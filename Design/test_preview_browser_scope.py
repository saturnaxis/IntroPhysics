import unittest
from preview_browser_scope import choose

class SelectionTests(unittest.TestCase):
    def test_selection(self):
        for mode, chapters, expected in (("none", [], "none"), ("chapter", ["Chapter04"], "chapter"), ("chapter", ["Chapter05"], "full"), ("full", [], "full")):
            plan = {"base":"a", "mode":mode, "chapters":chapters}
            self.assertEqual(choose(plan,"a","a","push"), expected)
            for retained,before,event in (("b","a","push"),("a","b","push"),("a","a","workflow_dispatch")):
                self.assertEqual(choose(plan,retained,before,event),"full")

    def test_formatting_targets(self):
        import json
        from preview_browser_scope import formatting_targets
        path = "Chapter05/newtons-laws.ipynb"
        plan = {"chapters":["Chapter05"],"notebooks":[{"path":path,"cells":[{"index":0,"verification_id":"ch05-lawnmower"}]}]}
        def read(side,path):
            return json.dumps({"cells":[{"source":["x=1" if side=="base" else "x = 1"]}]})
        self.assertEqual(formatting_targets(plan,read),["example-problem-pushing-a-lawnmower"])
        self.assertEqual(formatting_targets(plan,lambda side,path: json.dumps({"cells":[{"source":["x=1" if side=="base" else "x=2"]}]})),[])
        plan["notebooks"][0]["cells"][0]["verification_id"]="ch05-draw-fbd-helper"
        self.assertEqual(formatting_targets(plan,read),[])

    def test_layout_neutral(self):
        from preview_browser_scope import layout_neutral
        self.assertTrue(layout_neutral("m = Fy/ay\n", "m = Fy / ay\n"))
        for old,new in (("x=1\n","x=2\n"), ("x='a b'\n","x='ab'\n"), ("x=1\n"," x=1\n"), ("x=1\n","x=1\n\n"), ("x=1\n","x"+" "*81+"=1\n"), ("# a b\n","# ab\n")):
            self.assertFalse(layout_neutral(old,new), (old,new))

    def test_complete_inventory(self):
        from preview_browser_scope import ANCHORS
        self.assertEqual(len(ANCHORS),16)
        self.assertEqual(ANCHORS["ch05-pulley"],"example-problem-block-on-the-table")
