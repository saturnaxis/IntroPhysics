"""Standalone candidate browser smoke test (Chromium, actual viewport widths)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page()
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    for width in (320,375,390,480,600,768,1024,1280,1440,1920):
        for theme in ('light','dark'):
            page.set_viewport_size({'width':width,'height':900})
            page.emulate_media(color_scheme=theme)
            page.goto(os.environ.get('I01_URL','http://127.0.0.1:8765/_static/interactives/displacement-tangent.html'))
            assert page.locator('#error').inner_text()=='1.60000 m/s'
            page.locator('#h').focus();page.keyboard.press('Home')
            assert page.locator('#error').inner_text()=='0.00016 m/s'
            assert page.locator('#average').inner_text()==page.locator('#instant').inner_text()
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (width, theme, page.evaluate("""()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,overflow:[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).map(e=>({tag:e.tagName,id:e.id,cls:e.getAttribute('class'),right:e.getBoundingClientRect().right})).slice(0,20)})"""))
            assert page.locator('#compare').inner_text()=='Velocity Comp.'
            assert page.locator('#compare').get_attribute('aria-pressed')=='true'
            assert page.locator('.controls .results > div').count()==3
            assert page.locator('#result-h').count()==0
            assert page.locator('#average').evaluate('(e)=>getComputedStyle(e).color===getComputedStyle(e.parentElement).color')
            assert page.locator('.results').evaluate('(e)=>getComputedStyle(e).gridTemplateColumns.split(" ").length===1')
            assert page.locator('#reset').evaluate('(e)=>getComputedStyle(e).textDecorationLine')=='none'
            assert page.locator('.actions').evaluate('(e)=>e.scrollWidth<=e.clientWidth')
            on=page.locator('#compare').evaluate('(e)=>getComputedStyle(e).color')
            assert page.locator('#compare').evaluate('(e)=>getComputedStyle(e).textDecorationLine')=='none'
            assert page.locator('.legend').evaluate('(e)=>e.scrollWidth <= e.clientWidth && getComputedStyle(e).flexWrap === "nowrap"')
            page.locator('#compare').click();assert not page.locator('#comparison').is_visible()
            assert page.locator('#compare').inner_text()=='Velocity Comp.'
            assert page.locator('#compare').get_attribute('aria-pressed')=='false'
            assert page.locator('#compare').evaluate('(e)=>getComputedStyle(e).color')!=on
            page.locator('#reset').click();assert page.locator('#comparison').is_visible()
            assert page.locator('#interval').inner_text()=='1.0000 s'
    assert not errors,errors
    page.set_viewport_size({'width':900,'height':900});page.emulate_media(color_scheme='light');page.reload()
    if os.environ.get('I01_PREVIEW'):page.screenshot(path=os.environ['I01_PREVIEW'],full_page=True)
    browser.close()
print('20 standalone viewport/theme cases passed')
