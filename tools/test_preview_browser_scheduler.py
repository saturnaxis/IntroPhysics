"""Fast scheduler contract tests; no Chromium or network required."""
import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
import unittest
from unittest.mock import patch

import run_preview_browser as scheduler


class SchedulerSafety(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.identity = {"sha": "a"*40, "development": "test", "run_id": "123"}

    def child(self, mode):
        def execute(*args, **kwargs):
            self.assertEqual(kwargs["timeout"], 180)
            target = Path(kwargs["env"]["PREVIEW_CASE_TIMING"])
            if mode == "timeout":
                raise subprocess.TimeoutExpired(args[0], 180)
            if mode == "exit":
                return subprocess.CompletedProcess(args[0], 1)
            if mode == "malformed":
                target.write_text("{")
            elif mode != "missing":
                data = {**self.identity, "cases": [{**scheduler.CASES[0], "status":"passed", "seconds":1.0}]}
                if mode == "provenance":
                    data["sha"] = "wrong"
                if mode == "duplicate":
                    data["cases"] *= 2
                if mode == "wrong_case":
                    data["cases"][0]["theme"] = "dark"
                if mode == "failed":
                    data["cases"][0]["status"] = "failed"
                target.write_text(json.dumps(data))
            return subprocess.CompletedProcess(args[0], 0)
        return execute

    def check_child(self, mode, expected):
        directory = self.root / mode
        with patch.object(scheduler.subprocess, "run", side_effect=self.child(mode)):
            result = scheduler.run_case(0, directory, self.identity)
        self.assertEqual(result["status"], expected)
        self.assertTrue((directory/"case-00/browser.log").is_file())
        self.assertEqual(result["error"] is None, expected == "passed")

    def test_success(self):
        self.check_child("success", "passed")

    def test_nonzero_exit(self):
        self.check_child("exit", "failed")

    def test_timeout(self):
        self.check_child("timeout", "failed")

    def test_missing_report(self):
        self.check_child("missing", "failed")

    def test_malformed_report(self):
        self.check_child("malformed", "failed")

    def test_wrong_provenance(self):
        self.check_child("provenance", "failed")

    def test_duplicate_record(self):
        self.check_child("duplicate", "failed")

    def test_wrong_case(self):
        self.check_child("wrong_case", "failed")

    def test_failed_record(self):
        self.check_child("failed", "failed")

    def exercise_scheduler(self, workers, fail=False):
        path = self.root/"_build/html"
        path.mkdir(parents=True)
        (path/"preview-source.json").write_text(json.dumps(self.identity))
        started = []
        finished = []
        def case(index, directory, identity):
            started.append(index)
            if index == 17:
                time.sleep(0.05)
            finished.append(index)
            if fail and index == 4:
                raise RuntimeError("injected worker exception")
            return {**scheduler.CASES[index], "index":index, "seconds":0.001,
                    "status":"failed" if fail and index == 8 else "passed", "error":None}
        with patch.object(scheduler, "ROOT", self.root), patch.object(scheduler, "run_case", side_effect=case), patch.dict(os.environ, {"PREVIEW_BROWSER_WORKERS":str(workers), "GITHUB_RUN_ID":"123"}), contextlib.redirect_stdout(io.StringIO()):
            code = scheduler.main()
        report = json.loads((self.root/"preview-case-timing.json").read_text())
        self.assertEqual(report["workers"], workers)
        self.assertEqual(sorted(started), list(range(19)))
        self.assertEqual([r["index"] for r in report["cases"]], list(range(19)))
        self.assertEqual(code, int(fail))
        self.assertEqual([r["index"] for r in report["cases"] if r["status"] == "failed"], [4,8] if fail else [])
        return started, finished

    def test_sequential_fallback(self):
        started, finished = self.exercise_scheduler(1)
        self.assertEqual(started, list(range(19)))
        self.assertEqual(finished, started)

    def test_parallel_deterministic_reporting(self):
        started, finished = self.exercise_scheduler(2)
        self.assertNotEqual(finished, list(range(19)))

    def test_aggregate_failure(self):
        self.exercise_scheduler(2, fail=True)

    def test_push_sample(self):
        path = self.root/"_build/html"
        path.mkdir(parents=True)
        (path/"preview-source.json").write_text(json.dumps(self.identity))
        def case(index, directory, identity):
            return {**scheduler.CASES[index], "index":index, "seconds":0.001, "status":"passed", "error":None}
        with patch.object(scheduler, "ROOT", self.root), patch.object(scheduler, "run_case", side_effect=case), patch.dict(os.environ, {"PREVIEW_CASE_SAMPLE":"1", "GITHUB_RUN_ID":"123"}), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(scheduler.main(), 0)
        report = json.loads((self.root/"preview-case-timing.json").read_text())
        self.assertEqual([r["index"] for r in report["cases"]], list(scheduler.SAMPLE))
        for field in ("width", "zoom", "theme", "kind"):
            full, sample = ({c.get(field) for c in cases} for cases in (scheduler.CASES, report["cases"]))
            self.assertEqual(sample, full, field)

    def test_preflight_identity(self):
        (self.root/"Design").mkdir()
        (self.root/"Design/DEVELOPMENT_VERSION").write_text("test\n")
        with patch.object(scheduler, "ROOT", self.root), patch.object(subprocess, "check_output", return_value="a"*40+"\n"):
            for field in ("sha", "development"):
                with self.assertRaises(ValueError):
                    scheduler.preflight_directory({**self.identity, field:"wrong"})
            with patch.object(tempfile, "mkdtemp", return_value=str(self.root/"isolated")):
                self.assertEqual(scheduler.preflight_directory(self.identity), self.root/"isolated")

    def test_invalid_worker_count(self):
        with patch.dict(os.environ, {"PREVIEW_BROWSER_WORKERS":"3"}):
            with self.assertRaises(ValueError):
                scheduler.main()


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"Design"))
        self.addCleanup(sys.path.pop, 0)
        import preview_evidence
        self.evidence = preview_evidence
        self.candidate = {"source":{"sha":"a"*40, "development":"test"}, "runner":{"RUN_ID":"123"}, "rendered":"original"}
        cases = [{**case, "index":i, "seconds":1, "case_seconds":0.9, "status":"passed", "error":None} for i,case in enumerate(scheduler.CASES)]
        self.report = {"schema":2, **self.candidate["source"], "run_id":"123", "cases":cases}
        self.record = {"schema":1, "candidate":self.candidate, "report":self.report}

    def verify(self):
        self.evidence.validate(self.record, self.candidate, scheduler.CASES)

    def test_exact_candidate(self):
        self.verify()
        for key in ("rendered", "source", "runner", "inputs", "chromium", "playwright"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.evidence.validate(self.record, {**self.candidate, key:"changed"}, scheduler.CASES)

    def test_case_integrity(self):
        cases = self.report["cases"]
        for bad in (cases[:-1], cases+[cases[0]], [cases[1]]+cases[1:], list(reversed(cases))):
            self.report["cases"] = bad
            with self.assertRaises(ValueError):
                self.verify()
        for key,value in (("status","failed"), ("theme","wrong"), ("case_seconds",float("nan")), ("seconds",0), ("error","failed")):
            self.report["cases"] = [{**cases[0], key:value}]+cases[1:]
            with self.assertRaises(ValueError):
                self.verify()

    def test_report_provenance(self):
        for key in ("sha", "development", "run_id", "schema"):
            self.record["report"] = {**self.report, key:"stale"}
            with self.assertRaises(ValueError):
                self.verify()

    def test_rendered_fingerprint(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            page = root/"Chapter05/newtons-laws.html"
            page.parent.mkdir()
            page.write_text("one")
            baseline = self.evidence.rendered(root)
            page.write_text("two")
            self.assertNotEqual(baseline, self.evidence.rendered(root))
            page.write_text("one")
            (root/".hidden").write_text("extra")
            self.assertNotEqual(baseline, self.evidence.rendered(root))
            (root/"alias").symlink_to(page)
            with self.assertRaises(ValueError):
                self.evidence.rendered(root)


if __name__ == "__main__":
    unittest.main()
