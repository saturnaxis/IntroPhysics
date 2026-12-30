import os
from playwright.sync_api import sync_playwright
from pathlib import Path
assets=Path(__file__).resolve().parents[1]/'_static/interactives'
preview=(assets/'vector-products.html').read_text().replace('<link rel="stylesheet" href="layout.css">','<style>'+ (assets/'layout.css').read_text()+'</style>')
for f in ['vector-products.js','bridge.js']: preview=preview.replace(f'<script src="{f}" defer></script>','<script>'+ (assets/f).read_text()+'</script>')
def verify(preview):
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
  for w in [320,1200]:
   for theme in ['light','dark']:
    page=b.new_page(viewport={'width':w,'height':900},color_scheme=theme);page.set_content(preview); assert page.locator('[data-part=projection]').count()==1; assert page.locator('[data-part=right-angle]').count()==1; page.locator('#am').fill('2');page.locator('#bm').fill('8');page.locator('#bt').fill('30');assert page.locator('[data-part=extension]').count()==1;assert page.locator('#quantity').inner_text()=='B onto A';assert page.locator('[data-part=projection]').get_attribute('stroke-opacity')=='.48' or page.locator('[data-part=projection]').get_attribute('stroke-opacity')=='0.48';page.locator('#bt').fill('90');assert page.locator('[data-part=projection]').count()==0;page.locator('#bt').fill('120');assert '-' in page.locator('#measure').inner_text();assert page.locator('[data-part=extension]').count()==1;before=page.locator('#result').inner_text().split('=')[1];page.locator('#swap').click();assert page.locator('#quantity').inner_text()=='A onto B';assert page.locator('#result').inner_text().split('=')[1]==before;page.locator('#cross').click();assert page.locator('[data-part=drop]').count()==0;assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');print(w,theme,'pass');page.close()
  b.close()
if __name__=='__main__': verify(preview)
