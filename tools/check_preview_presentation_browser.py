"""Exercise the actual rendered preview in Chromium, not a mock page."""
import functools
import http.server
import json
from pathlib import Path
import threading
from playwright.sync_api import sync_playwright

root = Path("_build/html").resolve()
manifest = json.loads((root/"preview-source.json").read_text())
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root)))
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/Chapter05/newtons-laws.html"
try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width, height in ((1440,900),(768,1024),(390,844)):
            for zoom in (1,1.2,2):
                for theme in ("light","dark"):
                    page = browser.new_page(viewport={"width":width,"height":height}, color_scheme=theme)
                    page.goto(url+"#example-problem-mass-of-a-car", wait_until="domcontentloaded")
                    page.locator("html").evaluate("(e,t)=>e.dataset.theme=t",theme)
                    page.locator("html").evaluate("(e,z)=>e.style.zoom=z",zoom)
                    header = page.locator("#development-preview-header")
                    assert header.count()==1
                    assert "v"+manifest["development"] in header.inner_text()
                    assert header.locator("a").get_attribute("href").endswith("/"+manifest["sha"])
                    for target in ("#example-problem-mass-of-a-car","#example-problem-several-forces"):
                        page.locator(target).scroll_into_view_if_needed()
                        page.wait_for_timeout(150)
                        box=header.bounding_box()
                        assert box and box["y"]>=-1 and box["y"]+box["height"]<=height+1, (width,zoom,theme,target,box)
                        assert box["x"]>=-1 and box["x"]+box["width"]<=width+1
                        assert header.locator("a").evaluate("(e)=>{const r=e.getBoundingClientRect();return e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))}"), "Header link obscured"
                    page.close()
        browser.close()
finally:
    server.shutdown()
print("18 preview browser cases passed")
