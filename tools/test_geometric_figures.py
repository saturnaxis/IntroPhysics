import unittest
import numpy as np
from PIL import Image
from generate_geometric_figures import V, CHAIN, OUT, NAMES

class GeometricFigures(unittest.TestCase):
    def test_chain(self):
        self.assertEqual(NAMES, ['D','A','C','B'])
        np.testing.assert_allclose(np.diff(CHAIN, axis=0), V)
        np.testing.assert_allclose(CHAIN[-1], V.sum(axis=0))
    def test_assets(self):
        for name in ['geometric-construction.png','geometric-problem.png','geometric-construction.gif']:
            with Image.open(OUT/name) as im:
                self.assertGreater(im.width, 500)
                if name.endswith('.gif'): self.assertGreater(im.n_frames, 20)
