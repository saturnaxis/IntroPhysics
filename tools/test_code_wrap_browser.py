"""Local DOM fixture for the book's wrapping and disclosure styles."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

def main():
    static = Path(__file__).resolve().parents[1] / '_static'
    source = '    print("' + 'abc' * 80 + '")\n    x = 2'
    block = f'<div class="cell_input"><div class="highlight"><pre><span>{source}</span></pre><button class="copybtn">Copy</button></div></div>'
    html = f'''<style>pre{{overflow:auto}}.toggle-hidden>.math{{height:0;overflow:hidden}}
    {(static/'custom.css').read_text()}</style><div class="bd-content">{block*2}
    <div class="admonition toggle-hidden"><div class="math">equation</div></div></div>
    <script>{(static/'code-wrap.js').read_text()}</script>'''
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'))
        page = browser.new_page()
        page.route('https://book.test/**', lambda route: route.fulfill(content_type='text/html', body=html))
        page.goto('https://book.test/one')
        pre = page.locator('pre').first
        button = page.locator('.etamu-wrap-button').first
        for width in (320, 665, 1050):
            page.set_viewport_size({'width':width,'height':800})
            assert pre.evaluate('e=>e.scrollWidth<=e.clientWidth')
            assert pre.inner_text()==source and pre.text_content()==source
        assert page.locator('.math').bounding_box()['height']==0
        page.locator('.admonition').evaluate("e=>e.classList.remove('toggle-hidden')")
        assert page.locator('.math').bounding_box()['height']>0
        button.press('Space')
        assert page.locator('button[aria-pressed=false]').count()==2
        page.goto('https://book.test/two')
        assert pre.evaluate('e=>e.scrollWidth>e.clientWidth')
        button.press('Enter')
        assert pre.inner_text()==source and button.get_attribute('aria-pressed')=='true'
        browser.close()

if __name__=='__main__':
    main()
