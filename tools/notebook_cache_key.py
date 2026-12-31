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

if __name__ == "__main__":
    print(key())
