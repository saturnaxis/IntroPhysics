# Hosted acceptance — v1.1.12.07.01

Record exact commit SHA, workflow URL, run number, branch and duration. Do not mark any item passed without evidence. Author acceptance and technical evidence are separate.

## Build and metadata
- [ ] Standard main workflow succeeds with approved Python 3.11 and pinned dependencies; source and rendered gates pass; no new source candidates.
- [ ] Review build.log, source-check.json, rendered-check.json and reading-parsed-audit.json for exact commit; execute retained rendered audit against matching build.
- [ ] Execute skipped parsed fixtures in pinned environment; reconcile all 14 chapters, explicitly review Chapter 1 and 2 changes; no silent baseline replacement.
- [ ] Preserve 180 book-wide worked examples, Chapter 2 13 examples, 11 checkpoints, 38 computational outputs; verify visible outputs and animations.
- [ ] Confirm public VERSION 1.1.10 until consolidation; no official milestone release.

## Native rendering
- [ ] Figures 2.1–2.21 retain native numbering, captions, attribution and reference fragments; test links to displacement-path-fig, geometric-construction-example and direction-angle-example.
- [ ] Figure 2.5 static first, interactive second; Figure 2.8 geometric/animated/interactive; Figure 2.10 three static stages/animated/interactive; Figure 2.7 glue and code dropdown intact.
- [ ] Products Explore appears after component equations and before torque; Figures 2.17–2.19 unchanged.
- [ ] All four iframe titles and matching secure standalone links work; no broken assets or unexpected horizontal overflow.

## Embedded behavior (32 fixtures)
For each of four activities at 320, 375, 768, 1200 CSS px in light and dark themes, record pass/fail and evidence for initial activation, repeated switching (where tabs exist), actual height reporting and resize, explicit theme precedence, keyboard focus and controls, direct links, state retention and normal outside-graph scrolling. Test native tabs rather than synthetic substitutes. Products is standalone; tab switching is not applicable there.
- [ ] Distance: fixed 6 km NE, waypoint and slider synchronization, reset.
- [ ] Addition: both operations, three constructions, both vectors magnitude 6, resultant 12, overlap/zero selection and translated origins.
- [ ] Components: Cartesian/polar round trips, magnitude 8, full rotation and origin crossing, two-decimal display with internal precision.
- [ ] Products: both operations, reversal, magnitude 8, signed cross product, projection opacity .70, positive/negative/extended projections, adaptive grid, unchanged-input precision.
- [ ] Physical mobile: continuous dragging and rotation, touch target accessibility, normal scrolling outside graph, no clipping; desktop mouse and keyboard alternatives.
- [ ] Both themes: labels, focus, mathematical typography, auxiliary geometry and contrast remain acceptable.

## Runtime security (controlled matching build)
- [ ] Valid same-origin frame messages resize only intended visible frame; reject wrong origin/source/type, invalid/nonfinite/nonpositive height; enforce 10000 px cap.
- [ ] Child rejects wrong origin/source/type and unsupported theme; legitimate parent theme propagates.
- [ ] Confirm state survives actual tab switching, not merely iframe element persistence. Record console errors and any failed cases.

## Final decision
- [ ] Verify complete candidate tree against intended upload, including deletion instructions and protected files; review actual Git diff.
- [ ] Confirm isolated validation branch skipped by author; omit its workflow from candidate, delete it manually only if previously uploaded. Retain rendered audit script and existing main gates.
- [ ] Resolve blocking defects and obtain explicit author acceptance before consolidation. Unavailable evidence remains pending, not passed.

