import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import math
assets=Path(__file__).resolve().parents[1]/'_static/interactives'
preview=(assets/'vector-products.html').read_text().replace('<link rel="stylesheet" href="layout.css">','<style>'+ (assets/'layout.css').read_text()+'</style>')
for f in ['vector-products.js','bridge.js']: preview=preview.replace(f'<script src="{f}" defer></script>','<script>'+ (assets/f).read_text()+'</script>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [320,375,768,1200]:
  for theme in ['light','dark']:
   c=b.new_context(viewport={'width':w,'height':900},has_touch=True,color_scheme=theme);page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(preview);page.wait_for_timeout(150);cdp=c.new_cdp_session(page)
   def point(x,y):return page.locator('#plot').evaluate('(e,p)=>{let q=new DOMPoint(180+156/Number(e.dataset.range)*p[0],180-156/Number(e.dataset.range)*p[1]).matrixTransform(e.getScreenCTM());return {x:q.x,y:q.y}}',[x,y])
   def touch(kind,x=0,y=0):cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[] if kind=='touchEnd' else [point(x,y)]});page.wait_for_timeout(70)
   page.locator("#am").fill("8");page.locator("#bm").fill("8");page.locator("#bt").fill("0");assert "64.00" in page.locator("#result").inner_text();page.locator("#cross").click();assert page.locator("#plot").get_attribute("data-range")=="16";page.locator("#bt").fill("90");assert page.locator("#plot").get_attribute("data-range")=="14";page.locator("#am").fill("8.01");assert "0–8" in page.locator("#error").inner_text();page.locator("#reset").click()
   # Coincident tips alternate A then B, including zero vectors.
   for magnitude in [0,4]:
    page.locator('#reset').click();page.locator('#am').fill(str(magnitude));page.locator('#bm').fill(str(magnitude));page.locator('#bt').fill('0');page.locator('#plot').scroll_into_view_if_needed()
    touch('touchStart',magnitude,0);touch('touchMove',0,5);touch('touchEnd');assert abs(float(page.locator('#am').input_value())-5)<.2;assert float(page.locator('#bm').input_value())==magnitude
    page.locator('#am').fill(str(magnitude));page.locator('#at').fill('0');touch('touchStart',magnitude,0);touch('touchMove',0,-5);touch('touchEnd');assert abs(float(page.locator('#bm').input_value())-5)<.2;assert float(page.locator('#am').input_value())==magnitude
   page.locator('#reset').click()
   assert '6.00' in page.locator('#result').inner_text();page.locator('#cross').click();assert '10.39' in page.locator('#result').inner_text();page.locator('#swap').click();assert '-10.39' in page.locator('#result').inner_text();page.locator('#reset').click();page.locator('#plot').scroll_into_view_if_needed();page.wait_for_timeout(150);touch('touchStart',2,3.464)
   for t in range(0,361,30):
    a=math.radians(t);touch('touchMove',10*math.cos(a),10*math.sin(a));assert abs(float(page.locator('#bm').input_value())-8)<.1,(w,theme,t,page.locator('#bm').input_value(),page.locator('#am').input_value());assert abs((float(page.locator('#bt').input_value())-t+180)%360-180)<3
   touch('touchMove',0,0);assert float(page.locator('#bm').input_value())==0;touch('touchEnd');page.locator('#reset').click();page.locator('#plot').scroll_into_view_if_needed();q=point(3,0);r=point(-3,2);page.mouse.move(**q);page.mouse.down();page.mouse.move(**r,steps=5);page.mouse.up();assert abs(float(page.locator('#am').input_value())-math.sqrt(13))<.15;assert page.locator('#plot').bounding_box()['x'] < page.locator('.controls').bounding_box()['x']; assert all(len(page.locator('#'+i).input_value().split('.')[-1])<=2 for i in ['am','at','bm','bt']); assert page.locator('#swap').bounding_box()['y']==page.locator('#reset').bounding_box()['y']; assert page.evaluate("()=>{const g=document.querySelector('#drawing'),n=g.firstElementChild;document.querySelector('#am').value='3';document.querySelector('#am').dispatchEvent(new Event('input'));return n===g.firstElementChild}"); assert page.locator('#pickA,#pickB').count()==0; assert not errors,errors;assert 4<=page.locator('.hint').bounding_box()['y']-(page.locator('#plot').bounding_box()['y']+page.locator('#plot').bounding_box()['height'])<=8; assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');print(w,theme,'pass');c.close()
 b.close()
