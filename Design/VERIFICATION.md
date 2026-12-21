# Verification

## v1.0.03 — Build validation and source regression checks

Author confirmed successful v1.0.02 build and Pages deployment on 2026-12-21. No hosted log was supplied; this is author confirmation, not an independent browser or log audit.

The source baseline is the supplied archive overlaid with v1.0.02. All 14 active chapter notebooks are validated via the TOC; archived notebooks are excluded. Explicit label and relative HTML media checks are heuristic; the baseline records 83 occurrences across 80 distinct candidates, including omitted narration assets. New or increased source candidates block deployment pending review. Do not regenerate the baseline merely to silence a regression; review and remove resolved entries as chapters are revised. Rendered relative file-link candidates are advisory; external URLs, fragment anchors and root-relative URLs are not tested. Full MyST parsing is performed by the existing hosted build, not the source checker. Existing allow_errors behavior remains unchanged. Build logs and JSON diagnostics are retained by Actions; historical warning comparison awaits hosted logs. No notebook changes are included.

Local checks: run `python tools/check_book.py`, `python tools/release_version.py`, and `python -m unittest discover -s tools -p 'test_check_book.py'`. Hosted build and rendered link results remain pending for this release.
