"""Conservative execution cache identity, separate from rendered HTML provenance."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

# Exact reviewed build-only files, not a blanket tools/ or extension exclusion.
PRESENTATION_ONLY = frozenset({
    "tools/check_preview_presentation_browser.py",
    "tools/run_preview_browser.py",
    "tools/test_preview_browser_scheduler.py",
    "tools/test_preview_presentation.py",
    "tools/test_preview_site.py",
})
CELL_PRESENTATION = frozenset({"etamu_verification_id", "collapsed", "scrolled"})
PRESENTATION_TAGS = frozenset({"hide-input", "hide-output", "hide-cell"})

def execution_payload(nb):
    cells = []
    for cell in nb["cells"]:
        if cell["cell_type"] != "code":
            continue
        item = {k:v for k,v in cell.items() if k not in ("outputs", "execution_count")}
        metadata = {k:v for k,v in item.get("metadata", {}).items() if k not in CELL_PRESENTATION}
        if "tags" in metadata and isinstance(metadata["tags"], list):
            tags = [tag for tag in metadata["tags"] if tag not in PRESENTATION_TAGS]
            if tags:
                metadata["tags"] = tags
            else:
                metadata.pop("tags")
        item["metadata"] = metadata
        cells.append(item)
    return {**{k:v for k,v in nb.items() if k != "cells"}, "cells": cells}

def key():
    h = hashlib.sha256(b"execution-cache-v2\0")
    for name in subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0"):
        if not name or name.startswith(("Design/", ".github/")) or name in PRESENTATION_ONLY:
            continue
        p = Path(name)
        h.update(name.encode() + b"\0")
        if p.suffix == ".ipynb":
            payload = execution_payload(json.loads(p.read_text(encoding="utf-8")))
            h.update(json.dumps(payload, sort_keys=True).encode())
        else:
            h.update(p.read_bytes())
        h.update(b"\0")
    h.update(subprocess.check_output([sys.executable, "-m", "pip", "freeze"]))
    h.update(sys.version.encode())
    return h.hexdigest()


def isolation_identity(audit=None, overrides=None):
    """Separate shared inputs from notebook payloads; unknown dependencies stay global."""
    shared = hashlib.sha256(b"execution-cache-v3\0")
    overrides = overrides or {}
    notebooks = {}
    for name in subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0"):
        if not name:
            continue
        path = Path(name)
        if path.suffix != ".ipynb" and (name.startswith(("Design/", ".github/")) or name in PRESENTATION_ONLY):
            continue
        if path.suffix == ".ipynb":
            nb = overrides.get(name) or json.loads(path.read_text(encoding="utf-8"))
            payload = execution_payload(nb)
            notebooks[name] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
            if audit is not None:
                dependency = audit(name, nb, payload)
                shared.update(name.encode() + b"\0" + json.dumps(dependency, sort_keys=True).encode() + b"\0")
            elif payload["cells"]:
                shared.update(name.encode() + b"\0" + json.dumps(payload, sort_keys=True).encode() + b"\0")
        else:
            shared.update(name.encode() + b"\0" + path.read_bytes() + b"\0")
    shared.update(subprocess.check_output([sys.executable, "-m", "pip", "freeze"]))
    shared.update(sys.version.encode())
    namespace = shared.hexdigest()
    exact = hashlib.sha256(json.dumps(notebooks, sort_keys=True).encode()).hexdigest()
    return {"namespace": namespace, "exact": exact, "notebooks": notebooks}

if __name__ == "__main__":
    if sys.argv[1:] == ["--isolation"]:
        print(json.dumps(isolation_identity(), sort_keys=True))
    else:
        print(key())
