"""Explicit browser inventory; collect all failures without allowing promotion."""
import os
from pathlib import Path
import subprocess
import sys

active = [
    "test_chapter02_compact_browser.py",
    "test_chapter02_products_browser.py",
    "test_chapter02_projection_browser.py",
    "test_code_wrap_browser.py",
    "test_displacement_tangent_browser.py",
    "test_kinematics_slope_browser.py",
    "test_projectile_components_browser.py",
    "test_projectile_range_browser.py",
    "test_relative_frames_browser.py",
    "test_uniform_circular_browser.py",
]
historical = {
    "test_chapter02_consistency05_browser.py": "versioned 1.1.11.06.04 HTML",
    "test_chapter02_consistency_browser.py": "versioned 1.1.11.06.03 HTML",
    "test_chapter02_direct_browser.py": "versioned 1.1.11.06.02.02 HTML",
    "test_chapter02_limits_browser.py": "historical HTML positional argument",
    "test_chapter02_performance_browser.py": "versioned .06.03 and .06.04 HTML",
}
embedded = "test_chapter02_embedded_browser.py"
assert set(active) | set(historical) | {embedded} == {p.name for p in Path("tools").glob("test_*browser.py")}
cases = [[name] for name in active]
cases.append(['test_chapter02_projection053.py'])
cases.append(['test_chapter02_current_consistency.py'])
for activity in ("distance-displacement", "vector-addition", "vector-components", "vector-products"):
    cases.append([embedded, "--activity", activity, "--chromium", os.environ["CHROMIUM_PATH"]])
for theme in ('light', 'dark'):
    cases.append(['test_chapter02_final052.py', 'vector-addition', theme, '--inline'])
    for device in ('mouse', 'touch'):
        cases.append(['test_chapter02_gestures055.py', theme, device])
cases.extend([[name] for name in ('test_chapter02_current_gestures.py','test_chapter02_current_limits.py','test_chapter02_current_direct.py')])
failures = []
for case in cases:
    print("RUN", *case, flush=True)
    try:
        result = subprocess.run([sys.executable, str(Path("tools") / case[0]), *case[1:]], timeout=180)
        if result.returncode:
            failures.append(case)
    except subprocess.TimeoutExpired:
        failures.append(case)
for name, reason in historical.items():
    print("ARCHIVED PROTOTYPE; current replacement coverage required", name, reason, flush=True)
# Do not silently waive historical coverage or current layout failures.
if failures:
    raise SystemExit(f"Browser gate blocked: failures={failures}")
