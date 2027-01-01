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
        dropdown = nodes.container(design_component="dropdown", container_classes=["etamu-verification-dropdown"])
        marker = nodes.container(classes=[MARKER], verification_id="fixture")
        dropdown += marker
        exercise += dropdown
        section += exercise
        cell = nodes.container(classes=["cell"], nb_element="cell_code", cell_index=1, cell_metadata={"etamu_verification_id": "fixture"})
        cell += nodes.paragraph(text="code and output")
        section += cell
        group_verification_cells(None, section)
        self.assertIs(dropdown[0], cell)
        self.assertEqual(len(section), 1)
        dropdown += nodes.container(classes=[MARKER], verification_id="fixture")
        with self.assertRaises(SphinxError):
            group_verification_cells(None, section)

    def test_native_myst_notebook_dropdown(self):
        import base64
        import io
        import nbformat
        from sphinx.application import Sphinx
        from bs4 import BeautifulSoup
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "src"
            src.mkdir()
            extension_path = str(Path("_ext").resolve())
            (src / "conf.py").write_text(
                "import sys\n"
                f"sys.path.insert(0, {extension_path!r})\n"
                "extensions = ['myst_nb', 'sphinx_design', 'sphinx_exercise', 'etamu_verification']\n"
                "nb_execution_mode = 'off'\n"
                "master_doc = 'index'\n"
            )
            markdown = """# Fixture

## Example

`````{exercise}
:class: etamu-exercise

**The Problem**

Visible problem.

````{dropdown} Show worked solution
:class-container: etamu-dropdown

Analytical answer.

```{dropdown} Reducing Coupled Motion to One Dimension
:class-container: etamu-pulley-tip

Scalar analogy.
```
````

````{dropdown} Show computational verification
:class-container: etamu-dropdown etamu-verification-dropdown
:class-body: etamu-dropdown-body

**The Verification**

Computed answer.

```{etamu-verification-cell} fixture
```
````
`````
"""
            buffer = io.BytesIO()
            Image.new("RGB", (4, 4), "white").save(buffer, format="PNG")
            png = base64.b64encode(buffer.getvalue()).decode("ascii")
            code = nbformat.v4.new_code_cell("print(42)", execution_count=1, metadata={"etamu_verification_id": "fixture"}, outputs=[
                nbformat.v4.new_output("stream", name="stdout", text="42\n"),
                nbformat.v4.new_output("display_data", data={"image/png": png, "text/plain": "Figure"}, metadata={}),
                nbformat.v4.new_output("stream", name="stderr", text="second stream\n"),
                nbformat.v4.new_output("display_data", data={"image/png": png}, metadata={})
            ])
            notebook = nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell("print(0)"), nbformat.v4.new_markdown_cell(markdown), code, nbformat.v4.new_code_cell("print(99)")], metadata={"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}})
            nbformat.write(notebook, src / "index.ipynb")
            app = Sphinx(str(src), str(src), str(root / "html"), str(root / "doctrees"), "html", status=io.StringIO(), warning=io.StringIO(), freshenv=True)
            app.build(force_all=True)
            self.assertEqual(app.statuscode, 0)
            soup = BeautifulSoup((root / "html/index.html").read_text(), "html.parser")
            dropdown = soup.select_one("details.etamu-verification-dropdown")
            self.assertIsNotNone(dropdown)
            self.assertFalse(dropdown.has_attr("open"))
            self.assertIn("Computed answer.", dropdown.get_text())
            self.assertIn("42", dropdown.select_one(".output.stream").get_text())
            self.assertIsNotNone(dropdown.select_one(".cell_input"))
            self.assertIsNotNone(dropdown.select_one(".cell_output img"))
            self.assertEqual(len(soup.select(".cell")), 3)
            self.assertEqual(len(dropdown.select(".cell")), 1)
            self.assertEqual(len(dropdown.select(".cell_output img")), 2)
            self.assertIn("second stream", dropdown.get_text())
            self.assertIsNone(soup.select_one(".etamu-verification-cell-placeholder"))
            tip = soup.select_one("details.etamu-dropdown details.etamu-pulley-tip")
            self.assertIsNotNone(tip)
            self.assertFalse(tip.has_attr("open"))
            self.assertIsNone(dropdown.select_one("details.etamu-pulley-tip"))

    def test_source_association(self):
        import sys
        sys.path.insert(0, str(Path("_ext").resolve()))
        from etamu_verification import validate_source
        from sphinx.errors import SphinxError
        marker = {"cell_type": "markdown", "source": "```{etamu-verification-cell} fixture\n```"}
        target = {"cell_type": "code", "metadata": {"etamu_verification_id": "fixture"}}
        ordinary = {"cell_type": "code"}
        self.assertEqual(validate_source([marker, target]), {"fixture": 1})
        self.assertEqual(validate_source([ordinary, marker, target]), {"fixture": 2})
        for cells in ([marker], [target], [marker, target, target], [marker, marker, target],
                      [target, marker], [marker, ordinary, target],
                      [marker, {"cell_type": "markdown", "source": "## Other"}, target],
                      [marker, dict(target, cell_type="markdown")]):
            with self.subTest(cells=cells), self.assertRaises(SphinxError):
                validate_source(cells)
        notebook = json.loads(Path("Chapter05/newtons-laws.ipynb").read_text())
        self.assertEqual(set(validate_source(notebook["cells"])), {"ch05-cart-part-2", "ch05-car-first-law", "ch05-lawnmower", "ch05-comparing-forces", "ch05-sled", "ch05-soccer-ball", "ch05-mass-of-car", "ch05-draw-fbd-helper", "ch05-several-forces", "ch05-lifting-stone", "ch05-stationary-object", "ch05-cart-part-1", "ch05-skier", "ch05-tightrope", "ch05-two-block-incline", "ch05-two-block-contact", "ch05-pulley"})

        # The reusable helper belongs to Vector Notation for Force, not Newton's first law.
        cells = notebook["cells"]
        helper_index = next(i for i, cell in enumerate(cells) if cell.get("metadata", {}).get("etamu_verification_id") == "ch05-draw-fbd-helper")
        self.assertIn("ch05-draw-fbd-helper", "".join(cells[helper_index-1]["source"]))
        headings = [line.strip() for cell in cells[:helper_index] if cell["cell_type"] == "markdown" for line in cell["source"] if line.startswith("#")]
        self.assertEqual(headings[-1], "### Vector Notation for Force")
        self.assertTrue("".join(cells[helper_index+1]["source"]).startswith("## Newton's 1st Law"))

    def test_skier_signed_coordinate_convention(self):
        import math
        cells = json.loads(Path("Chapter05/newtons-laws.ipynb").read_text())["cells"]
        index = next(i for i, cell in enumerate(cells) if cell.get("metadata", {}).get("etamu_verification_id") == "ch05-skier")
        markdown = "".join(cells[index-1]["source"])
        source = "".join(cells[index]["source"])
        self.assertIn("positive up the slope", markdown)
        self.assertIn(r"$a_x=-a$", markdown)
        self.assertIn(r"\sum F_x &= -mg\sin\theta=m(-a)", markdown)
        self.assertIn(r"\sum F_x &= f-mg\sin\theta=m(-a)", markdown)
        self.assertIn("xy=(0.5*x_hat[0]+x_offset, 0.5*x_hat[1]+y_offset)", source)
        self.assertIn('ax.text(0.6*x_hat[0]+0.4, 0.6*x_hat[1]+y_offset/2, r"$x$"', source)
        self.assertIn("f_plot = 3*f", source)
        self.assertEqual(round(9.81*math.sin(math.radians(25)), 1), 4.1)
        self.assertEqual(round(9.81*math.sin(math.radians(25))-45.0/60.0, 1), 3.4)

    def test_two_block_verification_vectors(self):
        import numpy as np
        cells = json.loads(Path("Chapter05/newtons-laws.ipynb").read_text())["cells"]
        for key, helper, pair_names, figsize in [
                ("ch05-two-block-incline", "draw_two_block_fbd", [("N_AB", "N_BA"), ("f_AB", "f_BA")], "(9, 4)"),
                ("ch05-two-block-contact", "draw_contact_fbd", [("A12", "A21")], "(8, 4)")]:
            with self.subTest(key=key):
                index = next(i for i, cell in enumerate(cells) if cell.get("metadata", {}).get("etamu_verification_id") == key)
                markdown = "".join(cells[index-1]["source"])
                source = "".join(cells[index]["source"])
                self.assertIn("Show computational verification", markdown)
                self.assertNotIn("hide-input", cells[index]["metadata"].get("tags", []))
                self.assertIn("def " + helper + "(", source)
                self.assertNotIn("def draw_fbd(", source)
                self.assertIn("fig = plt.figure(figsize=" + figsize + ", dpi=120)", source)
                compile(source, key, "exec")
                namespace = {}
                exec(source.split("# Plot\n", 1)[0], namespace)
                for a, b in pair_names:
                    np.testing.assert_allclose(namespace[a], -namespace[b], atol=1e-15, rtol=0)

    def test_pulley_components(self):
        import numpy as np
        cells = json.loads(Path("Chapter05/newtons-laws.ipynb").read_text())["cells"]
        index = next(i for i, cell in enumerate(cells) if cell.get("metadata", {}).get("etamu_verification_id") == "ch05-pulley")
        source = "".join(cells[index]["source"])
        markdown = "".join(cells[index-1]["source"])
        self.assertNotIn("hide-input", cells[index]["metadata"].get("tags", []))
        self.assertIn("etamu-pulley-tip", markdown)
        self.assertIn("Reducing Coupled Motion to One Dimension", markdown)
        self.assertIn("def draw_pulley_fbd(", source)
        self.assertNotIn("def draw_fbd(", source)
        compile(source, "pulley", "exec")
        namespace = {}
        exec(source.split("# Plot\n", 1)[0], namespace)
        np.testing.assert_allclose(namespace["a1"], [3.924, 0], atol=1e-12, rtol=0)
        np.testing.assert_allclose(namespace["a2"], [0, -3.924], atol=1e-12, rtol=0)
        self.assertAlmostEqual(namespace["T"], 11.772)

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
