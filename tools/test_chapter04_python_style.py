"""Student-facing Chapter 4 plotting style regression."""
import ast
import json
from pathlib import Path
import unittest

class Chapter04Style(unittest.TestCase):
    def test_plotting_style(self):
        book = json.loads((Path(__file__).resolve().parents[1] / 'Chapter04/motion-in-2D-3D.ipynb').read_text())
        for i, cell in enumerate(book['cells']):
            if cell['cell_type'] != 'code':
                continue
            source = ''.join(cell['source'])
            if 'matplotlib.pyplot' not in source:
                continue
            with self.subTest(cell=i):
                tree = ast.parse(source)
                for node in ast.walk(tree):
                    self.assertNotIsInstance(node, (ast.With, ast.AsyncWith))
                    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                        self.assertNotIn(node.func.attr, ('subplots', 'rc_context'))
                self.assertIn('plt.figure(', source)
                self.assertIn('.add_subplot(', source)
                if i in (17, 22):
                    self.assertIn("rcParams.update({'font.size': 20})", source)
                    self.assertIn("rcParams.update({'font.size': previous_fontsize})", source)
