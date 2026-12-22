"""Isolated CSS regression fixture: not a built or deployed Jupyter Book."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "_static/custom.css").read_text()
# Reproduce the theme's target selector and desktop sidebar-collapse semantics.
THEME = """
:root { --pst-color-target: rgb(243, 207, 149); }
html[data-theme="dark"] { --pst-color-target: rgb(103, 92, 4); }
.bd-main .bd-content .bd-article-container .bd-article :target > :is(h1, .h1, h2, .h2, h3, .h3, h4, .h4, h5, .h5) { background-color: var(--pst-color-target); }
.admonition-title { background-color: rgb(242, 169, 0); }
@media (min-width: 992px) {
  #pst-primary-sidebar-checkbox:checked ~ .bd-container .bd-sidebar-primary { visibility: hidden; }
}
@media (max-width: 991px) {
  #pst-primary-sidebar-checkbox:not(:checked) ~ .bd-container .bd-sidebar-primary { visibility: hidden; }
}
#sidebar-search:focus-visible { outline: 3px solid blue; }
"""
HTML = """<input id="pst-primary-sidebar-checkbox" type="checkbox">
<header><button class="search-button__button" id="header-search">Search</button></header>
<div class="bd-container">
 <aside class="bd-sidebar-primary"><button class="search-button-field search-button__button" id="sidebar-search">Search</button></aside>
 <main class="bd-main"><div class="bd-content"><div class="bd-article-container"><article class="bd-article">
  <section id="solving-problems-in-physics"><h2>Solving Problems in Physics</h2></section>
  <section id="homework"><h2>Homework</h2><div class="admonition"><p class="admonition-title">Problem</p></div></section>
  <div class="section" id="legacy"><h3>Legacy heading</h3></div>
 </article></div></div></main>
</div>
<div id="search-dialog"><form><input type="search" aria-label="Search the book"><button type="submit">Search</button></form></div>"""

with sync_playwright() as playwright:
    # Use Playwright's managed executable when installed; system Chromium otherwise.
    managed = Path(playwright.chromium.executable_path)
    kwargs = {} if managed.is_file() else {"executable_path": which("chromium") or which("chromium-browser")}
    browser = playwright.chromium.launch(args=["--no-sandbox"], **kwargs)
    page = browser.new_page()
    cases = 0
    for width in (320, 768, 992, 1366, 1920):
        for theme in ("light", "dark"):
            page.set_viewport_size({"width": width, "height": 900})
            # Load the theme after custom.css deliberately to test the scoped override.
            page.set_content(f'<html data-theme="{theme}"><style>{CSS}</style><style>{THEME}</style>{HTML}</html>')
            page.evaluate("location.hash = 'homework'")
            for heading in ("#homework h2", "#solving-problems-in-physics h2", "#legacy h3"):
                assert page.locator(heading).evaluate("e => getComputedStyle(e).backgroundColor") == "rgba(0, 0, 0, 0)"
            assert page.locator(".admonition-title").evaluate("e => getComputedStyle(e).backgroundColor") == "rgb(242, 169, 0)"
            header = page.locator("#header-search")
            sidebar = page.locator("#sidebar-search")
            checkbox = page.locator("#pst-primary-sidebar-checkbox")
            assert header.is_visible() == (width < 992)
            assert sidebar.is_visible() == (width >= 992)
            checkbox.check()
            assert header.is_visible()
            assert page.locator("#search-dialog input").is_visible()
            checkbox.uncheck()
            page.locator(".bd-sidebar-primary").evaluate("e => e.remove()")
            assert header.is_visible()
            cases += 1
    print(f"PASS: {cases} isolated viewport/theme cases: native headings, desktop sidebar search, collapsed/absent sidebar and mobile fallback")
    browser.close()
