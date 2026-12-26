"""Standalone browser matrix, one activity per invocation. Requires playwright and Chromium."""
from pathlib import Path
import argparse, json
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('activity',choices=['distance-displacement','vector-addition','vector-components','vector-products']);p.add_argument('--chromium',default='/usr/bin/chromium');args=p.parse_args()
assets=Path(__file__).resolve().parents[1]/'_static/interactives'
html=(assets/(args.activity+'.html')).read_text()
import re
html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (assets/m[1]).read_text()+'</style>',html)
html=re.sub(r'<script src="([^"]+)" defer></script>',lambda m:'<script>'+ (assets/m[1]).read_text()+'</script>',html)
html=re.sub(r'<script defer="" src="([^"]+)"></script>',lambda m:'<script>'+(assets/m[1]).read_text()+'</script>',html)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=args.chromium,args=['--no-sandbox'])
 for width in [320,375,768,1200]:
  for theme in ['light','dark']:
   page=b.new_page(viewport={'width':width,'height':900},color_scheme=theme);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);page.locator('#reset').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors,errors
   print(json.dumps(dict(activity=args.activity,width=width,theme=theme,status='pass')),flush=True);page.close()
 b.close()
