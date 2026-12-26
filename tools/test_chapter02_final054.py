"""Independent srcdoc iframe and keyboard smoke batches; no HTTP navigation."""
from pathlib import Path
import re,sys,json
from playwright.sync_api import sync_playwright
assets=Path(__file__).resolve().parents[1]/'_static/interactives'
name,theme=sys.argv[1:3]
html=(assets/(name+'.html')).read_text()
html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(assets/m[1]).read_text()+'</style>',html)
html=re.sub(r'<script(?: defer="")? src="([^"]+)"(?: defer)?></script>',lambda m:'<script>'+(assets/m[1]).read_text()+'</script>',html)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':375,'height':800},color_scheme=theme);p.set_default_timeout(3000)
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_content('<iframe id="fixture" style="width:100%;height:650px;border:0"></iframe><div style="height:1200px">Scroll test</div>')
 p.locator('#fixture').evaluate('(e,h)=>e.srcdoc=h',html)
 f=p.frame_locator('#fixture');f.locator('#reset').wait_for();f.locator('#reset').click()
 assert f.locator('html').get_attribute('data-embedded')=='true'
 assert not errors,errors
 f.locator('#reset').focus();p.keyboard.press('Enter');assert not errors,errors
 print(json.dumps({'activity':name,'theme':theme,'srcdoc_reset':'pass','embedded_flag':'pass','keyboard_reset':'pass','origin':f.locator('html').evaluate('()=>location.origin')}),flush=True)
 b.close()
