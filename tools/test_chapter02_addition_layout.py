"""Responsive vector addition layout test; run with Playwright and Chromium."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
URL = (ROOT / "_static/interactives/vector-addition.html").as_uri()
with sync_playwright() as p:
    executable = os.environ.get("CHROMIUM_PATH")
    browser = p.chromium.launch(**({"executable_path": executable} if executable else {}), args=["--no-sandbox"])
    for width in (320, 375, 601, 720, 768, 1200):
        for theme in ("light", "dark"):
            for embedded in (False, True):
                page = browser.new_page(viewport={"width": width, "height": 950}, color_scheme=theme)
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(URL)
                # Only simulate the bridge's embedded styling flag; this is not an iframe test.
                page.evaluate("(embedded) => document.documentElement.dataset.embedded = String(embedded)", embedded)
                page.locator("#reset").click()
                assert page.locator("#magnitude").inner_text() == "5.00"
                assert page.locator("#rx").inner_text() == "4.00" and page.locator("#ry").inner_text() == "3.00"
                result = page.evaluate("""() => {
                    const rect = s => document.querySelector(s).getBoundingClientRect();
                    const plot = rect('#plot'), hint = rect('.plot-hint'), panel = rect('.controls');
                    const a = rect('.vector-input-row:first-child'), b = rect('.vector-input-row:last-child');
                    const inputs = [...document.querySelectorAll('.controls input[type=number]')];
                    return {
                        noOverflow: document.documentElement.scrollWidth <= innerWidth,
                        placement: innerWidth <= 600 ? panel.top >= hint.bottom - 1 && Math.abs(panel.width - plot.width) <= 2 : panel.left > [...document.querySelectorAll("#plot text")].find(e=>e.textContent==="x").getBoundingClientRect().right,
                        panelGap: innerWidth <= 600 || (panel.left - plot.right >= -5 && panel.left - plot.right <= 1),
                        noPadding: inputs.every(e => { const c=getComputedStyle(e); return [c.paddingTop,c.paddingRight,c.paddingBottom,c.paddingLeft,c.borderTopWidth,c.borderRightWidth,c.borderBottomWidth,c.borderLeftWidth].every(v=>v==='0px'); }),
                        rowAlignment: [...document.querySelectorAll(".number-row")].every(e=>{const l=e.querySelector("label").getBoundingClientRect(),i=e.querySelector("input").getBoundingClientRect(); return rect('.vector-inputs').width <= 210 ? l.bottom <= i.top + 1 : l.right <= i.left + 1 && Math.abs((l.top+l.bottom-i.top-i.bottom)/2) <= 1;}),
                        matchingBoxes: inputs.every(e => Math.abs(e.getBoundingClientRect().width-inputs[0].getBoundingClientRect().width)<=1 && Math.abs(e.getBoundingClientRect().height-inputs[0].getBoundingClientRect().height)<=1 && getComputedStyle(e).textAlign==="right"),
                        largerLabels: [...document.querySelectorAll(".number-row label")].every(e=>getComputedStyle(e).fontSize==="14px"),
                        sameRightEdge: [...document.querySelectorAll(".vector-input-row")].every(e=>{const [m,a]=e.querySelectorAll("input");return Math.abs(m.getBoundingClientRect().right-a.getBoundingClientRect().right)<=1;}),
                        groups: Math.abs(a.top - b.top) <= 1 && b.left >= a.right - 1,
                        controls: [...document.querySelectorAll('button,input,select')].every(e => e.closest('.controls')),
                        targets: inputs.every(e => { const r=e.getBoundingClientRect(); return r.height>=44 && r.width<=85; }),
                        results: rect('.va-result-box').top >= Math.max(a.bottom,b.bottom)-1 && (()=>{const [rx,mag,ry,dir]=[...document.querySelectorAll('.va-result-pair')].map(e=>e.getBoundingClientRect());return Math.abs(rx.top-mag.top)<=1 && Math.abs(ry.top-dir.top)<=1 && mag.left>=rx.right-1 && dir.left>=ry.right-1 && ry.top>=Math.max(rx.bottom,mag.bottom)-1;})(),
                        resultClearance: [...document.querySelectorAll('.va-result-pair')].every(e=>{const r=e.getBoundingClientRect(),l=e.querySelector('.va-result-label').getBoundingClientRect(),v=e.querySelector('output').getBoundingClientRect();return v.right<=r.right+1 && v.left>=r.left-1 && (v.left>=l.right-1 || v.top>=l.bottom-1) && getComputedStyle(e.querySelector('output')).whiteSpace==='nowrap';}),
                        resetBesideComponents: Math.abs(rect('#reset').top-rect('[data-value=comp]').top)<=1 && rect('#reset').left>=rect('[data-value=comp]').right-1,
                        verticalAlignment: innerWidth<=600 || Math.abs(panel.top-plot.top-Math.max(0,(plot.height-panel.height)/2-12))<=2,
                        boldVectorLabels: (()=>{const labels=[...document.querySelectorAll('#construction text')];return labels.length===3 && labels.every(e=>Number(getComputedStyle(e).fontWeight)>=700);})(),
                        legendRemoved: !document.querySelector('.plot-legend'),
                        viewBox: document.querySelector('#plot').getAttribute('viewBox')
                    };
                }""")
                assert all(v for k,v in result.items() if k != "viewBox"), (width,theme,embedded,result)
                assert result["viewBox"] == "-10 -10 380 380"
                for key,value in (("ma","6"),("aa","-179.99"),("mb","6"),("ab","-179.99")):
                    page.locator("#"+key).fill(value)
                    page.locator("#"+key).press("Tab")
                assert page.locator("#magnitude").inner_text() == "12.00"
                assert page.locator("#aa").input_value() == "-179.99"
                assert page.locator("#rx").inner_text() == "-12.00" and page.locator("#ry").inner_text() == "0.00"
                assert page.evaluate("""() => [...document.querySelectorAll('.controls input[type=number]')].every(e => {
                    const c=getComputedStyle(e), canvas=document.createElement('canvas'), ctx=canvas.getContext('2d');
                    ctx.font=c.fontSize+' '+c.fontFamily;
                    return ctx.measureText(e.value).width <= e.clientWidth + 0.5;
                })"""), (width,theme,embedded,"numeric text width")
                assert not errors, errors
                print(width, theme, "embedded-style" if embedded else "standalone", result)
                page.close()
    browser.close()
