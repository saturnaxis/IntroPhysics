# Chapter 2 figures — v1.1.07.06.03 hosted acceptance

## v1.1.08 — Accepted combined figure cycle

Author acceptance on December 23, 2026 covers Figures 2.4–2.9, native numbering, mobile readability, all eleven converted checkpoints, computational outputs and reading metadata. Figure 2.6 final centered 80% image width explicitly accepted. Figures 2.1–2.3 retained. v1.1.08.06 was a read-only acceptance audit; no files or separate deployed version. The author confirmed successful deployment of v1.1.08.05. Hosted main run 51491122324, checkout 4b557a1a82c52a7c1841fc2d83e01fb4ba649698, build completed 2026-12-24 02:27:41 UTC (December 23 local). HTML version check returned 1.1.08.05; 14 active chapters, 18 inherited source candidates, zero new, one inherited rendered candidate; 14 complete parsed comparisons and exact published fragments, excluded pages unchanged. Both validation and Pages artifacts uploaded successfully. Deployment completion is author-confirmed, not independently observed in the supplied build-job log. Live screenshot confirms 35 min conceptual reading, 45 min worked-example study, 13 examples and December 23 revision date. The parsed audit gate passed; individual parsed node evidence for this run was not supplied for independent reinspection. Two inherited Chapter 1 MyST warnings (dimensional-analysis, unit-conversion) and Node action deprecations remain maintenance backlog.

This intermediate consolidation changes only VERSION and Design records relative to the accepted candidate. Preserve notebook cells, assets, reading extension, dependency pins, README and strict publication gates. Historical pending statements below describe earlier stages and are superseded by this acceptance record. No push, deployment, tag or official GitHub release performed. Next v1.1.09.01: read-only inventory of baseline Figures 2.10–2.14 and CollegePhysics donor construction tabs, then bounded coordinate-system figure revisions. Preserve both reference targets when planning the 3D merge; audit resulting numbering. Chapter 2 milestone remains v1.2.00.


Use the exact candidate commit on the validation branch first. Do not consolidate until successful main deployment and author visual acceptance are recorded.

1. Build and rendered-link/publication gates succeed; record exact commit, version and workflow logs.
2. Figures 2.1–2.3 and all 21 native labels remain unchanged; references to Figures 2.4–2.6 resolve correctly.
3. Figure 2.4 has exactly one native number and shared caption; static tab opens first, animation second, no duplicate glue output.
4. Poster and MP4 load from published paths; video plays, seeks, pauses, ends on final comparison, does not autoplay, and has accessible controls and label.
5. Desktop/mobile tab navigation, keyboard focus, light/dark presentation and image readability are acceptable; no clipping or horizontal overflow.
6. Figure 2.5 shows two illustrative routes and the same 6 km displacement, with compass, labels and square 1 km grid; stronger vectors and 95% width.
7. Figure 2.6 shows A→C 4.5 km, C→D 1.2 km, D→B 2.7 km, consistent backgrounds and scale; three full-size tabs, one number and caption, labels readable.
8. Captions, alt text, original instructional attribution and generated-artwork credits appear correctly.
9. Parsed reading audit retains all 180 examples (13 in Chapter 2), counts shared instructional caption once, excludes video markup/output, and reconciles node totals; one responsive metadata region per chapter, no native duplicate.
10. All accepted computational outputs, Chapter 1, Preamble and other chapters remain intact. All 11 Chapter 2 checkpoints use the Chapter 1 main-text pattern with collapsed reasoning answers, no margin placement; verify on mobile and desktop.

Evidence requested: build/validation artifacts including parsed reading report, exact commit and version, desktop and mobile screenshots of both tabs and campsite figures, and author playback/visual confirmation.


v1.1.07.06.04: Author confirms all other visual corrections, including checkpoints; Figure 2.6 alone requires approximately 20% smaller maps. Use native unnumbered image directives with 80% width and centered alignment in all three tabs; preserve assets, alt text, shared caption and label. Final viewport fit and hosted workflow evidence remain pending.

## v1.1.08.05 — Geometric figure cumulative candidate

Serial subreleases: v1.1.08.02 adds reproducible static tail-to-head construction; v1.1.08.03 adds Matplotlib GIF and native static-first tab-set; v1.1.08.04 replaces the assigned problem illustration with exact equal-scale vectors (10 cm at 35°, 7 cm at −110°, 8 cm at 30°), without resultants. v1.1.08.05 audits cumulative changes. Figure 2.8 components are illustrative because no numerical values are specified; original external image could not be retrieved for exact visual matching. Preserve D→A→C→B order, original labels, all code cells and outputs. GIF has a held final frame and static alternative; hosted image collection, playback, numbering, caption classification and mobile readability remain pending. Reproduce with `python tools/generate_geometric_figures.py`. Previous v1.1.07 final acceptance remains pending. Next v1.1.08.06 hosted acceptance; no deployment or consolidation.

Local verification: version and notes passed; 49 Python tests, 44 passed and 5 skipped; 3 JS suites passed (6653 science assertions); 14 chapters, 18 inherited source candidates, zero new. Notebook schema valid; only cells 27 and 28 changed relative to .08.01; all code cells identical. Source counts conceptual 4698, examples 5133 (14 additional caption words), checkpoints 298, assignments 765, reference 312, 13 examples. Hosted: verify 2.7 glue, 2.8 static/GIF tabs and final vector closure, 2.9 exact scales and no solution disclosure, 21 labels, caption classification, all prior pending checks.
