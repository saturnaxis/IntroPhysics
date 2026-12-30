import ast
import unittest
from pathlib import Path
import numpy as np

class Chapter04Manim(unittest.TestCase):
    def test_geometry(self):
        root=Path(__file__).parent
        tree=ast.parse((root/'manim/chapter04_manim.py').read_text())
        nodes=[n for n in tree.body if isinstance(n,ast.Assign) or isinstance(n,ast.FunctionDef)]
        scope={'np':np}
        exec(compile(ast.Module(body=nodes,type_ignores=[]),'scene','exec'),scope)
        r,v,a,p=[scope[k] for k in ('position','velocity','average_velocity','project')]
        errors=[]
        for h in np.linspace(1,.02,101):
            np.testing.assert_allclose((r(h)-r(0))/h,a(h),atol=1e-12)
            np.testing.assert_allclose(p(r(h)-r(0)),p(r(h))-p(r(0)))
            errors.append(np.linalg.norm(a(h)-v(0)))
        self.assertTrue(np.all(np.diff(errors)<0))
        self.assertAlmostEqual(errors[-1],.032)
        static=ast.parse((root/'generate_chapter04_path.py').read_text())
        original=next(n for n in ast.walk(static) if isinstance(n,ast.FunctionDef) and n.name=='r')
        exec(compile(ast.Module(body=[original],type_ignores=[]),'static','exec'),scope)
        for t in np.linspace(-.12,1.2,101):
            np.testing.assert_allclose(r(t),scope['r'](t))
