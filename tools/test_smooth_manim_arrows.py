import unittest
import numpy as np
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "manim"))
from smooth_arrows import arrow_geometry

class SmoothArrowTests(unittest.TestCase):
    def test_exact_endpoints_and_continuity(self):
        for end in ([4,0,0],[0,3,0],[0,0,2],[4,3,2],[-2,1,-3],[.1,0,0]):
            start=np.array([1.,2.,3.]); end=start+end
            previous=0
            for p in np.linspace(0,1,101):
                tip,base,h,r=arrow_geometry(start,end,p)
                np.testing.assert_allclose(tip,start+p*(end-start),atol=1e-12)
                self.assertGreaterEqual(h+1e-12,previous)
                self.assertAlmostEqual(np.linalg.norm(tip-base),h)
                self.assertGreaterEqual(r,0)
                previous=h
            np.testing.assert_allclose(tip,end)
    def test_invalid(self):
        with self.assertRaises(ValueError): arrow_geometry([0,0,0],[0,0,0],1)
