import os
"""Serve repository on port 8765."""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page()
    for width in (320,375,390,480,600,768,1024,1280,1440,1920):
        for theme in ('light','dark'):
            page.set_viewport_size({'width':width,'height':900});page.emulate_media(color_scheme=theme)
            page.goto('http://127.0.0.1:8765/_static/interactives/relative-frames.html')
            assert page.locator('#vg').inner_text()=='(4.0,9.8) m/s'
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            a,b=page.locator('.panels svg').all();assert abs(a.bounding_box()['width']/296-b.bounding_box()['width']/76)<.02
            assert abs(b.bounding_box()['y']-a.bounding_box()['y'])<1
            assert abs(b.bounding_box()['height']-a.bounding_box()['height'])<1
            assert page.locator('.result').evaluate_all('(rows)=>rows.every(r=>r.scrollWidth<=r.clientWidth)')
            before=a.bounding_box()
            page.locator('#speed').fill('0');page.locator('#time').fill('2')
            assert a.bounding_box()==before
            page.locator('#reset').click()
            page.locator('#visibility').click();assert page.locator('#frame0 .velocity').count()==0
            page.locator('#play').click();page.wait_for_timeout(200);page.locator('#play').click();assert float(page.locator('#time').input_value())>0
            page.locator('#reset').click();assert float(page.locator('#time').input_value())==0
    browser.close()
print('20 viewport/theme cases passed')
