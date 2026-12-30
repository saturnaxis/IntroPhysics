from pathlib import Path
from playwright.sync_api import sync_playwright
import sys, os
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
 for name in (sys.argv[1:] or ['distance-displacement','vector-addition','vector-components','vector-products']):
  for width in [320,375,768,1200]:
   for theme in ['light','dark']:
    page=b.new_page(viewport={'width':width,'height':900},color_scheme=theme);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(f'http://127.0.0.1:8765/_static/interactives/{name}.html');page.wait_for_timeout(40)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(name,width,theme)
    page.locator('#reset').click();assert not errors,errors
    if name=='vector-addition':
     page.fill('#ma','5.123456');page.locator('#ma').blur();assert page.input_value('#ma')=='5.12'
     for _ in range(3):
      page.locator('[data-select=method][data-value=para]').click();page.locator('[data-select=method][data-value=head]').click()
     page.fill('#aa','-0.001');page.locator('#aa').blur();assert page.input_value('#aa')=='0.00'
     page.fill('#ma','0');page.fill('#mb','0');assert page.inner_text('#direction')=='Undefined'
    if name=='vector-components':
     page.fill('#x','2.123456');page.locator('#x').blur();assert page.input_value('#x')=='2.12'
     before=page.locator('#drag-handle').get_attribute('cx')
     for _ in range(4):page.click('#mode-polar');page.click('#mode-cart')
     assert page.locator('#drag-handle').get_attribute('cx')==before
     page.fill('#x','0');page.fill('#y','0');page.click('#mode-cart');assert page.inner_text('#out-angle')=='Undefined'
    assert not errors,errors
    print(name,width,theme,'pass',flush=True);page.close()
 b.close()
