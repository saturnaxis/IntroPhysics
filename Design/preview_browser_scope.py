"""Conservative development-only selection; production workflows are unchanged."""
import argparse
import ast
import io
import tokenize
import re
import json
import os
from pathlib import Path
import subprocess

ANCHORS = dict(zip(
    ("car-first-law", "lawnmower", "comparing-forces", "sled", "soccer-ball", "mass-of-car", "several-forces", "lifting-stone", "stationary-object", "cart-part-1", "cart-part-2", "skier", "tightrope", "two-block-incline", "two-block-contact", "pulley"),
    ("applying-newton-s-1st-law-to-your-car", "pushing-a-lawnmower", "comparing-forces", "thrust-on-a-sled", "force-on-a-soccer-ball", "mass-of-a-car", "several-forces", "lifting-a-stone", "forces-on-a-stationary-object", "force-on-the-cart-part-1", "force-on-the-cart-part-2", "weight-on-an-incline", "tension-in-a-tightrope", "two-blocks-on-an-inclined-plane", "two-blocks-in-contact", "block-on-the-table")))
ANCHORS = {"ch05-"+key: "example-problem-"+value for key,value in ANCHORS.items()}

def formatting_targets(plan, read):
    if plan.get("chapters") != ["Chapter05"] or len(plan.get("notebooks", [])) != 1:
        return []
    item = plan["notebooks"][0]
    if item["path"] != "Chapter05/newtons-laws.ipynb":
        return []
    try:
        old, new = (json.loads(read(side, item["path"]))["cells"] for side in ("base", "head"))
        targets = []
        for cell in item["cells"]:
            i = cell["index"]
            anchor = ANCHORS[cell["verification_id"]]
            if cell.get("editorial"):
                targets.append(anchor)
                continue
            a, b = (ast.dump(ast.parse("".join(c[i]["source"])), include_attributes=False) for c in (old,new))
            if a != b:
                return []
            targets.append(anchor)
        return sorted(set(targets))
    except (KeyError, ValueError, TypeError, SyntaxError, IndexError):
        return []

def layout_neutral(old, new):
    """Only bounded horizontal whitespace edits; never infer safety from AST alone."""
    a, b = old.splitlines(), new.splitlines()
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if x == y:
            continue
        if "\t" in x or "\t" in y or len(y) > 80:
            return False
        if len(x)-len(x.lstrip()) != len(y)-len(y.lstrip()):
            return False
        if re.sub(r" +", "", x) != re.sub(r" +", "", y):
            return False
    def tokens(source):
        return [(t.type, t.string) for t in tokenize.generate_tokens(io.StringIO(source).readline)]
    try:
        return tokens(old) == tokens(new)
    except (tokenize.TokenError, IndentationError):
        return False

def neutral_targets(plan, read):
    if not formatting_targets(plan, read):
        return False
    item = plan["notebooks"][0]
    old, new = (json.loads(read(side, item["path"]))["cells"] for side in ("base", "head"))
    return all(not c.get("editorial") and layout_neutral("".join(old[c["index"]]["source"]), "".join(new[c["index"]]["source"])) for c in item["cells"])

def outputs_preserved():
    path = "Chapter05/newtons-laws.html"
    old = subprocess.check_output(["git", "show", "origin/gh-pages:preview/"+path]).decode()
    new = (Path("_build/html")/path).read_text()
    for pattern in (r'<img\b[^>]*>', r'<div class="output stream[^"]*"[^>]*>[\s\S]*?</div>\s*</div>'):
        a, b = sorted(re.findall(pattern, old)), sorted(re.findall(pattern, new))
        if not a or a != b:
            return False
    for src in re.findall(r'<img\b[^>]*\bsrc="(\.\./_images/[^"]+)"', new):
        name = src.removeprefix("../")
        if (Path("_build/html")/name).read_bytes() != subprocess.check_output(["git", "show", "origin/gh-pages:preview/"+name]):
            return False
    return True

def choose(plan, retained, before, event):
    if event != "push" or before != plan["base"] or retained != plan["base"]:
        return "full"
    if plan["mode"] == "none":
        return "none"
    if plan["mode"] != "chapter" or "Chapter05" in plan["chapters"]:
        return "full"
    return "chapter"

def main():
    plan = json.loads(Path("preview-change-scope.json").read_text())
    retained = json.loads(subprocess.check_output(["git", "show", "origin/gh-pages:preview/preview-source.json"]))["sha"]
    mode = choose(plan, retained, os.environ.get("PUSH_BEFORE"), os.environ.get("EVENT_NAME"))
    targets = []
    if mode == "full" and plan["mode"] == "chapter" and retained == plan["base"] == os.environ.get("PUSH_BEFORE") and os.environ.get("EVENT_NAME") == "push":
        targets = formatting_targets(plan, lambda side,path: subprocess.check_output(["git","show",plan[side]+":"+path]))
        if targets:
            try:
                if outputs_preserved():
                    mode = "none" if neutral_targets(plan, lambda side,path: subprocess.check_output(["git","show",plan[side]+":"+path])) else "examples"
            except (OSError, subprocess.CalledProcessError, UnicodeError):
                pass
    editorial = mode == "examples" and all(c.get("editorial") for n in plan["notebooks"] for c in n["cells"])
    report = {"editorial": editorial, "mode": mode, "plan": plan, "retained": retained, "targets": targets if mode in ("examples", "none") else [], "reason": "bounded whitespace and preserved outputs" if mode == "none" and targets else mode}
    Path("preview-browser-scope.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report))
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        print("mode=" + mode, file=out)

def browser():
    import functools
    import http.server
    import threading
    from playwright.sync_api import sync_playwright
    report = json.loads(Path("preview-browser-scope.json").read_text())
    assert report["mode"] == "chapter"
    root = Path("_build/html").resolve()
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for notebook in report["plan"]["notebooks"]:
                path = str(Path(notebook["path"]).with_suffix(".html"))
                assert (root/path).is_file(), path
                for width,height in ((1440,900),(768,1024),(390,844)):
                    for theme in ("light","dark"):
                        page = browser.new_page(viewport={"width":width,"height":height}, color_scheme=theme)
                        response = page.goto(f"http://127.0.0.1:{server.server_port}/{path}", wait_until="domcontentloaded")
                        assert response.ok
                        page.locator("html").evaluate("(e,t)=>e.dataset.theme=t",theme)
                        header = page.locator("#development-preview-header")
                        assert header.count() == 1 and header.is_visible()
                        assert header.locator("a").get_attribute("href").endswith("/"+report["plan"]["head"])
                        assert page.locator("main").count() >= 1
                        print(f"Affected chapter smoke passed: {path} {width}x{height} {theme}", flush=True)
                        page.close()
            browser.close()
    finally:
        server.shutdown()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--browser", action="store_true")
    args = parser.parse_args()
    browser() if args.browser else main()
