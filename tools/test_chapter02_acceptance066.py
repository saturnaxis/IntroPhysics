"""Targeted standalone review. Run one activity/theme/width per invocation."""
from pathlib import Path
import re,sys,json,math
from playwright.sync_api import sync_playwright
activity,theme,width=sys.argv[1:];width=int(width)
assets=Path(__file__).resolve().parents[1]/'_static/interactives'
html=(assets/(activity+'.html')).read_text()
html=re.sub(r'<link\b[^>]*href="([^"]+)"[^>]*>',lambda m:'<style>'+(assets/m[1]).read_text()+'</style>',html)
html=re.sub(r'<script\b[^>]*src="([^"]+)"[^>]*></script>',lambda m:'<script>'+(assets/m[1]).read_text()+'</script>',html)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':width,'height':900},color_scheme=theme);p.set_default_timeout(2000);p.set_content(html)
 def edit(k,v):
  e=p.locator('#'+k);e.fill(str(v));e.blur()
 def geom():return p.locator('svg').inner_html()
 if activity=='vector-products':
  for k,v in [('am',3.123456),('at',12.345678),('bm',7.987654),('bt',57.123456)]:edit(k,v)
 elif activity=='vector-components':
  edit('x',2.123456);edit('y',3.987654)
 elif activity=='vector-addition':
  for k,v in [('ma',5.123456),('aa',12.345678),('mb',5.987654),('ab',57.123456)]:edit(k,v)
 before=geom()
 for _ in range(5):
  for e in p.locator('input[type=number]:visible').all():
   v=e.input_value();e.fill(v);e.blur()
 after=geom()
 if activity=='vector-addition':
  for k,v in [('ma',6),('aa',0),('mb',6),('ab',0)]:edit(k,v)
 elif activity=='vector-components':edit('y',0);edit('x',8)
 elif activity=='vector-products':
  for k,v in [('am',3),('at',0),('bm',8),('bt',30)]:edit(k,v)
 else:p.locator('#offset').focus();p.keyboard.press('End')
 labels=p.locator('svg').evaluate('''s=>{let r=s.getBoundingClientRect();return [...s.querySelectorAll('text')].map(e=>{let b=e.getBoundingClientRect();return {text:e.textContent,clipped:b.left<r.left-1||b.right>r.right+1||b.top<r.top-1||b.bottom>r.bottom+1}})}''')
 text=p.locator('main').inner_text();print(json.dumps(dict(activity=activity,theme=theme,width=width,unchanged=before==after,clipped=[x for x in labels if x['clipped']],text=text)),flush=True);b.close()
