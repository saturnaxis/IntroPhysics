import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
import yaml
from check_reading_validation import validate, KEYS, EXAMPLE_BASELINE, parsed_entry, render_metadata


class ValidationTests(unittest.TestCase):
    def test_scope_and_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            chapters = [f'Chapter{i:02}/chapter.ipynb' for i in range(1, 15)]
            paths = chapters + ['Preamble/intro', 'home']
            (root / '_toc.yml').write_text(yaml.safe_dump({'root': 'home', 'parts': [{'chapters': [{'file': p} for p in paths[:-1]]}]}))
            for p in paths:
                page = root / '_build/html' / Path(p).with_suffix('.html')
                page.parent.mkdir(parents=True, exist_ok=True)
                page.write_text('<p>100 words | 5 min read</p>' if p in chapters else '<p>Intro</p>')
            report = {'publication_enabled': True, 'chapters': {p: {'comparison': {k: {'source': 1, 'parsed': 2, 'delta': 1} for k in KEYS}, 'parsed_evidence': [{'category': k, 'reason': 'prose', 'words': 2} for k in KEYS - {'example_count'}]} for p in chapters}}
            for p, count in zip(chapters, EXAMPLE_BASELINE):
                report['chapters'][p]['comparison']['example_count'] = {'source': count, 'parsed': count, 'delta': 0}
            for p in chapters:
                e = report['chapters'][p]
                entry = parsed_entry(p, {k: v['parsed'] for k,v in e['comparison'].items()}, {})
                e['estimate'] = entry['estimate']
                (root / '_build/html' / Path(p).with_suffix('.html')).write_text(render_metadata(entry))
            target = root / '_build/reading-parsed-audit.json' 
            def save(): target.write_text(json.dumps(report))
            save()
            with contextlib.redirect_stdout(io.StringIO()): validate(root)
            report['chapters'][chapters[4]]['comparison']['example_count']['parsed'] -= 1
            report['chapters'][chapters[4]]['comparison']['example_count']['delta'] = -1
            save()
            with self.assertRaisesRegex(ValueError, 'Worked-example baseline mismatch'): validate(root)
            report['chapters'][chapters[4]]['comparison']['example_count'] = {'source': 16, 'parsed': 16, 'delta': 0}
            report['chapters']['Preamble/intro'] = {}; save()
            with self.assertRaises(ValueError): validate(root)
            del report['chapters']['Preamble/intro']
            report['publication_enabled'] = False; save()
            with self.assertRaises(ValueError): validate(root)
            report['publication_enabled'] = True; save()
            page = root / '_build/html' / Path(chapters[0]).with_suffix('.html')
            original = page.read_text()
            for bad in (original*2, original+'<p>100 words | 5 min read</p>', original.replace('~5 min', '~99 min')):
                page.write_text(bad)
                with self.assertRaises(ValueError): validate(root)
            page.write_text(original)
            (root / '_build/html/Preamble/intro.html').write_text('<section class="etamu-reading-metadata"></section>')
            with self.assertRaises(ValueError): validate(root)

    def test_main_publication_gate(self):
        workflow = yaml.safe_load((Path(__file__).resolve().parents[1] / '.github/workflows/pages.yml').read_text())
        gate = workflow['jobs']['deploy']['if']
        self.assertTrue("github.ref_name == 'main'" in gate or "github.ref == 'refs/heads/main'" in gate)
        if "workflow_run" in gate:
            self.assertIn("needs.build.result == 'success'", gate)
            self.assertIn("github.event.workflow_run.conclusion == 'success'", gate)
            self.assertIn("github.event.workflow_run.head_repository.full_name == github.repository", gate)
        self.assertEqual(workflow['jobs']['deploy']['needs'], 'build')
        steps = workflow['jobs']['build']['steps']
        self.assertTrue(any('python tools/check_reading_validation.py' in step.get('run', '') for step in steps))

    def test_workflow_branch_and_required_artifact(self):
        workflow = yaml.safe_load((Path(__file__).resolve().parents[1] / '.github/workflows/reading-validation.yml').read_text())
        triggers = workflow[True]  # PyYAML YAML 1.1 interprets unquoted on as true
        self.assertEqual(triggers['push']['branches'], ['reading-metadata-validation'])
        self.assertIn('workflow_dispatch', triggers)
        job = workflow['jobs']['validate']
        self.assertIn("github.ref_name == 'reading-metadata-validation'", job['if'])
        self.assertEqual(workflow['permissions'], {'contents': 'read'})
        steps = job['steps']
        self.assertTrue(any('test -s _build/reading-parsed-audit.json' in step.get('run', '') for step in steps))
        required = [step for step in steps if step.get('with', {}).get('if-no-files-found') == 'error']
        self.assertEqual(len(required), 1)
        self.assertEqual(required[0]['with']['path'], '_build/reading-parsed-audit.json')
        self.assertEqual(required[0]['if'], 'always()')
        self.assertFalse(any('deploy-pages' in step.get('uses', '') for step in steps))
