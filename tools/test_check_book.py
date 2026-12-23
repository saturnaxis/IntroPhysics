import unittest
from unittest.mock import patch
import tempfile
from pathlib import Path
import check_book as c

class Checks(unittest.TestCase):
    def test_activity_css_isolation(self):
        c.check_activity_styles()
        scope = c.ACTIVITY_SCOPE
        c.check_activity_stylesheet(f'{scope} body {{font-size:14px}} @media(max-width:600px) {{{scope} sup, {scope} .controls {{line-height:0}}}}', 'fixture')
        for invalid in ['body {font-size:14px}', f'{scope} body, sup {{line-height:0}}', f'@media(max-width:600px) {{{scope} body {{margin:0}} sup {{font-size:.75em}}}}', '@import "other.css";']:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                c.check_activity_stylesheet(invalid, 'fixture')

    def test_book_page_activity_marker_guard(self):
        parser = c.Links(); parser.feed('<html class="other"><body>Book</body></html>')
        c.check_book_activity_scope(parser, 'home.html')
        parser = c.Links(); parser.feed('<html class="etamu-activity-document"><body>Book</body></html>')
        with self.assertRaisesRegex(ValueError, 'marker leaked'):
            c.check_book_activity_scope(parser, 'home.html')

    def test_display_math_spacing(self):
        import re
        css = (c.ROOT / '_static/custom.css').read_text()
        css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
        rules = {tuple(x.strip() for x in selector.split(',')): dict((k.strip(), v.strip()) for k, v in (part.split(':', 1) for part in body.split(';') if ':' in part)) for selector, body in re.findall(r'([^{}]+)\{([^{}]*)\}', css)}
        outer = rules[('.bd-content div.math', '.bd-content mjx-container[display="true"]', '.bd-content .MathJax_Display')]
        self.assertEqual(outer['padding-block'], '0.45em')
        self.assertEqual(outer['overflow-x'], 'auto')
        self.assertEqual(outer['overflow-y'], 'hidden')
        self.assertEqual(outer['max-width'], '100%')
        margin = rules[('.bd-content mjx-container[jax][display="true"]', '.bd-content .MathJax_Display')]
        self.assertEqual(margin, {'margin-block': '0.3em'})
        inner = rules[('.bd-content div.math mjx-container[display="true"]', '.bd-content div.math .MathJax_Display')]
        self.assertEqual(inner, {'max-width': 'none', 'padding-block': '0', 'overflow': 'visible'})

    def test_chapter2_output_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / 'vectors.html'
            (page.parent / 'plot.png').write_bytes(b'fixture')
            output = '<div class="cell_output docutils container"><img src="plot.png"></div>'
            page.write_text(output * 12)
            c.check_chapter2_outputs(page)
            for bad in [output * 11 + '<img src="plot.png">',
                        output * 11 + '<details>' + output + '</details>',
                        output * 11 + output.replace('plot.png', 'missing.png')]:
                page.write_text(bad)
                with self.assertRaisesRegex(ValueError, 'found 11'):
                    c.check_chapter2_outputs(page)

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
                dest = page.parent / url; dest.parent.mkdir(parents=True, exist_ok=True)
                for asset in (c.ROOT / '_static/interactives').iterdir():
                    if asset.is_file():
                        (dest.parent / asset.name).write_bytes(asset.read_bytes())
                html += f'<iframe class="etamu-interactive" src="{url}"></iframe><a class="etamu-activity-link" href="{url}" target="_blank" rel="noopener noreferrer">Open</a>'
            parser = c.Links(); parser.feed(html); c.check_chapter1_media(parser, page)
            script = root / '_static/interactives/significant-figures.js'
            original = script.read_bytes()
            script.unlink()
            with self.assertRaisesRegex(ValueError, 'Missing published activity asset.*significant-figures.js'):
                c.check_chapter1_media(parser, page)
            script.write_bytes(b'// stale JavaScript')
            with self.assertRaisesRegex(ValueError, 'Published activity asset differs from source.*significant-figures.js'):
                c.check_chapter1_media(parser, page)
            script.write_bytes(original)
            style = root / '_static/interactives/layout.css'
            original = style.read_bytes()
            style.unlink()
            with self.assertRaisesRegex(ValueError, 'Missing published activity asset.*layout.css'):
                c.check_chapter1_media(parser, page)
            style.write_bytes(original)
            parser = c.Links(); parser.feed(html.replace('target="_blank"', 'download'))
            with self.assertRaises(ValueError): c.check_chapter1_media(parser, page)
            (page.parent / 'accuracy_precision.svg').unlink()
            parser = c.Links(); parser.feed(html)
            with self.assertRaises(ValueError): c.check_chapter1_media(parser, page)
            with self.assertRaisesRegex(ValueError, 'missing published asset'): c.check_chapter1_media(parser, page)
            parser = c.Links(); parser.feed(html.replace('<img src="accuracy_precision.svg">', ''))
            with self.assertRaisesRegex(ValueError, 'missing rendered reference'): c.check_chapter1_media(parser, page)

    def test_homework_rendered_navigation_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            preamble = root / 'Preamble'; preamble.mkdir()
            chapter_dir = root / 'Chapter01'; chapter_dir.mkdir()
            chapter = chapter_dir / 'units-and-measurement.html'
            guide = preamble / 'preparing-homework.html'
            primer = preamble / 'computational-writing-primer.html'
            faq = preamble / 'course-faq.html'
            chapter.write_text('<section id="sec-solving-problems-physics"><a href="../Preamble/preparing-homework.html#preparing-homework">Guide</a></section>')
            labels = ['primer-colab', 'primer-python', 'primer-markdown', 'primer-math']
            primer_text = ''.join(f'<section id="{label}"></section>' for label in labels)
            primer.write_text(primer_text)
            faq.write_text('<h1>Course FAQ</h1>')
            guide.write_text('<h1 id="preparing-homework">Guide</h1><a href="../Chapter01/units-and-measurement.html#sec-solving-problems-physics">Chapter</a><a href="course-faq.html">FAQ</a>' + ''.join(f'<a href="computational-writing-primer.html#{label}">Primer</a>' for label in labels))
            c.check_homework_navigation(root)
            primer.write_text(primer_text.replace('id="primer-math"', 'id="other"'))
            with self.assertRaisesRegex(ValueError, 'Missing rendered homework navigation.*primer-math'):
                c.check_homework_navigation(root)
