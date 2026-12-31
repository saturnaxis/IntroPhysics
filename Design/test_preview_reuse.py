"""Exercise authenticated restore and fallback without network access."""
import hashlib
import io
import json
import os
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import preview_reuse as reuse
from preview_evidence import rendered, raw_pages


def bundle(files):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as archive:
        for name, value in files.items():
            archive.writestr(name, value)
    return stream.getvalue()


class RestoreTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.repo = "owner/book"
        self.sha = "a"*40
        self.run = dict(id=7, path=reuse.WORKFLOW, event="push", head_branch=reuse.BRANCH, head_sha=self.sha, status="completed", conclusion="success", run_attempt=1, repository={"full_name":self.repo}, head_repository={"full_name":self.repo})
        runner = reuse.origin(self.run, self.repo, self.sha)
        manifest = {"sha":self.sha, "development":"test"}
        self.files = {"Chapter05/newtons-laws.html":"test", "preview-source.json":json.dumps(manifest)}
        html = self.root/"html"
        reuse.unpack(io.BytesIO(bundle(self.files)), html)
        raw = self.root/"raw"
        (raw/"Chapter05").mkdir(parents=True)
        (raw/"Chapter05/newtons-laws.html").write_text("original")
        self.raw = raw_pages(raw)
        self.current = {"source":manifest, "runner":{"RUN_ID":"42"}, "rendered":rendered(html), "execution_key":"test"}
        cases = [{**case, "index":i, "seconds":2, "case_seconds":1, "status":"passed", "error":None} for i,case in enumerate(reuse.CASES)]
        self.record = {"raw":self.raw, "schema":1, "reading_audit":{}, "candidate":{**self.current, "runner":runner}, "report":{"schema":2, **manifest, "run_id":"7", "cases":cases}}
        self.archives = {}
        self.artifacts = []
        for mock in (patch.object(reuse, "ROOT", self.root), patch.object(reuse, "api", self.api), patch.object(reuse, "snapshot", return_value=self.current), patch.dict(os.environ, GITHUB_REPOSITORY=self.repo, GITHUB_SHA=self.sha)):
            mock.start()
            self.addCleanup(mock.stop)

    def upload(self, name, number, files):
        data = bundle(files)
        checksum = hashlib.sha256(data).hexdigest()
        self.archives[f"artifacts/{number}/zip"] = data
        self.artifacts.append(dict(name=name, id=number, expired=False, digest="sha256:"+checksum))
        return {"id":str(number), "sha256":checksum}

    def prepare(self):
        self.record["artifact"] = self.upload("preview-html", 1, self.files)
        self.upload("preview-evidence", 2, {"preview-evidence.json":json.dumps(self.record)})

    def api(self, path, output=None):
        if path.startswith("runs?"):
            return {"workflow_runs":[self.run]}
        if path == "runs/7":
            return self.run
        if path.startswith("runs/7/artifacts"):
            return {"artifacts":self.artifacts}
        output.write(self.archives[path])

    def test_restore(self):
        self.prepare()
        self.assertTrue(reuse.attempt())
        self.assertEqual(rendered(self.root/"_build/html"), self.raw["fingerprint"])

    def test_changed_original(self):
        self.raw["pages"]["Chapter05/newtons-laws.html"] = "YWJj"
        self.prepare()
        self.assertFalse(reuse.attempt())

    def test_wrong_run(self):
        self.prepare()
        for key, value in (("path","other"), ("head_sha","stale"), ("head_branch","development"), ("run_attempt",2), ("conclusion","failure"), ("event","pull_request"), ("head_repository",{"full_name":"fork"})):
            with patch.dict(self.run, {key:value}), self.subTest(key=key):
                self.assertFalse(reuse.attempt())

    def test_missing_expired_or_corrupt(self):
        self.assertFalse(reuse.attempt())
        self.prepare()
        with patch.dict(self.artifacts[0], expired=True):
            self.assertFalse(reuse.attempt())
        self.archives["artifacts/1/zip"] += b"modified"
        self.assertFalse(reuse.attempt())
        self.assertFalse((self.root/"_build/html").exists())

    def test_incomplete_matrix(self):
        self.record["report"]["cases"].pop()
        self.prepare()
        self.assertFalse(reuse.attempt())

    def test_changed_execution_inputs(self):
        self.prepare()
        self.current["execution_key"] = "changed"
        self.assertFalse(reuse.attempt())

    def test_api_failure(self):
        with patch.object(reuse, "api", side_effect=TimeoutError):
            self.assertFalse(reuse.attempt())

    def test_archive_escape(self):
        with self.assertRaises(ValueError):
            reuse.unpack(io.BytesIO(bundle({"../escape":"bad"})), self.root/"extract")
        self.assertFalse((self.root/"escape").exists())
