"""Run every preview case in isolated subprocesses; aggregate in manifest order."""
import argparse
import concurrent.futures
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import tempfile

CASES = [{"kind": "responsive", "width": w, "height": h, "zoom": z, "theme": t}
         for (w,h),z,t in itertools.product(((1440,900),(768,1024),(390,844)), (1,1.2,2), ("light","dark"))] + [{"kind":"javascript_disabled"}]
# Every width, zoom and theme appears at least once, plus the JavaScript-disabled case.
SAMPLE = (0, 9, 14, 17, 18)
ROOT = Path(__file__).resolve().parent.parent

def run_case(index, directory, identity):
    started = time.monotonic()
    target = directory / f"case-{index:02d}"
    target.mkdir(parents=True, exist_ok=False)
    report = target / "timing.json"
    env = dict(os.environ, PREVIEW_CASE_TIMING=str(report))
    error = None
    record = {}
    with (target / "browser.log").open("w") as log:
        try:
            result = subprocess.run([sys.executable, str(ROOT/"tools/check_preview_presentation_browser.py"), str(index)],
                                    cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT, timeout=180)
            if result.returncode:
                raise RuntimeError(f"exit {result.returncode}")
            data = json.loads(report.read_text())
            if any(data.get(k) != v for k,v in identity.items()) or len(data["cases"]) != 1:
                raise ValueError("invalid timing provenance or count")
            record = data["cases"][0]
            if any(record.get(k) != v for k,v in CASES[index].items()) or record.get("status") != "passed":
                raise ValueError("wrong case or unsuccessful result")
        except Exception as exc:
            error = str(exc)
    return {**CASES[index], "index": index, "seconds": round(time.monotonic()-started,6),
            "case_seconds": record.get("seconds"), "status": "failed" if error else "passed", "error": error}

def preflight_directory(manifest):
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    version = (ROOT/"Design/DEVELOPMENT_VERSION").read_text().strip()
    if manifest.get("sha") != sha or manifest.get("development") != version:
        raise ValueError("Rebuild and identify the preview for the current candidate")
    output = Path(tempfile.mkdtemp(prefix="preview-preflight-"))
    print(f"Preflight diagnostics: {output}", flush=True)
    return output

def main(preflight=False):
    workers = int(os.environ.get("PREVIEW_BROWSER_WORKERS", "2"))
    if workers not in (1,2):
        raise ValueError("workers must be 1 or 2")
    manifest = json.loads((ROOT/"_build/html/preview-source.json").read_text())
    identity = {"sha":manifest["sha"], "development":manifest["development"], "run_id":os.environ.get("GITHUB_RUN_ID")}
    output = preflight_directory(manifest) if preflight else ROOT
    if preflight:
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a") as stream:
                print(f"diagnostics={output}", file=stream)
        if not __debug__:
            raise RuntimeError("Browser assertions must be enabled")
        sys.path.insert(0, str(ROOT/"Design"))
        import preview_evidence
        candidate = preview_evidence.snapshot()
    directory = output/"preview-browser-diagnostics"
    directory.mkdir(exist_ok=False)
    # Accepted serial timing priority, never eligibility. Sequential fallback preserves order.
    priority = [21.402446,21.836976,22.214736,22.642014,24.061232,24.18316,22.010363,22.041325,22.244696,22.399251,22.663298,22.68204,21.915519,21.884306,22.154559,22.067367,25.188855,25.329,0.960748]
    order = sorted(range(len(CASES)), key=lambda i:(-priority[i],i)) if workers == 2 else list(range(len(CASES)))
    editorial = not preflight and os.environ.get("PREVIEW_TARGETED_EXAMPLES") == "1" and json.loads((ROOT/"preview-browser-scope.json").read_text()).get("editorial") is True
    sample = editorial or (not preflight and os.environ.get("PREVIEW_CASE_SAMPLE") == "1")
    if sample:
        order = [i for i in order if i in SAMPLE]
    started = time.monotonic()
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(run_case,i,directory,identity):i for i in order}
        for future in concurrent.futures.as_completed(futures):
            i = futures[future]
            try:
                results[i] = future.result()
            except Exception as exc:
                results[i] = {**CASES[i],"index":i,"seconds":0,"status":"failed","error":str(exc)}
    wall = time.monotonic()-started
    records = [results[i] for i in sorted(order)]
    cumulative = sum(r["seconds"] for r in records)
    report = {"schema":2,**identity,"workers":workers,"wall_seconds":wall,"cumulative_seconds":cumulative,
              "worker_utilization":cumulative/(workers*wall),"cases":records}
    (output/"preview-case-timing.json").write_text(json.dumps(report,indent=2)+"\n")
    for record in records:
        print(json.dumps(record),flush=True)
        if record["status"] != "passed":
            log = directory/f"case-{record['index']:02d}"/"browser.log"
            if log.exists():
                print(log.read_text()[-12000:],flush=True)
    if not all(r["status"] == "passed" for r in records):
        return 1
    if preflight:
        evidence = {"schema":1, "candidate":candidate, "report":report}
        preview_evidence.validate(evidence, preview_evidence.snapshot(), CASES)
        (directory/"evidence.json").write_text(json.dumps(evidence, indent=2, allow_nan=False)+"\n")
        print("Verified preflight candidate", json.dumps(candidate, sort_keys=True))
    print(f"Sampled preview: {len(records)} of {len(CASES)} cases passed; full matrix runs before promotion" if sample else "18 responsive configurations; full scheduled browser matrix passed")
    return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preflight", action="store_true", help="Check the local candidate identity and run the full matrix with separate diagnostics")
    sys.exit(main(parser.parse_args().preflight))
