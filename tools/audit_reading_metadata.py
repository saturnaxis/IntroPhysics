"""Browser fixture audit; no generated JupyterBook pages are changed."""
import argparse
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '_ext'))
from etamu_reading_metadata import estimates, render_metadata


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--chromium')
    args = parser.parse_args()
    css = (ROOT / '_static/custom.css').read_text()
    entry = list(estimates(ROOT).values())[1]
    empty = {'counts': {'example_count': 0}, 'estimate': {'conceptual_minutes': 0, 'example_minutes': 0}}
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chromium, args=['--no-sandbox'])
        page = browser.new_page()
        count = 0
        for width in (320, 375, 1024):
            page.set_viewport_size({'width': width, 'height': 900})
            for os_theme in ('light', 'dark'):
                page.emulate_media(color_scheme=os_theme)
                for theme in ('light', 'dark', ''):
                    for data in (entry, empty):
                        page.set_content(f'<html lang="en" data-theme="{theme}"><meta name="viewport" content="width=device-width, initial-scale=1"><style>{css}</style><main class="bd-content" style="max-width:742px;margin:auto">{render_metadata(data)}</main></html>')
                        region = page.get_by_role('region', name='Chapter reading estimates')
                        assert region.count() == 1
                        assert region.locator('svg[aria-hidden=true]').count() == 2
                        assert region.locator('time').count() == (1 if data is entry else 0)
                        assert region.evaluate('e => e.scrollWidth <= e.clientWidth')
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                        columns = region.locator('.reading-metadata-grid').evaluate('e => getComputedStyle(e).gridTemplateColumns.split(" ").length')
                        assert columns == (1 if width < 480 else 2)
                        dark = (theme or os_theme) == 'dark'
                        assert region.evaluate('e => getComputedStyle(e).backgroundColor') == ('rgb(37, 42, 50)' if dark else 'rgb(247, 248, 250)')
                        contrast = region.evaluate('''e => {const lum=c=>{let a=c.match(/\\d+/g).slice(0,3).map(x=>{let v=+x/255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4});return .2126*a[0]+.7152*a[1]+.0722*a[2]};let b=lum(getComputedStyle(e).backgroundColor);return [...e.querySelectorAll('.reading-metadata-label,.reading-metadata-duration,.reading-metadata-description,.reading-metadata-date')].every(n=>{let f=lum(getComputedStyle(n).color);return (Math.max(b,f)+.05)/(Math.min(b,f)+.05)>=4.5})}''')
                        assert contrast
                        count += 1
        browser.close()
        print(f'{count} reading metadata browser configurations passed')

if __name__ == '__main__':
    main()
