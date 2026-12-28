"""Standalone activity checks; run with Playwright and Chromium installed."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
URL = (ROOT/'_static/interactives/kinematics-slope.html').as_uri()

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
        count = 0
        for width in [320,375,480,601,665,768,1200]:
            for theme in ['light','dark']:
                for mode in ['position','acceleration']:
                    page = browser.new_page(viewport={'width':width,'height':850},color_scheme=theme)
                    errors=[]
                    page.on('pageerror',lambda error: errors.append(str(error)))
                    page.goto(URL+'?mode='+mode)
                    assert page.locator('#heading').inner_text().startswith('Velocity' if mode=='acceleration' else 'Position')
                    assert page.locator('.legend').bounding_box()['y'] < page.locator('#graph').bounding_box()['y']
                    assert page.locator('.results strong').count()==4
                    assert page.evaluate("[...document.querySelectorAll('.results strong')].every(e=>e.scrollWidth<=e.clientWidth)")
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                    assert page.locator('html').get_attribute('class')=='etamu-activity-document'
                    q=page.locator('#q'); h=page.locator('#h')
                    def set_range(locator,value):
                        locator.evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}));}',value)
                    set_range(q,1);set_range(h,-.5)
                    assert '2.50' in page.locator('#average').inner_text()
                    assert '2.00' in page.locator('#instant').inner_text()
                    set_range(h,0)
                    assert 'undefined' in page.locator('#average').inner_text()
                    h.focus();h.press('ArrowRight')
                    assert '1.95' in page.locator('#average').inner_text()
                    set_range(q,4);assert float(h.input_value())<=0
                    page.locator('#reset').click()
                    assert q.input_value()=='1' and h.input_value()=='1'
                    # Drag second point left, within plot.
                    handle=page.locator('[data-handle="end"]'); box=handle.bounding_box()
                    graph=page.locator('#graph').bounding_box()
                    page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
                    page.mouse.down();page.mouse.move(box['x']+box['width']/2-graph['width']*122/600*.5,box['y']+box['height']/2,steps=8);page.mouse.up()
                    assert abs(float(h.input_value())-.5)<=.05
                    assert not errors, errors
                    assert page.evaluate('''()=>{const b=[...document.querySelectorAll('#graph text')].map(el=>el.getBoundingClientRect());return b.every((a,i)=>b.slice(0,i).every(c=>Math.min(a.right,c.right)-Math.max(a.left,c.left)<1||Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top)<1))}''')
                    if os.environ.get('PREVIEW_DIR') and width in [375,768]:
                        page.screenshot(path=str(Path(os.environ['PREVIEW_DIR'])/f'slope-{mode}-{width}-{theme}.png'),full_page=True)
                    page.close();count+=1
        browser.close()
        print(f'{count} standalone viewport/theme/mode browser cases passed')
if __name__=='__main__': main()
