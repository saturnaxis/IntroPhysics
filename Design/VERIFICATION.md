# Verification

## v1.0.04 — Disable course narration

Removed 62 standalone narration cells across 11 notebooks; all 14 active notebooks inspected. Chapters 11–13 already had no narration. All retained cells and notebook metadata preserved as JSON objects. Removed 62 narration-only diagnostic entries; 18 distinct legacy entries remain. Shared player files are inert stubs and explicit configuration entries removed. Narration assets are not deleted. Source and rendered narration guards added. Hosted build and browser network checks remain pending; v1.0.03 hosted deployment not independently confirmed.

- Chapter01/units-and-measurement.ipynb: 6 narration cells removed
- Chapter02/vectors.ipynb: 4 narration cells removed
- Chapter03/motion-along-1D.ipynb: 6 narration cells removed
- Chapter04/motion-in-2D-3D.ipynb: 4 narration cells removed
- Chapter05/newtons-laws.ipynb: 7 narration cells removed
- Chapter06/application-of-newtons-laws.ipynb: 4 narration cells removed
- Chapter07/work-kinetic-energy.ipynb: 4 narration cells removed
- Chapter08/potential-energy-conservation.ipynb: 5 narration cells removed
- Chapter09/momentum-collisions.ipynb: 7 narration cells removed
- Chapter10/fixed-axis-rotation.ipynb: 8 narration cells removed
- Chapter11/angular-momentum.ipynb: 0 narration cells removed
- Chapter12/static-equilibrium-elasticity.ipynb: 0 narration cells removed
- Chapter13/gravitation.ipynb: 0 narration cells removed
- Chapter14/fluids.ipynb: 7 narration cells removed

## v1.0.03 — Build validation and source regression checks

Author confirmed successful v1.0.02 build and Pages deployment on 2026-12-21. No hosted log was supplied; this is author confirmation, not an independent browser or log audit.

The source baseline is the supplied archive overlaid with v1.0.02. All 14 active chapter notebooks are validated via the TOC; archived notebooks are excluded. Explicit label and relative HTML media checks are heuristic; the baseline records 83 occurrences across 80 distinct candidates, including omitted narration assets. New or increased source candidates block deployment pending review. Do not regenerate the baseline merely to silence a regression; review and remove resolved entries as chapters are revised. Rendered relative file-link candidates are advisory; external URLs, fragment anchors and root-relative URLs are not tested. Full MyST parsing is performed by the existing hosted build, not the source checker. Existing allow_errors behavior remains unchanged. Build logs and JSON diagnostics are retained by Actions; historical warning comparison awaits hosted logs. No notebook changes are included.

Local checks: run `python tools/check_book.py`, `python tools/release_version.py`, and `python -m unittest discover -s tools -p 'test_check_book.py'`. Hosted build and rendered link results remain pending for this release.

Local v1.0.04 checks: all 14 active notebooks validated; retained cells and metadata compared against original archive; five unit tests passed; version and YAML checks passed; zero new source findings.

## v1.0.05 — Chapter 1 copy corrections

Compared against supplied archive overlaid with v1.0.02–04. Only Chapter 1 markdown source edited; other notebooks, code cells, outputs and metadata preserved. All 14 active chapters validated, 21 existing source candidates and zero new candidates; five unit tests passed. Hosted build and rendered checks pending. See CHAPTER01_COPY_PASS.md for exact edits and deferred issues.
