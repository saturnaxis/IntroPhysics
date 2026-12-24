"""Source contracts for the author-rendered vector animation."""
import json
import re
import unittest
from pathlib import Path
from html.parser import HTMLParser
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '_ext'))
from etamu_reading_metadata import classify, parsed_inventory

class VideoParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        if tag == 'video': self.video = dict(attrs)

class VectorAnimationTests(unittest.TestCase):
    def test_single_figure_and_glue(self):
        nb = json.loads((ROOT / 'Chapter02/vectors.ipynb').read_text())
        markdown = '\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'markdown')
        self.assertEqual(len(re.findall(r'^:label: vector-relations-fig$', markdown, re.M)), 1)
        self.assertNotIn('{figure-md} vector-relations-fig', markdown)
        self.assertEqual(markdown.count('{glue:} vector-relations-video'), 1)
        self.assertLess(markdown.index('{tab-item} Vector relationships'), markdown.index('{tab-item} Animated transformations'))
        cell, = [c for c in nb['cells'] if c['cell_type'] == 'code' and 'glue("vector-relations-video"' in ''.join(c['source'])]
        self.assertIn('remove-cell', cell['metadata']['tags'])
        self.assertIn('display=False', ''.join(cell['source']))
        output, = cell['outputs']
        self.assertEqual(output['metadata']['scrapbook']['name'], 'vector-relations-video')
        html = output['data']['application/papermill.record/text/html']
        self.assertIn(html, ''.join(cell['source']))
        parser = VideoParser(); parser.feed(html)
        for key in ('src', 'poster'):
            self.assertTrue((ROOT / 'Chapter02' / parser.video[key]).is_file())
        for key in ('controls', 'playsinline', 'aria-label'): self.assertIn(key, parser.video)
        self.assertNotIn('autoplay', parser.video)
        self.assertEqual(parser.video['preload'], 'metadata')
        self.assertEqual(classify(nb)['counts']['example_count'], 13)
        self.assertEqual(classify(nb)['diagnostics'], [])

    def test_parsed_caption_and_media(self):
        try:
            from docutils import nodes
        except ImportError:
            self.skipTest('approved build dependencies unavailable')
        figure = nodes.figure(); figure += nodes.image(uri='poster.png')
        figure += nodes.raw('', '<video>Optional playback fallback</video>', format='html')
        figure += nodes.caption('', 'Required instructional caption')
        counts = parsed_inventory(figure)
        self.assertEqual(counts['conceptual'], 3)
        self.assertEqual(counts['multimedia'], 0)
