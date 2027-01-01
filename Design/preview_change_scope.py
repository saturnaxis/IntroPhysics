"""Advisory change inventory; never authorizes skipping mandatory validation."""
import argparse
import json
import subprocess

NOTEBOOKS = {
    "Chapter01/units-and-measurement.ipynb", "Chapter02/vectors.ipynb",
    "Chapter03/motion-along-1D.ipynb", "Chapter04/motion-in-2D-3D.ipynb",
    "Chapter05/newtons-laws.ipynb", "Chapter06/application-of-newtons-laws.ipynb",
    "Chapter07/work-kinetic-energy.ipynb", "Chapter08/potential-energy-conservation.ipynb",
    "Chapter09/momentum-collisions.ipynb", "Chapter10/fixed-axis-rotation.ipynb",
    "Chapter11/angular-momentum.ipynb", "Chapter12/static-equilibrium-elasticity.ipynb",
    "Chapter13/gravitation.ipynb", "Chapter14/fluids.ipynb",
}
DOCS = {"Design/DEVELOPMENT_VERSION", "Design/CHAPTER05_DEVELOPMENT_MAP.md",
        "Design/CHAPTER05_PYTHON_STYLE_AUDIT.md", "Design/PREVIEW_CHANGE_PLAN.json"}

def classify(changes, read):
    result = {"mode": "none", "chapters": [], "notebooks": [], "fallback": []}
    chapters = set()
    for status, path in sorted(changes):
        if status in ("A", "M") and path in DOCS:
            continue
        if status != "M" or path not in NOTEBOOKS:
            result["fallback"].append(path)
            continue
        try:
            old, new = (json.loads(read(side, path)) for side in ("base", "head"))
            a, b = old["cells"], new["cells"]
            if len(a) != len(b) or {k:v for k,v in old.items() if k != "cells"} != {k:v for k,v in new.items() if k != "cells"}:
                raise ValueError("notebook structure or metadata changed")
            cells = []
            for i, (x, y) in enumerate(zip(a, b)):
                if x == y:
                    continue
                if x.get("cell_type") != "code" or y.get("cell_type") != "code":
                    raise ValueError("non-code change may affect cross references")
                if {k:v for k,v in x.items() if k != "source"} != {k:v for k,v in y.items() if k != "source"}:
                    raise ValueError("metadata or stored output changed")
                cells.append({"index": i, "verification_id": y.get("metadata", {}).get("etamu_verification_id")})
            chapter = path.split("/")[0]
            chapters.add(chapter)
            result["notebooks"].append({"path": path, "cells": cells})
        except (ValueError, KeyError, TypeError):
            result["fallback"].append(path)
    result["chapters"] = sorted(chapters)
    result["mode"] = "full" if result["fallback"] else "chapter" if chapters else "none"
    return result

def git(*args):
    return subprocess.check_output(["git", *args])

def plan(base, head):
    base, head = (git("rev-parse", "--verify", ref + "^{commit}").decode().strip() for ref in (base, head))
    if subprocess.run(["git", "merge-base", "--is-ancestor", base, head]).returncode:
        raise ValueError("base is not an ancestor")
    raw = git("diff", "--name-status", "--no-renames", "-z", base, head).decode().split("\\0")
    changes = list(zip(raw[:-1:2], raw[1:-1:2]))
    result = classify(changes, lambda side, path: git("show", (base if side == "base" else head) + ":" + path))
    return {"schema": 1, "base": base, "head": head, "changes": changes, **result}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base")
    parser.add_argument("head")
    args = parser.parse_args()
    print(json.dumps(plan(args.base, args.head), indent=2))
