"""Read-only rendered integration gate; run after the pinned book build."""
import json
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
from check_book import check_activity_publication
ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.tags = []; self.feed(text)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

def audit(root=ROOT):
    page = root / '_build/html/Chapter02/vectors.html'
    tags = Page(page.read_text()).tags
    frames = [a for t,a in tags if t == 'iframe' and 'etamu-interactive' in a.get('class','').split()]
    links = [a for t,a in tags if t == 'a' and 'etamu-activity-link' in a.get('class','').split()]
    expected = {'distance-displacement.html','vector-addition.html','vector-components.html','vector-products.html'}
    assert len(frames) == len(links) == 4
    assert {Path(a['src']).name for a in frames} == expected
    assert {a['src'] for a in frames} == {a['href'] for a in links}
    assert len({a.get('title') for a in frames}) == 4
    for a in frames:
        assert a.get('title') and a.get('loading') == 'lazy'
        u = urlsplit(a['src']); assert not u.scheme and not u.netloc and not u.path.startswith('/')
        check_activity_publication(page.parent / unquote(u.path))
    for a in links:
        assert a.get('target') == '_blank' and {'noopener','noreferrer'} <= set(a.get('rel','').split())
    ids = [a['id'] for t,a in tags if 'id' in a]
    labels = ['displacement-path-fig','geometric-construction-example','direction-angle-example']
    for label in labels:
        assert ids.count(label) == 1, label
    report = json.loads((root/'_build/reading-parsed-audit.json').read_text())
    source = json.loads((root/'Design/CHAPTER02_READING_COMPARISON_v1.1.12.06.02.json').read_text())
    historical = json.loads((root/'Design/reading-hosted-review-v1.1.06.25.07.json').read_text())['comparison']
    comparison = {}
    assert set(report['chapters']) == set(source) == set(historical)
    for path, entry in report['chapters'].items():
        comparison[path] = {}
        for key, values in entry['comparison'].items():
            assert values['source'] == source[path]['integrated_corrected'][key], (path,key)
            comparison[path][key] = dict(values, historical_parsed=historical[path][key]['parsed'], historical_delta=values['parsed']-historical[path][key]['parsed'])
    result = {'frames': frames, 'links': links, 'native_ids': labels, 'reading_comparison': comparison,
              'historical_reference': 'v1.1.06.25.07; not a v1.1.10 parsed baseline',
              'pending_manual': ['figure numbers 2.1–2.21, captions and credits','static-first tabs, animation playback, computational outputs, examples and checkpoints','Chapter 1 and 2 parsed semantic review','same-origin interaction and security']}
    (root/'chapter02-rendered-audit.json').write_text(json.dumps(result, indent=2)+'\n')
    print('Four rendered activity paths, published dependencies, native IDs and fourteen reading comparisons verified; manual acceptance remains pending.')

if __name__ == '__main__':
    audit()
