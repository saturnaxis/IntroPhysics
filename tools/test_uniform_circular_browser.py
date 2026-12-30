"""Serve repository on port 8765."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page()
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    for width in (320,375,390,480,600,768,1024,1280,1440,1920):
        for theme in ('light','dark'):
            page.set_viewport_size({'width':width,'height':900});page.emulate_media(color_scheme=theme)
            page.goto('http://127.0.0.1:8765/_static/interactives/uniform-circular.html')
            assert page.locator('#ac').inner_text()=='8.00 m/s²'
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            svg=page.locator('.display svg').bounding_box(); controls=page.locator('.controls').bounding_box()
            if width>=600 and controls['height']<=svg['height']:
                assert abs((svg['y']+svg['height']/2)-(controls['y']+controls['height']/2))<=2
            elif width<600:
                assert controls['y']>=svg['y']+svg['height']-1
            assert page.locator('.controls > .legend').count()==1
            assert page.locator('.controls > .note').count()==1
            assert page.locator('.legend').bounding_box()['y'] < page.locator('.actions').bounding_box()['y']
            assert page.locator('.note').bounding_box()['y'] >= page.locator('.results').bounding_box()['y']+page.locator('.results').bounding_box()['height']-1
            page.locator('#visibility').click();assert not page.locator('#vectors').is_visible()
            page.locator('#play').click();page.wait_for_timeout(200);page.locator('#play').click();assert page.locator('#phase').input_value()!='45'
            page.locator('#reset').click();assert page.locator('#phase').input_value()=='45'
    assert not errors,errors
    browser.close()
print('20 viewport/theme cases passed')
