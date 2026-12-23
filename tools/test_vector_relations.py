import unittest
import numpy as np
import matplotlib.pyplot as plt
from generate_vector_relations import A, RELATIONS, build_figure

class VectorRelationsTests(unittest.TestCase):
    def test_relationships(self):
        vectors = {name: b for name, b, _ in RELATIONS}
        for name, factor in [('Equal', 1), ('Parallel', 1.5), ('Antiparallel', -1.5), ('Negative', -1), ('Scalar multiple', .5)]:
            np.testing.assert_allclose(vectors[name], factor*A)
        self.assertAlmostEqual(float(A @ vectors['Orthogonal']), 0)
        self.assertNotAlmostEqual(np.linalg.norm(vectors['Antiparallel']), np.linalg.norm(A))

    def test_rendered_geometry(self):
        fig = build_figure()
        try:
            fig.canvas.draw()
            scales = []
            for ax, (_, b, _) in zip(fig.axes, RELATIONS):
                origin, x, y = ax.transData.transform([[0,0],[1,0],[0,1]])
                scale = np.linalg.norm(x-origin)
                self.assertAlmostEqual(scale, np.linalg.norm(y-origin))
                scales.append(scale)
                arrows = [t for t in ax.texts if getattr(t, 'arrow_patch', None) is not None]
                self.assertEqual(len(arrows), 2)
                for arrow, vector in zip(arrows, [A,b]):
                    np.testing.assert_allclose(np.array(arrow.xy)-np.array(arrow.xyann), vector)
                    self.assertEqual(arrow.arrow_patch.shrinkA, 0)
                    self.assertEqual(arrow.arrow_patch.shrinkB, 0)
            np.testing.assert_allclose(scales, scales[0])
        finally:
            plt.close(fig)
