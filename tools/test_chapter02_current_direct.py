from pathlib import Path
from playwright.sync_api import sync_playwright
import math,os

def run(root=Path('/mnt/data')):
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
  for touch in [False,True]:
   page=b.new_page(viewport={'width':768,'height':900},has_touch=touch);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   cdp=page.context.new_cdp_session(page)
   def drag(a,z):
    def pt(q):return page.evaluate('(q)=>{let p=new DOMPoint(...q).matrixTransform(document.querySelector("svg").getScreenCTM());return [p.x,p.y]}',q)
    a,z=pt(a),pt(z)
    if touch:
     for typ,points in [('touchStart',[a]),('touchMove',[z]),('touchEnd',[])]:
      cdp.send('Input.dispatchTouchEvent',{'type':typ,'touchPoints':[{'x':x,'y':y} for x,y in points]});page.wait_for_timeout(35)
    else:
     page.mouse.move(*a);page.mouse.down();page.mouse.move(*z,steps=5);page.mouse.up()
    page.wait_for_timeout(50)
   page.goto('http://127.0.0.1:8765/_static/interactives/vector-addition.html')
   for method in ['head','para','comp']:
    for op in ['add','sub']:
     page.locator('#reset').click();page.click(f'[data-select=method][data-value={method}]');page.click(f'[data-select=operation][data-value={op}]')
     sign=1 if op=='add' else -1; x=236 if method=='head' else 180
     drag([x,180-42*sign],[x+28*sign,180-28*sign]);assert abs(float(page.input_value('#mb'))-math.sqrt(8))<.08,(touch,method,op,page.input_value('#mb'));assert abs(float(page.input_value('#ab'))-45)<2
     drag([236,180],[180,124]);assert abs(float(page.input_value('#ma'))-4)<.08;assert abs(float(page.input_value('#aa'))-90)<2
   page.goto('http://127.0.0.1:8765/_static/interactives/distance-displacement.html');u=math.sqrt(.5)
   drag([78+36*u,242-180*u],[78+108*u,242-108*u]);assert abs(float(page.input_value('#offset')))<.26;assert page.locator('#magnitude').inner_text()=='6.00 km northeast';assert not errors,errors
   print('touch' if touch else 'mouse','six construction/operation cases and waypoint passed');page.close()
  b.close()
if __name__=='__main__':run()
