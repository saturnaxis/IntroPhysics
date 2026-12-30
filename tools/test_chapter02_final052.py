"""Small independent browser batches using actual HTTP assets and iframe bridge."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
import threading, sys, math, json
root=Path(__file__).resolve().parents[1]
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
name,theme=sys.argv[1:3]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']); p=b.new_page(viewport={'width':768,'height':900},color_scheme=theme);p.set_default_timeout(3000)
 # Route the fixture origin through Playwright; no network server access required.
 def route(r):
  path=root/r.request.url.split('/',3)[3]
  if path.is_file():r.fulfill(path=path)
  else:r.fulfill(status=404,body='Not found')
 p.route(base+'/**',route)
 import re
 assets=root/'_static/interactives'
 html=(assets/(name+'.html')).read_text()
 html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(assets/m[1]).read_text()+'</style>',html)
 html=re.sub(r'<script(?: defer="")? src="([^"]+)"(?: defer)?></script>',lambda m:'<script>'+(assets/m[1]).read_text()+'</script>',html)
 p.set_content(html);p.locator('#reset').click()
 if name=='vector-addition':
  def point(x,y):return p.locator('#plot').evaluate('(e,p)=>{let q=new DOMPoint(180+14*p[0],180-14*p[1]).matrixTransform(e.getScreenCTM());return [q.x,q.y]}',[x,y])
  for method in ['head','para','comp']:
   for op in ['add','sub']:
    for idx in [0,1]:
     p.click('#reset');p.click(f'[data-select=method][data-value={method}]');p.click(f'[data-select=operation][data-value={op}]')
     for id,v in [('ma','6'),('mb','6'),('aa','0'),('ab','90')]:p.fill('#'+id,v)
     p.locator('#plot').scroll_into_view_if_needed();basept=(6,0) if idx==1 and method=='head' else (0,0);sign=-1 if idx==1 and op=='sub' else 1;start=0 if idx==0 else 90
     def q(a):return point(basept[0]+sign*6*math.cos(math.radians(a)),basept[1]+sign*6*math.sin(math.radians(a)))
     p.mouse.move(*q(start));p.mouse.down()
     for a in range(start+30,start+361,30):
      p.mouse.move(*q(a));p.wait_for_timeout(35);assert abs(float(p.input_value('#ma' if idx==0 else '#mb'))-6)<.1;assert abs((float(p.input_value('#aa' if idx==0 else '#ab'))-a+180)%360-180)<3
     p.mouse.up();print('mouse',theme,method,op,idx,'PASS',flush=True)
  for method in ['head','para','comp']:
   for op in ['add','sub']:
    p.click('#reset');p.click(f'[data-select=method][data-value={method}]');p.click(f'[data-select=operation][data-value={op}]');p.fill('#ma','0');p.fill('#mb','0')
    p.mouse.move(*point(0,0));p.mouse.down();p.mouse.move(*point(2,1));p.mouse.up()
    assert max(float(p.input_value('#ma')),float(p.input_value('#mb')))>2
    print('zero overlap',theme,method,op,'PASS',flush=True)
 if '--inline' in sys.argv:
  b.close();sys.exit(0)
 # Actual same-origin iframe message exchange, independent of Sphinx parent.
 p.goto(base+'/_static/interactives/'+name+'.html');p.evaluate('''name=>{document.body.innerHTML='';window.reports=[];addEventListener('message',e=>{if(e.data?.type==='etamu:height')reports.push(e.data.height)});let f=document.createElement('iframe');f.id='fixture';f.src=name+'.html';f.style.width='100%';document.body.append(f)}''',name)
 f=p.frame_locator('#fixture');f.locator('#reset').wait_for();p.evaluate('''theme=>document.querySelector('#fixture').contentWindow.postMessage({type:'etamu:layout',theme},location.origin)''',theme);p.wait_for_timeout(150)
 assert f.locator('html').get_attribute('data-theme')==theme;assert f.locator('html').get_attribute('data-embedded')=='true';assert p.evaluate('reports.some(x=>x>0)');print('iframe bridge',name,theme,'PASS',flush=True)
 b.close()
server.shutdown()
