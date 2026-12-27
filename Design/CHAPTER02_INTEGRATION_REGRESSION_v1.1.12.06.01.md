# v1.1.12.06.01 — Source integration regression

Baseline: consolidated v1.1.10 notebook byte-identical to the notebook in its consolidated ZIP; working tree reconstructed from available standalone candidate and hotfix/integration overlays through v1.1.12.05. Public VERSION 1.1.10. All 67 prior author confirmations retained. No implementation changes.

## Executed checks

- `python tools/check_book.py --report /tmp/source1206.json`: 14 active chapters, 18 inherited source candidates, zero new; rendered links not checked.
- `node tools/test_chapter02_distance.js`: 25 offsets, straight/extreme routes and invalid inputs passed.
- Addition 156972, components 35049, products 13367 and adaptive grid 2168 assertions passed via corresponding tools/test_chapter02_*.js.
- `python tools/test_chapter02_integration_source.py /path/to/consolidated/Chapter02/vectors.ipynb`: passed structural assertions. 73 cells, only 12/27/34/66 changed, 25 code cells unchanged, notebook metadata identical. 11 checkpoints, 13 examples, 38 output records unchanged. Unique titled lazy frames, matching secure new-tab links and local paths verified. Existing addition/components content recovered after removing new tab (blank-line normalization); products insertion reverses exactly; campsite caption/alt/image preserved. Source classifier reports no fence diagnostics. Native rendering still pending.
- Selected Python unittest modules: check_book (12), reading_metadata (22, 4 skipped), campsite (2), checkpoints (2), coordinate (4), cyclic (1), geometric (2), milestone (1), parallelogram (1), reading_validation (3), release_version (1), right_hand_rule (3), smooth_manim (2), vector_animation (2, 1 skipped), vector_relations (2). Total 60 tests, 5 skips, 55 passed. Broad discovery timed out; no claim of full suite success.

## Blocking source metadata discrepancy

Source conceptual 4633 -> 4590; examples 5188 unchanged; checkpoints 298, assignments 770, reference 312, code lines 1262, outputs 38, examples 13 unchanged. Multimedia 0 -> 79, media blocks 2 -> 6. Cell 12 loses 76 caption words because :caption: option is skipped; cell 66 gains 33 conceptual words because Explore title is not recognized by MEDIA_TITLE. Cells 27/34 conceptual unchanged. Parsed classifier does not explicitly recognize etamu-explore; actual parsed effect unverified. Do not change baseline counts or silently waive discrepancy. Revision registry remains unchanged (2026-12-23). Next .06.02: targeted source and parsed classification tests, count etamu-tab-figure captions as instructional prose, classify explicit Explore wrappers as multimedia, audit all 14 chapters for side effects (including Chapter 1); reconcile actual parsed counts with baseline, preserve existing examples and checkpoints. Avoid broad classifier changes without evidence.

## Environment and remaining gates

Local Python 3.13.5; hosted Ubuntu 24.04/Python 3.11. requirements-build.txt pins jupyter-book 1.0.4, sphinx-external-toc 1.0.1, myst-parser 3.0.1, myst-nb 1.2.0, sphinx-book-theme 1.1.4, jupyter-cache 0.6.1, nbclient 0.7.4. Other dependencies are not fully locked. Local jupyter_book, sphinx, myst_nb, myst_parser, docutils absent; playwright present. No fresh rendered or browser tests this source-only release. Earlier same-origin HTTP navigation was blocked; not retried here. No hosted hotfix confirmation.

Proposed serial gates:
- .06.02 metadata correction and regression; compare source and parsed evidence with exact consolidated baseline; no baseline adjustment without review.
- .06.03 pinned build and native rendering: obtain Python 3.11 environment or author-run nondeploy validation; run source check, jupyter-book build . --all, release_version --check-html, check_book --html, check_reading_validation. Inspect 2.1–2.21 numbering/fragments, static first, captions, alt, images/GIF/glue, 13 examples, 11 checkpoints, no new warnings or links. Retain build log and parsed audit. Existing reading-validation workflow must be inspected for suitability; do not change main deployment gates.
- .06.04 actual same-origin HTTP browser fixtures: 4 activities x 4 widths (320/375/768/1200) x 2 themes; first and repeated tab activation, state retention, iframe height and resize, explicit theme precedence and OS fallback, direct links, keyboard/focus, mouse/touch, outside scroll. Reject wrong origin/source, invalid height and nonparent messages; verify multiple frame independence, no oscillation or clipping. Inline fixtures cannot certify this gate.
- .06.05 complete continuity against exact Git tree or full baseline with deletion manifests; compare all protected notebooks/media/assets/workflows/README and accepted Chapter 1/Preamble, record remaining limitations; prepare author physical mobile and hosted checklist. If unavailable retain as mandatory pending, not pass.
- .07 cumulative deployment candidate only after required evidence or explicit author-approved hosted validation path; successful strict hosted workflow and rendered author acceptance before consolidation. Public VERSION remains 1.1.10 absent explicit authorization.

Deferred Chapter 1 interactive compliance audit retained. No deployment, consolidation, agentic handoff or implementation edits.
