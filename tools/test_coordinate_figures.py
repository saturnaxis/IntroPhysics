import unittest
from pathlib import Path
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
class CoordinateTests(unittest.TestCase):
    def test_geometry(self):
        p=np.array([4.,3.]); r=p/5; t=np.array([-3.,4.])/5
        self.assertAlmostEqual(np.linalg.norm(p),5)
        self.assertAlmostEqual(np.dot(r,t),0)
        self.assertAlmostEqual(np.linalg.det([r,t]),1)
        np.testing.assert_array_equal(np.diag([4,3,2]).sum(axis=0),[4,3,2])
    def test_assets(self):
        for kind in ('cartesian','polar'):
            for i in range(1,4):
                with Image.open(ROOT/f'Chapter02/figures/{kind}-stage-{i}.png') as im: im.verify()
            with Image.open(ROOT/f'Chapter02/figures/{kind}-construction.gif') as im: self.assertGreaterEqual(im.n_frames,35)

    def test_progressive_geometry(self):
        from generate_coordinate_figures import progress
        self.assertEqual(progress(0),(0,0,0))
        self.assertEqual(progress(17),(.5,0,0))
        self.assertEqual(progress(39),(1,.5,0))
        self.assertEqual(progress(89),(1,1,1))

    def test_linked_attribution(self):
        import json
        nb=json.loads((ROOT/'Chapter02/vectors.ipynb').read_text())
        for cell in nb['cells']:
            if cell['cell_type']=='markdown':
                for line in cell['source']:
                    if 'Credit:' in line and 'OpenStax' in line:
                        self.assertIn('https://openstax.org/books/university-physics-volume-1/pages/',line)
