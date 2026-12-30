from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,math,os
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
 page=b.new_page(viewport={'width':768,'height':900})
 for ver in ['current']:
  page.close();page=b.new_page(viewport={"width":768,"height":900})
  page.goto('http://127.0.0.1:8765/_static/interactives/vector-components.html')
  result=page.evaluate('''()=>{const g=document.querySelector('#drawing'),plot=document.querySelector('#plot'),m=plot.getScreenCTM();let added=0,removed=0;const obs=new MutationObserver(()=>{});obs.observe(g,{childList:true});const t=performance.now();for(let i=0;i<100;i++){const x=document.querySelector('#x');x.value=2+i/100;x.dispatchEvent(new Event('input'));}for(const r of obs.takeRecords()){added+=r.addedNodes.length;removed+=r.removedNodes.length;}obs.disconnect();return {ms:performance.now()-t,added,removed}}''')
  print(ver,result,flush=True)
 page.close()
 for touch in [False,True]:
  page=b.new_page(viewport={'width':768,'height':900},has_touch=touch);cdp=page.context.new_cdp_session(page)
  def drag(points):
   for i,q in enumerate(points):
    x,y=page.evaluate('(q)=>{const p=new DOMPoint(...q).matrixTransform(document.querySelector("svg").getScreenCTM());return [p.x,p.y]}',q)
    if touch:cdp.send('Input.dispatchTouchEvent',{'type':'touchStart' if i==0 else 'touchMove','touchPoints':[{'x':x,'y':y}]})
    else:
     page.mouse.move(x,y)
     if i==0:page.mouse.down()
    page.wait_for_timeout(25)
   if touch:cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
   else:page.mouse.up()
   page.wait_for_timeout(30)
  page.goto('http://127.0.0.1:8765/_static/interactives/vector-components.html');drag([[256,123],[332,180]]+[[180+152*math.cos(math.radians(a)),180-152*math.sin(math.radians(a))] for a in range(30,361,30)]);assert abs(float(page.input_value('#x'))-8)<.08;drag([[332,180],[180,180],[104,180]]);assert abs(float(page.input_value('#x'))+4)<.08
  page.goto('http://127.0.0.1:8765/_static/interactives/vector-addition.html')
  for method in ['head','para','comp']:
   for op in ['add','sub']:
    page.click('#reset');page.click(f'[data-select=method][data-value={method}]');page.click(f'[data-select=operation][data-value={op}]');sign=1 if op=='add' else -1;x=236 if method=='head' else 180;drag([[x,180-42*sign],[x+28*sign,180-28*sign]]);assert abs(float(page.input_value('#mb'))-math.sqrt(8))<.1;drag([[236,180],[180,124]]);assert abs(float(page.input_value('#aa'))-90)<2
  page.goto('http://127.0.0.1:8765/_static/interactives/distance-displacement.html');u=math.sqrt(.5);drag([[78+36*u,242-180*u],[78+108*u,242-108*u]]);assert abs(float(page.input_value('#offset')))<.26;assert page.inner_text('#magnitude')=='6.00 km northeast';print('touch' if touch else 'mouse','components rotation/origin, six addition cases, waypoint passed',flush=True);page.close()
 b.close()
