"""Synthetic browser regression using real custom.css; not a hosted book audit."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / '_static/custom.css').read_text()
BASE = CSS.split('/* Worked-example surfaces:')[0]
FIXTURE = '''<main class="bd-content">
<div id="example" class="admonition exercise etamu-exercise"><p class="admonition-title">Example</p><blockquote>Problem</blockquote><p>Expanded solution</p>
<details id="solution" class="sd-dropdown etamu-dropdown"><summary class="sd-summary-title"><span class="sd-summary-text">Solution</span><span class="sd-summary-state-marker">+</span></summary><div class="sd-summary-content etamu-dropdown-body">Math</div></details></div>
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
                        return page.locator(selector).evaluate('e=>{const s=getComputedStyle(e);return [s.backgroundColor,[s.borderLeftWidth,s.borderLeftStyle,s.borderLeftStyle==="none"?"none":s.borderLeftColor],s.borderRadius,s.padding,s.margin,s.fontSize,s.lineHeight,s.color,s.fontWeight]}')
                    load(BASE)
                    selectors = ['#example','#solution','#solution .sd-summary-content','#example .admonition-title','#solution summary','#example blockquote','#other','#mistake','#outside']
                    before = {s: styles(s) for s in selectors}
                    load(CSS)
                    dark = (theme or os_theme) == 'dark'
                    expected = 'rgb(41, 43, 35)' if dark else 'rgb(255, 248, 206)'
                    border = 'rgb(145, 183, 129)' if dark else 'rgb(84, 131, 74)'
                    header = 'rgb(53, 61, 44)' if dark else 'rgb(240, 239, 199)'
                    heading_text = 'rgb(245, 245, 233)' if dark else 'rgb(21, 21, 21)'
                    for s in selectors[:3]:
                        actual = styles(s)
                        assert actual[0] == expected, (theme, os_theme, s, actual)
                        assert actual[1][:2] == before[s][1][:2]
                        assert actual[2:7] == before[s][2:7]
                    for s in selectors[:2]:
                        assert styles(s)[1][2] == border
                    for s in selectors[3:5]:
                        actual = styles(s)
                        assert actual[0] == header and actual[7:] == [heading_text, '800'], actual
                        assert actual[1:7] == before[s][1:7]
                    assert styles('#example blockquote')[0] == ('rgb(48, 50, 54)' if dark else 'rgb(241, 242, 243)')
                    assert styles('#example blockquote')[1:7] == before['#example blockquote'][1:7]
                    assert styles('#solution .sd-summary-text')[7] == heading_text
                    assert styles('#solution .sd-summary-state-marker')[7] == ('rgb(183, 213, 165)' if dark else 'rgb(69, 101, 58)')
                    for s in selectors[6:]:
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
