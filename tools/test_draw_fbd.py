"""Headless geometry and scientific regression tests."""
import unittest
import sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.text import Annotation
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'Chapter05'))
from draw_fbd import draw_fbd


class TestDrawFbd(unittest.TestCase):
    def setUp(self):
        self.fig = plt.figure(figsize=(10, 5), dpi=120)
        self.ax = self.fig.add_subplot(111)

    def tearDown(self):
        plt.close(self.fig)

    def arrows(self):
        return [t for t in self.ax.texts if isinstance(t, Annotation) and t.arrow_patch is not None]

    def test_geometry(self):
        draw_fbd(self.ax, [[3, 4], [-6, 0]], ['A', 'B'], scale=2)
        arrows = self.arrows()
        np.testing.assert_allclose([a.xy for a in arrows], [[6, 8], [-12, 0]])
        np.testing.assert_allclose([a.xyann for a in arrows], [[0, 0], [0, 0]])
        self.assertEqual(self.ax.get_aspect(), 1)

    def test_zero_and_empty(self):
        draw_fbd(self.ax, [[0, 0]], ['zero'])
        self.assertEqual(len(self.arrows()), 0)
        draw_fbd(self.ax, [], [])
        self.assertEqual(len(self.arrows()), 0)

    def test_offsets_and_colors(self):
        draw_fbd(self.ax, [[2, 0], [2, 0]], ['A', 'B'], colors=['red', 'blue'], offsets=[[0, 1], [0, -1]], label_offsets=[(8, 6), (8, -6)])
        np.testing.assert_allclose([a.xy for a in self.arrows()], [[2, 1], [2, -1]])
        np.testing.assert_allclose([a.xyann for a in self.arrows()], [[0, 1], [0, -1]])

    def test_shared_limits(self):
        bounds = ((-20, 20), (-20, 20))
        draw_fbd(self.ax, [[2, 0]], ['A'], limits=bounds, show_axes=True)
        self.assertEqual(self.ax.get_xlim(), bounds[0])
        self.assertEqual(self.ax.get_ylim(), bounds[1])
        self.assertTrue(self.ax.spines['left'].get_visible())

    def test_invalid(self):
        cases = [([[1]], ['A'], {}), ([[np.nan, 0]], ['A'], {}), ([[1, 0]], [], {}), ([[1, 0]], ['A'], {'scale': 0}), ([[1, 0]], ['A'], {'colors': ['invalid']}), ([[1, 0]], ['A'], {'offsets': []}), ([[1, 0]], ['A'], {'label_offsets': [[1]]}), ([[1, 0]], ['A'], {'limits': ((1, 0), (-1, 1))})]
        for forces, labels, kwargs in cases:
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    draw_fbd(self.ax, forces, labels, **kwargs)
        self.assertEqual(len(self.ax.lines), 0)

    def test_no_mutation(self):
        forces = np.array([[3., 4.]])
        original = forces.copy()
        settings = dict(rcParams)
        self.assertIs(draw_fbd(self.ax, forces, ['A']), self.ax)
        np.testing.assert_array_equal(forces, original)
        self.assertEqual(dict(rcParams), settings)

    def test_rendered_labels(self):
        draw_fbd(self.ax, [[0, 10], [0, -10], [6, 0], [-3, 0]], ['N', 'w', 'F', 'f'])
        self.fig.canvas.draw()
        renderer = self.fig.canvas.get_renderer()
        labels = [t for t in self.ax.texts if t.get_text()]
        for label in labels:
            bbox = label.get_window_extent(renderer)
            self.assertTrue(self.fig.bbox.contains(bbox.x0, bbox.y0))
            self.assertTrue(self.fig.bbox.contains(bbox.x1, bbox.y1))
        for i, label in enumerate(labels):
            for other in labels[i+1:]:
                self.assertFalse(label.get_window_extent(renderer).overlaps(other.get_window_extent(renderer)))

    def test_scientific_vectors(self):
        theta = np.deg2rad(30)
        w = 5 * 9.81
        forces = np.array([[w*np.sin(theta), -w*np.cos(theta)], [0, w*np.cos(theta)]])
        draw_fbd(self.ax, forces, ['w', 'N'])
        np.testing.assert_allclose(np.sum(forces, axis=0), [w/2, 0], atol=1e-12)
        np.testing.assert_allclose([a.xy for a in self.arrows()], forces)

    def test_equilibrium_and_third_law(self):
        forces = np.array([[0, 49.05], [0, -49.05], [12, 0], [-12, 0]])
        draw_fbd(self.ax, forces, ['N', 'w', 'F', 'f'])
        np.testing.assert_allclose(np.sum(forces, axis=0), [0, 0])
        np.testing.assert_allclose([a.xy for a in self.arrows()], forces)
        other = self.fig.add_subplot(122)
        draw_fbd(other, [[-12, 0]], ['reaction'])
        reaction = next(t for t in other.texts if isinstance(t, Annotation) and t.arrow_patch is not None)
        np.testing.assert_allclose(np.array(reaction.xy) + forces[2], [0, 0])


    def test_student_notebook(self):
        import json
        import nbformat
        from unittest.mock import patch
        from contextlib import redirect_stdout
        from io import StringIO
        root = Path(__file__).resolve().parents[1]
        notebook = nbformat.read(root / 'docs/draw_fbd_starter.ipynb', as_version=4)
        nbformat.validate(notebook)
        helper = (root / 'Chapter05/draw_fbd.py').read_text()
        self.assertEqual(next(c.source for c in notebook.cells if c.id == 'helper'), helper)
        namespace = {}
        original_font = rcParams['font.size']
        output = StringIO()
        try:
            with patch.object(plt, 'show'), redirect_stdout(output):
                for cell in notebook.cells:
                    if cell.cell_type == 'code':
                        exec(compile(cell.source, cell.id, 'exec'), namespace)
            self.assertEqual(rcParams['font.size'], 20)
            np.testing.assert_allclose(namespace['F_net'], [20, 0])
            np.testing.assert_allclose(namespace['a'], [4, 0])
            self.assertIn('Acceleration (m/s^2):', output.getvalue())
            fig = namespace['fig']
            ax = namespace['ax']
            fig.canvas.draw()
            renderer = fig.canvas.get_renderer()
            labels = [t for t in ax.texts if t.get_text()]
            self.assertEqual(len(labels), 4)
            for i, label in enumerate(labels):
                self.assertEqual(label.get_fontsize(), 20)
                bbox = label.get_window_extent(renderer)
                self.assertTrue(fig.bbox.contains(bbox.x0, bbox.y0))
                self.assertTrue(fig.bbox.contains(bbox.x1, bbox.y1))
                for other in labels[i+1:]:
                    self.assertFalse(bbox.overlaps(other.get_window_extent(renderer)))
            arrows = [t for t in ax.texts if isinstance(t, Annotation) and t.arrow_patch is not None]
            np.testing.assert_allclose([t.xy for t in arrows], namespace['forces'])
        finally:
            rcParams.update({'font.size': original_font})
            if 'fig' in namespace:
                plt.close(namespace['fig'])


if __name__ == '__main__':
    unittest.main()
