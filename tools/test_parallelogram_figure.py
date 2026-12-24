"""Regression contracts for the original author-generated parallelogram figure."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ParallelogramFigureTests(unittest.TestCase):
    def test_native_figure_and_hidden_glue(self):
        nb = json.loads((ROOT / 'Chapter02/vectors.ipynb').read_text())
        markdown = '\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'markdown')
        self.assertEqual(markdown.count('{glue:figure} parallelogram-construction'), 1)
        self.assertEqual(markdown.count(':name: parallelogram-example'), 1)
        self.assertNotIn('{figure-md} parallelogram-example', markdown)
        self.assertIn('Figure Credit: Billy Quarles, IntroPhysics.', markdown)
        cell, = [c for c in nb['cells'] if c['cell_type'] == 'code' and 'glue("parallelogram-construction"' in ''.join(c['source'])]
        self.assertIn('remove-cell', cell['metadata']['tags'])
        source = ''.join(cell['source'])
        self.assertIn('glue("parallelogram-construction", fig, display=False)', source)
        self.assertTrue(source.rstrip().endswith('plt.close(fig)'))
        self.assertNotIn('plt.show()', source)
        output, = cell['outputs']
        self.assertEqual(output['metadata']['scrapbook']['name'], 'parallelogram-construction')
        self.assertIn('application/papermill.record/image/png', output['data'])
        self.assertNotIn('image/png', output['data'])
