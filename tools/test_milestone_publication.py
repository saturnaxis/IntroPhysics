import os
from pathlib import Path
import subprocess
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SHA = 'a' * 40

class MilestonePublicationTests(unittest.TestCase):
    def test_workflow_gate(self):
        workflow = yaml.safe_load((ROOT / '.github/workflows/pages.yml').read_text())
        inputs = workflow[True]['workflow_dispatch']['inputs']
        self.assertIs(inputs['publish_milestone']['default'], False)
        self.assertEqual(inputs['publish_milestone']['type'], 'boolean')
        jobs = workflow['jobs']
        self.assertEqual(jobs['milestone']['needs'], ['build', 'deploy'])
        self.assertEqual(jobs['deploy']['needs'], 'build')
        self.assertEqual(jobs['milestone']['if'], "${{ success() && github.event_name == 'workflow_dispatch' && inputs.publish_milestone == true && github.ref_type == 'branch' && github.ref_name == 'main' }}")
        self.assertIn('python tools/check_book.py --html', str(jobs['build']))
        self.assertIn('python tools/check_reading_validation.py', str(jobs['build']))

    def run_case(self, mode='new', version='1.3.00', accepted='1.3.00', accepted_sha=SHA):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            stub = '''#!/usr/bin/env bash
set -eu
name=$(basename "$0")
echo "$name $*" >> "$LOG"
case "$name:$1" in
python:tools/release_version.py) echo "$VERSION";;
python:tools/milestone_archive.py) touch "$4";;
python:tools/verify_milestone_release.py) exec "$REAL_PYTHON" "$ROOT/tools/verify_milestone_release.py" "$2";;
git:rev-parse) echo "$GITHUB_SHA";;
git:fetch) :;;
git:show-ref) [[ "$MODE" != new ]];;
git:rev-list) if [[ "$MODE" == conflict ]]; then echo wrong; else echo "$GITHUB_SHA"; fi;;
git:tag|git:push) :;;
git:ls-remote) printf '%s\\trefs/tags/v%s\\n' "$GITHUB_SHA" "$VERSION";;
gh:api) if [[ "$MODE" == existing || -f "$LOG.created" ]]; then
  if [[ "$MODE" == incomplete ]]; then echo '{}'; else
  printf '{"tag_name":"v%s","draft":false,"prerelease":false,"published_at":"now","body":"notes","assets":[{"name":"IntroPhysics-v%s-source.zip","state":"uploaded","size":1},{"name":"IntroPhysics-v%s-changed-files.zip","state":"uploaded","size":1}]}\\n' "$VERSION" "$VERSION" "$VERSION"; fi
elif [[ "$MODE" == api_error ]]; then echo 'HTTP 403'; exit 1; else echo 'HTTP 404'; exit 1; fi;;
gh:release) touch "$LOG.created";;
*) exit 99;;
esac
'''
            for name in ('git', 'gh', 'python'):
                f = p / name; f.write_text(stub); f.chmod(0o755)
            env = dict(os.environ, REAL_PYTHON=__import__('sys').executable, ROOT=str(ROOT), PATH=f'{tmp}:'+os.environ['PATH'], LOG=str(p/'log'), MODE=mode, VERSION=version, ACCEPTED_VERSION=accepted, ACCEPTED_SHA=accepted_sha, GITHUB_SHA=SHA, GITHUB_REPOSITORY='test/repo')
            r = subprocess.run(['bash', str(ROOT/'tools/publish_milestone.sh')], env=env, capture_output=True, text=True)
            return r.returncode, (p/'log').read_text()

    def test_authorized_new(self):
        rc, log = self.run_case(); self.assertEqual(rc, 0); self.assertIn('gh release create', log); self.assertIn('--verify-tag', log); self.assertIn('git push origin refs/tags/v1.3.00', log)

    def test_existing_release(self):
        rc, log = self.run_case('existing'); self.assertEqual(rc, 0); self.assertNotIn('gh release create', log); self.assertNotIn('git push', log)

    def test_conflict(self):
        rc, log = self.run_case('conflict'); self.assertNotEqual(rc, 0); self.assertNotIn('git push', log); self.assertNotIn('gh release', log)

    def test_retained_version_mismatch(self):
        rc, log = self.run_case(version='1.2.00'); self.assertNotEqual(rc, 0); self.assertNotIn('git tag', log)

    def test_minor_version(self):
        rc, log = self.run_case(version='1.2.04', accepted='1.2.04'); self.assertNotEqual(rc, 0); self.assertNotIn('git tag', log)

    def test_wrong_sha(self):
        rc, log = self.run_case(accepted_sha='b'*40); self.assertNotEqual(rc, 0); self.assertNotIn('git tag', log)

    def test_api_failure(self):
        rc, log = self.run_case('api_error'); self.assertNotEqual(rc, 0); self.assertNotIn('gh release create', log)

    def test_incomplete_release(self):
        rc, log = self.run_case('incomplete'); self.assertNotEqual(rc, 0)
