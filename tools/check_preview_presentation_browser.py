"""Exercise the actual rendered preview in Chromium, not a mock page."""
import functools
import http.server
import json
from pathlib import Path
import threading
import os
import time
import sys
from playwright.sync_api import sync_playwright

root = Path("_build/html").resolve()
manifest = json.loads((root/"preview-source.json").read_text())
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root)))
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/Chapter05/newtons-laws.html"
timing_path = Path(os.environ.get("PREVIEW_CASE_TIMING", "preview-case-timing.json"))
selected = int(sys.argv[1]) if len(sys.argv) == 2 else None
assert selected is None or 0 <= selected < 19
targets = None
if os.environ.get("PREVIEW_TARGETED_EXAMPLES") == "1":
    scope = json.loads(Path("preview-browser-scope.json").read_text())
    assert scope["mode"] == "examples" and scope["plan"]["head"] == manifest["sha"]
    targets = set(scope["targets"])
    assert targets
case_index = -1
timings = []
active_case = None

def record_case(status):
    global active_case
    if active_case is None:
        return
    case, started = active_case
    timings.append({**case, "seconds": round(time.monotonic()-started, 6), "status": status})
    timing_path.write_text(json.dumps({"schema": 1, "sha": manifest["sha"], "development": manifest["development"], "run_id": os.environ.get("GITHUB_RUN_ID"), "cases": timings}, indent=2)+"\n")
    active_case = None

try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width, height in ((1440,900),(768,1024),(390,844)):
            for zoom in (1,1.2,2):
                for theme in ("light","dark"):
                    case_index += 1
                    if selected is not None and selected != case_index:
                        continue
                    active_case = ({"kind": "responsive", "width": width, "height": height, "zoom": zoom, "theme": theme}, time.monotonic())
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
                    if targets is None or "example-problem-force-on-the-cart-part-2" in targets:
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
                        solution.locator(":scope > summary").click()
                        assert solution.evaluate("(e)=>e.open") and not verification.evaluate("(e)=>e.open")
                    for anchor, expected, images in [["example-problem-applying-newton-s-1st-law-to-your-car","Parked car net force:",1],["example-problem-pushing-a-lawnmower","2.1 m/s^2",1],["example-problem-comparing-forces","Constant velocity horizontal force sum:",1],["example-problem-thrust-on-a-sled","2.6e+04 N",1],["example-problem-force-on-a-soccer-ball","3.05 N",1],["example-problem-mass-of-a-car","3000 kg",0],["example-problem-several-forces","0.9151",0],["example-problem-lifting-a-stone","207.523 N",1],["example-problem-forces-on-a-stationary-object","[0, 0]",0],["example-problem-force-on-the-cart-part-1","1.5 m/s^2",1],["example-problem-weight-on-an-incline","4.1 m/s^2",1],["example-problem-tension-in-a-tightrope","3900 N",0],["example-problem-two-blocks-on-an-inclined-plane","draw_two_block_fbd",1],["example-problem-two-blocks-in-contact","draw_contact_fbd",1],["example-problem-block-on-the-table","3.92 m/s^2",1]]:
                        if targets is not None and anchor not in targets:
                            continue
                        example = page.locator("#"+anchor)
                        verify = example.locator("details.etamu-verification-dropdown")
                        worked = example.locator("details.etamu-dropdown:not(.etamu-verification-dropdown)")
                        assert verify.count() == worked.count() == 1, anchor
                        assert not verify.evaluate("(e)=>e.open") and not worked.evaluate("(e)=>e.open"), anchor
                        assert example.get_by_text("The Problem", exact=True).is_visible(), anchor
                        code = verify.locator(".cell")
                        assert code.count() == example.locator(".cell").count() == 1, anchor
                        assert not code.is_visible(), anchor
                        assert code.locator(".cell_input").count() == 1, anchor
                        if anchor in ("example-problem-two-blocks-on-an-inclined-plane", "example-problem-two-blocks-in-contact"):
                            assert code.locator(".output.stream").count() == 0, anchor
                        else:
                            assert code.locator(".output.stream").count() >= 1, anchor
                        assert code.locator(".cell_output img").count() == images, anchor
                        assert verify.get_by_text("The Verification", exact=True).count() == 1, anchor
                        summary = verify.locator("summary")
                        summary.focus()
                        summary.press("Enter")
                        assert verify.evaluate("(e)=>e.open") and not worked.evaluate("(e)=>e.open"), anchor
                        assert code.locator(".cell_input").is_visible(), anchor
                        assert expected in code.inner_text(), anchor
                        if anchor == "example-problem-weight-on-an-incline":
                            assert "3.4 m/s^2" in code.locator(".output.stream").inner_text(), anchor
                        if anchor == "example-problem-tension-in-a-tightrope":
                            assert "686.7 N; the weight is 686.7 N" in code.locator(".output.stream").inner_text(), anchor
                        if anchor == "example-problem-block-on-the-table":
                            stream = code.locator(".output.stream").inner_text()
                            assert "11.8 N" in stream and "(3.92, 0)" in stream and "(0, -3.92)" in stream
                        if anchor == "example-problem-block-on-the-table":
                            stream = "\n".join(code.locator(".output.stream").all_inner_texts())
                            assert "11.8 N" in stream and "(3.92, 0)" in stream and "(0, -3.92)" in stream, anchor
                        for output in code.locator(".cell_output .output, .cell_output img").all():
                            assert output.is_visible(), anchor
                        summary.press("Enter")
                        assert not code.is_visible(), anchor
                        worked.locator(":scope > summary").click()
                        assert worked.evaluate("(e)=>e.open") and not verify.evaluate("(e)=>e.open"), anchor
                        if anchor == "example-problem-block-on-the-table":
                            tip = worked.locator("details.etamu-pulley-tip")
                            assert tip.count() == 1 and not tip.evaluate("(e)=>e.open")
                            tip.locator("summary").focus()
                            tip.locator("summary").press("Enter")
                            assert tip.evaluate("(e)=>e.open") and not verify.evaluate("(e)=>e.open")
                            assert "tension" in worked.inner_text() and "perpendicular force vectors" in tip.inner_text()
                            tip.locator("summary").press("Enter")
                            assert not tip.evaluate("(e)=>e.open")
                        worked.locator(":scope > summary").click()
                    if targets is None:
                        helper = page.locator("details.etamu-fbd-helper-dropdown")
                        assert helper.count() == 1
                        assert helper.locator("xpath=ancestor::section[1]").get_attribute("id") == "vector-notation-for-force"
                        assert helper.locator("xpath=ancestor::div[contains(concat(' ',normalize-space(@class),' '),' tip ')]").count() >= 1
                        assert not helper.evaluate("(e)=>e.open")
                        helper_cell = helper.locator(".cell")
                        assert helper_cell.count() == 1 and not helper_cell.is_visible()
                        helper.locator("summary").focus()
                        helper.locator("summary").press("Enter")
                        assert helper_cell.locator(".cell_input").is_visible()
                        assert "def draw_fbd" in helper_cell.inner_text()
                        assert helper_cell.locator(".cell_output").count() == 0
                        helper.locator("summary").press("Enter")
                        assert not helper_cell.is_visible()
                        assert "def draw_fbd" not in page.locator("#example-problem-applying-newton-s-1st-law-to-your-car .cell_input").text_content()
                    print(f'Responsive configuration passed: {width}x{height}, zoom={zoom}, theme={theme}; selected examples={sorted(targets) if targets is not None else "all"}', flush=True)
                    page.close()
                    record_case("passed")
        if selected is None or selected == 18:
            active_case = ({"kind": "javascript_disabled"}, time.monotonic())
            page = browser.new_page(java_script_enabled=False)
            page.goto(url+"#example-problem-force-on-the-cart-part-2", wait_until="domcontentloaded")
            # The helper shares the verification class, but is not a worked example.
            assert page.locator("details.etamu-verification-dropdown").count() == 17
            assert page.locator("details.etamu-verification-dropdown:not(.etamu-fbd-helper-dropdown)").count() == 16
            assert page.locator("details.etamu-verification-dropdown.etamu-fbd-helper-dropdown").count() == 1
            assert page.locator("details.etamu-pulley-tip").count() == 1
            assert page.locator("details.etamu-pulley-tip.etamu-verification-dropdown").count() == 0
            helper = page.locator("details.etamu-fbd-helper-dropdown")
            assert helper.count() == 1 and helper.get_attribute("open") is None
            assert helper.locator("xpath=ancestor::section[1]").get_attribute("id") == "vector-notation-for-force"
            assert helper.locator(".cell").count() == 1 and not helper.locator(".cell").is_visible()
            print("JavaScript-disabled reusable helper concealment passed", flush=True)
            for anchor in ["example-problem-applying-newton-s-1st-law-to-your-car","example-problem-pushing-a-lawnmower","example-problem-comparing-forces","example-problem-thrust-on-a-sled","example-problem-force-on-a-soccer-ball","example-problem-mass-of-a-car","example-problem-force-on-the-cart-part-2","example-problem-several-forces","example-problem-lifting-a-stone","example-problem-forces-on-a-stationary-object","example-problem-force-on-the-cart-part-1","example-problem-weight-on-an-incline","example-problem-tension-in-a-tightrope","example-problem-two-blocks-on-an-inclined-plane","example-problem-two-blocks-in-contact","example-problem-block-on-the-table"]:
                if targets is not None and anchor not in targets:
                    continue
                section = page.locator("#"+anchor)
                verification = section.locator("details.etamu-verification-dropdown")
                solution = section.locator("details.etamu-dropdown:not(.etamu-verification-dropdown)")
                assert verification.count() == solution.count() == 1, anchor
                assert verification.get_attribute("open") is None, anchor
                assert solution.get_attribute("open") is None, anchor
                cell = verification.locator(".cell")
                assert cell.count() == section.locator(".cell").count() == 1, anchor
                assert not cell.is_visible(), anchor
                assert "Show computational verification" in verification.locator("summary").inner_text(), anchor
                print(f"JavaScript-disabled concealment passed: {anchor}", flush=True)
            pulley = page.locator("#example-problem-block-on-the-table")
            tip = pulley.locator("details.etamu-pulley-tip")
            assert tip.count() == 1 and tip.get_attribute("open") is None
            assert not tip.is_visible()
            pulley.locator("details.etamu-dropdown:not(.etamu-verification-dropdown) > summary").click()
            assert tip.is_visible()
            tip.locator("summary").click()
            assert tip.get_attribute("open") is not None
            assert pulley.locator("details.etamu-verification-dropdown").get_attribute("open") is None
            tip.locator("summary").click()
            assert tip.get_attribute("open") is None
            print("JavaScript-disabled pulley tip passed", flush=True)
            page.close()
            record_case("passed")
            print("1 additional JavaScript-disabled concealment case passed (16 examples)", flush=True)
        browser.close()
finally:
    try:
        record_case("failed")
    finally:
        server.shutdown()
if selected is None:
    print("18 preview browser cases passed; targets:", sorted(targets) if targets is not None else "all")
