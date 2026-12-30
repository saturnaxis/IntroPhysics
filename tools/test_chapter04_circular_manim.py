import ast
import unittest
from pathlib import Path
import numpy as np

class CircularMotion(unittest.TestCase):
    def test_geometry(self):
        tree = ast.parse((Path(__file__).parent/'manim/chapter04_circular_manim.py').read_text())
        scope = {'np': np}
        exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,(ast.Assign,ast.FunctionDef))],type_ignores=[]),'geometry','exec'),scope)
        state, R, w = (scope[k] for k in ('state','R','OMEGA'))
        for t in np.linspace(0,8,361):
            r,v,a = state(t)
            np.testing.assert_allclose([np.linalg.norm(r),np.linalg.norm(v),np.linalg.norm(a)],[R,R*w,R*w*w])
            self.assertAlmostEqual(r@v,0)
            self.assertAlmostEqual(v@a,0)
            np.testing.assert_allclose(a,-w*w*r)
            np.testing.assert_allclose((state(t+1e-4)[0]-state(t-1e-4)[0])/2e-4,v,atol=1e-8)
            np.testing.assert_allclose((state(t+1e-4)[1]-state(t-1e-4)[1])/2e-4,a,atol=1e-8)
            for point in (scope['CENTER']+r,scope['CENTER']+r+.85*v,scope['CENTER']+r+.85*a):
                self.assertLess(abs(point[0]),7.1)
                self.assertLess(abs(point[1]),4)
        np.testing.assert_allclose(state(0),state(8))
