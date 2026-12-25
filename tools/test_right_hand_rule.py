"""Source and schematic geometry regression tests, not anatomical recognition."""
import json
import unittest
from pathlib import Path
import numpy as np
from PIL import Image
from generate_right_hand_rule import A, B, C, SOURCE, OUT, ORIGIN, LANDMARKS, project

ROOT = Path(__file__).resolve().parents[1]

class RightHandRuleTests(unittest.TestCase):
    def test_right_handed_directions(self):
        np.testing.assert_allclose(np.cross(A, B), C)
        np.testing.assert_allclose(np.cross(B, A), -C)
        np.testing.assert_allclose(np.stack([A, B, C]) @ np.stack([A, B, C]).T, np.eye(3), atol=1e-12)
        self.assertGreater(np.linalg.det(np.stack([A, B, C])), 0)
        self.assertGreater(B[2], 0)
        self.assertLess(A[0], 0)
        self.assertGreater(C[0], 0)

    def test_common_origin_and_projected_geometry(self):
        np.testing.assert_allclose(project(np.zeros(3)), ORIGIN)
        for vector, landmark in zip((A, B, C), LANDMARKS):
            ray = project(vector)-ORIGIN
            target = landmark-ORIGIN
            np.testing.assert_allclose(ray/np.linalg.norm(ray), target/np.linalg.norm(target), atol=1e-12)
        for vector in (A, B):
            self.assertAlmostEqual(float(vector @ C), 0.)

    def test_native_figure_and_assets(self):
        nb = json.loads((ROOT / 'Chapter02/vectors.ipynb').read_text())
        text = '\n'.join(''.join(cell['source']) for cell in nb['cells'] if cell['cell_type'] == 'markdown')
        self.assertEqual(text.count('```{figure-md} right-hand-rule\n'), 1)
        self.assertIn('](figures/right-hand-rule.png)', text)
        self.assertNotIn('Right-hand_rule_for_cross_product.png', text)
        for path in (SOURCE, OUT):
            with Image.open(path) as im:
                im.verify()

if __name__ == '__main__':
    unittest.main()
