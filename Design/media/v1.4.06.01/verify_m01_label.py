"""Independent rendered-frame equivalence and label-clearance checks."""
import sys
from pathlib import Path
import hashlib
import numpy as np
from PIL import Image

original, corrected = map(Path, sys.argv[1:])
assert hashlib.sha256(original.read_bytes()).hexdigest() == "f11ccb79eb5ea159a53203b354f99baf7a6916ca5c751461369feb316e959b54"
assert hashlib.sha256(corrected.read_bytes()).hexdigest() == "57d67f9bff04d06de66f4320998c21dc653767ee604173a174527ed00122abb5"
with Image.open(original) as a, Image.open(corrected) as b:
    assert a.size == b.size == (1100, 620)
    assert a.n_frames == b.n_frames == 45
    assert a.info["loop"] == b.info["loop"] == 0
    minclear, total = float("inf"), 0
    for i in range(45):
        a.seek(i); b.seek(i)
        assert a.info["duration"] == b.info["duration"], i
        x, y = np.array(a.convert("RGB")), np.array(b.convert("RGB"))
        diff = np.any(x != y, axis=2)
        total += int(diff.sum())
        if i < 11:
            assert not diff.any(), i
            continue
        dx = dy = 0
        if i >= 22:
            shaft = (x[:,:,0] == 105) & (x[:,:,1] == 62) & (x[:,:,2] >= 149) & (x[:,:,2] <= 150)
            yy, xx = np.where(shaft)
            dx, dy = int(xx.min())-537, int(yy.min())-200
        allowed = np.zeros(diff.shape, bool)
        allowed[264+dy:291+dy,605+dx:655+dx] = True
        allowed[236+dy:266+dy,585+dx:635+dx] = True
        assert not np.any(diff & ~allowed), i
        py, px = np.where(diff[236+dy:264+dy,585+dx:635+dx])
        # Distance from the measured shaft centerline, less half its width.
        clearance = np.min((232.5-(11/15)*(px+585-680)-(py+236))/np.sqrt(1+(11/15)**2)-5.5)
        assert clearance > 5, (i, clearance)
        minclear = min(minclear, clearance)
    print(f"45 frame checks, 11 identical opening frames, {total} changed pixels within allowed patches; minimum clearance {minclear:.2f} px.")
