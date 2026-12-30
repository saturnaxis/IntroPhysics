"""Conservative notebook execution cache identity; never cache rendered HTML."""
import hashlib
import json
import subprocess
from pathlib import Path

def key():
    h = hashlib.sha256()
    for name in subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0"):
        if not name or name.startswith(("Design/", ".github/")):
            continue
        p = Path(name)
        h.update(name.encode() + b"\0")
        if p.suffix == ".ipynb":
            nb = json.loads(p.read_text(encoding="utf-8"))
            # Preserve all execution inputs, including cell metadata and order.
            payload = {"metadata": nb.get("metadata"), "cells": [
                {k:v for k,v in cell.items() if k not in ("outputs", "execution_count")}
                for cell in nb["cells"] if cell["cell_type"] == "code"]}
            h.update(json.dumps(payload, sort_keys=True).encode())
        else:
            h.update(p.read_bytes())
        h.update(b"\0")
    h.update(subprocess.check_output(["python", "-m", "pip", "freeze"]))
    return h.hexdigest()

if __name__ == "__main__":
    print(key())
