from pathlib import Path
from playwright.sync_api import sync_playwright
import math,sys,os
url='http://127.0.0.1:8765/_static/interactives/vector-addition.html'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
 for touch in [False,True]:
  page=b.new_page(viewport={'width':768,'height':900},has_touch=touch);page.goto(url);cdp=page.context.new_cdp_session(page)
  def point(x,y):return page.evaluate('(q)=>{let p=new DOMPoint(...q).matrixTransform(document.querySelector("svg").getScreenCTM());return [p.x,p.y]}',[180+14*x,180-14*y])
  def gesture(pts):
   for i,(x,y) in enumerate(pts):
    a,z=point(x,y)
    if touch:cdp.send('Input.dispatchTouchEvent',{'type':'touchStart' if i==0 else 'touchMove','touchPoints':[{'x':a,'y':z}]})
    else:
     page.mouse.move(a,z)
     if i==0:page.mouse.down()
    page.wait_for_timeout(25)
   if touch:cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
   else:page.mouse.up()
   page.wait_for_timeout(40)
  for method in ['head','para','comp']:
   for op in ['add','sub']:
    page.locator('#reset').click();page.click(f'[data-select=method][data-value={method}]');page.click(f'[data-select=operation][data-value={op}]')
    for id,v in [('ma','6'),('mb','6'),('aa','0'),('ab','0' if op=='add' else '180')]:page.fill('#'+id,v)
    assert page.inner_text('#magnitude')=='12.00'
    page.fill('#ma','6.01');assert not page.locator('#ma').evaluate('(e)=>e.validity.valid');page.fill('#ma','6')
    # Rotate A with B initially aligned, choose A first for coincident tips.
    gesture([(6*math.cos(math.radians(a)),6*math.sin(math.radians(a))) for a in range(0,361,30)])
    assert abs(float(page.input_value('#ma'))-6)<.03
    assert abs(float(page.input_value('#aa')))<2
    print(touch,method,op,'passed',flush=True)
  page.close()
 for w in [320,375,768,1200]:
  for theme in ['light','dark']:
   page=b.new_page(viewport={'width':w,'height':900},color_scheme=theme);page.goto(url)
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert page.locator('#ma').get_attribute('max')=='6';page.close()
 print('8 responsive cases passed');b.close()
