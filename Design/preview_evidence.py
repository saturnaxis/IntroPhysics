"""Full preview preflight evidence. A JSON file alone never authorizes publication."""
import base64
import hashlib
import json
import math
import os
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUTS = ("tools/run_preview_browser.py", "tools/check_preview_presentation_browser.py", "Design/preview_evidence.py", "Design/ACTIVE_REVIEW.json", ".github/workflows/development-preview.yml", ".github/workflows/preview-preflight.yml", ".github/workflows/preview-build.yml", "Design/preview_reuse.py")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def rendered(root):
    files = {}
    if root.is_symlink() or not (root/"Chapter05/newtons-laws.html").is_file():
        raise ValueError("Missing or indirect preview")
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise ValueError(f"Unsupported preview entry {path}")
        if path.is_file():
            files[path.relative_to(root).as_posix()] = digest(path)
    return {"files":len(files), "sha256":hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()}


def snapshot(html=None):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        chromium = browser.version
        browser.close()
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if os.getenv("GITHUB_SHA", head) != head:
        raise ValueError("Wrong runner checkout")
    subprocess.run(["git", "diff", "--exit-code", "HEAD", "--", *INPUTS, "Design/DEVELOPMENT_VERSION"], cwd=ROOT, check=True)
    tree = subprocess.check_output(["git", "rev-parse", "HEAD^{tree}"], cwd=ROOT, text=True).strip()
    source = {"sha":head, "tree":tree, "development":(ROOT/"Design/DEVELOPMENT_VERSION").read_text().strip()}
    runner = {k:os.getenv("GITHUB_"+k) for k in ("REPOSITORY", "REF", "WORKFLOW_REF", "RUN_ID", "RUN_ATTEMPT", "EVENT_NAME")}
    return {"execution_key":os.getenv("PREVIEW_EXECUTION_KEY"), "source":source, "runner":runner, "chromium":chromium, "playwright":version("playwright"), "inputs":{p:digest(ROOT/p) for p in INPUTS}, "rendered":rendered(html or ROOT/"_build/html")}


def validate(record, expected, cases):
    if record.get("schema") != 1 or record.get("candidate") != expected:
        raise ValueError("Candidate changed")
    report = record["report"]
    source = expected["source"]
    if report["schema"] != 2 or report["sha"] != source["sha"] or report["development"] != source["development"] or report["run_id"] != expected["runner"]["RUN_ID"]:
        raise ValueError("Wrong timing provenance")
    if len(report["cases"]) != len(cases) or len(cases) != 19:
        raise ValueError("Incomplete matrix")
    for i, (result, case) in enumerate(zip(report["cases"], cases)):
        required = {**case, "index":i, "status":"passed", "error":None}
        if any(result[k] != v for k,v in required.items()):
            raise ValueError(f"Incorrect browser case {i}")
        for key in ("seconds", "case_seconds"):
            value = result[key]
            if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
                raise ValueError(f"Invalid timing for case {i}")


def raw_pages(root):
    pages = {p.relative_to(root).as_posix():base64.b64encode(p.read_bytes()).decode("ascii") for p in root.rglob("*.html")}
    return {"fingerprint":rendered(root), "pages":pages}


def restore_pages(root, raw):
    paths = {p.relative_to(root).as_posix():p for p in root.rglob("*.html")}
    if paths.keys() != raw["pages"].keys():
        raise ValueError("Raw page inventory mismatch")
    for name, path in paths.items():
        path.write_bytes(base64.b64decode(raw["pages"][name], validate=True))
    (root/"preview-source.json").unlink()
    if rendered(root) != raw["fingerprint"]:
        raise ValueError("Raw render differs from validated input")


def bind_artifact():
    sys.path.insert(0, str(ROOT/"tools"))
    from run_preview_browser import CASES
    record = json.loads((ROOT/"preview-browser-diagnostics/evidence.json").read_text())
    current = snapshot()
    if "reuse" in record:
        reuse = record["reuse"]
        if reuse["consumer"] != current["runner"] or [r["index"] for r in reuse["smoke"] if r["status"] == "passed"] != [12,18]:
            raise ValueError("Invalid smoke verification")
        current["runner"] = reuse["producer"]
    validate(record, current, CASES)
    if "reuse" not in record:
        record["raw"] = json.loads((ROOT/"preview-raw.json").read_text())
    record["reading_audit"] = json.loads((ROOT/"_build/reading-parsed-audit.json").read_text())
    if rendered(Path(os.environ["RUNNER_TEMP"])/"uploaded-preview") != record["candidate"]["rendered"]:
        raise ValueError("Uploaded files differ from the tested preview")
    artifact = os.environ["PREVIEW_ARTIFACT_ID"]
    checksum = os.environ["PREVIEW_ARTIFACT_DIGEST"].removeprefix("sha256:")
    if not artifact.isdecimal() or int(artifact) <= 0 or len(checksum) != 64 or any(c not in "0123456789abcdef" for c in checksum):
        raise ValueError("Invalid preview artifact identity")
    record["artifact"] = {"id":artifact, "sha256":checksum}
    with (ROOT/"preview-evidence.json").open("x") as stream:
        json.dump(record, stream, indent=2, allow_nan=False)
    print(f"Verified all 19 cases for preview artifact {artifact} ({checksum})")


if __name__ == "__main__":
    if sys.argv[1:] == ["capture"]:
        (ROOT/"preview-raw.json").write_text(json.dumps(raw_pages(ROOT/"_build/html")))
    else:
        bind_artifact()
