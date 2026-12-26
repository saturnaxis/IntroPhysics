"""Run one activity/theme/width: python tools/test_chapter02_accessibility056.py vector-products dark 375 /tmp/screens."""
from pathlib import Path
import sys,re,json,html as h
from playwright.sync_api import sync_playwright
activity,theme,width,out=sys.argv[1:];width=int(width);out=Path(out);out.mkdir(parents=True,exist_ok=True)
assets=Path(__file__).resolve().parents[1]/'_static/interactives'
html=(assets/(activity+'.html')).read_text()
html=re.sub(r'<link\b[^>]*href="([^"]+)"[^>]*>',lambda m:'<style>'+(assets/m[1]).read_text()+'</style>',html)
html=re.sub(r'<script\b[^>]*src="([^"]+)"[^>]*></script>',lambda m:'<script>'+(assets/m[1]).read_text()+'</script>',html)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':width,'height':900},color_scheme=theme);p.set_default_timeout(2500);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(html)
 controls=p.locator('button:visible,input:visible,select:visible');expected=controls.evaluate_all('(es)=>es.map(e=>e.id||e.textContent.trim())');focus=[]
 for _ in expected:
  p.keyboard.press('Tab');focus.append(p.evaluate('''()=>{let e=document.activeElement,s=getComputedStyle(e);return {id:e.id||e.textContent.trim(),name:e.getAttribute('aria-label')||Array.from(e.labels||[]).map(x=>x.textContent.trim()).join(' ')||e.textContent.trim(),visible:e.matches(':focus-visible'),outline:s.outlineStyle,width:s.outlineWidth}}'''))
 p.locator('#reset').focus();p.keyboard.press('Enter');p.screenshot(path=str(out/f'{activity}-{theme}-{width}-default.png'),full_page=True)
 toggles=[]
 for e in p.locator('button[aria-pressed]').all():
  if e.is_visible():
   e.focus();p.keyboard.press('Space');toggles.append([e.inner_text(),e.get_attribute('aria-pressed')])
 for e in p.locator('input[type=number]:visible').all():
  e.focus();p.keyboard.press('Control+a');p.keyboard.type(e.get_attribute('max') or '6');p.keyboard.press('Tab')
 if activity=='distance-displacement':
  p.locator('#offset').focus();p.keyboard.press('End')
 p.screenshot(path=str(out/f'{activity}-{theme}-{width}-extreme.png'),full_page=True)
 print(json.dumps(dict(activity=activity,theme=theme,width=width,expected=expected,focus=focus,toggles=toggles,errors=errors,overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth'),text=p.locator('main').inner_text(),svg=p.locator('svg').evaluate('e=>({width:e.getBoundingClientRect().width,height:e.getBoundingClientRect().height})'))),flush=True);b.close()
