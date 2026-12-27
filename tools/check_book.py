"""Check active book sources and rendered local links; baseline legacy source findings."""
import argparse
import collections
import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import nbformat
import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'Design/source-regression.json'

def pages():
    toc = yaml.safe_load((ROOT / '_toc.yml').read_text())
    def walk(node):
        if 'file' in node:
            yield node['file']
        for key in ('parts', 'chapters', 'sections'):
            for child in node.get(key, []):
                yield from walk(child)
    yield toc['root']
    yield from walk(toc)

def source_path(name):
    p = ROOT / name
    candidates = [p] if p.suffix else [p.with_suffix('.md'), p.with_suffix('.ipynb')]
    found = [x for x in candidates if x.is_file()]
    if len(found) != 1:
        raise ValueError(f'Missing or ambiguous TOC source: {name}')
    return found[0]

def check_narration(text, location):
    if re.search(r'_static/audio/Chapter\d+_|class=["\']audio-card["\']|This narration is AI-generated from the course text|This audio is AI-generated', text, re.I):
        raise ValueError(f'Course narration reintroduced: {location}')

def inventory():
    findings = collections.Counter()
    labels = collections.Counter()
    refs = []
    chapters = []
    for name in pages():
        p = source_path(name)
        rel = p.relative_to(ROOT).as_posix()
        if p.suffix == '.ipynb':
            nb = nbformat.read(p, as_version=4)
            nbformat.validate(nb)
            if re.match(r'Chapter\d+/', rel):
                chapters.append(rel)
            text = '\n'.join(c.source for c in nb.cells if c.cell_type == 'markdown')
        else:
            text = p.read_text(encoding='utf-8')
        if rel in chapters: check_narration(text, rel)
        for label in re.findall(r'^\s*`{3,}\{figure-md\}\s+([^\s]+)', text, re.M):
            labels[label] += 1
        for label in re.findall(r'^\s*\(([^\s()]+)\)=\s*$', text, re.M):
            labels[label] += 1
        for label in re.findall(r'^\s*:label:\s*(\S+)', text, re.M):
            labels[label] += 1
        for block in re.findall(r'^\s*`{3,}\{glue:figure\}[^\n]*\n((?:[ \t]*:[^\n]*\n)*)', text, re.M):
            for label in re.findall(r'^\s*:name:\s*(\S+)', block, re.M):
                labels[label] += 1
        for label in re.findall(r'\{(?:ref|numref)\}`([^`]+)`', text):
            refs.append((rel, label.rsplit('<', 1)[-1].rstrip('>').strip()))
        for target in re.findall(r'<(?:img|iframe|audio|source)\b[^>]*?\bsrc\s*=\s*["\']([^"\']+)', text, re.I):
            u = urlsplit(target)
            if not u.scheme and not u.netloc and u.path and not u.path.startswith('/') and not (p.parent / unquote(u.path)).exists():
                findings[f'missing local media | {rel} | {target}'] += 1
    if len(chapters) != 14 or {p.split('/')[0] for p in chapters} != {f'Chapter{i:02}' for i in range(1,15)}:
        raise ValueError('Expected exactly one active notebook per chapter, 01–14')
    for label, count in labels.items():
        if count > 1:
            findings[f'duplicate explicit label | {label}'] = count - 1
    for rel, label in refs:
        if label not in labels:
            findings[f'unresolved explicit-label candidate | {rel} | {label}'] += 1
    return dict(sorted(findings.items())), chapters

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.targets = []; self.ids = set(); self.elements = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.elements.append((tag, a))
        if a.get('id'): self.ids.add(a['id'])
        for key in ('href', 'src'):
            if a.get(key): self.targets.append(a[key])

ACTIVITY_DOCUMENT_CLASS = 'etamu-activity-document'
ACTIVITY_SCOPE = ':where(html.etamu-activity-document)'


def check_activity_stylesheet(css, location):
    """Fail closed on unscoped rules in shared activity CSS, including nested media rules."""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    # The shared layout uses ordinary selector blocks and conditional media rules.
    # Reject at-rules that can introduce unscoped styles (e.g. @import or @font-face).
    if re.search(r'@(?!media\b)[\w-]+', css):
        raise ValueError(f'Unsupported activity stylesheet at-rule: {location}')
    for match in re.finditer(r'(?:(?<=\{)|(?<=\})|\A)\s*([^{}]+?)\s*\{', css):
        selectors = match.group(1).strip()
        if selectors.startswith('@media'):
            continue
        # Split top-level comma-separated selectors, not commas within functions.
        depth = 0
        start = 0
        for i, ch in enumerate(selectors + ','):
            if ch in '([':
                depth += 1
            elif ch in ')]':
                depth -= 1
            elif ch == ',' and depth == 0:
                selector = selectors[start:i].strip()
                if not selector.startswith(ACTIVITY_SCOPE):
                    raise ValueError(f'Unscoped activity CSS selector: {location}: {selector}')
                start = i + 1
        if depth != 0 or start != len(selectors) + 1:
            raise ValueError(f'Invalid activity CSS selector list: {location}: {selectors}')


def check_activity_styles():
    directory = ROOT / '_static/interactives'
    for stylesheet in sorted(directory.rglob('*.css')):
        check_activity_stylesheet(stylesheet.read_text(encoding='utf-8'), stylesheet)
    for source in sorted(directory.glob('*.html')):
        parser = Links()
        parser.feed(source.read_text(encoding='utf-8'))
        roots = [a for tag, a in parser.elements if tag == 'html']
        if len(roots) != 1 or ACTIVITY_DOCUMENT_CLASS not in roots[0].get('class', '').split():
            raise ValueError(f'Missing activity CSS isolation marker: {source}')


def check_book_activity_scope(parser, page):
    if any(tag == 'html' and ACTIVITY_DOCUMENT_CLASS in a.get('class', '').split() for tag, a in parser.elements):
        raise ValueError(f'Activity CSS isolation marker leaked into book page: {page}')


def check_chapter1_media(parser, page):
    """Fail deployment for missing revised figure assets or broken activity navigation."""
    source = ROOT / 'Chapter01/units-and-measurement.ipynb'
    text = '\n'.join(c.source for c in nbformat.read(source, as_version=4).cells if c.cell_type == 'markdown')
    expected = set(json.loads((ROOT / 'Design/chapter01-svg-manifest.json').read_text()))
    declared = set(re.findall(r'\{etamu-figure-image\} /Chapter01/([\w]+\.svg)', text))
    if declared != expected:
        raise ValueError(f'Chapter 1 figure declaration mismatch: missing {sorted(expected-declared)}, unexpected {sorted(declared-expected)}')
    images = collections.defaultdict(list)
    for tag, a in parser.elements:
        if tag == 'img':
            url = a.get('src', '')
            images[Path(unquote(urlsplit(url).path)).name].append(url)
    errors = []
    for name in sorted(expected):
        source_asset = ROOT / 'Chapter01' / name
        if not source_asset.is_file():
            errors.append(f'missing source asset: {source_asset}')
            continue
        if not images[name]:
            errors.append(f'missing rendered reference: {name}')
            continue
        for url in images[name]:
            dest = page.parent / unquote(urlsplit(url).path)
            if not dest.is_file():
                errors.append(f'missing published asset: {name} ({url})')
            elif dest.read_bytes() != source_asset.read_bytes():
                errors.append(f'published asset differs from source: {name} ({url})')
    if errors:
        raise ValueError('Chapter 1 SVG validation failed:\n' + '\n'.join(errors))
    frames = [a.get('src') for tag, a in parser.elements if tag == 'iframe' and 'etamu-interactive' in a.get('class', '').split()]
    links = [a for tag, a in parser.elements if tag == 'a' and 'etamu-activity-link' in a.get('class', '').split()]
    if len(frames) != 8 or len(set(frames)) != 8 or len(links) != 8 or set(frames) != {a.get('href') for a in links}:
        raise ValueError('Chapter 1 activity links must match all eight iframe URLs')
    for a in links:
        if a.get('target') != '_blank' or 'download' in a or not {'noopener', 'noreferrer'} <= set(a.get('rel', '').split()):
            raise ValueError('Chapter 1 activity link is not safe new-tab navigation')
        check_activity_publication(page.parent / a['href'])


def check_activity_publication(destination):
    """Check the activity document and its executable/static dependencies, not just its link."""
    source = ROOT / '_static/interactives' / destination.name
    if not source.is_file():
        raise ValueError(f'Missing source activity: {source}')
    parser = Links()
    parser.feed(source.read_text(encoding='utf-8'))
    dependencies = {
        a['src'] for tag, a in parser.elements if tag == 'script' and a.get('src')
    } | {
        a['href'] for tag, a in parser.elements
        if tag == 'link' and 'stylesheet' in a.get('rel', '').split() and a.get('href')
    }
    required = {source.with_suffix('.js').name, 'bridge.js', 'layout.css'}
    if not required <= dependencies:
        raise ValueError(f'Missing source activity dependency reference: {source.name}: {sorted(required - dependencies)}')
    assets = [(source, destination)]
    for url in sorted(dependencies):
        u = urlsplit(url)
        if u.scheme or u.netloc or not u.path or u.path.startswith('/'):
            raise ValueError(f'Expected local activity dependency: {source.name}: {url}')
        path = Path(unquote(u.path))
        assets.append((source.parent / path, destination.parent / path))
    for original, published in assets:
        if not original.is_file():
            raise ValueError(f'Missing source activity asset: {original} ({source.name})')
        if not published.is_file():
            raise ValueError(f'Missing published activity asset: {published} ({source.name})')
        if published.read_bytes() != original.read_bytes():
            raise ValueError(f'Published activity asset differs from source: {published} ({source.name})')


def check_homework_navigation(root):
    """Require the rendered guide, chapter and primer links to reach real targets."""
    guide = root / 'Preamble/preparing-homework.html'
    chapter = root / 'Chapter01/units-and-measurement.html'
    primer = root / 'Preamble/computational-writing-primer.html'
    faq = root / 'Preamble/course-faq.html'

    def parse(page):
        if not page.is_file():
            raise ValueError(f'Missing rendered homework page: {page}')
        parsed = Links()
        parsed.feed(page.read_text(encoding='utf-8'))
        return parsed

    def require_link(start, target, anchors=None):
        source_parser = parse(start)
        target_parser = parse(target)
        for tag, attrs in source_parser.elements:
            if tag != 'a' or not attrs.get('href'):
                continue
            u = urlsplit(attrs['href'])
            if u.scheme or u.netloc:
                continue
            actual = (start.parent / unquote(u.path)).resolve() if u.path else start.resolve()
            fragment = unquote(u.fragment)
            if actual == target.resolve() and (anchors is None or fragment in anchors and fragment in target_parser.ids):
                return
        raise ValueError(f'Missing rendered homework navigation: {start.name} -> {target.name} ({anchors or "page"})')

    require_link(chapter, guide, {'preparing-homework', 'preparing-your-homework'})
    require_link(guide, chapter, {'sec-solving-problems-physics', 'solving-problems-in-physics'})
    for label, heading in [('primer-colab', 'working-in-google-colab'), ('primer-python', 'python-basics-for-physics'), ('primer-markdown', 'writing-in-markdown'), ('primer-math', 'mathematics-with-latex')]:
        require_link(guide, primer, {label, heading})
    require_link(guide, faq)


class OutputImages(HTMLParser):
    """Collect images inside visible MyST-NB cell output containers."""
    void = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
    def __init__(self):
        super().__init__()
        self.stack = []
        self.images = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = set(a.get('class', '').split())
        output = 'cell_output' in classes
        hidden = ('hidden' in a or a.get('aria-hidden') == 'true' or
                  'hide-output' in classes or 'remove-output' in classes or
                  tag == 'details' and 'open' not in a)
        if tag == 'img' and any(x[1] for x in self.stack) and not hidden and not any(x[2] for x in self.stack):
            self.images.append(a.get('src', ''))
        if tag not in self.void:
            self.stack.append((tag, output, hidden))
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.void: self.handle_endtag(tag)


def check_chapter2_outputs(page):
    # Baseline: twelve saved PNG outputs in visible cells; cell 48 is hide-cell.
    parser = OutputImages()
    parser.feed(page.read_text(encoding='utf-8'))
    valid = 0
    for src in parser.images:
        u = urlsplit(src)
        if u.scheme or u.netloc or not u.path or u.path.startswith('/'):
            continue
        asset = page.parent / unquote(u.path)
        if asset.is_file() and asset.stat().st_size and asset.suffix.lower() in {'.png', '.svg', '.jpg', '.jpeg', '.webp'}:
            valid += 1
    if valid < 12:
        raise ValueError(f'Chapter 2 computational figure outputs: expected at least 12 visible local images, found {valid}')


def rendered():
    root = ROOT / '_build/html'
    issues = collections.Counter()
    for name in pages():
        p = root / Path(name).with_suffix('.html')
        if not p.is_file() or not p.stat().st_size:
            raise ValueError(f'Missing rendered page: {p}')
        text = p.read_text(encoding='utf-8')
        if re.match(r'Chapter\d+/', name): check_narration(text, name)
        parser = Links(); parser.feed(text)
        check_book_activity_scope(parser, p)
        if Path(name).with_suffix("").as_posix() == "Chapter01/units-and-measurement": check_chapter1_media(parser, p)
        if Path(name).with_suffix("").as_posix() == "Chapter02/vectors": check_chapter2_outputs(p)
        for target in parser.targets:
            u = urlsplit(target)
            if u.scheme or u.netloc or u.path.startswith('/') or not u.path: continue
            dest = p.parent / unquote(u.path)
            if not dest.exists(): issues[f'{p.relative_to(root)} | {target}'] += 1
    if any(Path(name).with_suffix('').as_posix() == 'Preamble/preparing-homework' for name in pages()):
        check_homework_navigation(root)
    return dict(sorted(issues.items()))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--html', action='store_true'); ap.add_argument('--report', type=Path); args = ap.parse_args()
    from check_accepted_figures import check_accepted_figures
    check_accepted_figures(ROOT)
    check_activity_styles()
    findings, chapters = inventory()
    baseline = json.loads(BASE.read_text())
    if chapters != baseline['chapters']: raise ValueError('Active chapter paths/order changed')
    new = {k:v for k,v in findings.items() if v > baseline['findings'].get(k,0)}
    report = {'source_findings': findings, 'new_source_findings': new, 'rendered_link_candidates': rendered() if args.html else None}
    if args.report: args.report.write_text(json.dumps(report, indent=2)+'\n')
    print(f'Validated {len(chapters)} active chapters; {sum(findings.values())} source candidates, {len(new)} new; rendered link candidates: {len(report["rendered_link_candidates"] or {}) if args.html else "not checked"}')
    if new: raise SystemExit('New source regression candidates: '+json.dumps(new))

if __name__ == '__main__': main()
