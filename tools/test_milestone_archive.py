import os
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from milestone_archive import archive


class ArchiveTest(unittest.TestCase):
    def test_historical_commit(self):
        old = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                os.chdir(tmp)
                def git(*args):
                    return subprocess.check_output(['git', *args])
                git('init', '-q')
                git('config', 'user.email', 'test@example.invalid')
                git('config', 'user.name', 'Test')
                for name in ['VERSION', 'Chapter01/a.ipynb', 'docs/a', '_build/a', 'narration/a', 'tts_scripts/a', 'a.mp3', 'Chapter01/a.wav', 'Chapter01/a.svg']:
                    p = Path(name); p.parent.mkdir(parents=True, exist_ok=True); p.write_text('1.1.00' if name == 'VERSION' else name)
                git('add', '.'); git('commit', '-qm', 'milestone')
                sha = git('rev-parse', 'HEAD').decode().strip()
                Path('VERSION').write_text('1.1.01'); git('commit', '-qam', 'minor')
                archive(sha, '1.1.00', 'source.zip')
                with zipfile.ZipFile('source.zip') as z:
                    self.assertEqual(set(z.namelist()), {'VERSION', 'Chapter01/a.ipynb', 'Chapter01/a.svg'})
                with self.assertRaises(ValueError):
                    archive('HEAD', '1.1.00', 'wrong.zip')
            finally:
                os.chdir(old)


if __name__ == '__main__':
    unittest.main()

class DeltaTest(unittest.TestCase):
    def test_delta_reconstruction(self):
        from milestone_archive import delta
        old = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                os.chdir(tmp)
                def git(*args):
                    return subprocess.check_output(['git', *args])
                git('init', '-q'); git('config', 'user.email', 'test@example.invalid'); git('config', 'user.name', 'Test')
                for name, value in {'VERSION':'1.3.00','old':'remove','keep':'same','edit':'before'}.items():
                    Path(name).write_text(value)
                git('add', '.'); git('commit', '-qm', 'base'); git('tag', 'v1.3.00')
                Path('VERSION').write_text('1.4.00'); Path('old').unlink(); Path('edit').write_text('after'); Path('new').write_text('new')
                git('add', '-A'); git('commit', '-qm', 'next')
                delta('HEAD', '1.4.00', 'delta.zip', 'v1.3.00')
                with zipfile.ZipFile('delta.zip') as z:
                    self.assertEqual(set(z.namelist()), {'VERSION','edit','new','MILESTONE-DELETIONS.txt'})
                    self.assertEqual(z.read('edit'), b'after'); self.assertEqual(z.read('MILESTONE-DELETIONS.txt'), b'old\n')
            finally:
                os.chdir(old)
