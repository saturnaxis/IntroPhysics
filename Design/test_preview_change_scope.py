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
