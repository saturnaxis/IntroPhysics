import json
import unittest
from preview_change_scope import classify

class ScopeTests(unittest.TestCase):
    def scope(self, changes, old=None, new=None):
        return classify(changes, lambda side, path: json.dumps(old if side == "base" else new))

    def test_docs(self):
        self.assertEqual(self.scope([("M", "Design/DEVELOPMENT_VERSION")])["mode"], "none")

    def test_unknown(self):
        for path in ("_config.yml", "_toc.yml", "_static/custom.css", "Chapter04/data.csv", "Design/unknown.py"):
            self.assertEqual(self.scope([("M", path)])["mode"], "full")

    def test_chapter_only(self):
        old = {"cells": [{"cell_type":"code", "source":["x=1"], "metadata":{}}]}
        new = {"cells": [{"cell_type":"code", "source":["x=2"], "metadata":{}}]}
        for chapter, name in (("Chapter03", "motion-along-1D"), ("Chapter04", "motion-in-2D-3D")):
            result = self.scope([("M", chapter+"/"+name+".ipynb")], old, new)
            self.assertEqual(result["mode"], "chapter")
            self.assertEqual(result["chapters"], [chapter])
            self.assertEqual(result["notebooks"][0]["cells"][0]["index"], 0)

    def test_structure_and_metadata(self):
        path = "Chapter05/newtons-laws.ipynb"
        old = {"cells":[{"cell_type":"code","source":["x=1"],"metadata":{}}]}
        for new in ({"cells":[]}, {"cells":[{"cell_type":"markdown","source":["x=1"],"metadata":{}}]}, {"cells":[{"cell_type":"code","source":["x=1"],"metadata":{"unknown":True}}]}):
            self.assertEqual(self.scope([("M",path)], old,new)["mode"], "full")

    def test_delete(self):
        self.assertEqual(self.scope([("D","Chapter04/motion-in-2D-3D.ipynb")])["mode"], "full")

class GitIntegrationTests(unittest.TestCase):
    def test_real_git_diff_and_inventory(self):
        import os
        import subprocess
        import tempfile
        from pathlib import Path
        from preview_change_scope import plan, reconcile
        with tempfile.TemporaryDirectory() as directory:
            previous = os.getcwd()
            try:
                os.chdir(directory)
                def git(*args):
                    return subprocess.check_output(["git", *args], stderr=subprocess.STDOUT).decode().strip()
                git("init", "-q")
                git("config", "user.email", "test@example.invalid")
                git("config", "user.name", "Test")
                path = Path("Chapter04/motion-in-2D-3D.ipynb")
                path.parent.mkdir()
                notebook = {"cells": [{"cell_type": "code", "source": ["x=1"], "metadata": {}}]}
                path.write_text(json.dumps(notebook))
                git("add", ".")
                git("commit", "-qm", "base")
                base = git("rev-parse", "HEAD")
                notebook["cells"][0]["source"] = ["x=2"]
                path.write_text(json.dumps(notebook))
                git("add", ".")
                git("commit", "-qm", "code")
                actual = plan(base, "HEAD")
                self.assertEqual(actual["changes"], [("M", str(path))])
                self.assertEqual(actual["chapters"], ["Chapter04"])
                self.assertEqual(actual["mode"], "chapter")
                declared = {"schema": 1, "base": base, "mode": "chapter", "paths": [str(path)]}
                self.assertEqual(reconcile(actual, declared), actual)
                for wrong in ({"paths": []}, {"mode": "none"}, {"base": "wrong"}):
                    with self.assertRaises(ValueError):
                        reconcile(actual, {**declared, **wrong})
                Path("unknown file.txt").write_text("unknown")
                path.unlink()
                git("add", "-A")
                git("commit", "-qm", "unknown and deletion")
                actual = plan(base, "HEAD")
                self.assertEqual(actual["mode"], "full")
                self.assertEqual(set(actual["changes"]), {("D", str(path)), ("A", "unknown file.txt")})
                self.assertEqual(plan("HEAD", "HEAD")["changes"], [])
            finally:
                os.chdir(previous)

class EditorialTests(unittest.TestCase):
    def test_bounded_math(self):
        from preview_change_scope import editorial_math
        a = {"source":["### **Example Problem**: Test\n**The Math**\nOld math\n**The Conclusion**\nSame"]}
        b = {"source":[a["source"][0].replace("Old math", "New math")]}
        self.assertTrue(editorial_math(a,b))
        for value in ("# New heading", "{ref}`other`", "```{include} other"):
            self.assertFalse(editorial_math(a, {"source":[a["source"][0].replace("Old math",value)]}))
        self.assertFalse(editorial_math(a, {"source":[b["source"][0].replace("Same","Changed")]}))
