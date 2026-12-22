import unittest
from unittest.mock import patch
import tempfile
from pathlib import Path
import check_book as c

class Checks(unittest.TestCase):
    def test_active_inventory(self):
        findings, chapters = c.inventory()
        self.assertEqual(len(chapters), 14)
        self.assertFalse(any('-old' in p for p in chapters))
    def test_preamble_homework_navigation(self):
        import nbformat
        import yaml
        toc = yaml.safe_load((c.ROOT / '_toc.yml').read_text())
        preamble = [part for part in toc['parts'] if part['caption'] == 'Preamble'][0]
        self.assertFalse(preamble.get('numbered', False))
        self.assertIn('Preamble/preparing-homework.ipynb', [page['file'] for page in preamble['chapters']])

        def markdown(path):
            return '\n'.join(cell.source for cell in nbformat.read(c.ROOT / path, as_version=4).cells if cell.cell_type == 'markdown')

        guide = markdown('Preamble/preparing-homework.ipynb')
        chapter = markdown('Chapter01/units-and-measurement.ipynb')
        primer = (c.ROOT / 'Preamble/computational-writing-primer.md').read_text()
        for label, target, referring in [
            ('preparing-homework', guide, chapter),
            ('sec-solving-problems-physics', chapter, guide),
            *((label, primer, guide) for label in ('primer-colab', 'primer-python', 'primer-markdown', 'primer-math')),
        ]:
            with self.subTest(label=label):
                self.assertEqual(target.count(f'({label})='), 1)
                self.assertIn(f'<{label}>', referring)
        self.assertIn('D2L', guide)
        self.assertNotIn('drive.google.com', guide)

    def test_missing_source(self):
        with self.assertRaises(ValueError):
            c.source_path('nonexistent-test-page')
    def test_rendered_missing_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); html = root / '_build/html'; html.mkdir(parents=True)
            (html / 'home.html').write_text('<img src="missing.png"><a href="https://example.org">external</a>')
            with patch.object(c, 'ROOT', root), patch.object(c, 'pages', return_value=['home']):
                self.assertEqual(c.rendered(), {'home.html | missing.png': 1})
    def test_missing_rendered_page(self):
        with patch.object(c, 'pages', return_value=['nonexistent-test-page']):
            with self.assertRaises(ValueError): c.rendered()

    def test_narration_guard(self):
        for text in ['<audio src="../_static/audio/Chapter01_example.mp3">', '<div class="audio-card">', 'This audio is AI-generated.']:
            with self.assertRaises(ValueError): c.check_narration(text, 'test')
        c.check_narration('<audio src="sound-wave.mp3"></audio><iframe src="video.html"></iframe>', 'test')

    def test_chapter1_media_gate(self):
        import re
        import nbformat
        source = c.ROOT / 'Chapter01/units-and-measurement.ipynb'
        text = '\n'.join(x.source for x in nbformat.read(source, as_version=4).cells if x.cell_type == 'markdown')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); page = root / 'Chapter01/page.html'; page.parent.mkdir()
            html = ''
            for name in re.findall(r'\{etamu-figure-image\} /Chapter01/([\w]+\.svg)', text):
                (page.parent / name).write_bytes((source.parent / name).read_bytes()); html += f'<img src="{name}">'
            for url in re.findall(r'<iframe class="etamu-interactive" src="([^"]+)"', text):
                dest = page.parent / url; dest.parent.mkdir(parents=True, exist_ok=True); dest.touch()
                html += f'<iframe class="etamu-interactive" src="{url}"></iframe><a class="etamu-activity-link" href="{url}" target="_blank" rel="noopener noreferrer">Open</a>'
            parser = c.Links(); parser.feed(html); c.check_chapter1_media(parser, page)
            parser = c.Links(); parser.feed(html.replace('target="_blank"', 'download'))
            with self.assertRaises(ValueError): c.check_chapter1_media(parser, page)
            (page.parent / 'accuracy_precision.svg').unlink()
            parser = c.Links(); parser.feed(html)
            with self.assertRaises(ValueError): c.check_chapter1_media(parser, page)
            with self.assertRaisesRegex(ValueError, 'missing published asset'): c.check_chapter1_media(parser, page)
            parser = c.Links(); parser.feed(html.replace('<img src="accuracy_precision.svg">', ''))
            with self.assertRaisesRegex(ValueError, 'missing rendered reference'): c.check_chapter1_media(parser, page)
