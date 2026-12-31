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
                    section = page.locator("#example-problem-force-on-the-cart-part-2")
                    verification = section.locator("details.etamu-verification-dropdown")
                    # Use native details state, not a CSS-only concealment.
                    assert verification.count() == 1
                    solution = section.locator("details.etamu-dropdown:not(.etamu-verification-dropdown)")
                    assert solution.count() == 1
                    assert not verification.evaluate("(e)=>e.open") and not solution.evaluate("(e)=>e.open")
                    assert section.locator("blockquote").first.is_visible()
                    cell = verification.locator(".cell")
                    assert cell.count() == 1 and section.locator(".cell").count() == 1
                    assert cell.locator(".cell_input").count() == 1
                    assert cell.locator(".output.stream").count() == 1
                    assert cell.locator(".cell_output img").count() >= 1
                    assert not cell.is_visible()
                    summary = verification.locator("summary")
                    summary.focus()
                    summary.press("Enter")
                    assert verification.evaluate("(e)=>e.open") and not solution.evaluate("(e)=>e.open")
                    assert cell.locator(".cell_input").is_visible()
                    assert cell.locator(".output.stream").is_visible()
                    assert cell.locator(".cell_output img").first.is_visible()
                    assert "52.5 N" in cell.inner_text()
                    summary.press("Enter")
                    assert not cell.is_visible()
                    solution.locator("summary").click()
                    assert solution.evaluate("(e)=>e.open") and not verification.evaluate("(e)=>e.open")
                    page.close()
        page = browser.new_page(java_script_enabled=False)
        page.goto(url+"#example-problem-force-on-the-cart-part-2", wait_until="domcontentloaded")
        verification = page.locator("details.etamu-verification-dropdown")
        assert verification.count() == 1
        assert verification.get_attribute("open") is None
        assert not verification.locator(".cell").is_visible()
        assert "Show computational verification" in verification.locator("summary").inner_text()
        page.close()
        print("1 additional JavaScript-disabled concealment case passed")
        browser.close()
finally:
    server.shutdown()
print("18 preview browser cases passed")
