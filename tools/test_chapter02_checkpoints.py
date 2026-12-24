import json
import re
import unittest
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '_ext'))
from etamu_reading_metadata import classify

class Chapter02CheckpointTests(unittest.TestCase):
    def test_checkpoint_contract(self):
        nb = json.loads((ROOT / 'Chapter02/vectors.ipynb').read_text())
        text = '\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'markdown')
        self.assertNotIn(':class: tip margin', text)
        blocks = re.findall(r'````\{admonition\} Checkpoint\n:class: tip etamu-checkpoint\n(.*?)\n````', text, re.S)
        self.assertEqual(len(blocks), 11)
        for block in blocks:
            question, answer = block.split('```{dropdown} Check your reasoning\n:class-container: etamu-checkpoint-answer\n')
            self.assertTrue(question.strip())
            self.assertTrue(answer.removesuffix('```').strip())
        counts = classify(nb)['counts']
        self.assertEqual(counts['example_count'], 13)
        self.assertEqual(counts['examples'], 5119)
        self.assertEqual(counts['checkpoints'], 298)

    def test_campsite_tabs(self):
        nb = json.loads((ROOT / 'Chapter02/vectors.ipynb').read_text())
        text = '\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'markdown')
        self.assertEqual(text.count(':label: displacement-example-fig'), 1)
        for name in ('ac', 'cd', 'db'):
            self.assertEqual(text.count(f'{{image}} figures/displacement-{name}.png'), 1)
            self.assertRegex(text, rf'\{{image\}} figures/displacement-{name}\.png\n:alt: [^\n]+\n:width: 80%\n:align: center')
            self.assertTrue((ROOT / f'Chapter02/figures/displacement-{name}.png').is_file())
