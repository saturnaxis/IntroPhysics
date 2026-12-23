"""Optional local Chromium regression: shared CSS leakage and activity rendering.

Run from any directory with Playwright and Chromium installed. The parent is a
theme-metric fixture, not a generated JupyterBook. Activity pages are the actual
source HTML, CSS and JS served over local HTTP, including iframe bridges.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import parse_qs, urlsplit
import argparse
import html
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
ACTIVITIES = sorted(p.name for p in (ROOT / '_static/interactives').glob('*.html'))
BASE = '/_static/interactives/'


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != '/fixture':
            return super().do_GET()
        q = parse_qs(url.query)
        theme = 'dark' if q.get('theme') == ['dark'] else 'light'
        shared = f'<link rel="stylesheet" href="{BASE}layout.css">' if q.get('layout') == ['1'] else ''
        activity = q.get('activity', [''])[0]
        frame = ''
        if activity in ACTIVITIES:
            frame = f'<iframe class="etamu-interactive" title="Activity" src="{BASE}{html.escape(activity)}"></iframe>'
        bg, ink = ('#20252b', '#edf4fa') if theme == 'dark' else ('#fff', '#182b38')
        content = f'''<!doctype html><html data-theme="{theme}"><head>
        <style>html {{font-size:16px}} body {{margin:8px;font:16px/1.65 system-ui;color:{ink};background:{bg}}}
        main > section {{max-width:calc(100% - 12px);overflow-wrap:normal}}
        sup {{font-size:80%;line-height:1;vertical-align:super}}
        .controls {{display:grid;gap:11px}} .controls button {{padding:2px}}
        .expression {{line-height:1.8}} .quantity {{white-space:normal}}</style>
        <link rel="stylesheet" href="/_static/custom.css">{shared}
        <script src="/_static/etamu-explore.js" defer></script></head><body>
        <main><section><p>Book text 10<sup>3</sup></p><div class="controls"><button>Book button</button></div>
        <p class="expression"><span class="quantity">A quantity</span></p>
        {frame}</section></main></body></html>'''.encode()
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(content)))
        self.end_headers()
        self.wfile.write(content)


METRICS = """() => Object.fromEntries(['html','body','main > section','p','sup','.controls',
'.controls button','.expression','.quantity'].map(s=>{
const c=getComputedStyle(document.querySelector(s));
return [s,[c.fontSize,c.lineHeight,c.margin,c.backgroundColor,c.maxWidth,c.overflowWrap,
c.gap,c.padding,c.whiteSpace,c.getPropertyValue('--control-accent')]];}))"""


def check_activity(target, embedded):
    target.wait_for_function(f'document.documentElement.dataset.embedded === "{str(embedded).lower()}"')
    target.locator('#reset').wait_for()
    assert target.evaluate("""() => {
        const root=document.querySelector('main#etamu-activity'), c=getComputedStyle(document.body);
        const r=root.getBoundingClientRect();
        return document.documentElement.classList.contains('etamu-activity-document') &&
            c.fontSize==='14px' && Math.abs(parseFloat(c.lineHeight)-19.6)<.05 &&
            r.width<=960 && document.documentElement.scrollWidth<=innerWidth &&
            r.left>=0 && r.right<=innerWidth+1;
    }""")
    for control in target.locator('main :is(button,select,input)').all():
        control.focus()
        assert control.evaluate("""e=>{const r=e.getBoundingClientRect();return r.left>=0 &&
            r.right<=innerWidth+1 && getComputedStyle(e).outlineStyle!=='none'}""")
    target.locator('#reset').press('Enter')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--chromium', help='Optional explicit Chromium executable')
    args = parser.parse_args()
    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(Handler, directory=str(ROOT)))
    Thread(target=server.serve_forever, daemon=True).start()
    origin = f'http://127.0.0.1:{server.server_port}'
    count = 0
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=args.chromium, args=['--no-sandbox'])
            page = browser.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            for width in [375, 768, 1363, 1920]:
                page.set_viewport_size({'width': width, 'height': 900})
                for theme in ['light', 'dark']:
                    page.emulate_media(color_scheme=theme)
                    page.goto(f'{origin}/fixture?theme={theme}')
                    before = page.evaluate(METRICS)
                    page.goto(f'{origin}/fixture?theme={theme}&layout=1')
                    after = page.evaluate(METRICS)
                    assert after == before, (width, theme, before, after)
                    assert after['body'][:2] == ['16px', '26.4px']
                    count += 1
                    for activity in ACTIVITIES:
                        page.goto(origin + BASE + activity)
                        check_activity(page, False)
                        page.goto(f'{origin}/fixture?theme={theme}&layout=1&activity={activity}')
                        frame = page.frame_locator('iframe')
                        frame.locator('#reset').wait_for()
                        child = page.frame(url=origin + BASE + activity)
                        assert child is not None
                        child.wait_for_function(f'document.documentElement.dataset.theme === "{theme}"')
                        check_activity(child, True)
                        page.wait_for_function("""() => {
                            const f=document.querySelector('iframe'), doc=f.contentDocument,
                            root=doc?.querySelector('main#etamu-activity');
                            return root && f.clientHeight>=root.getBoundingClientRect().bottom &&
                            f.clientHeight<=root.getBoundingClientRect().bottom+12;
                        }""")
                        assert page.evaluate(METRICS) == after
                        count += 2
            assert not errors, errors
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    print(f'{count} browser cases passed (8 parent typography + 128 activity cases).')


if __name__ == '__main__':
    main()
