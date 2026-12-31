import json
import tempfile
import unittest
from pathlib import Path
from preview_site import identify, assemble, fingerprint

class PreviewTests(unittest.TestCase):
    def test_html_variants_and_assembly(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            preview = root / "candidate"
            preview.mkdir()
            pages = {
                "index.html": '<meta http-equiv="refresh" content="0; url=home.html">',
                "home.html": '<!DOCTYPE html><html><HEAD></HEAD><BODY>Book</BODY></html>',
                "fragment.html": '<div id="plot">Plot</div>',
                "redirect.html": '<html><head><meta http-equiv="refresh" content="0; url=home.html"></head><body>Redirect</body></html>',
            }
            for name, html in pages.items():
                (preview / name).write_text(html)
            sha = "a" * 40
            identify(preview, sha)
            for name in pages:
                self.assertIn('content="noindex,nofollow"', (preview / name).read_text())
            self.assertIn(pages["index.html"], (preview / "index.html").read_text())
            self.assertIn(pages["fragment.html"], (preview / "fragment.html").read_text())
            self.assertNotIn("Development preview", (preview / "redirect.html").read_text())
            self.assertIn(sha[:12], (preview / "home.html").read_text())
            self.assertEqual(json.loads((preview / "preview-source.json").read_text())["sha"], sha)
            production = root / "production"
            production.mkdir()
            for name in ("index.html", "home.html"):
                (production / name).write_bytes(b"production")
            (production / "preview").mkdir()
            (production / "preview" / "obsolete.html").write_text("old")
            before = fingerprint(production)
            output = root / "assembled"
            assemble(production, preview, output)
            self.assertEqual(before, fingerprint(output))
            for page in output.rglob("*.html"):
                if page.relative_to(output).parts[0] != "preview":
                    self.assertNotIn("development-preview-header", page.read_text())
            self.assertFalse((output / "preview" / "obsolete.html").exists())
            self.assertEqual((output / "preview" / "home.html").read_bytes(), (preview / "home.html").read_bytes())

    def test_starter_colab_preview_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            chapter = root / "Chapter05"
            chapter.mkdir()
            url = "https://colab.research.google.com/github/saturnaxis/IntroPhysics/blob/main/docs/draw_fbd_starter.ipynb"
            html = f'<a href="{url}">Open in Colab</a><a href="../_downloads/starter.ipynb">Download</a>'
            target = chapter / "newtons-laws.html"
            target.write_text(html)
            other = root / "other.html"
            other.write_text(html)
            identify(root, "a" * 40)
            self.assertIn(url.replace("/main/", "/development/"), target.read_text())
            self.assertNotIn(url, target.read_text())
            self.assertIn("../_downloads/starter.ipynb", target.read_text())
            self.assertIn(url, other.read_text())

    def test_persistent_header_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            page = root / "home.html"
            page.write_text("<html><head></head><body>Book</body></html>")
            sha = "b" * 40
            version = "1.4.04.03.02"
            identify(root, sha, version)
            html = page.read_text()
            self.assertEqual(html.count('id="development-preview-header"'), 1)
            self.assertEqual(html.count("Development preview · v" + version), 2)
            self.assertIn("position:sticky;top:0", html)
            self.assertIn("overflow-wrap:anywhere", html)
            self.assertIn("var(--pst-color-background", html)
            self.assertIn("https://github.com/saturnaxis/IntroPhysics/commit/" + sha, html)
            self.assertEqual(json.loads((root / "preview-source.json").read_text()), {"sha": sha, "development": version})

    def test_invalid_development_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                identify(Path(tmp), "a" * 40, "<invalid>")

    def test_invalid_sha(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                identify(Path(tmp), "invalid")

class ReviewTests(unittest.TestCase):
    def fixture(self):
        return '<html><head></head><body><section id="example"><div><details><summary>Show solution</summary><div class="etamu-dropdown-body"><p><strong>The Math</strong></p><div>Equation</div><hr/><p><strong>The Conclusion</strong></p><p>Unchanged</p><hr/><p><strong>The Verification</strong></p><p>Check</p></div></details></div><div class="cell"><details><summary>Code</summary><pre>print(1)</pre></details><div>Output</div></div></section></body></html>'

    def entry(self, region="Math"):
        return {"page": "chapter.html", "section": "example", "region": region}

    def test_granular_review(self):
        from review_markers import mark_html, TOKEN
        source = self.fixture()
        result = mark_html(source, [self.entry(r) for r in ("Math", "Verification", "Code")], "1.4.04.02.02")
        self.assertEqual(result.count(f'class="{TOKEN}"'), 3)
        self.assertEqual(result.count("Revised solution"), 1)
        self.assertIn("<hr/><p><strong>The Conclusion</strong></p><p>Unchanged</p>", result)
        self.assertIn('<details><summary>Code</summary>', result)
        self.assertIn('[data-theme="dark"]', result)
        self.assertNotIn("<details open", result)
        self.assertEqual(mark_html(source, [], "1.0"), source)
        with self.assertRaises(ValueError):
            mark_html(result, [self.entry()], "1.0")

    def test_missing_ambiguous_overlap(self):
        from review_markers import mark_html
        for entries, source in [
            ([dict(self.entry(), section="missing")], self.fixture()),
            ([self.entry()], self.fixture().replace('<body>', '<body><div id="example"></div>')),
            ([self.entry(), self.entry("Section")], self.fixture()),
        ]:
            with self.assertRaises(ValueError):
                mark_html(source, entries, "1.0")

    def test_inventory_and_production(self):
        from review_markers import apply, require_clean
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "review.json"
            page = root / "chapter.html"
            page.write_text(self.fixture())
            for entries in [[dict(self.entry(), page="../bad.html")], [self.entry(), self.entry()], [dict(self.entry(), page="missing.html")]]:
                manifest.write_text(json.dumps({"revision": "1.0", "regions": entries}))
                with self.assertRaises(ValueError):
                    apply(root, manifest)
                self.assertEqual(page.read_text(), self.fixture())
            manifest.write_text(json.dumps({"revision": "1.0", "regions": [self.entry()]}))
            with self.assertRaises(ValueError):
                require_clean(root, manifest)
            apply(root, manifest)
            manifest.write_text(json.dumps({"revision": "1.0", "regions": []}))
            with self.assertRaises(ValueError):
                require_clean(root, manifest)
            page.write_text(self.fixture())
            apply(root, manifest)
            require_clean(root, manifest)
            self.assertEqual(page.read_text(), self.fixture())

if __name__ == "__main__":
    unittest.main()
