from pathlib import Path
from playwright.sync_api import sync_playwright
import re, math, json, sys
assets=Path(__file__).resolve().parents[1]/'_static/interactives'
name=sys.argv[1]
html=(assets/(name+'.html')).read_text()
html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (assets/m[1]).read_text()+'</style>',html)
html=re.sub(r'<script src="([^"]+)" defer></script>',lambda m:'<script>'+ (assets/m[1]).read_text()+'</script>',html)
html=re.sub(r'<script defer="" src="([^"]+)"></script>',lambda m:'<script>'+(assets/m[1]).read_text()+'</script>',html)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for theme in (sys.argv[2:] or ['light','dark']):
  page=b.new_page(viewport={'width':768,'height':900},color_scheme=theme,has_touch=True);page.set_content(html);page.wait_for_timeout(100)
  colors=page.evaluate('''()=>{let s=getComputedStyle(document.documentElement);return Object.fromEntries(['--bg','--ink','--a','--b','--r','--line','--projection'].map(k=>[k,s.getPropertyValue(k).trim()]))}''')
  colors={k:('#ffffff' if v=='#fff' else v) for k,v in colors.items()}
  def lum(s):
   c=[int(s[i:i+2],16)/255 for i in (1,3,5)];return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for w,v in zip([.2126,.7152,.0722],c))
  ratios={k:round((max(lum(v),lum(colors['--bg']))+.05)/(min(lum(v),lum(colors['--bg']))+.05),2) for k,v in colors.items() if k!='--bg' and re.fullmatch('#[0-9a-fA-F]{6}',v) and re.fullmatch('#[0-9a-fA-F]{6}',colors['--bg'])}
  print(name,theme,'palette',ratios,flush=True)
  if name=='vector-components':
   page.fill('#x','2.123456');page.locator('#x').blur();before=page.locator('#drag-handle').get_attribute('cx')
   for _ in range(30):page.click('#mode-polar');page.click('#mode-cart')
   assert page.locator('#drag-handle').get_attribute('cx')==before
   print('30 representation cycles exact endpoint',flush=True)
  if name=='vector-addition':
   cdp=page.context.new_cdp_session(page)
   def point(x,y):return page.locator('#plot').evaluate('(e,p)=>{let q=new DOMPoint(180+14*p[0],180-14*p[1]).matrixTransform(e.getScreenCTM());return {x:q.x,y:q.y}}',[x,y])
   for method in ['head','para','comp']:
    for op in ['add','sub']:
     for idx in [0,1]:
      page.click('#reset');page.click(f'[data-select=method][data-value={method}]');page.click(f'[data-select=operation][data-value={op}]')
      for id,v in [('ma','6'),('mb','6'),('aa','0'),('ab','90')]:page.fill('#'+id,v)
      page.locator('#plot').scroll_into_view_if_needed();page.wait_for_timeout(150)
      base=(6,0) if idx==1 and method=='head' else (0,0); sign=-1 if idx==1 and op=='sub' else 1; start=0 if idx==0 else 90
      def q(a):return point(base[0]+sign*6*math.cos(math.radians(a)),base[1]+sign*6*math.sin(math.radians(a)))
      cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[q(start)]})
      for a in range(start+30,start+361,30):
       cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[q(a)]});page.wait_for_timeout(40)
       assert abs(float(page.input_value('#ma' if idx==0 else '#mb'))-6)<.1
       assert abs((float(page.input_value('#aa' if idx==0 else '#ab'))-a+180)%360-180)<3,(theme,method,op,idx,a,page.input_value('#aa'),page.input_value('#ab'))
      cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});print(theme,method,op,idx,'rotation pass',flush=True)
  page.close()
 b.close()
