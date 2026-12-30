"""Serve repository on port 8765 before running; override I02_URL as needed."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(); errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    for width in (320,375,390,480,600,768,1024,1280,1440,1920):
        for theme in ('light','dark'):
            page.set_viewport_size({'width':width,'height':900});page.emulate_media(color_scheme=theme)
            page.goto(os.environ.get('I02_URL','http://127.0.0.1:8765/_static/interactives/projectile-components.html'))
            assert page.locator('#outx').inner_text()=='14.00 m/s'
            axes=page.locator('#geometry line').nth(0).get_attribute('x2')
            page.locator('#vx').evaluate('(e)=>{e.value=25;e.dispatchEvent(new Event("input"))}')
            assert page.locator('#geometry line').nth(0).get_attribute('x2')==axes
            page.locator('#reset').click()
            page.locator('#time').evaluate('(e)=>{e.value=500;e.dispatchEvent(new Event("input"))}')
            assert page.locator('#outy').inner_text()=='0.00 m/s'
            assert page.locator('#speed').inner_text()=='14.00 m/s'
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            page.locator('#components').click();assert page.locator('#components').get_attribute('aria-pressed')=='false'
            page.locator('#reset').click();assert page.locator('#elapsed').inner_text()=='0.00 s'
            page.locator('#play').click();page.wait_for_timeout(150);page.locator('#play').click();assert float(page.locator('#time').input_value())>0
    assert not errors,errors
    browser.close()
print('20 viewport/theme cases passed')
