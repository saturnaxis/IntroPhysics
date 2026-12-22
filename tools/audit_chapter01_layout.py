from playwright.sync_api import sync_playwright
from pathlib import Path
import re,html
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(); n=0; failures=[]; errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 for f in sorted(Path('_static/interactives').glob('*.html')):
  s=f.read_text();s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (f.parent/m[1]).read_text()+'</style>',s);s=re.sub(r'<script src="([^"]+)" defer></script>',lambda m:'<script>'+ (f.parent/m[1]).read_text()+'</script>',s)
  for w in [320,600,800,1920]:
   for theme in ['light','dark']:
    page.set_viewport_size({'width':w,'height':900});page.emulate_media(color_scheme=theme)
    for embedded in [False,True]:
     page.goto("about:blank")
     try:
      if embedded:
       page.set_content('<style>'+Path('_static/custom.css').read_text()+'</style><div class="bd-content" style="padding:12px"><div class="admonition etamu-explore" style="padding:12px"><iframe class="etamu-interactive" style="height:1000px" srcdoc="'+html.escape(s,quote=True)+'"></iframe></div></div>');target=page.frames[1]
      else: page.set_content(s);target=page
      target.wait_for_selector('#reset'); assert target.evaluate('document.documentElement.scrollWidth <= innerWidth && document.querySelector("main").offsetWidth <= 960');
      controls=target.locator('main :is(button,select,input)').all()
      for c in controls:
       c.focus(); assert c.evaluate('e=>{let r=e.getBoundingClientRect();return r.left>=5 && r.right<=innerWidth-5 && getComputedStyle(e).outlineStyle!=="none"}')
      target.locator('#reset').press('Enter');n+=1
     except Exception as e: failures.append((f.name,w,theme,embedded,str(e)[:150]))
 print(n,'passed',len(failures),'failed',failures[:30], 'JS errors',errors[:10]);b.close()
