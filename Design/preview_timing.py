"""Record elapsed preview stage boundaries without changing test selection."""
import json
import os
import sys
import time
from pathlib import Path

path = Path("preview-stage-timing.json")
name = sys.argv[1]
now = time.time()
identity = {"schema": 1, "sha": os.environ["GITHUB_SHA"], "run_id": os.environ["GITHUB_RUN_ID"], "attempt": os.environ["GITHUB_RUN_ATTEMPT"]}
report = json.loads(path.read_text()) if path.exists() else {**identity, "checkpoints": []}
assert all(report[k] == v for k, v in identity.items())
points = report["checkpoints"]
assert name not in {p["name"] for p in points}
points.append({"name": name, "epoch_seconds": now, "seconds_since_previous": round(now-points[-1]["epoch_seconds"], 6) if points else None})
path.write_text(json.dumps(report, indent=2)+"\n")
