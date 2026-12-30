"""Serve repository on port 8765; optional I03_URL override."""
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
            page.goto(os.environ.get('I03_URL','http://127.0.0.1:8765/_static/interactives/projectile-range.html'))
            assert page.locator('#idealrange').inner_text()=='91.74 m'
            page.locator('#drag').click();assert page.locator('#airresults').is_visible()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert page.evaluate("""() => {const svg=document.querySelector('svg');const texts=[...svg.querySelectorAll('text')];const label=texts.find(t=>t.textContent==='x (m)').getBoundingClientRect();return texts.filter(t=>t.getAttribute('y')==='329').every(t=>t.getBoundingClientRect().bottom<label.top) && label.bottom<=svg.getBoundingClientRect().bottom;}""")
            page.locator('#angle').evaluate('(e)=>{e.value=0;e.dispatchEvent(new Event("input"))}')
            assert page.locator('#airrange').inner_text()=='0.00 m'
            page.locator('#reset').click();assert not page.locator('#airresults').is_visible()
            assert page.locator('#idealrange').inner_text()=='91.74 m'
    assert not errors,errors
    browser.close()
print('20 viewport/theme cases passed')
