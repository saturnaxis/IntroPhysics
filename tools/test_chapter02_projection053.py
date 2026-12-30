"""Check actual computed SVG projection colors and layering in Chromium."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
import re
assets=Path(__file__).resolve().parents[1]/'_static/interactives'
html=(assets/'vector-products.html').read_text().replace('<link rel="stylesheet" href="layout.css">','<style>'+ (assets/'layout.css').read_text()+'</style>')
for f in ['vector-products.js','bridge.js']:
    html=html.replace(f'<script src="{f}" defer></script>','<script>'+ (assets/f).read_text()+'</script>')
def lum(c):
    return sum(w*(v/255/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4) for w,v in zip((.2126,.7152,.0722),c))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    for theme in ['light','dark']:
        page=b.new_page(viewport={'width':768,'height':900},color_scheme=theme)
        page.set_content(html)
        for angle in ['0','120','90']:
            page.locator('#am').fill('3');page.locator('#bm').fill('8');page.locator('#bt').fill(angle)
            proj=page.locator('[data-part=projection]')
            if angle=='90':
                assert proj.count()==0
                continue
            fg,bg,alpha,layer=proj.evaluate('e=>[getComputedStyle(e).stroke,getComputedStyle(document.body).backgroundColor,Number(getComputedStyle(e).strokeOpacity),Array.from(e.parentNode.children).slice(Array.from(e.parentNode.children).indexOf(e)+1).some(n=>getComputedStyle(n).strokeWidth==="3px" && getComputedStyle(n).strokeOpacity==="1")]')
            f,g=[list(map(float,re.findall(r'[\d.]+',s)))[:3] for s in [fg,bg]]
            assert alpha==.7 and layer,(alpha,layer)
            x,y=lum([alpha*a+(1-alpha)*b for a,b in zip(f,g)]),lum(g)
            ratio=(max(x,y)+.05)/(min(x,y)+.05)
            assert ratio>=3,ratio
            print(theme,angle,round(ratio,3),'opaque vector above projection')
        page.close()
    b.close()
