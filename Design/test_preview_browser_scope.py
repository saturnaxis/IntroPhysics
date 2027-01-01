import unittest
from preview_browser_scope import choose

class SelectionTests(unittest.TestCase):
    def test_selection(self):
        for mode, chapters, expected in (("none", [], "none"), ("chapter", ["Chapter04"], "chapter"), ("chapter", ["Chapter05"], "full"), ("full", [], "full")):
            plan = {"base":"a", "mode":mode, "chapters":chapters}
            self.assertEqual(choose(plan,"a","a","push"), expected)
            for retained,before,event in (("b","a","push"),("a","b","push"),("a","a","workflow_dispatch")):
                self.assertEqual(choose(plan,retained,before,event),"full")
