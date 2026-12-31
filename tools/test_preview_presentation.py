"""Preview presentation checks, independent of student-facing code."""
import json
import unittest
from decimal import Decimal
from pathlib import Path
import tempfile
from preview_site import identify, assemble
from review_markers import apply

def notation(value):
    magnitude = abs(Decimal(value))
    return "decimal" if magnitude == 0 or Decimal("0.001") <= magnitude <= Decimal("10000") else "scientific"

class PresentationTests(unittest.TestCase):
    def test_verification_grouping(self):
        from docutils import nodes
        import sys
        sys.path.insert(0, str(Path('_ext').resolve()))
        from etamu_verification import group_verification_cells, MARKER
        from sphinx.errors import SphinxError
        section = nodes.section()
        exercise = nodes.container()
        dropdown = nodes.container(classes=["etamu-verification-dropdown"])
        marker = nodes.container(classes=[MARKER])
        dropdown += marker
        exercise += dropdown
        section += exercise
        cell = nodes.container(classes=["cell"])
        cell += nodes.paragraph(text="code and output")
        section += cell
        group_verification_cells(None, section)
        self.assertIs(dropdown[0], cell)
        self.assertEqual(len(section), 1)
        dropdown += nodes.container(classes=[MARKER])
        with self.assertRaises(SphinxError):
            group_verification_cells(None, section)

    def test_boundaries(self):
        for value, expected in [("0","decimal"),("0.000999","scientific"),("0.001","decimal"),("0.001001","decimal"),("9999","decimal"),("10000","decimal"),("10001","scientific")]:
            for sign in ("", "-"):
                with self.subTest(value=sign+value):
                    self.assertEqual(notation(sign+value), expected)

    def test_empty_review_and_production(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            preview = root / "preview"
            production = root / "production"
            for folder in (preview, production):
                folder.mkdir()
                for name in ("home.html", "index.html"):
                    (folder / name).write_text("<html><head></head><body>Book</body></html>")
            inventory = root / "review.json"
            inventory.write_text(json.dumps({"revision":"1.0","regions":[]}))
            apply(preview, inventory)
            version = Path("Design/DEVELOPMENT_VERSION").read_text().strip()
            identify(preview, "a"*40, version)
            output = root / "output"
            assemble(production, preview, output)
            self.assertEqual(json.loads((output/"preview"/"preview-source.json").read_text())["development"], version)
            self.assertIn("v"+version, (output/"preview"/"home.html").read_text())
            self.assertNotIn("development-preview-header", (output/"home.html").read_text())

if __name__ == "__main__":
    unittest.main()
