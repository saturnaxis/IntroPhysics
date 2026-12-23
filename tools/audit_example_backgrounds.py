"""Synthetic browser regression using real custom.css; not a hosted book audit."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / '_static/custom.css').read_text()
BASE = CSS.split('/* Worked-example surfaces:')[0]
FIXTURE = '''<main class="bd-content">
<div id="example" class="admonition exercise etamu-exercise"><p class="admonition-title">Example</p><blockquote>Problem</blockquote><p>Expanded solution</p>
<details id="solution" class="sd-dropdown etamu-dropdown"><summary class="sd-summary-title">Solution</summary><div class="sd-summary-content etamu-dropdown-body">Math</div></details></div>
<div id="other" class="admonition exercise"><p class="admonition-title">Other</p></div>
<details id="mistake" class="sd-dropdown etamu-common-mistake"><summary>Warning</summary><div class="sd-summary-content">Text</div></details></main>
<div id="outside" class="exercise etamu-exercise">Outside book</div>'''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--chromium')
    args = parser.parse_args()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chromium, args=['--no-sandbox'])
        page = browser.new_page()
        count = 0
        for width in (375, 1363):
            page.set_viewport_size({'width': width, 'height': 900})
            for os_theme in ('light', 'dark'):
                page.emulate_media(color_scheme=os_theme)
                for theme in ('light', 'dark', ''):
                    attr = f'data-theme="{theme}"' if theme else ''
                    def load(css):
                        page.set_content(f'<html {attr}><style>html[data-theme=light] {{color:#222; color-scheme:light}} html[data-theme=dark] {{color:#eee; color-scheme:dark}} {css}</style>{FIXTURE}</html>')
                    def styles(selector):
                        return page.locator(selector).evaluate('e=>{const s=getComputedStyle(e);return [s.backgroundColor,[s.borderLeftWidth,s.borderLeftStyle,s.borderLeftStyle==="none"?"none":s.borderLeftColor],s.borderRadius,s.padding,s.margin,s.fontSize,s.lineHeight,s.color]}')
                    load(BASE)
                    selectors = ['#example','#solution','#solution .sd-summary-content','#example .admonition-title','#solution summary','#example blockquote','#other','#mistake','#outside']
                    before = {s: styles(s) for s in selectors}
                    load(CSS)
                    expected = 'rgb(30, 30, 30)' if (theme or os_theme) == 'dark' else 'rgb(255, 255, 255)'
                    for s in selectors[:3]:
                        assert styles(s)[0] == expected, (theme, os_theme, s, styles(s))
                        assert styles(s)[1:7] == before[s][1:7], (s, styles(s), before[s])
                    for s in selectors[3:]:
                        assert styles(s) == before[s], s
                    assert not page.locator('#solution .sd-summary-content').is_visible()
                    page.locator('#solution summary').press('Enter')
                    assert page.locator('#solution .sd-summary-content').is_visible()
                    assert styles('#solution')[0] == styles('#solution .sd-summary-content')[0] == expected
                    page.locator('#solution summary').press('Space')
                    assert not page.locator('#solution .sd-summary-content').is_visible()
                    assert styles('#solution')[0] == expected
                    count += 1
        browser.close()
        print(f'PASS: {count} theme/OS/viewport cases, open and closed states')


if __name__ == '__main__':
    main()
