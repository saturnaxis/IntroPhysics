import ast
import unittest
from pathlib import Path
import numpy as np

class Chapter03Manim(unittest.TestCase):
    def test_motion(self):
        source=Path(__file__).parent/'manim/chapter03_manim.py'
        tree=ast.parse(source.read_text())
        names={'position','velocity','acceleration','secant','gazelle','cheetah'}
        scope={}
        exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in names],type_ignores=[]),str(source),'exec'),scope)
        t=np.linspace(0,4,17)
        np.testing.assert_allclose(scope['position'](t),4*t-t*t)
        np.testing.assert_allclose(scope['velocity'](t),4-2*t)
        self.assertEqual(scope['velocity'](2),0)
        self.assertEqual(scope['acceleration'](2),-2)
        for h in [.05,.25,1,-.25]:
            self.assertAlmostEqual(scope['secant'](1,h),(scope['position'](1+h)-scope['position'](1))/h)
        self.assertEqual(scope['gazelle'](5),scope['cheetah'](5))
        self.assertEqual(scope['gazelle'](5),50)
        self.assertEqual(scope['gazelle'](2.5)-scope['cheetah'](2.5),12.5)
