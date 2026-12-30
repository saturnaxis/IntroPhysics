"""Same-origin synthetic tab fixture, not a rendered JupyterBook. Run with Playwright/Chromium."""
import argparse, json, re
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
NAMES=['distance-displacement','vector-addition','vector-components','vector-products']
ORIGIN='http://introphysics.test'
parser=argparse.ArgumentParser(); parser.add_argument('--activity',choices=NAMES,required=True); parser.add_argument('--chromium',default='/usr/bin/chromium'); args=parser.parse_args()
nb=json.loads((ROOT/'Chapter02/vectors.ipynb').read_text())
source='\n'.join(''.join(c['source']) for c in nb['cells'])
name=args.activity
frame=re.search(r'<iframe[^>]+/'+name+r'\.html"[^>]*></iframe>',source).group()
link=re.search(r'<a[^>]+/'+name+r'\.html"[^>]*>.*?</a>',source).group()
fixture=f'''<!doctype html><html data-theme="light"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{{margin:0}}iframe{{width:100%;box-sizing:border-box;border:0;height:100px}}#outside{{height:1500px}}</style><button id="static">Static</button><button id="interactive">Interactive</button><section id="panel" {'hidden' if name!='vector-products' else ''}>{frame}{link}</section><div id="outside">Outside graph</div><script src="../_static/etamu-explore.js"></script><script>static.onclick=()=>panel.hidden=true;interactive.onclick=()=>panel.hidden=false;</script></html>'''.replace('static.onclick','document.getElementById("static").onclick')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=args.chromium,args=['--no-sandbox'])
 for width in (320,375,768,1200):
  for theme in ('light','dark'):
   page=b.new_page(viewport={'width':width,'height':800},color_scheme='dark' if theme=='light' else 'light',has_touch=width<768)
   errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
   def route(r):
    path=r.request.url.split(ORIGIN,1)[-1].split('?')[0]
    if path=='/Chapter02/fixture.html': r.fulfill(content_type='text/html',body=fixture)
    else:
     f=ROOT/path.lstrip('/')
     if f.is_file(): r.fulfill(path=str(f))
     else: r.abort()
   page.route(ORIGIN+'/**',route)
   try:
    page.goto(ORIGIN+'/Chapter02/fixture.html',timeout=5000)
    page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
    page.locator('#interactive').click(timeout=3000)
    child=page.frame_locator('iframe'); child.locator('#etamu-activity').wait_for(timeout=3000)
    page.wait_for_function('t=>document.querySelector("iframe").contentDocument.documentElement.dataset.theme===t',arg=theme,timeout=3000)
    page.wait_for_function('()=>{let f=document.querySelector("iframe"),r=f.contentDocument.querySelector("#etamu-activity");return f.clientHeight>=r.getBoundingClientRect().bottom}',timeout=3000)
    assert child.locator('html').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
    page.evaluate('()=>document.querySelector("iframe").contentWindow.__fixtureMarker=123')
    page.locator('#static').click();page.locator('#interactive').click()
    assert page.evaluate('()=>document.querySelector("iframe").contentWindow.__fixtureMarker')==123
    page.evaluate('t=>document.documentElement.dataset.theme=t', 'dark' if theme=='light' else 'light')
    page.wait_for_function('t=>document.querySelector("iframe").contentDocument.documentElement.dataset.theme===t',arg='dark' if theme=='light' else 'light',timeout=3000)
    # Synthetic hostile messages exercise parent listener without changing accepted assets.
    assert page.evaluate('''()=>{let f=document.querySelector('iframe'),h=f.style.height;for(let [origin,source,height] of [['https://wrong.test',f.contentWindow,9999],[location.origin,window,9999],[location.origin,f.contentWindow,-1],[location.origin,f.contentWindow,NaN]])window.dispatchEvent(new MessageEvent('message',{origin,source,data:{type:'etamu:height',height}}));return h===f.style.height}''')
    assert page.locator('a').get_attribute('target')=='_blank' and 'noopener' in page.locator('a').get_attribute('rel')
    page.locator('a').focus();assert page.locator('a').evaluate('e=>e===document.activeElement')
    page.locator('#outside').scroll_into_view_if_needed();assert page.evaluate('scrollY')>0
    assert not errors,errors
    print(json.dumps(dict(activity=name,width=width,theme=theme,status='pass')),flush=True)
   except Exception as e:
    print(json.dumps(dict(activity=name,width=width,theme=theme,status='failed_or_blocked',detail=str(e))),flush=True)
    raise
   finally: page.close()
 b.close()
