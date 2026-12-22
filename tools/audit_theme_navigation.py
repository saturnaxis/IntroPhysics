"""Isolated CSS fixture matching observed PyData/Sphinx Book Theme markup."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "_static/custom.css").read_text()
# Modern sidebar classes and optional legacy checkbox. The actual deployed
# v1.0.32.01 page does not have a checkbox; header and sidebar both have search.
THEME = """
:root { --pst-color-target: rgb(243, 207, 149); }
html[data-theme="dark"] { --pst-color-target: rgb(103, 92, 4); }
.bd-main .bd-content .bd-article-container .bd-article :target > :is(h1, .h1, h2, .h2, h3, .h3, h4, .h4, h5, .h5) { background-color: var(--pst-color-target); }
.admonition-title { background-color: rgb(242, 169, 0); }
#pst-header { min-height: 64px; display: flex; }
@media (min-width: 992px) {
  .bd-sidebar-primary.pst-sidebar-hidden, .bd-sidebar-primary.pst-squeeze,
  #pst-primary-sidebar-checkbox:checked ~ .bd-container .bd-sidebar-primary { visibility: hidden; }
  .navbar-persistent--mobile { display: none; }
}
@media (max-width: 991px) {
  .bd-sidebar-primary { visibility: hidden; }
  .navbar-header-items { display: none; }
}
#sidebar-search:focus-visible { outline: 3px solid blue; }
"""
HTML = """
<header id="pst-header" class="bd-header navbar navbar-expand-lg bd-navbar d-print-none noprint">
 <div class="bd-header__inner bd-page-width">
  <div class="col-lg-9 navbar-header-items"><div class="navbar-header-items__end"><div class="navbar-item navbar-persistent--container"><button class="btn search-button-field search-button__button pst-js-only" id="header-search">Search</button></div></div></div>
  <div class="navbar-persistent--mobile"><button class="btn search-button-field search-button__button pst-js-only" id="mobile-search">Search</button></div>
 </div>
</header>
<div class="bd-container"><div class="bd-container__inner bd-page-width">
 <div id="pst-primary-sidebar" class="bd-sidebar-primary bd-sidebar noprint"><div class="sidebar-primary-items__start"><div class="sidebar-primary-item"><button class="btn search-button-field search-button__button pst-js-only" id="sidebar-search">Search</button></div></div></div>
 <main class="bd-main"><div class="bd-content"><div class="bd-article-container"><article class="bd-article">
  <section id="solving-problems-in-physics"><h2>Solving Problems in Physics</h2></section>
  <section id="homework"><h2>Homework</h2><div class="admonition"><p class="admonition-title">Problem</p></div></section>
  <div class="section" id="legacy"><h3>Legacy heading</h3></div>
 </article></div></div></main>
</div></div>
<div id="search-dialog"><form><input type="search" aria-label="Search the book"><button type="submit">Search</button></form></div>"""

with sync_playwright() as playwright:
    managed = Path(playwright.chromium.executable_path)
    kwargs = {} if managed.is_file() else {"executable_path": which("chromium") or which("chromium-browser")}
    browser = playwright.chromium.launch(args=["--no-sandbox"], **kwargs)
    page = browser.new_page()
    cases = 0
    for width in (320, 768, 992, 1366, 1920):
        for theme in ("light", "dark"):
            for legacy in (False, True):
                page.set_viewport_size({"width": width, "height": 900})
                checkbox_html = '<input id="pst-primary-sidebar-checkbox" type="checkbox">' if legacy else ""
                page.set_content(f'<html data-theme="{theme}"><style>{CSS}</style><style>{THEME}</style>{checkbox_html}{HTML}</html>')
                page.evaluate("location.hash = 'homework'")
                for heading in ("#homework h2", "#solving-problems-in-physics h2", "#legacy h3"):
                    assert page.locator(heading).evaluate("e => getComputedStyle(e).backgroundColor") == "rgba(0, 0, 0, 0)"
                assert page.locator(".admonition-title").evaluate("e => getComputedStyle(e).backgroundColor") == "rgb(242, 169, 0)"
                header = page.locator("#pst-header")
                sidebar = page.locator("#pst-primary-sidebar")
                assert header.is_visible() == (width < 992)
                assert page.locator("#sidebar-search").is_visible() == (width >= 992)
                if width >= 992:
                    assert header.evaluate("e => e.getBoundingClientRect().height") == 0
                else:
                    assert page.locator("#mobile-search").is_visible()
                for cls in ("pst-sidebar-hidden", "pst-squeeze"):
                    sidebar.evaluate("(e, cls) => e.classList.add(cls)", cls)
                    assert header.is_visible()
                    sidebar.evaluate("(e, cls) => e.classList.remove(cls)", cls)
                if legacy:
                    checkbox = page.locator("#pst-primary-sidebar-checkbox")
                    checkbox.check()
                    assert header.is_visible()
                    checkbox.uncheck()
                assert page.locator("#search-dialog input").is_visible()
                sidebar.evaluate("e => e.remove()")
                assert header.is_visible()
                cases += 1
    print(f"PASS: {cases} isolated viewport/theme/markup cases (including missing legacy checkbox, zero-height desktop header, collapsed/absent sidebar and mobile search)")
    browser.close()
