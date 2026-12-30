"""Run one theme/input batch: python tools/test_chapter02_gestures055.py light mouse."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
import re,sys,math
assets=Path(__file__).resolve().parents[1]/'_static/interactives'
theme,device=sys.argv[1:3]
html=(assets/'vector-addition.html').read_text()
html=re.sub(r'<script(?: defer="")? src="([^"]+)"(?: defer)?></script>',lambda m:'<script>'+(assets/m[1]).read_text()+'</script>',html)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']); p=b.new_page(viewport={'width':768,'height':900},color_scheme=theme,has_touch=device=='touch');p.set_default_timeout(3000);p.set_content(html)
 c=p.context.new_cdp_session(p)
 def point(x,y):return p.locator('#plot').evaluate('(e,p)=>{let q=new DOMPoint(180+14*p[0],180-14*p[1]).matrixTransform(e.getScreenCTM());return {x:q.x,y:q.y}}',[x,y])
 def gesture(x,y,tx,ty):
  q=point(x,y);t=point(tx,ty)
  if device=='mouse':p.mouse.move(q['x'],q['y']);p.mouse.down();p.mouse.move(t['x'],t['y']);p.wait_for_timeout(40);p.mouse.up()
  else:c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[q]});c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[t]});p.wait_for_timeout(40);c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
 def selected(x,y):
  q=point(x,y)
  if device=='mouse':p.mouse.move(q['x'],q['y']);p.mouse.down()
  else:c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[q]})
  widths=p.locator('#construction > circle').evaluate_all('(es)=>es.slice(-2).map(e=>e.getAttribute("stroke-width"))');idx=widths.index('2.5')
  if device=='mouse':p.mouse.up()
  else:c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
  return idx
 for method in ['head','para','comp']:
  for op in ['add','sub']:
   p.click('#reset');p.click(f'[data-select=method][data-value={method}]');p.click(f'[data-select=operation][data-value={op}]')
   for ma,mb,ab,x in [(0,0,0,0),(3,0 if method=='head' else 3,180 if op=='sub' else 0,3)]:
    for id,v in [('ma',ma),('mb',mb),('aa',0),('ab',ab)]:p.fill('#'+id,str(v))
    seq=[selected(x,0) for _ in range(4)];assert seq[0]!=seq[1] and seq[:2]==seq[2:],seq
   for id,v in [('ma',2.123456789),('mb',3.234567891),('aa',31.123456789),('ab',-72.234567891)]:p.fill('#'+id,str(v))
   p.locator('#ab').blur();before=p.locator('#construction > circle').evaluate_all('(es)=>es.slice(-2).map(e=>[e.getAttribute("cx"),e.getAttribute("cy")])')
   for _ in range(10):
    for id in ['ma','mb','aa','ab']:p.fill('#'+id,p.input_value('#'+id));p.locator('#'+id).blur()
   after=p.locator('#construction > circle').evaluate_all('(es)=>es.slice(-2).map(e=>[e.getAttribute("cx"),e.getAttribute("cy")])');assert before==after,(before,after)
   # Drag each tip, then verify that unchanged rounded fields do not quantize its endpoint.
   for idx in [0,1]:
    tips=p.locator('#construction > circle').evaluate_all('(es)=>es.slice(-2).map(e=>[(+e.getAttribute("cx")-180)/14,(180- +e.getAttribute("cy"))/14])');x,y=tips[idx];gesture(x,y,x+.37,y+.29)
    endpoint=lambda:p.locator('#construction > circle').evaluate_all('(es)=>es.slice(-2).map(e=>[e.getAttribute("cx"),e.getAttribute("cy")])')
    before=endpoint();assert before!=after;after=before
    for id in ['ma','mb','aa','ab']:p.fill('#'+id,p.input_value('#'+id));p.locator('#'+id).blur()
    assert endpoint()==before
   print(theme,device,method,op,'PASS',flush=True)
 b.close()
