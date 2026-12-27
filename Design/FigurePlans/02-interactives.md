# Chapter 2 interactive development — v1.1.11

## Milestone status v1.2.00

Author confirmed all five final corrective hosted criteria. Source consolidation complete; historic acceptance evidence retained. See ../CHAPTER02_MILESTONE_v1.2.00.md for technical evidence limits and publication boundary. Do not reopen accepted figures or activities without specific authorization.

Baseline: accepted consolidated v1.1.10. Four core activities approved in CHAPTER02_DEVELOPMENT_MAP.md. The following serial implementation sequence is proposed; confirm inventory before modifying instruction. No PhET. Prefer local JS and existing bridge/layout infrastructure; evaluate oPhysics or CollegePhysics donors only if they satisfy the exact learning objective and accessibility/provenance requirements.

| Subrelease | Scope | Acceptance contract |
|---|---|---|
| 1.1.11.01 | Read-only inventory and implementation contracts | Locate existing figure directives, tabs, captions, native labels, donor opportunities and reusable Chapter 1 infrastructure; freeze accepted assets; identify publication and iframe sizing requirements. |
| 1.1.11.02 | Distance versus displacement, 2.5–2.6 | Vary route with fixed endpoints; show path length and unchanged displacement, consistent calibrated units; reset; test straight route and detours. Pair with 2.5 if equivalent; do not duplicate native numbering. |
| 1.1.11.03 | Vector addition/subtraction, 2.7–2.8 | Change two vectors; compare tail-to-head, parallelogram and components; subtraction reverses second vector; verify zero, parallel, antiparallel and general cases. Preserve 2.7 glue and code dropdown. |
| 1.1.11.04 | Components and direction, 2.10–2.12 | Change magnitude/direction or Cartesian components; show signed projections and polar representation; test axes, quadrants, negative angles and zero-vector undefined direction. Preserve existing GIFs and static views. |
| 1.1.11.05 | Dot and cross products, 2.4 section | Vary included angle and magnitudes; show signed projection and perpendicular product, distinguish scalar/vector units; test 0, 90, 180 degrees, reversed order and zero inputs. No assigned-problem solutions. |
| 1.1.11.06 | Local activity audit and candidate | Verify science, keyboard, reset, responsive sizing, theme, direct links, no duplicate IDs, no new numbering or reading-classification regressions; package cumulative candidate for author review. |
| 1.1.12 | Integration and hosted acceptance | Integrate approved activities with static-first figure tab-sets where equivalent; standalone Explore otherwise; preserve all accepted static figures and media; author-controlled deployment and acceptance before consolidation. |

## Shared contracts

Static instruction must remain complete without JavaScript. Use compact labeled controls, keyboard access, visible focus, reset, direct new-tab links, responsive iframe bridge and explicit theme precedence. Reuse existing etamu-tab-figure infrastructure only after checking native numbering and caption behavior; never add a second number to an equivalent interactive. Keep existing static/animated tabs and labels. Use exact vector geometry, meaningful precision, clear annotations at reduced widths, and no unnecessary complexity. Tests cover scientific invariants and edge cases, control behavior, theme and responsive browser fixtures where available. Run source, Python, JS and pinned rendered gates without weakening them. Preserve Chapter 1, Preamble, all other chapters, README, numerical outputs, 13 worked examples and 11 checkpoints. Reading estimates remain subject to parsed reconciliation if instructional prose changes. Torque-specific activity optional only after pedagogical justification. Instant only; explicit permission before handoff; no deployment or official release without authorization.

## v1.1.11.01 — Source inventory and implementation contracts

Planning-only release; public VERSION remains 1.1.10. Source inventory verified against all 37 entries in the consolidated archive. No notebook, asset, runtime, workflow or test changes. Cell indices below are zero-based in Chapter02/vectors.ipynb.

### Integration inventory

| Activity | Target | Preservation and integration decision |
|---|---|---|
| Distance | cell 12, displacement-path-fig (2.5), figure-md | Convert only this wrapper during 1.1.12 to etamu-tab-figure with static map first, Interactive last; preserve label, alt, width and credit. Cell 14 displacement-example-fig (2.6) retains three existing tabs. |
| Addition | cell 27, geometric-construction-example (2.8) | Append Interactive after Geometric construction and Animated construction during integration. Caption must distinguish four-vector static fixture from two-vector activity. If scope cannot be reconciled without changing caption meaning, use standalone Explore adjacent. Cell 25 parallelogram-example (2.7), glue parallelogram-construction and code dropdown untouched. |
| Components | cell 34, direction-angle-example (2.10) | Append Interactive after three static stages and Animated construction. Keep quadrant-example (cell 36) and polar-example (cell 39) including all four polar tabs unchanged. |
| Products | section 2.4, cell 65 cross-product-fig (2.17) | Prefer standalone Explore after cross-product explanation and before assigned applications; combined dot/cross scope exceeds the existing caption. Preserve right-hand-rule and cross-unit-vectors. No extra figure number. |

All .02–.05 releases implement standalone local assets and tests only; notebook integration belongs to .12. .06 is the local asset candidate, not a deployed chapter. Retain static-first defaults, captions outside tabs, one native figure target, existing media and source order. Verify native numref and fragment links in pinned build before integration acceptance. Do not merge figures or add aliases.

### Reusable infrastructure and donor decisions

Eight Chapter 1 HTML/JS pairs: order-of-magnitude, falling-models, si-prefixes, unit-conversion, dimensional-analysis, accuracy-precision, significant-figures, ruler-reading. Accuracy/precision is a useful SVG/control pattern. Use local HTML with lang=en, viewport, html.etamu-activity-document, main#etamu-activity, same-basename deferred JS, layout.css and bridge.js. Scoped shared CSS stacks below 600px. Parent _static/etamu-explore.js checks origin and frame source, ignores hidden/zero-width frames, caps height at 10000px and refreshes on load, ResizeObserver, change and theme changes. Child bridge reports root height and accepts only same-origin parent layout messages; file:// cannot exercise messaging. Test over HTTP, including initially hidden lazy iframe and repeated tab activation. Explicit book theme overrides OS preference; standalone follows OS. Direct link class etamu-activity-link, target=_blank, rel=noopener noreferrer, matching iframe URL; iframe class etamu-interactive, meaningful title and loading=lazy. Use the existing Chapter 1 Explore template. _ext/etamu_tab_figure.py registers one native figure target; its explicit SVG publication directive is Chapter01-only, so do not use it for Chapter02 PNGs.

CollegePhysics Chapter03/2D-kinematics.html public text inspected: static/animated head-to-tail and component constructions are relevant conceptual donors; the Vector Components GeoGebra activity is attributed to oPhysics. Reuse pedagogical patterns, not donor assets. Existing Design/CHAPTER01_SIMULATION_AUDIT.md records nonprofit educational permission, not blanket source redistribution. Current oPhysics direct catalog and simulation controls/license were not independently verified; no external embed approved. Local JS is preferred for exact signed angles, shared state, accessible controls and deterministic tests. No PhET, network dependencies or new framework.

### .02 — distance-displacement.html/js

Use a calibrated schematic grid, optionally the existing unannotated campsite background only if the exact similarity transform in 02-campsite-calibration.md can be reproduced without altering accepted assets. Fixed A=(0,0), B=(6/sqrt(2),6/sqrt(2)) km. Route via midpoint plus perpendicular offset h in [-3,3] km, step 0.25, default 2; straight route preset h=0. Show route segments, distinct straight displacement, distance=2*hypot(3,h), displacement=6 km, direction NE, excess distance. Reset restores default. No implied surveyed trail length. Optional backtracking preset A,C,D,B uses 4.5,3.3,6 km along same unit vector; distance 8.4 km, displacement 6 km. Test h=0 (6), h=±3 (sqrt(72)), symmetry, distance>=6, fixed endpoints, reset and keyboard. Equal scale and consistent compass. Prompt: change route, predict what remains unchanged.

### .03 — vector-addition.html/js

Two illustrative vectors, not assignment values. A magnitude 4, angle 0; B magnitude 3, angle 90; ranges 0–5 step .25 and -180–180 step 5 degrees. Operation +/− and construction selector (tail-to-head, parallelogram, components). Use one shared state; B effective sign reverses only in subtraction; preserve original B label and show -B explicitly. Result components and magnitude, signed atan2 direction; zero resultant direction undefined. Fixed equal-scale axes covering ±10 plus label margin. Dashed translated sides, open arrows, zero vectors as points. Test default (4,3), subtraction (4,-3), parallel/antiparallel, equal cancellation, zero inputs, commutativity of addition, noncommutativity of subtraction, same result across views. Reset restores all controls. Prompt: predict how reversal changes the resultant.

### .04 — vector-components.html/js

Single vector, default (4,3) units, magnitude 5, angle atan2(3,4). Input mode Cartesian (each component -5..5 step .25) or polar (magnitude 0..sqrt(50), angle -180..180; numeric precision sufficient to retain exact state). Switching modes must not quantize the underlying vector; allow Cartesian bounds ±sqrt(50) or wider to cover polar domain, with consistent validation. Display signed projections, magnitude and angle measured from +x; optional polar basis overlay only for nonzero radius. atan2, signed angle convention (-180,180], zero vector direction and radial/transverse basis undefined. Test all four quadrants, axes, zero, negative angles, round-trip and mode switches; no division by zero or negative zero display. Fixed equal scale, no changing axis origin. Prompt: predict signs before changing quadrant.

### .05 — vector-products.html/js

Planar A along +x, B at signed relative angle -180..180 degrees, magnitude sliders 0..5 step .25, default A=3, B=4, angle=60. Dimensionless illustrative vectors (products dimensionless); if physical units later used, product units must be multiplied. Dot scalar AB cos(theta), signed projection of B onto A when A nonzero; cross vector AB sin(theta) k with explicit out-of-page/in-page symbols and labels, not a misleading planar arrow. Order swap changes cross sign, not dot; projection recomputed for chosen first vector. Included unsigned angle shown separately from signed rotation. Zero input makes angle undefined and both products zero; projection onto zero vector undefined. Test 0, ±90, ±180, 60, swap, zero inputs, dot symmetry, cross antisymmetry, perpendicularity and magnitude identity. Reset restores order and controls. Prompt: predict sign and direction before swapping. No dog or wrench assignment values; no torque activity in this cycle.

### .06 — local candidate and .12 integration gates

Each activity: deterministic pure science functions independently tested in Node, finite input validation, tolerance 1e-9 for fixtures, no NaN/Infinity, exact zeros near cardinal angles, no rounded intermediate state. Native labeled controls with keyboard operation, visible focus, reset, no drag-only actions, SVG title/desc and text equivalents for numerical outputs; avoid live announcements on every slider tick. Color is redundant with text/line style. Test 320/375/768/1200px standalone and embedded, both explicit themes and OS fallback, no horizontal overflow or clipping, no console errors, direct link, reset and tab activation. Browser evidence must be recorded separately from source checks. If browser unavailable, leave acceptance pending. No remote dependencies.

Existing check_book.py check_chapter1_media requires exactly eight Chapter 1 frames and matching links and verifies source/published dependencies byte-for-byte. Preserve this gate; add analogous Chapter 2 four-activity gate during integration, not by relaxing Chapter 1 counts. Extend tests for source CSS isolation, actual initialized controls, matching published assets, native labels and parsed reading classification. Run existing Python/JS/source and pinned build gates. Compare notebook bytes until integration; after integration compare all code cells and outputs, 13 examples, 11 checkpoints, native labels and accepted media hashes. Keep 35/45 min reading estimates subject to parsed reconciliation; do not silently alter registry. No deployment or official release until author approval. Inherited warnings, 18 source candidates, Chapter10 link and alias investigation remain backlog.

## v1.1.11.02 — Standalone distance versus displacement

Implemented `_static/interactives/distance-displacement.html` and `.js` using existing layout.css and bridge.js unchanged. Fixed A=(0,0), B=(6/sqrt(2),6/sqrt(2)) km; waypoint midpoint plus perpendicular offset h, -3 to 3 km in 0.25 km steps, default 2. Distance calculated from both segment lengths; displacement 6 km northeast; excess distance displayed. Straight preset and reset, native labeled slider, keyboard focus, SVG description, redundant dashed/solid encoding. Schematic grid chosen instead of photographic background: arbitrary detours need not follow painted trails; the existing calibration and artwork are preserved. Optional backtracking preset deferred. No notebook integration or public version change.

Verification: Node test covers all 25 offsets, symmetry, endpoint invariants, straight/extreme routes and invalid inputs; campsite calibration passed. Python 60 tests, 55 passed, 5 skipped; existing three Chapter 1 JS suites passed (6653 science assertions); source validation 14 chapters, 18 inherited candidates, zero new. Chromium inline fixture (exact HTML with local CSS/JS inlined) passed 8 cases at 320/375/768/1200 px in OS light/dark: initialization, straight preset, keyboard End, reset, no horizontal overflow or page errors. Local file and HTTP navigation blocked by administrator; actual iframe messaging, explicit parent theme, published asset loading and pinned book build remain pending. Preview screenshot at 768 px inspected. Next .03 vector addition; integration deferred to .12.


## v1.1.11.03 — Standalone vector addition and subtraction

Public VERSION remains 1.1.10. Author accepted all five v1.1.11.02 criteria: distance/displacement distinction; fixed endpoints and square grid; compact controls and numerical feedback; straight-route preset and reset; schematic presentation appropriate for Figure 2.5. Distance assets unchanged.

New local vector-addition.html and vector-addition.js reuse layout.css and bridge.js. Shared polar-to-Cartesian model, addition/subtraction, tail-to-head, parallelogram and component views; signed angles, resultant components, magnitude and undefined zero direction. Equal scale, open heads, dashed second vector, thick resultant, adaptive label placement. Default A=4 at 0 degrees, B=3 at 90 degrees. Fixed grid accommodates maximum resultant 10. Component view shows resultant projections and signed input component sum. Coincident vectors necessarily share geometry; line styles and numerical feedback distinguish them.

Verification: 100000 numerical assertions across 10000 input combinations, explicit cancellation and invalid input checks; all existing Chapter 1 JS suites and 25 distance offsets passed; Python 60 tests, 55 passed, 5 skipped; source validation 14 chapters, 18 inherited candidates, zero new. Chromium inline exact assets: 8 cases (320, 375, 768, 1200 px, light/dark), operation and representation switching, keyboard slider, reset, overflow and JS errors passed. Default screenshot inspected. Exhaustive visual collision testing, actual iframe messaging and pinned JupyterBook build not performed. No notebook integration or deployment. Next: author review then v1.1.11.04 components and direction angles.


## v1.1.11.04 — Standalone components and direction angles

Author accepted all six v1.1.11.03 criteria: equivalent resultants across three methods; correct addition/subtraction; label, arrowhead and grid clearance; compact controls and feedback; zero vectors, cancellation and reset; suitability for Figure 2.8. Both accepted activities remain unchanged.

New vector-components.html/js reuse existing layout and bridge. Cartesian state is authoritative; mode changes do not round or reconstruct it. Numeric inputs support arbitrary precision, fixed equal-scale grid, open arrowhead, signed projections, angle arc and adaptive labels. Default (4,3); signed atan2 direction in (-180,180]; zero direction undefined, with last input angle retained only as a polar editing preference. Circular magnitude domain 0–8 replaces the proposed rectangular range to ensure every valid vector is representable in either mode; invalid entries retain last valid state.

Verification: 35,033 numerical assertions passed after correcting floating-point tolerance at maximum magnitude; explicit quadrant, axis, zero and invalid input fixtures passed. Existing JS suites passed (including 100,000 addition assertions and 25 distance offsets). Python 60 tests, 55 passed, 5 skipped. Source validation 14 chapters, 18 inherited candidates, zero new. Chromium exact inlined assets passed eight OS-theme/width fixtures (320/375/768/1200 px), default, mode switching, negative angle, zero vector, reset, overflow and page errors. Default screenshot inspected. Exhaustive annotation collision checks, keyboard-only traversal, explicit parent theme, iframe messaging, published assets and full pinned build remain pending. Public VERSION 1.1.10 unchanged. No notebook integration or deployment. Next: author review, then .05 dot and cross products.


## v1.1.11.04.01 — Direct manipulation and representation toggle

Author requested draggable vector tip and Cartesian–Polar toggle. Stable SVG hit target uses inverse screen CTM, grab offset, pointer capture and pointerup/cancel/lostcapture cleanup. Touch-action none is limited to the handle. Circular magnitude limit 8, fixed origin and scale preserved; a two SVG-unit origin snap permits exact zero despite pointer pixel quantization. Numeric inputs remain available for exact values and keyboard access. Native pressed-state buttons switch representation without changing state. Both prior accepted activities and all notebooks remain unchanged.

Verification: 35,049 numerical assertions including pointer mapping; existing JS suites passed; Python 60 tests (55 pass, 5 skip); source validation 14 chapters, 18 inherited candidates, zero new. Exact inlined Chromium assets passed mouse drag, quadrant change, keyboard toggle, zero snap, boundary clamp, reset, overflow and page error checks at 320/375/768/1200 px in both OS themes; emulated touch drag passed at 375 px. Default screenshot inspected. Real device touch, explicit parent theme, iframe integration, exhaustive collision testing and full pinned build pending. Author acceptance pending; public VERSION 1.1.10 unchanged.


### v1.1.11.04.02 — Mobile direct manipulation

Author reported poor physical mobile dragging and HTML attachment source-only preview. Separate visible handle from transparent hit target; maintain at least 44 CSS px diameter using the SVG screen transform and ResizeObserver. Apply touch-action:none only to the hit target; use pointer capture and window-level move/release handling, cancellation and blur cleanup. Retain numerical inputs, shared state and existing physical constraints. Provide an executable conversation preview where supported and standalone HTML; conversation preview is not repository acceptance evidence. Physical phone acceptance is mandatory before proceeding.

Verification: existing component suite 35,049 counted numerical assertions passed. Chromium inlined HTML fixtures passed mouse and CDP touch dragging, target dimensions, toggle, reset, horizontal overflow and no JS errors at 320, 375, 768, 1200 CSS px in light and dark. File URL navigation blocked by environment; used set_content. Normal scrolling outside target and physical device behavior still require acceptance. Full repository and book regression not rerun. Public VERSION and other activities/notebooks excluded from patch.


### v1.1.11.04.03 — Mobile rotation and quantitative grid

The stable SVG plot captures the gesture rather than the moving endpoint. Touch-action is disabled throughout the plot, allowing direct placement anywhere on the grid; scrolling remains available outside it. The magnitude limit remains 8. Numbered major ticks every 2 units and minor ticks every 1 unit use equal Cartesian scaling. Quantitative diagrams must permit independent visual verification of numerical feedback. Physical mobile acceptance is pending; the exact host gesture failure is not reproduced. Chromium inlined HTML tests passed at 320, 375, 768 and 1200 px in both themes, with continuous touch rotation beyond the radius limit, movement through zero and mouse dragging. Node passed 5,415 component and magnitude assertions. Full repository and hosted tests were not rerun.


## v1.1.11.05 — Dot and cross products

Author accepted all seven v1.1.11.04.03 physical mobile criteria: continuous finger tracking; uninterrupted rotation through all quadrants; rotation at maximum magnitude; movement through zero and continued dragging; distinguishable major/minor ticks; visual verification by counting grid cells; acceptable overall mobile interaction. Preserve all three accepted activities.

New vector-products.html/js use shared layout and bridge, fixed equal scale with major ticks 2 and minor ticks 1, signed projection onto the first operand, shaded parallelogram, signed perpendicular product and page-direction symbols. Default A=3 at 0 degrees, B=4 at 60 degrees; both vectors independently adjustable (0–5) by precise polar inputs or stationary plot gestures. Select A/B to disambiguate coincident endpoints; nearest distinct tip selects automatically. Operand reversal changes order without changing vectors. Zero angle and projection onto zero are undefined.

Verification: 10,830 numerical assertions passed; existing JS suites passed; Python 60 tests, 55 passed and 5 skipped. Chromium exact inlined assets passed eight width/theme fixtures (320/375/768/1200 px), full-circle emulated touch of B at magnitude boundary, zero, mouse drag A, mode/order/reset, overflow and page errors. Test fixture scrolls plot into view before gesture. Physical mobile acceptance, exhaustive label clearance, parent iframe integration and pinned build pending. Public VERSION 1.1.10 unchanged; no notebook integration or deployment. Next .06 after author acceptance.


### v1.1.11.05.01 — Increased product vector limits

Both magnitudes now range from 0 to 8; fixed equal-scale grid spans −16 to +16, with major ticks 2 and minor ticks 1. Default vectors, product modes and gesture capture unchanged. Node: 13,367 assertions passed, including ±64 product extrema and invalid magnitude boundaries. Chromium: eight width/theme fixtures passed full-circle touch rotation at radius 8, zero, mouse drag, numeric boundaries, reset and overflow. Existing JS suites passed. Physical mobile readability and hosted integration remain pending. VERSION remains 1.1.10.


### v1.1.11.05.02 — Compact coordinate grid
Default ±14; cross-product corner exceeding either coordinate bound triggers ±16 after gesture release. Scale locked during drag; reserved SVG margins accommodate transient corners up to 16. Magnitudes remain 8; major/minor spacing 2/1. Scientific tests: 13,367 existing and 2,168 new assertions passed. Eight Chromium standalone fixtures passed. Physical mobile and exhaustive annotation clearance pending; full repository build not run. Public VERSION unchanged.


### v1.1.11.05.03 — Compact controls and display precision
Diagram left, controls and computed feedback right at all tested widths. Computed values and synchronized fields use two decimal places; internal Cartesian state remains unrounded, and editing one polar field uses the other internal quantity rather than its rounded display. Magnitude 8 and adaptive ±14/±16 grid unchanged. Node: 13,367 product and 2,168 grid assertions passed. Chromium: eight width/theme fixtures passed including touch rotation, mouse, boundaries, right-hand layout, two-decimal synchronized fields and overflow. Physical mobile readability and full book integration remain pending. Public VERSION remains 1.1.10; no notebook changes. Next .06.01 audit all four activities, .06.02 standardize layout and precision, .06.03 responsive regression, .06.04 standalone acceptance.


### v1.1.11.05.04 — Products performance and compact controls

Products activity: 29% control-column target (138 px minimum, 230 px maximum), compact inputs, single-row Reverse and Reset, persistent SVG nodes and animation-frame scheduling. Unicode product operators avoid TeX command concatenation. Public VERSION remains 1.1.10. Scientific tests: 13,367 product and 2,168 grid assertions passed. Chromium: eight width/theme fixtures passed, including touch rotation, mouse dragging, same-row actions and SVG node reuse. Physical mobile acceptance, measured frame latency and full book regression remain pending. Next: author acceptance then v1.1.11.06.01 layout inventory.


### v1.1.11.05.05 — Direct vector selection
Remove Drag A/B buttons. Select nearest tip on pointer down; tips within 12 CSS pixels alternate A then B on successive ambiguous gestures (including zero vectors). Highlight only the active tip; retain pointer capture, frame scheduling and numerical inputs. No notebook or VERSION changes. Physical mobile acceptance pending.


### v1.1.11.05.06 — Graph framing and spacing
Products grid span increases from 280 to 312 SVG units (+11.43% linear); viewBox height 350, hint margin 6 CSS px. Pointer inverse uses the same scale as rendering. Node: 13,367 product and 2,168 grid assertions passed. Chromium: eight width/theme fixtures passed across separate runs (initial run timed out after five passes; remaining three passed). Includes mouse, emulated touch, overlap, zero, adaptive grid, hint spacing and overflow checks. Physical mobile acceptance and exhaustive visual annotation audit pending. Next: author acceptance then .06.01 comprehensive layout inventory. Public VERSION and notebooks excluded from patch.


### v1.1.11.05.07 — Distinct auxiliary geometry
Dot-product projection and perpendicular construction use contrasting crimson (lighter crimson in dark mode), foreground rendering with primary arrowheads restored above it, and a right-angle marker only when both legs have sufficient clearance. Cross-product shading remains unchanged. Public VERSION remains 1.1.10. Physical mobile and hosted acceptance pending.


### v1.1.11.05.08 — Projection geometry clarity
Render a wide translucent crimson projection beneath primary vectors, with a dashed reference extension beyond the tip or opposite the reference direction. Identify the projected and reference operands explicitly. Preserve exact projection geometry and suppress degenerate right-angle markers. Public VERSION remains 1.1.10; physical mobile acceptance pending.

## v1.1.11.06.01 — Interactive standards inventory

All seven .05.08 author criteria accepted, including physical mobile. Current authoritative contracts and source findings: `Design/FigurePlans/02-interactive-compliance.md`. Six-stage .06.01–06 roadmap supersedes earlier shorter .06 schedules. Permanent standards reconciled in DESIGN_PRINCIPLES.md and FIGURE_GUIDE.md; historical test evidence retained in this planning/verification series. Chapter 1 audit deferred. Documentation only; no new browser tests, integration or deployment. Public VERSION 1.1.10.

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


# v1.1.11.06.06 — Conditional standalone candidate

Reconstructed v1.1.10 from milestone and consolidated overlays, then all 31 interactive changed-files archives through .05.07. No deletion manifest replay or live Git tree comparison. 76 protected baseline files (notebooks, figure/media directories, workflows, README and VERSION) byte-identical. Public VERSION 1.1.10.

Prior author records retained: .02 five criteria; .03 six; .04.03 seven physical mobile; .05.08 seven; .06.02.03 six; .06.03 seven; .06.04 eight; .06.05.03 six. These are historical acceptances, not approval of the new products correction. See 02-interactives.md and earlier regression records for individual criteria.

Fresh Node suites: distance 25 offsets plus edge cases; addition 156972; components 35049; products 13367 plus grid 2168. Targeted Chromium fixtures: 16/16 at 375 and 1200 CSS px, both themes, actual linked assets inlined. Five cycles of re-entering synchronized number fields preserve SVG markup (distance has no number fields; this is a no-op control). Selected extreme states have no text bounding boxes outside SVG. This is not a proof of collision-free labels or exhaustive editing. Rendered DOM text captured; glyph appearance not independently certified.

Defects found in products: re-entering rounded values changed geometry; y label exceeded SVG bounds. Corrected only products JS: unchanged formatted inputs preserve state, y label baseline 12→18. All 16 targeted fixtures passed after correction. Projection .70 unchanged; positive/negative/zero regression passed, background contrast 3.429 light and 3.691 dark. Pixel-level intersection contrast remains unverified. Targeted author acceptance of products correction required before final sign-off.

Nonblocking limitations proposed for author disposition: exhaustive arbitrary editing, all possible annotation intersections, screen-reader audit, physical-device frame timing. Earlier performance, responsive and gesture evidence retained. Mandatory integration gates: actual same-origin iframe messaging, height/theme synchronization, static-first tabs and native numbering, pinned build and hosted regression, complete source-tree continuity including deletion manifests. No deployment or integration.


## v1.1.12.01 — Integration planning

Standalone author acceptance 67/67 (52 historical + 15 final). See `Design/CHAPTER02_STANDALONE_ACCEPTANCE_v1.1.11.06.06.md` for exact final criteria. Authoritative integration placement and .02–07 contracts: `Design/FigurePlans/02-interactive-integration.md`. Earlier pending standalone author status superseded. CSS hotfix .06.06.01 included; hosted rerun pending. Chapter 1 audit deferred; public VERSION 1.1.10. Planning only.
