"""Restore a checked preview only from an exact successful GitHub preflight."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from preview_evidence import ROOT, digest, snapshot, validate, restore_pages

sys.path.insert(0, str(ROOT/"tools"))
from run_preview_browser import CASES, run_case

BRANCH = "preview-preflight"
WORKFLOW = ".github/workflows/preview-preflight.yml"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def api(path, output=None):
    url = "repos/" + os.environ["GITHUB_REPOSITORY"] + "/actions/" + path
    result = subprocess.run(["gh", "api", url], stdout=output or subprocess.PIPE, check=True, timeout=90)
    if output is None:
        return json.loads(result.stdout)


def origin(run, repo, sha):
    fields = {"path":WORKFLOW, "event":"push", "head_branch":BRANCH, "head_sha":sha, "status":"completed", "conclusion":"success", "run_attempt":1}
    require(all(run[k] == v for k,v in fields.items()), "Untrusted preflight run")
    require(run["head_repository"]["full_name"] == repo == run["repository"]["full_name"], "Wrong repository")
    return {"REPOSITORY":repo, "REF":"refs/heads/"+BRANCH, "WORKFLOW_REF":f"{repo}/{WORKFLOW}@refs/heads/{BRANCH}", "RUN_ID":str(run["id"]), "RUN_ATTEMPT":"1", "EVENT_NAME":"push"}


def download(artifacts, name, temp):
    item, = [a for a in artifacts if a["name"] == name]
    require(not item["expired"], "Expired artifact")
    path = temp/(name+".zip")
    with path.open("xb") as stream:
        api(f"artifacts/{int(item['id'])}/zip", stream)
    checksum = digest(path)
    require(item["digest"] == "sha256:"+checksum, "Wrong archive digest")
    return path, {"id":str(item["id"]), "sha256":checksum}


def unpack(archive, destination):
    with zipfile.ZipFile(archive) as bundle:
        for member in bundle.infolist():
            target = destination/member.filename
            require(target.resolve().is_relative_to(destination.resolve()) and not target.exists(), "Unsafe archive path")
            require(not member.is_dir() and (member.external_attr >> 28) != 10, "Unsupported entry")
            target.parent.mkdir(parents=True, exist_ok=True)
            with bundle.open(member) as source, target.open("xb") as output:
                shutil.copyfileobj(source, output)


def restore(temp):
    repo, sha = os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_SHA"]
    runs = api(f"runs?branch={BRANCH}&event=push&head_sha={sha}&per_page=100")["workflow_runs"]
    run = next(r for r in runs if r["path"] == WORKFLOW)
    runner = origin(run, repo, sha)
    artifacts = api(f"runs/{run['id']}/artifacts?per_page=100")["artifacts"]
    evidence, identity = download(artifacts, "preview-evidence", temp)
    with zipfile.ZipFile(evidence) as bundle:
        require(bundle.namelist() == ["preview-evidence.json"], "Wrong evidence bundle")
        record = json.loads(bundle.read("preview-evidence.json"))
    archive, artifact = download(artifacts, "preview-html", temp)
    require(record["artifact"] == artifact and "reuse" not in record, "Wrong preflight artifact")
    html = temp/"html"
    unpack(archive, html)
    candidate = snapshot(html)
    validate(record, {**candidate, "runner":runner}, CASES)
    source = candidate["source"]
    manifest = json.loads((html/"preview-source.json").read_text())
    require(manifest == {"sha":sha, "development":source["development"]}, "Wrong preview manifest")
    require(origin(api(f"runs/{run['id']}"), repo, sha) == runner, "Run changed")
    restore_pages(html, record.pop("raw"))
    audit = json.dumps(record["reading_audit"], allow_nan=False)
    record["reuse"] = {"producer":runner, "artifact":artifact, "evidence":identity, "consumer":candidate["runner"]}
    build = ROOT/"_build"
    build.mkdir(exist_ok=True)
    require(not (build/"html").exists(), "Unexpected previous render")
    (build/"reading-parsed-audit.json").write_text(audit)
    (ROOT/"preflight-origin.json").write_text(json.dumps(record, allow_nan=False))
    html.rename(build/"html")
    print(f"Authenticated preflight run {run['id']} and exact HTML {artifact['id']} from evidence {identity['id']}", flush=True)


def smoke():
    record = json.loads((ROOT/"preflight-origin.json").read_text())
    current = snapshot()
    validate(record, {**current, "runner":record["reuse"]["producer"]}, CASES)
    require(current["runner"] == record["reuse"]["consumer"], "Wrong consumer")
    directory = ROOT/"preview-browser-diagnostics"
    directory.mkdir()
    identity = {k:current["source"][k] for k in ("sha", "development")}
    identity["run_id"] = os.environ["GITHUB_RUN_ID"]
    results = [run_case(i, directory, identity) for i in (12,18)]
    print("Development smoke checks", results, flush=True)
    require(all(r["status"] == "passed" for r in results), "Smoke check failed")
    record["reuse"]["smoke"] = results
    (directory/"evidence.json").write_text(json.dumps(record, allow_nan=False))
    (ROOT/"preview-case-timing.json").write_text(json.dumps({"schema":3, **identity, "reuse":record["reuse"], "cases":results}, indent=2))


def attempt():
    try:
        with tempfile.TemporaryDirectory(dir=ROOT) as folder:
            restore(Path(folder))
    except Exception as error:
        print(f"No authenticated preview ({type(error).__name__}: {error}). Running full build and browser suite.")
        return False
    return True


if __name__ == "__main__":
    if sys.argv[1:] == ["smoke"]:
        smoke()
    elif sys.argv[1:] == ["restore"]:
        if attempt():
            with open(os.environ["GITHUB_OUTPUT"], "a") as output:
                print("hit=true", file=output)
    else:
        raise SystemExit("Expected restore or smoke")
