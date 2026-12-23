import unittest
import numpy as np
import matplotlib.pyplot as plt
from campsite_geometry import A, B, C, D, BACKGROUND, pixel_to_km, PIXEL_A, PIXEL_B
from generate_campsite_figures import base, arrow

class CampsiteTests(unittest.TestCase):
    def test_geometry(self):
        np.testing.assert_allclose(pixel_to_km([PIXEL_A, PIXEL_B]), [A,B], atol=1e-12)
        np.testing.assert_allclose([np.linalg.norm(C-A), np.linalg.norm(D-C), np.linalg.norm(B-D)], [4.5,1.2,2.7])
        np.testing.assert_allclose(C-A+D-C+B-D, B-A)
        self.assertLess(np.dot(D-C,B-A),0)
    def test_rendered_scale_and_endpoints(self):
        fig, ax = plt.subplots()
        base(ax, plt.imread(BACKGROUND))
        annotations = [arrow(ax,s,e) for s,e in [(A,B),(A,C),(C,D),(D,B)]]
        fig.canvas.draw()
        origin, x, y = ax.transData.transform([[0,0],[1,0],[0,1]])
        self.assertAlmostEqual(np.linalg.norm(x-origin),np.linalg.norm(y-origin))
        for ann, (s,e) in zip(annotations,[(A,B),(A,C),(C,D),(D,B)]):
            np.testing.assert_allclose(ann.xy,e)
            np.testing.assert_allclose(ann.xyann,s)
        plt.close(fig)
