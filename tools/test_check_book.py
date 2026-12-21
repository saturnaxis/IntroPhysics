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
