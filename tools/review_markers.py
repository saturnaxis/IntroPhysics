"""Temporary review annotations for generated preview HTML only."""
import json
import re
from html import escape
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath

TOKEN = "etamu-review-marker"
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
CSS = """<style id="etamu-review-marker-style">
.etamu-review-marker { outline: 1px solid #b45309; outline-offset: -1px; border-radius: 4px; }
.etamu-review-marker-label { color: #92400e; font-size: .8rem; font-weight: 600; overflow-wrap: anywhere; }
[data-theme="dark"] .etamu-review-marker { outline-color: #fbbf24; }
[data-theme="dark"] .etamu-review-marker-label { color: #fbbf24; }
</style>"""

class Node:
    def __init__(self, tag, attrs, start, opening_end, parent):
        self.tag, self.attrs, self.start, self.opening_end, self.parent = tag, dict(attrs), start, opening_end, parent
        self.end = opening_end
        self.children = []
        self.text = ""

    def descendants(self):
        for child in self.children:
            yield child
            yield from child.descendants()

    def has_class(self, name):
        return name in self.attrs.get("class", "").split()

class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.source = source
        self.lines = [0] + [m.end() for m in re.finditer("\n", source)]
        self.root = Node("", [], 0, 0, None)
        self.stack = [self.root]
        self.feed(source)
        self.close()

    def position(self):
        line, col = self.getpos()
        return self.lines[line-1] + col

    def handle_starttag(self, tag, attrs):
        start = self.position()
        node = Node(tag, attrs, start, start + len(self.get_starttag_text()), self.stack[-1])
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.stack.pop()

    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                self.stack[i].end = self.source.index(">", self.position()) + 1
                del self.stack[i:]
                return

    def handle_data(self, data):
        for node in self.stack:
            node.text += data

def unique(items, description):
    items = list(items)
    if len(items) != 1:
        raise ValueError(f"Expected one {description}; found {len(items)}")
    return items[0]

def inventory(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) != {"revision", "regions"} or not isinstance(data["revision"], str) or not re.fullmatch(r"\d+(?:\.\d+)+", data["revision"]) or not isinstance(data["regions"], list):
        raise ValueError("Invalid review inventory")
    seen = set()
    for entry in data["regions"]:
        if not isinstance(entry, dict) or set(entry) != {"page", "section", "region"} or not all(isinstance(v, str) and v for v in entry.values()):
            raise ValueError("Invalid review entry")
        page = PurePosixPath(entry["page"])
        if page.is_absolute() or ".." in page.parts or "\\" in entry["page"] or page.suffix != ".html" or page.as_posix() != entry["page"]:
            raise ValueError("Unsafe review page")
        if entry["region"] not in {"Math", "Verification", "Code", "Section", "Figure", "Interactive"}:
            raise ValueError("Unknown review region")
        key = tuple(entry[k] for k in ("page", "section", "region"))
        if key in seen:
            raise ValueError("Duplicate review entry")
        seen.add(key)
    return data

def mark_html(source, entries, revision):
    if TOKEN in source:
        raise ValueError("Review markup already present; rebuild clean HTML")
    if not entries:
        return source
    doc = Document(source)
    nodes = list(doc.root.descendants())
    ranges, summaries = [], {}
    for entry in entries:
        target = unique((n for n in nodes if n.attrs.get("id") == entry["section"]), entry["section"])
        region = entry["region"]
        if region in {"Section", "Figure", "Interactive"}:
            start, end = target.start, target.end
        elif region == "Code":
            cell = unique((n for n in target.children if n.has_class("cell")), "direct computational cell")
            start, end = cell.start, cell.end
        else:
            body = unique((n for n in target.descendants() if n.has_class("etamu-dropdown-body")), "solution body")
            heading = unique((n for n in body.children if n.tag == "p" and n.text.strip() == "The " + region), region)
            siblings = body.children
            index = siblings.index(heading)
            following = next((n for n in siblings[index+1:] if n.tag == "hr"), None)
            start = heading.start
            end = following.start if following else siblings[-1].end
            details = body.parent
            if details.tag != "details":
                raise ValueError("Expected native solution dropdown")
            summary = unique((n for n in details.children if n.tag == "summary"), "dropdown summary")
            summaries[summary.opening_end] = summary
        if end <= start:
            raise ValueError("Unclosed review target")
        ranges.append((start, end, region))
    ranges.sort()
    if any(a[1] > b[0] for a, b in zip(ranges, ranges[1:])):
        raise ValueError("Overlapping review targets")
    edits = []
    for start, end, region in ranges:
        label = escape(f"Revised · {revision} · {region}")
        edits.extend([(start, f'<div class="{TOKEN}"><div class="{TOKEN}-label">{label}</div>'), (end, "</div>")])
    for pos in summaries:
        edits.append((pos, f'<span class="{TOKEN}-label">Revised solution · {escape(revision)} </span>'))
    head = unique((n for n in nodes if n.tag == "head"), "HTML head")
    if head.end <= head.opening_end:
        raise ValueError("Unclosed HTML head")
    edits.append((source.rfind("</", head.opening_end, head.end), CSS))
    for pos, value in sorted(edits, key=lambda e: e[0], reverse=True):
        source = source[:pos] + value + source[pos:]
    return source

def apply(root, manifest):
    data = inventory(manifest)
    pages = {}
    for entry in data["regions"]:
        pages.setdefault(entry["page"], []).append(entry)
    rendered = {}
    for page, entries in pages.items():
        path = root / page
        if not path.resolve().is_relative_to(root.resolve()) or not path.is_file():
            raise ValueError(f"Missing or unsafe review page: {page}")
        rendered[path] = mark_html(path.read_text(encoding="utf-8"), entries, data["revision"])
    for path, source in rendered.items():
        path.write_text(source, encoding="utf-8")
    print(f"Review markers: {len(data['regions'])} regions on {len(pages)} pages")

def require_clean(root, manifest):
    if inventory(manifest)["regions"]:
        raise ValueError("Pending author review blocks production")
    for path in root.rglob("*"):
        if path.is_file() and path.suffix.lower() in {".html", ".css", ".js"} and TOKEN in path.read_text(encoding="utf-8"):
            raise ValueError(f"Review markup in production: {path}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    require_clean(args.root, args.manifest)
