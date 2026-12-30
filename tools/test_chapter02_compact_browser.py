"""Run from repository root; requires Playwright and Chromium."""
from pathlib import Path
import os, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
os.chdir(root)
server=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever,daemon=True).start()
try:
 with sync_playwright() as p:
  executable=os.environ.get('CHROMIUM_PATH')
  b=p.chromium.launch(**({'executable_path':executable} if executable else {}),args=['--no-sandbox'])
  for name in ['distance-displacement','vector-addition','vector-components']:
   for w in [320,375,768,1200]:
    for theme in ['light','dark']:
     for touch in (False,True):
      page=b.new_page(viewport={'width':w,'height':900},color_scheme=theme,has_touch=touch); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
      page.goto(f'http://127.0.0.1:{server.server_port}/_static/interactives/{name}.html');page.wait_for_timeout(60);assert page.evaluate("matchMedia('(pointer:coarse)').matches")==touch
      result=page.evaluate("""()=>{let s=document.querySelector('svg').getBoundingClientRect(),c=document.querySelector('.controls').getBoundingClientRect(),h=document.querySelector('.plot-hint').getBoundingClientRect();return [document.documentElement.scrollWidth<=innerWidth,(c.left>=s.right-1 || c.top>=h.bottom-1 || c.right<=s.left+1),Math.round(h.top-s.bottom),[...document.querySelectorAll('button,input,select')].filter(e=>e.getBoundingClientRect().height>0).every(e=>e.getBoundingClientRect().height >= (matchMedia('(pointer:coarse)').matches ? 44 : e.type==='range' ? 28 : 36))]}""")
      page.locator('#reset').click();assert not errors,(name,w,theme,errors);assert result[0] and result[1] and result[2]>=0 and result[3],(name,w,theme,touch,result);print(name,w,theme,touch,result);page.close()
  b.close()
finally:
 server.shutdown()
