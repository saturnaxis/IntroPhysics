"""Conservative development-only selection; production workflows are unchanged."""
import argparse
import json
import os
from pathlib import Path
import subprocess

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
    report = {"mode": mode, "plan": plan, "retained": retained}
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
