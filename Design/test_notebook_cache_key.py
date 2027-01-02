import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from notebook_cache_key import key

class CacheKeyTests(unittest.TestCase):
    def test_execution_inputs(self):
        old = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                os.chdir(tmp)
                subprocess.run(["git","init","-q"], check=True)
                nb = {"metadata": {}, "cells": [
                    {"cell_type":"markdown","source":["prose"]},
                    {"cell_type":"code","source":["x=1"],"metadata":{},"outputs":[],"execution_count":1}]}
                p = Path("book.ipynb")
                p.write_text(json.dumps(nb))
                Path("data.csv").write_text("1")
                subprocess.run(["git","add","."],check=True)
                original = key()
                nb["cells"][0]["source"] = ["changed prose"]
                nb["cells"][1]["execution_count"] = 2
                p.write_text(json.dumps(nb))
                self.assertEqual(original,key())
                nb["cells"][1]["source"] = ["x=2"]
                p.write_text(json.dumps(nb))
                self.assertNotEqual(original,key())
                nb["cells"][1]["source"] = ["x=1"]
                p.write_text(json.dumps(nb))
                Path("data.csv").write_text("2")
                self.assertNotEqual(original,key())
            finally:
                os.chdir(old)

    def test_payload_contract(self):
        from copy import deepcopy
        from notebook_cache_key import execution_payload
        nb = {"nbformat":4,"nbformat_minor":5,"metadata":{"kernelspec":{"name":"python3"}},
              "cells":[{"cell_type":"markdown","source":["prose"]},
                       {"cell_type":"code","id":"a","source":["x=1"],"metadata":{},"outputs":[],"execution_count":1},
                       {"cell_type":"code","id":"b","source":["print(x)"],"metadata":{}}]}
        baseline = execution_payload(nb)
        for field, value in [("etamu_verification_id","example"),("collapsed",True),("scrolled",True),("tags",["hide-input","hide-output","hide-cell"])]:
            with self.subTest(field=field):
                changed = deepcopy(nb)
                changed["cells"][1]["metadata"][field] = value
                self.assertEqual(baseline, execution_payload(changed))
        for field, value in [("unknown",True),("tags",["skip-execution"]),("tags",["remove-cell"]),("tags",["hide-input","custom"]),("execution",{"timeout":1})]:
            with self.subTest(field=field,value=value):
                changed = deepcopy(nb)
                changed["cells"][1]["metadata"][field] = value
                self.assertNotEqual(baseline, execution_payload(changed))
        changed = deepcopy(nb)
        changed["cells"][1:] = reversed(changed["cells"][1:])
        self.assertNotEqual(baseline, execution_payload(changed))
        changed = deepcopy(nb)
        changed["metadata"]["kernelspec"]["name"] = "other"
        self.assertNotEqual(baseline, execution_payload(changed))
        changed = deepcopy(nb)
        changed["nbformat_minor"] = 4
        self.assertNotEqual(baseline, execution_payload(changed))

    def test_file_scope_and_environment(self):
        from unittest.mock import patch
        from notebook_cache_key import PRESENTATION_ONLY
        old = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                os.chdir(tmp)
                subprocess.run(["git","init","-q"],check=True)
                names = sorted(PRESENTATION_ONLY) + ["tools/scientific.py","data.csv","requirements-build.txt","_config.yml","_ext/custom.py","unknown.css"]
                for name in names:
                    p = Path(name)
                    p.parent.mkdir(parents=True,exist_ok=True)
                    p.write_text("original")
                subprocess.run(["git","add","."],check=True)
                real = subprocess.check_output
                def output(args, *a, **kw):
                    return b"dependency==1" if "freeze" in args else real(args,*a,**kw)
                with patch("notebook_cache_key.subprocess.check_output",side_effect=output):
                    baseline = key()
                    for name in names:
                        with self.subTest(name=name):
                            p = Path(name)
                            p.write_text("changed")
                            self.assertEqual(key()==baseline,name in PRESENTATION_ONLY)
                            p.write_text("original")
                def changed_env(args,*a,**kw):
                    return b"dependency==2" if "freeze" in args else real(args,*a,**kw)
                with patch("notebook_cache_key.subprocess.check_output",side_effect=changed_env):
                    self.assertNotEqual(baseline,key())
            finally:
                os.chdir(old)

    def test_jupyter_cache_identity(self):
        import copy
        import nbformat
        from jupyter_cache.cache.main import JupyterCacheBase
        from notebook_cache_key import execution_payload

        path = Path(__file__).resolve().parents[1] / "Chapter05/newtons-laws.ipynb"
        notebook = nbformat.read(path, as_version=4)
        with tempfile.TemporaryDirectory() as tmp:
            cache = JupyterCacheBase(tmp)
            def identity(nb):
                return cache.create_hashed_notebook(nb)[1]

            baseline = copy.deepcopy(notebook)
            markdown = next(cell for cell in baseline.cells if cell.cell_type == "markdown")
            markdown.metadata.pop("jupyter", None)
            helper = next(cell for cell in baseline.cells if cell.metadata.get("etamu_verification_id") == "ch05-draw-fbd-helper")
            helper.metadata.pop("collapsed", None)
            expected = identity(baseline)
            markdown.metadata["jupyter"] = {"source_hidden": False}
            self.assertEqual(identity(baseline), expected)
            self.assertEqual(identity(notebook), expected)
            before = execution_payload(baseline)
            helper.metadata["collapsed"] = False
            self.assertEqual(execution_payload(baseline), before)
            self.assertNotEqual(identity(baseline), expected)
            helper.metadata.pop("collapsed")
            helper.source += "\nprint(1)"
            self.assertNotEqual(identity(baseline), expected)
            self.assertNotEqual(execution_payload(baseline), before)

    def test_isolation_conservative_namespace(self):
        from unittest.mock import patch
        from notebook_cache_key import isolation_identity
        old = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                os.chdir(tmp)
                subprocess.run(["git","init","-q"],check=True)
                a = Path("a.ipynb")
                b = Path("b.ipynb")
                a.write_text(json.dumps({"metadata":{},"cells":[{"cell_type":"code","source":["x=1"],"metadata":{}}]}))
                b.write_text(json.dumps({"metadata":{},"cells":[{"cell_type":"markdown","source":["text"]}]}))
                Path("data.csv").write_text("1")
                subprocess.run(["git","add","."],check=True)
                real = subprocess.check_output
                with patch("notebook_cache_key.subprocess.check_output",side_effect=lambda args,*a,**kw: b"env==1" if "freeze" in args else real(args,*a,**kw)):
                    original = isolation_identity()
                    b.write_text(json.dumps({"metadata":{"unknown":1},"cells":[{"cell_type":"markdown","source":["text"]}]}))
                    changed = isolation_identity()
                    self.assertEqual(original["namespace"],changed["namespace"])
                    self.assertNotEqual(original["exact"],changed["exact"])
                    self.assertEqual(original["notebooks"]["a.ipynb"],changed["notebooks"]["a.ipynb"])
                    a.write_text(json.dumps({"metadata":{},"cells":[{"cell_type":"code","source":["x=2"],"metadata":{}}]}))
                    self.assertNotEqual(changed["namespace"],isolation_identity()["namespace"])
                    Path("data.csv").write_text("2")
                    self.assertNotEqual(changed["namespace"],isolation_identity()["namespace"])
            finally:
                os.chdir(old)

class PreviewCacheTests(unittest.TestCase):
    def test_review_boundary(self):
        from preview_notebook_cache import footprint
        def signature(source):
            return footprint({"cells": [{"source": source}]})
        plain = signature("x = 1")
        for source in ("x = 2", "x = 1.0 # note", "def f(a):\n    return a\nprint(f(3), '4.1 m/s^2')", "ax.get_xlim()"):
            self.assertEqual(plain, signature(source), source)
        for source in ("x = open('file')", "%run other.ipynb", "import os", "name = 'data.csv'",
                       "fig.savefig(name)", "np.loadtxt(name)", "Path(name).write_text('a')", "f = open",
                       "requests.get(url)", "getattr(x, y)()"):
            self.assertNotEqual(plain, signature(source), source)
        self.assertNotEqual(signature("read_csv(a)"), signature("read_csv(b)"))

    def test_changed_notebook_keeps_other_records(self):
        import preview_notebook_cache as cache
        name = "Chapter05/newtons-laws.ipynb"
        original = json.loads(Path(name).read_text())
        def edited(source):
            nb = json.loads(json.dumps(original))
            nb["cells"].append({"cell_type": "code", "metadata": {}, "source": [source]})
            return cache.plan({name: nb})
        before = cache.plan()
        after = edited("mass_check = 3.0\nprint(mass_check)")
        self.assertEqual(after["unknown"], [])
        self.assertEqual(after["namespace"], before["namespace"])
        self.assertEqual({n for n, v in after["notebooks"].items() if v != before["notebooks"][n]}, {name})
        writes = edited("plt.savefig('other.png')")
        self.assertEqual(writes["unknown"], [name])
        self.assertNotEqual(writes["namespace"], before["namespace"])

    def test_bad_manifest_discards_cache(self):
        from preview_notebook_cache import prune, MANIFEST
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "cache"
            folder.mkdir()
            (folder / MANIFEST).write_text('{"namespace":"old"}')
            prune(folder, {"namespace":"new", "unknown":[]})
            self.assertFalse(folder.exists())

    def test_file_dependencies(self):
        from preview_notebook_cache import inspect_notebook
        nb = {"cells":[{"cell_type":"code", "source":["plt.imread('earth.jpg')\n", "fig.savefig('result.png')"]}]}
        self.assertEqual(inspect_notebook(nb)["calls"], ["fig.savefig", "plt.imread"])

    def test_plotly_staging(self):
        from preview_notebook_cache import stage_plotly
        from contextlib import chdir
        with tempfile.TemporaryDirectory() as tmp, chdir(tmp):
            root = Path("_build/html")
            page = root / "Chapter10/fixed-axis-rotation.html"
            page.parent.mkdir(parents=True)
            page.write_text('<iframe src="iframe_figures/figure_2.html"></iframe><iframe src="../_static/plotly/omega_3d.html"></iframe>')
            files = [Path("Chapter10/iframe_figures/figure_2.html"), Path("_static/plotly/omega_3d.html")]
            with self.assertRaises(RuntimeError):
                stage_plotly()
            for source in files:
                source.parent.mkdir(parents=True)
                source.write_text(str(source))
            stage_plotly()
            for source in files:
                self.assertEqual((root / source).read_bytes(), source.read_bytes())
