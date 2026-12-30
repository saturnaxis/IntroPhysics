# Chapter 4 final acceptance — v1.3.12

2026-12-30. Public VERSION remains 1.3.00. Documentation-only acceptance; no deployment, publication or consolidation.

## Hosted evidence

Workflow [52829865205](https://github.com/saturnaxis/IntroPhysics/actions/runs/52829865205), main commit `7d132328eb73e81b1e65f0adec02d5b6c59d44c2`, tree `482476e8eafb8b0db55215160e5fb3a04b68a702`. Build and deploy successful; milestone skipped. Diagnostic artifact 18274635162 downloaded and CRC verified; four reports inspected. Source and rendered checks each show 18 inherited source findings and zero new. Rendered candidate: Chapter10/fixed-axis-rotation.html | iframe_figures/figure_2.html (1). Chapter 4 parsed reading estimate 30 conceptual + 35 example minutes; 13 examples in source and parsed, no source diagnostics. Parsed/source word counts: conceptual 3758/3761, examples 4113/4185, checkpoints 412/412, assignments 668/668, multimedia 307/307.

## Acceptance reconciliation

Author explicitly confirms all 15 hosted checklist criteria on 2026-12-30: both themes and neutral canvases, expanded/collapsed navigation, mobile/zoom, clipping/overlap/scrollbars, I03 drag height, resize height, tab/theme synchronization, keyboard/focus/touch, contrast, reduced motion, hidden-document pause/no restart, CSS-hidden tab behavior, strict hosted build, exact candidate and preservation. These are author confirmations, not an independently repeated browser matrix. All five interactive visual approvals retained; I02/I04/I05 authorized lifecycle changes retained. Historical pending statements in prior release entries are superseded by this disposition, not erased.

Four-section organization, 13 worked examples, nine checkpoints, six Watch videos, seven in-class and six homework exercises retained from accepted development. Accepted static artwork and computational plots, three Manim animations and two GIF animations, five primary interactives retained; optional I06 deferred. Registry and all instructional files unchanged. Prior local regression evidence: 30 Python tests plus 27 subtests, 18 JS suites, 133701 scientific states; hosted workflow does not independently rerun the full browser matrix.

## Exact-source scope and milestone blocker

Reconstructed archive contains 560 files; hosted tree contains 544 blobs. Git tree fingerprints match for Chapter04 (65 files, `49d9f0d4d9bcd057143a5f43c2e62674624e34b9`), Design (102, `798900ee61954b4b2dc55421c65ddbc592f3435f`), _static (72, `c51c600be6ddfe22eea88877ef28ed27fcee3b6b`), tools (156, `52aa04ad63eb696707bd953c3c2af3c4761e1151`), .github, Chapters 1,3,5–14 and Movie_review. Tree comparison assumes ordinary 100644 file modes. Differences: hosted Chapter02 contains two additional files figures/vector-relations.mp4 and figures/vector-relations-poster.png; Preamble/course-faq.md differs; hosted _ext contains a tracked responsive_video.pyc absent locally; local scripts directory contains 19 legacy files absent hosted. Root files differing: .nojekyll, LICENSE.md, _toc.yml, conf.py, environment.yml, home.md, render_environment.yml. Other root files match. Do not silently overwrite, delete or resurrect any of these files. Chapter 4 acceptance is supported; full repository equivalence is NOT certified. Reconcile against exact hosted tree before milestone consolidation, retaining author-approved hosted content and reviewing legacy cleanup. This documentation patch does not resolve those differences.

## Separate maintenance findings

Four build warnings: Chapter01 missing dimensional-analysis and unit-conversion targets; Chapter03 missing Chapter02 algebra-of-vectors-in-1d anchor; Chapter03/figures/illustrations/README.md not in toctree. Chapter10 rendered iframe candidate noted above. Node runtime deprecation notices. No Chapter 4 warning. No corrective changes authorized to earlier chapters.

## Disposition

Chapter 4 instructional and visual acceptance recorded, hosted build and Chapter 4 source verified. Full repository reconciliation remains a milestone prerequisite. No independent hosted browser rerun or published Pages artifact byte audit performed. No GitHub changes made.


## v1.4.00 — Chapter 4: Motion in Two and Three Dimensions milestone

Consolidates v1.3.12 acceptance on exact hosted commit `7d132328eb73e81b1e65f0adec02d5b6c59d44c2` (544 blobs; verified Git tree `482476e8eafb8b0db55215160e5fb3a04b68a702`). Four sections, 13 worked examples, nine checkpoints, six Watch videos, seven in-class and six homework exercises, accepted figures and computational plots, three Manim and two GIF animations, five primary interactives. All 15 hosted criteria author-confirmed; workflow 52829865205 successful. Optional wind interactive deferred. All instructional bytes, registry and workflows preserved from hosted source. Historical archive discrepancies resolved by retaining hosted files, including both Chapter 2 animation assets and hosted FAQ/root files; 19 absent legacy scripts not restored. Removed one tracked Python cache and ignored future caches. README retained. Historical pending entries superseded by final acceptance. Four earlier-chapter warnings and one inherited rendered link candidate remain maintenance backlog. No deployment or official release performed; milestone commit requires normal strict hosted validation before tagging. Next: Chapter 5 read-only inventory.
