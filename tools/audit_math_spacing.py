"""Optional Chromium regression for display math spacing.

Uses a synthetic JupyterBook/MathJax DOM and the real custom.css. Checks
computed CSS, scroll geometry and disclosure behavior, not actual glyph ink.
Live generated-book visual acceptance remains necessary.
"""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / '_static/custom.css').read_text()
THEME = '''
body {font:16px/1.65 system-ui; margin:0}
.bd-content {width: min(742px, 100%); margin:auto}
p {margin:0 0 1.15em}
div.math {overflow:hidden; margin:0}
mjx-container[jax="CHTML"] {font-size:119.5%}
mjx-container[jax="CHTML"][display="true"] {display:block; text-align:center; margin:1em 0; padding-bottom:.2rem}
mjx-math {display:inline-block; white-space:nowrap; vertical-align:middle}
.wide mjx-math {min-width:1100px}
.MathJax_Display {display:block; margin:1em 0}
'''
FIXTURE = '''
<main class="bd-content">
<p id="before">A sentence introduces the equation</p>
<div class="math" id="wrapped"><mjx-container jax="CHTML" display="true"><mjx-math>∫ x² dx = x³/3</mjx-math></mjx-container></div>
<p id="after">and the sentence continues here.</p>
<p id="inline">An inline <mjx-container jax="CHTML"><mjx-math>x²</mjx-math></mjx-container> expression.</p>
<div class="math wide" id="wide"><mjx-container jax="CHTML" display="true"><mjx-math>Long aligned equation</mjx-math></mjx-container></div>
<mjx-container id="standalone" class="wide" jax="CHTML" display="true"><mjx-math>Standalone long display</mjx-math></mjx-container>
<div class="math" id="legacy"><div class="MathJax_Display">Legacy display</div></div>
<details class="sd-dropdown" id="disclosure"><summary>Show worked solution</summary>
<div class="math" id="dropdown"><mjx-container jax="CHTML" display="true"><mjx-math>∑ xᵢ</mjx-math></mjx-container></div></details>
</main>
'''


def near(actual, expected, label):
    assert abs(actual - expected) < 0.15, (label, actual, expected)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--chromium', help='Optional explicit Chromium executable')
    args = parser.parse_args()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chromium, args=['--no-sandbox'])
        page = browser.new_page()
        count = 0
        for width in [375, 768, 1363, 1920]:
            page.set_viewport_size({'width': width, 'height': 900})
            for theme in ['light', 'dark']:
                page.emulate_media(color_scheme=theme)
                # Theme/MathJax styles intentionally follow custom CSS to exercise specificity.
                page.set_content(f'<!doctype html><html data-theme="{theme}"><head><style>{CSS}</style><style>{THEME}</style></head><body>{FIXTURE}</body></html>')
                values = page.evaluate("""() => {
                  const style = s => getComputedStyle(document.querySelector(s));
                  const rect = s => document.querySelector(s).getBoundingClientRect();
                  const outer = s => {const e=document.querySelector(s), c=getComputedStyle(e);
                    return {padding:parseFloat(c.paddingTop), bottom:parseFloat(c.paddingBottom), overflow:c.overflowX,
                     width:e.clientWidth, scroll:e.scrollWidth};};
                  const inner = s => {const c=style(s);return {padding:parseFloat(c.paddingTop),
                    bottom:parseFloat(c.paddingBottom),margin:parseFloat(c.marginTop),overflow:c.overflowX};};
                  return {body:style('body').fontSize, line:parseFloat(style('body').lineHeight),
                    outer:outer('#wrapped'), inner:inner('#wrapped mjx-container'),
                    before:rect('#wrapped mjx-container').top-rect('#before').bottom,
                    after:rect('#after').top-rect('#wrapped mjx-container').bottom,
                    wide:outer('#wide'), wideInner:inner('#wide mjx-container'),
                    standalone:outer('#standalone'), legacy:inner('#legacy .MathJax_Display'),
                    inline:style('#inline mjx-container').paddingTop,
                    pageOverflow:document.documentElement.scrollWidth>innerWidth};
                }""")
                assert values['body'] == '16px'
                near(values['line'], 26.4, 'body line height')
                for key in ['outer', 'wide']:
                    near(values[key]['padding'], 7.2, key)
                    near(values[key]['bottom'], 7.2, key)
                    assert values[key]['overflow'] == 'auto'
                for key in ['inner', 'wideInner', 'legacy']:
                    assert values[key]['padding'] == values[key]['bottom'] == 0
                    assert values[key]['overflow'] == 'visible'
                near(values['inner']['margin'], 19.12 * .3, 'inner margin')
                near(values['before'], 18.4 + 7.2 + 19.12 * .3, 'prose-to-display gap')
                near(values['after'], 7.2 + 19.12 * .3, 'display-to-prose gap')
                assert values['wide']['scroll'] > values['wide']['width']
                assert values['standalone']['scroll'] > values['standalone']['width']
                near(values['standalone']['padding'], 19.12 * .45, 'standalone clearance')
                assert values['standalone']['overflow'] == 'auto'
                assert values['inline'] == '0px' and not values['pageOverflow']
                for selector in ['#wide', '#standalone']:
                    assert page.locator(selector).evaluate('e=>{e.scrollLeft=e.scrollWidth;return e.scrollLeft>0}')
                assert not page.locator('#dropdown').is_visible()
                page.locator('#disclosure summary').press('Enter')
                assert page.locator('#dropdown').is_visible()
                near(page.locator('#dropdown').evaluate('e=>parseFloat(getComputedStyle(e).paddingTop)'), 7.2, 'dropdown clearance')
                page.locator('#disclosure summary').press('Space')
                assert not page.locator('#dropdown').is_visible()
                count += 1
        browser.close()
    print(f'{count} viewport/theme fixture cases passed')


if __name__ == '__main__':
    main()
