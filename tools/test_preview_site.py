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

    def test_invalid_sha(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                identify(Path(tmp), "invalid")

if __name__ == "__main__":
    unittest.main()
