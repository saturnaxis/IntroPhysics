"""Run with the book's Matplotlib environment; compare pixels in the same renderer."""
import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]

class FigureContext(unittest.TestCase):
    def test_restorations(self):
        cells = json.loads((ROOT / 'Chapter02/vectors.ipynb').read_text())['cells']
        for index in (55, 68):
            with self.subTest(cell=index):
                src = cells[index]['source']
                original = src[:3] + [line[4:] if line.strip() else line for line in src[5:]]
                def render(source, font):
                    stream = io.BytesIO()
                    with matplotlib.rc_context({'font.size': font}), redirect_stdout(io.StringIO()) as printed:
                        plt.close('all')
                        with patch.object(plt, 'show', lambda: plt.gcf().savefig(stream, format='png', dpi=100, bbox_inches='tight')):
                            exec(''.join(source), {})
                        self.assertEqual(matplotlib.rcParams['font.size'], font)
                    stream.seek(0)
                    pixels = np.array(Image.open(stream).convert('RGBA'))
                    plt.close('all')
                    return pixels, printed.getvalue()
                ref, numbers = render(original, 10)
                for inherited in (10, 16, 20):
                    result, printed = render(src, inherited)
                    self.assertTrue(np.array_equal(result, ref))
                    self.assertEqual(printed, numbers)
                leaked, _ = render(original, 20)
                self.assertFalse(np.array_equal(leaked, ref))

if __name__ == '__main__':
    unittest.main()
