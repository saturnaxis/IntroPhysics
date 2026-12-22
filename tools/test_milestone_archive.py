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
