# Chapter 2 interactive standardization inventory — v1.1.11.06.01

## Milestone status v1.2.00

Author confirmed all five final corrective hosted criteria. Source consolidation complete; historic acceptance evidence retained. See ../CHAPTER02_MILESTONE_v1.2.00.md for technical evidence limits and publication boundary. Do not reopen accepted figures or activities without specific authorization.

Baseline: consolidated 1.1.10 plus incremental 1.1.11.01–05.08 archives in order. Source-only inspection; no new browser or physical-device tests. Public VERSION stays 1.1.10.

## Author acceptance of 1.1.11.05.08
All seven explicitly confirmed: primary vectors visible; crimson projection distinguishable; extended projections clear; negative projections intuitive; operand-specific feedback appropriate; cross-product visualization acceptable; desktop and physical mobile dragging acceptable. Preserve accepted products behavior.

## Compliance matrix
P = source evidence consistent or prior author acceptance; R = revision required; V = rendered or runtime verification needed; N/A = not applicable. P is not a new test pass.

| Standard | Distance .02 | Addition .03 | Components .04.03 | Products .05.08 |
|---|---|---|---|---|
| Right-hand compact layout including mobile | R | R | R | P/V |
| Two-decimal feedback | P | P | P | P |
| Synchronized inputs and unrounded state | R (drag state) | R (drag state) | R | P/V |
| Segmented toggles | N/A | R | P | P |
| Direct manipulation | R | R | P | P |
| Quantitative grid | P (1 km) | R | P | P |
| Equal scale | P | P | P | P |
| Persistent drawing nodes | P | R | R | P |
| Frame-coalesced dragging | R | R | R | P |
| Auxiliary geometry and clearance | V | V | V | P/V |
| Tight framing and adjacent instructions | R/V | R/V | R/V | P/V |
| Keyboard, focus, theme, iframe, contrast | V | V | V | V |
| Physical mobile after revisions | Required | Required | Required | Recheck if changed |

## Source findings and implementation contracts
Distance: routeGeometry(h) constrains offset ±3 km, endpoints (0,0) and (6/sqrt(2),6/sqrt(2)), waypoint ((3-h)/sqrt(2),(3+h)/sqrt(2)); persistent path/circle updates and two-decimal km feedback already present. Preserve slider, straight preset, reset h=2 and one-km calibration. Drag waypoint along perpendicular bisector only: h=(y-x)/sqrt(2), clamp ±3; do not move endpoints. Keep exact distance >=6 and straight equality. Distinguish coincident route/displacement.

Addition: solve uses polar components and signed second vector; render reads input values, rebuilds construction group via replaceChildren, and uses operation/method selectors. Existing direction feedback uses one decimal (compliant). Add segmented add/subtract and three construction modes, persistent nodes, exact state independent of rounded fields. Drag A and B with translated B tip mapped relative to A in tail-to-head mode; for subtraction invert displayed -B to recover B. Never drag resultant as independent input. Preserve existing bounds, defaults, cancellation, zero direction undefined, shared resultant across methods. Add numbered 2/1 grid and ensure all translated endpoints fit.

Components: sync writes String(v), render rebuilds drawing group via replaceChildren. Existing stable plot capture, Cartesian/polar toggle, ±8 magnitude constraint and 2/1 grid are accepted. Replace synchronized display with two decimals, retain remembered angle at zero and exact state, reuse nodes and frame-coalesce. Verify full-circle rotation, through-zero, all quadrants, axes and round-trip without rounding drift.

Products: reference implementation uses 29% target, persistent nodes, frame scheduling, automatic selection, magnitude 8, adaptive ±14/16 grid, two-decimal feedback, translucent crimson projection and explicit operands. Preserve accepted cross area and signed direction. Verify actual contrast, narrow-screen input widths, transient corner clearance and pointer cleanup; no speculative redesign.

## Sequenced contracts
| Release | Changes and acceptance gate |
|---|---|
| .06.02 | Scope shared compact layout to Chapter 2 opt-in only; right controls, content-sized inputs, related actions same row, 4–8 px hints; test four widths and themes, no overflow, no Chapter 1 changes. |
| .06.03 | Separate exact state from display; two-decimal synchronized fields, glyphs, segmented toggles, addition 2/1 grid, preserve campsite calibration; test repeated edits and mode changes, zero/negative zero, scale and labels. |
| .06.04 | Add constrained waypoint and input-vector dragging; persistent nodes and frame scheduling for addition/components; preserve accepted products; test pointer mapping, capture, cancel, blur, overlap, translated/subtracted tips, boundary rotation and normal scrolling outside plot. |
| .06.05 | Run existing and new scientific suites; browser matrix 4 widths × 2 themes × 4 activities, keyboard/focus, contrast, annotation clearance, iframe bridge fixtures, node identity and frame coalescing; report actual timings and failures, not inferred passes. Verify hashes of protected assets and notebook outputs. |
| .06.06 | Provide exact standalone HTML and executable previews, require author visual and physical mobile acceptance for changed activities; reconcile records, prepare later integration plan only. No deployment or notebook integration. |

Deferred: audit Chapter 1 interactives against book-wide standards after Chapter 2 development; do not modify accepted Chapter 1 in this series. Preserve all four current activities in this documentation-only release. Full pinned build and hosted acceptance remain later gates.

## v1.1.11.06.02 — Compact layout standardization

Three activities opt into chapter02-compact.css; products and existing shared layout/bridge are unchanged. Feedback moves to right controls; distance actions share a row; component number fields use 72px widths. Graph SVG maximum-height restrictions removed without changing viewBox or physical geometry. Hints have 6px top margin. Control column targets 29%, minimum 138px, maximum content width 230px. Existing JavaScript remains byte-identical.

Verification: Chromium standalone fixtures passed 24/24 (three activities, 320/375/768/1200 CSS px, light/dark); checked horizontal document overflow, right-hand control position, 6px hint gap, visible control heights >=44px, reset click and absence of page errors. Existing Node suites passed: distance 25 offsets plus edge/invalid cases; addition 100000 assertions; components 35049 including pointer mapping; products 13367 plus 2168 grid assertions. These are not exhaustive visual, physical mobile, iframe, or full repository checks. Narrow plots need author readability review. Numerical state, grid and gesture modernization remain .06.03–04. Public VERSION remains 1.1.10. No deployment or integration.

## v1.1.11.06.02.01 — Author-directed layout refinement
Components: complementary feedback, visually hidden accessible legends, two-decimal synchronized fields, edits retain the untouched exact coordinate. Addition: precise number inputs retain original 0–5 magnitude bounds, result row under plot, two-decimal direction, numbered 2-unit major and 1-unit minor grid. Existing construction selectors retained; direct dragging remains deferred. Distance: unchanged SVG and JS, larger feedback and distributed controls. Products unchanged. Standalone Chromium layout fixtures passed 24/24 at 320/375/768/1200 in both themes; existing Node scientific suites passed (100000 addition, 35049 components, 25 distance offsets plus edge cases, 13367 products and 2168 grid assertions). Physical mobile and exhaustive annotation checks remain pending. Public VERSION 1.1.10 unchanged; no notebook integration or deployment.

## v1.1.11.06.02.02 — Direct manipulation
Addition: both input tips draggable in all three constructions, translated origin and subtraction sign accounted for, nearest-tip selection with alternating overlap, exact state and two-decimal display. Distance: waypoint constrained to existing perpendicular offset path and slider increments (0.25 km). Both use SVG coordinate transforms, pointer capture and frame scheduling; addition reuses SVG slots. Direct manipulation moved forward from 06.04; retain performance and exhaustive edge-case audit there. Deferred Chapter 1 audit must assess direct graphical interaction and purposeful sliders. Standalone Chromium: 16 responsive fixtures passed at 320/375/768/1200 in both themes; mouse and emulated touch passed six construction/operation combinations for both vectors and waypoint straight-route gesture. Existing four scientific suites passed. Physical mobile, overlap/zero gesture and exhaustive performance verification pending. VERSION and notebook content unchanged.

### v1.1.11.06.02.03 — Addition magnitude bounds

Both input magnitudes now allow 0–6; resultant maximum 12 in addition and subtraction. Grid remains ±12 with 2-unit major and 1-unit minor ticks; SVG viewBox adds 10 units of framing on each side. Scientific suites passed (addition 156972 assertions, components 35049, distance 25 offsets plus edge cases, products 13367 and grid 2168). Chromium: 12 mouse/emulated-touch construction/operation cases including full-circle A rotation at magnitude 6, maximum resultant and invalid input rejection; eight viewport/theme overflow checks passed. Physical mobile and exhaustive rendered annotation inspection pending. Other activities and public VERSION unchanged.

## v1.1.11.06.03 — Numerical and graphical consistency
Author acceptance of .06.02.03: both magnitudes reach 6; resultant reaches 12; graph utilization improved; arrowheads and labels visible at maximum; both vectors rotate freely at maximum on desktop and physical mobile; all three constructions clear. All six confirmed.

Source audit: distance retains one-km grid, fixed 6 km displacement and two-decimal feedback; products retains adaptive ±14/16 grid, two-decimal feedback, undefined angle and projection for zero reference, and operation buttons. Both assets unchanged. Addition retains ±12 grid, 2/1 ticks and magnitude 6; operation and construction use accessible pressed buttons backed by existing selectors. Components retains ±8 grid, 2/1 ticks, magnitude 8 and Cartesian/polar toggle. Addition and components normalize rounded negative zero, retain exact unedited state, synchronize on blur, and avoid reinterpreting unchanged displayed values. Components synchronizes other fields during valid edits.

Verification: four existing Node suites passed (distance 25 offsets plus edge cases; addition 156972 assertions; components 35049; products 13367 and grid 2168). Standalone Chromium 32/32 width/theme cases at 320,375,768,1200; reset, overflow, no runtime errors; addition precision, negative zero, cancellation and construction buttons; components precision, repeated mode switching preserves endpoint and zero direction. No fresh gesture tests or exhaustive rendered typography/contrast inspection; products editing and exact-state repeated drag checks remain for .06.04–05. Physical mobile final acceptance remains .06.06. Public VERSION 1.1.10 unchanged. No integration or deployment.


## v1.1.11.06.04
All seven author-confirmed criteria for v1.1.11.06.03: two-decimal inputs after editing; Cartesian–polar switching preserves vector; complementary feedback clear; addition operation and construction controls organized; quantitative grids and labels readable; zero-vector and negative-zero feedback appropriate; dragging and compact layouts acceptable.

v1.1.11.06.04: components now reuses SVG slots and coalesces pointer moves per animation frame, flushing final pointer-up; addition skips unchanged SVG attributes and pressed-state writes; distance skips unchanged offsets; products unchanged. Scientific suites passed: distance 25 offsets plus edge cases, addition 156972, components 35049, products 13367 plus 2168 grid assertions. Chromium mouse and emulated touch: components maximum-radius rotation and origin crossing, six addition operation/construction combinations, waypoint straight-route gesture passed. 22 responsive cases passed before timeout; remaining 10 not completed. Single 100-edit synchronous components benchmark: baseline 92.2 ms, 1000 SVG children added and 1000 removed; revised 109.8 ms, zero added or removed. Reduced DOM churn, not demonstrated wall-clock speedup. Dropped frames, physical mobile, scrolling, overlap/zero selection, product gesture regression and exhaustive maximum-magnitude rotation remain pending.


## v1.1.11.06.05 — partial comprehensive regression

All eight .06.04 author criteria confirmed. Fresh 32/32 standalone responsive cases and four scientific suites passed; targeted gestures and products smoke passed. Remaining gates and reproduction details: Design/CHAPTER02_REGRESSION_v1.1.11.06.05.md. Final standalone acceptance draft: Design/CHAPTER02_STANDALONE_ACCEPTANCE_v1.1.11.06.06.md. Do not promote yet. No implementation changes; VERSION 1.1.10.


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


## v1.1.12.01 — Integration planning

Standalone author acceptance 67/67 (52 historical + 15 final). See `Design/CHAPTER02_STANDALONE_ACCEPTANCE_v1.1.11.06.06.md` for exact final criteria. Authoritative integration placement and .02–07 contracts: `Design/FigurePlans/02-interactive-integration.md`. Earlier pending standalone author status superseded. CSS hotfix .06.06.01 included; hosted rerun pending. Chapter 1 audit deferred; public VERSION 1.1.10. Planning only.
