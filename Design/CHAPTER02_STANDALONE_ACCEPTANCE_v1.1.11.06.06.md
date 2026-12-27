# v1.1.11.06.06 final standalone acceptance checklist (draft; gated)

- [ ] Close or explicitly disposition all open automated gates in CHAPTER02_REGRESSION_v1.1.11.06.05.md.
- [ ] All four activities retain accepted scientific configurations and quantitative grids.
- [ ] All direct manipulation works on desktop and physical mobile, including extreme and zero configurations.
- [ ] Numerical feedback and editing retain exact state and two-decimal presentation.
- [ ] Controls, typography, contrast, annotation clearance and keyboard accessibility are acceptable in both themes.
- [ ] Normal scrolling outside graph and stable grid during gestures.
- [ ] Standalone assets and repository continuity verified; public VERSION 1.1.10 unchanged.
- [ ] Explicit author approval before notebook integration.


## v1.1.11.06.05.01

Fresh evidence and remaining gates: Design/CHAPTER02_REGRESSION_v1.1.11.06.05.01.md. Corrected repository-source fixture inlining; 32/32 responsive, eight products gesture batches, 24 addition touch rotation cases passed. Final acceptance remains gated; no implementation changes.


## v1.1.11.06.05.02 verification update

Prior .05.01 scientific, responsive and products evidence retained; no implementation assets modified. VERSION 1.1.10.

- Fresh Chromium inline fixtures: 24/24 independent full-circle mouse rotations at magnitude 6, both vectors, all constructions, both operations and themes at 768 px; checked magnitude and angle every 30 degrees.
- 12/12 coincident zero-vector mouse departure cases, all constructions, operations and themes. This establishes movement of at least one vector, not alternating selection or touch coverage.
- Actual HTTP iframe navigation blocked by browser administrator policy in all eight activity/theme attempts. Not an application failure. Runner supports inline fallback; full iframe continuity remains open.
- Products projection opacity .48 yields calculated contrast 2.32:1 light and 2.43:1 dark against declared backgrounds, below 3:1 graphical target. Opaque construction lines remain; evaluate complete rendered geometry and higher opacity in targeted corrective subrelease before altering accepted artwork.
- Sustained frame delivery, dropped frames, exhaustive editing, automated scrolling, keyboard audit, rendered typography, extreme annotation clearance, complete composited contrast and full repository continuity remain open. Final standalone acceptance not ready.

Reproduce: `python tools/test_chapter02_final052.py vector-addition light --inline` and separately dark. Omit --inline for same-origin iframe fixture on a browser permitting local HTTP. The iframe fixture is not a full Sphinx parent integration test.


# v1.1.11.06.05.03 — Projection contrast correction

Public VERSION remains 1.1.10. Only products JS stroke-opacity changed from .48 to .70. Light contrast 2.323 → 3.429; dark 2.431 → 3.691 against actual computed body backgrounds. Primary vector paths remain opaque above projection. No scientific or layout changes.

Fresh tests: node tools/test_chapter02_products.js (13,367 product and 2,168 grid assertions); python tools/test_chapter02_products_batch051.py 375 light and dark (both passed); python tools/test_chapter02_projection053.py (both themes, positive extension, negative projection and zero projection passed). Computed contrast does not establish all pixel-level overlap contrast. Targeted author visual acceptance pending. Remaining .05.02 gates retained for .05.04, including iframe continuity, sustained frame delivery, exhaustive editing, scrolling, keyboard and rendered clearance. No deployment or integration.


## v1.1.11.06.05.04 — partial verification

Six projection acceptance criteria confirmed. Four scientific suites and eight isolated iframe initialization/reset/keyboard smoke fixtures passed; 11 protected archive members identical. Same-origin bridge messaging and remaining technical gates are open; see `Design/CHAPTER02_REGRESSION_v1.1.11.06.05.04.md`. Final standalone acceptance remains gated.


## v1.1.11.06.05.05 — Gesture and precision verification

Fresh Chromium inline repository-JavaScript fixtures at 768 CSS px: 24/24 configuration batches passed (three constructions, two operations, two themes, mouse and emulated touch). Each batch checks four successive selections at coincident zero tips and coincident nonzero displayed tips (tail-to-head uses nonzero A and zero B), 10 cycles of re-entering displayed numerical values, and two drag/re-entry sequences. Exact SVG endpoint attributes remain unchanged by re-entry. This establishes targeted precision preservation, not exhaustive arbitrary numerical edits or all viewport/device combinations. External linked styles were not inlined by this runner; full responsive styling is covered by earlier evidence, not this test. No implementation assets changed. VERSION 1.1.10. Prior evidence retained. Remaining: exhaustive numerical precision across activities, keyboard/visible focus, rendered typography and extreme clearance, composited intersections, sustained frame delivery, outside-graph scrolling, same-origin iframe messaging and full repository continuity. No deployment or integration. Next: v1.1.11.06.05.06 accessibility and presentation.

## v1.1.11.06.05.06 — Accessibility and presentation

Fresh Chromium fixtures used actual repository HTML with linked CSS and JS inlined. All 16 activity/theme/viewport combinations (375 and 1200 CSS px) completed. Initial Tab order matched visible DOM controls; all focused controls had nonempty DOM-derived names and computed visible outlines. All 36 segmented button activations via Space selected the requested option. Enter activated reset; keyboard input editing and range End exercised. No runtime errors or horizontal document overflow. These are smoke checks, not a screen-reader audit or exhaustive keyboard state verification. Screenshots capture default and maximum-input states. Mobile contact sheet inspection shows narrow plots and wrapped magnitude labels in components/products; retain accepted layout pending targeted author review. Extreme addition case is cancellation, not maximum resultant; products case is parallel, not exhaustive intersections. Full annotation clearance, composited intersection contrast, focus contrast and exhaustive mathematical typography remain open. No implementation changes; prior evidence retained. Public VERSION 1.1.10. Next: targeted presentation checks and remaining performance gates; standalone acceptance not unconditional.


## v1.1.11.06.05.07 — Performance and scrolling

Eight Chromium batches at 768 CSS px, both themes, actual inlined assets. Real mouse down/up with synthetic pointer moves at 17 ms intervals (120 moves); not a physical device benchmark. Callback durations exclude paint; missed frames estimated from median rAF interval, not compositor telemetry. Mutation counts include text node replacements. All eight outside-graph CDP touch swipes scrolled a padded fixture. Focus outline/background contrast calculated from observed colors: light 6.84:1, dark 9.60:1; not exhaustive focus adjacency. Eleven notebook/media members in consolidated v1.1.10 archive byte-identical. Full repository baseline not established. No implementation changes.

| Activity | Theme | Frames | Estimated missed | Mean callback ms | Max ms | Added/removed nodes | Scroll px |
|---|---|---:|---:|---:|---:|---:|---:|
| distance-displacement | light | 128 | 0 | 0.27 | 3.10 | 56/56 | 449 |
| distance-displacement | dark | 129 | 2 | 0.51 | 32.40 | 56/56 | 335 |
| vector-addition | light | 130 | 0 | 0.89 | 4.50 | 360/360 | 471 |
| vector-addition | dark | 130 | 0 | 0.86 | 5.80 | 357/357 | 448 |
| vector-components | light | 131 | 0 | 0.67 | 1.40 | 480/480 | 335 |
| vector-components | dark | 130 | 0 | 0.77 | 4.40 | 480/480 | 458 |
| vector-products | light | 129 | 0 | 0.75 | 4.70 | 90/66 | 475 |
| vector-products | dark | 128 | 0 | 0.68 | 6.90 | 90/66 | 472 |

Outstanding: exhaustive numerical precision across activities, extreme annotation clearance, mathematical typography, graphical intersection contrast against actual adjacent pixels, full repository continuity and same-origin iframe bridge. One dark distance callback exceeded a nominal 16.7 ms frame budget; repeat on physical hardware before diagnosing a defect. Node counts do not establish SVG element reconstruction because text nodes are included. Prior evidence retained. Standalone acceptance remains conditional. VERSION 1.1.10.


# v1.1.11.06.06 — Conditional standalone candidate

Reconstructed v1.1.10 from milestone and consolidated overlays, then all 31 interactive changed-files archives through .05.07. No deletion manifest replay or live Git tree comparison. 76 protected baseline files (notebooks, figure/media directories, workflows, README and VERSION) byte-identical. Public VERSION 1.1.10.

Prior author records retained: .02 five criteria; .03 six; .04.03 seven physical mobile; .05.08 seven; .06.02.03 six; .06.03 seven; .06.04 eight; .06.05.03 six. These are historical acceptances, not approval of the new products correction. See 02-interactives.md and earlier regression records for individual criteria.

Fresh Node suites: distance 25 offsets plus edge cases; addition 156972; components 35049; products 13367 plus grid 2168. Targeted Chromium fixtures: 16/16 at 375 and 1200 CSS px, both themes, actual linked assets inlined. Five cycles of re-entering synchronized number fields preserve SVG markup (distance has no number fields; this is a no-op control). Selected extreme states have no text bounding boxes outside SVG. This is not a proof of collision-free labels or exhaustive editing. Rendered DOM text captured; glyph appearance not independently certified.

Defects found in products: re-entering rounded values changed geometry; y label exceeded SVG bounds. Corrected only products JS: unchanged formatted inputs preserve state, y label baseline 12→18. All 16 targeted fixtures passed after correction. Projection .70 unchanged; positive/negative/zero regression passed, background contrast 3.429 light and 3.691 dark. Pixel-level intersection contrast remains unverified. Targeted author acceptance of products correction required before final sign-off.

Nonblocking limitations proposed for author disposition: exhaustive arbitrary editing, all possible annotation intersections, screen-reader audit, physical-device frame timing. Earlier performance, responsive and gesture evidence retained. Mandatory integration gates: actual same-origin iframe messaging, height/theme synchronization, static-first tabs and native numbering, pinned build and hosted regression, complete source-tree continuity including deletion manifests. No deployment or integration.

## Final author acceptance — v1.1.11.06.06

- [ ] Distance: fixed 6 km northeast displacement, waypoint/slider, straight route and reset.
- [ ] Addition: all three methods, both operations, magnitude 6 each, resultant 12, overlapping/zero tips and dragging.
- [ ] Components: Cartesian/polar switching, two-decimal inputs, quadrant/zero feedback, continuous rotation and drag through origin.
- [ ] Products: corrected unchanged-input precision and y-axis clearance, dot projection, cross area/direction, reversal, magnitude 8, adaptive grid.
- [ ] All four: compact controls, readable math, labels and contrast in both themes at desktop and physical mobile sizes.
- [ ] All four: keyboard alternatives, reset, outside-graph scrolling and stable drag behavior.
- [ ] Accept documented standalone limitations or request targeted corrections.
- [ ] Explicitly authorize subsequent notebook integration; same-origin bridge and full build remain mandatory.


### Final author acceptance — 15/15 confirmed

Distance versus displacement:
- [x] Fixed 6 km northeast displacement remains correct.
- [x] Waypoint dragging, slider synchronization and reset remain acceptable.

Vector addition and subtraction:
- [x] All three construction methods and both operations remain clear.
- [x] Both vectors reach magnitude 6 and the resultant reaches 12.
- [x] Overlapping and zero-vector dragging remain acceptable.

Components and direction angles:
- [x] Cartesian–polar switching preserves the vector.
- [x] Two-decimal numerical feedback remains appropriate.
- [x] Continuous dragging and rotation remain acceptable.

Dot and cross products:
- [x] Re-entering unchanged displayed values preserves the vector.
- [x] The corrected y-axis label is fully visible.
- [x] Projection, cross-product geometry and operand reversal remain acceptable.
- [x] Desktop and physical mobile dragging remain acceptable.

Overall standalone acceptance:
- [x] Controls, mathematical labels and contrast are acceptable in both themes.
- [x] Keyboard alternatives, reset and normal page scrolling remain acceptable.
- [x] The documented standalone verification limitations are acceptable.

Historical criteria retained: .02 5; .03 6; .04.03 7; .05.08 7; .06.02.03 6; .06.03 7; .06.04 8; .06.05.03 6. Total 52 + 15 = 67 confirmations (not independent test cases). Author acceptance does not certify iframe integration. CSS isolation hotfix .06.06.01 included; hosted rerun evidence not supplied.

This supersedes the earlier unchecked draft and conditional author status; historical evidence remains unchanged.
