# v1.1.12.06.03 — Pinned build and native rendering

Local Python 3.13.5; Python 3.11 and JupyterBook executable unavailable. Offline installation with `python -m pip install --no-index -r requirements-build.txt` failed: no matching distribution for jupyter-book==1.0.4. `jupyter-book build . --all` failed before execution (command not found). No dependency substitutions. Full source validation passed: 14 chapters, 18 inherited candidates, zero new. Reading tests: 23 passed, 5 skipped (approved parsed dependencies unavailable); source tests: 12 passed. Source integration audit against reconstructed consolidated notebook passed all four cells, conceptual 4893 vs 4893, examples 5188, outputs 38, 13 examples unchanged. No new parsed or rendered evidence.

## Isolated hosted pathway

Create branch `chapter02-integration-validation` from the exact candidate tree, apply this archive there, push and run **Chapter 2 integration validation (no deployment)**. Do not merge or manually run the Pages workflow. The new workflow uses read-only permissions, exact SHA checkout, Ubuntu 24.04, Python 3.11 and unchanged requirements-build.txt. It reuses the existing reading-validation commands and adds rendered activity asset/ID and reading comparison checks. Download the diagnostics, parsed audit and rendered HTML artifacts; record commit and run ID. Existing Pages and reading-validation workflows remain unchanged. A successful validation is not author acceptance or permission to deploy.

## Required review before progression

- Review all 14 source/parsed comparisons and evidence, especially Chapter 1 conceptual source 6157→6148 (45 min unchanged) and Chapter 2 corrected source 4893 (35 min), 5188 example words (45 min). Historical accepted parsed Chapter 1 conceptual 6390 and Chapter 2 4730 are from v1.1.06.25.07, not consolidated v1.1.10. Do not treat historical differences as integration-only deltas. Obtain a matching consolidated v1.1.10 parsed build if attribution requires it. Inspect caption nodes and Explore ancestry; explicitly approve any published estimate change. No baseline updates in this release.
- Inspect rendered Figures 2.1–2.21, original captions/credits, reference links and fragments, default static tabs and existing animations. Verify 13 examples, 11 checkpoints and computational outputs; source continuity is not rendered proof.
- Serve rendered artifact over local HTTP for v1.1.12.06.04: four activities × four widths (320,375,768,1200) × two themes. Verify lazy activation, repeated switching/state, resizing, explicit theme precedence, valid and invalid message origin/source/height, direct links, keyboard and touch, normal scrolling. Require physical mobile author review. No browser gate claimed here.
- v1.1.12.06.05: reconcile complete Git-tree continuity, diagnostics and acceptance checklist. v1.1.12.07: author-controlled candidate upload only after gates pass.

All 67 prior author criteria retained. Public VERSION 1.1.10. No notebook, interactive, baseline, dependency or deployment workflow changes. Hosted workflow and rendered audit not executed locally; no deployment, consolidation or handoff.
