# Chapter 4 interactive development plan — v1.3.10.01

Planning only; public VERSION 1.3.00. No candidate implementation or integration authorized by this release. Historical pending author acceptance statements in earlier records are superseded by the accepted animation dispositions below; hosted technical acceptance remains open.

## Animation closure

M01 Figure 4.3 (3D-path-fig), M03 Figure 4.10 (uniform-circular-motion-fig): native static-first Diagram/Animation tabs. M02 Figure 4.4 (independent-path-fig), M05 Figure 4.7 (projectile-components-fig): retain accepted Matplotlib GIFs, no replacement. M04 standalone Watch in cell 45 after equal-acceleration derivation; preserve fig-vector-2D. All three MP4/poster pairs match approved Colab ZIP bytes; ffprobe confirms each H.264 1920x1080 30 fps 330 frames 11 s. Registry 168 files, 16 directives, zero unresolved; full strict check passed. Rendering notebook 23 cells, exact prefixes of archived 11- and 17-cell notebooks. The following hashes are independently computed from reconstructed v1.3.09.06; registry unchanged.

| Artifact | SHA-256 |
|---|---|
| `tools/manim/smooth_arrows.py` | `1f1e1304c58713b384940341819f982539fc1a2c8a45509eac448918243b05c0` |
| `Chapter04/figures/independent-motion-animation.gif` | `ef08d1fdf241506f7019d9d4e6c66c92a5bfac588396978702ead1fe9e784003` |
| `Chapter04/figures/projectile-velocity-animation.gif` | `826e4a11fc98e475bbb064b43c6d3920cd9eb574613332061a8486933a6e0091` |
| `_static/videos/DisplacementToTangent.mp4` | `db582c059e5b575e32fb8640c1a8acabd7ec2c44da96a6bf4d5772a01e7a0f68` |
| `_static/images/DisplacementToTangent-poster.png` | `149e96e236fe440cc9cc288fc47cf92e7c680d8bfd0aba307c60e8f162e39a7c` |
| `tools/manim/chapter04_manim.py` | `150bedf40b67d6bca03a5975578e0af7f77574a11d5cfb4c1efb40046920e79f` |
| `tools/manim/Chapter04_manim_M01_accepted.ipynb` | `f72ac2974a2b0ae2a378397f2ee13f81696bdb74900841ad3da342f9d28afbc7` |
| `tools/manim/Chapter04_manim.ipynb` | `d629aeca4dca09fba471a24b3faf936b9411b54568b13161f505affeb54020f7` |
| `_static/videos/UniformCircularMotion.mp4` | `d98e70586c553cee09f35289790118ddcf8f87d432ed100c17f898c512f3ac41` |
| `_static/images/UniformCircularMotion-poster.png` | `e3c1df4e74ffe62e0f908d3699bd379e26d97e0822ef2cce971845f3d2f18425` |
| `tools/manim/chapter04_circular_manim.py` | `959392fbbb78430592e22a91781f5d93b8ff782d8374d0e5e0ebbc18a3c49aae` |
| `tools/manim/Chapter04_manim_M01_M03_accepted.ipynb` | `a150a1fb3d35d24d51cba83de357a93b44113d9d09edf6e105a3591b10f1ff0c` |
| `tools/manim/chapter04_relative_manim.py` | `72d87b3c1ef40fc2899ccfdb01d7cea9a56470e9ec6f6ec2d44f472852e3ce9c` |
| `_static/videos/RelativeReferenceFrames.mp4` | `b3752976ffb05494613b9ffec276e37c97c93980fdab96fbd94f67d17b56bf92` |
| `_static/images/RelativeReferenceFrames-poster.png` | `7cb34e3e2ceb36165e1f44f20e9e2cfdac13e2c706e6e193354e81d50869821b` |

## Shared implementation contract

Use independent local HTML/JS pairs in `_static/interactives/`, pure exported scientific functions testable with Node, native SVG or canvas with accessible text equivalents. Reuse `bridge.js` (#etamu-activity, same-origin etamu:layout / etamu:height, ResizeObserver), `_static/etamu-explore.js`, existing Explore directive conventions, `layout.css` where compatible; inspect `kinematics-slope.html/js`, `free-fall.html/js`, `vector-addition.html/js`, `vector-components.html/js` for native controls, scientific separation and theme handling. Existing bridge has a compact-path allowlist for four Chapter 3 activities; do not change it or other protected shared files merely to add Chapter 4. Verify height reporting with actual new pages; if needed use candidate-local sizing or seek explicit shared change authorization. No external libraries or PhET. Local direct link and fallback explanatory text. Preserve historical shared fingerprints.

Display left ~75%, controls right ~20%, remaining gap; sidebar-aware minimum control width ~156px as in kinematics-slope; stack only below 480px available iframe width (not browser width). Legend above display, wrap without overlap; <=3 compact results under controls, >3 below display/controls; labels and values with units, two-line results where necessary. No fixed desktop height or nested scrollbars. Native labeled sliders with output, reset to exact defaults, keyboard/touch operable 44px targets, visible focus, no color-only encoding (line styles/labels), meaningful SVG description and accessible numerical results; no continuous screen-reader announcements during playback. No autoplay; optional play/pause with reduced-motion preference and pause on hidden tab; time slider always available. Test light/dark, standalone and embedded, tab activation, sidebar expanded/collapsed at 1024/1280/1440/1920 browser widths, 320/375/390/768 mobile/tablet, 100/120% zoom, actual iframe widths, keyboard traversal, reset, clipping and theme/height synchronization. No accepted figure changes except explicitly authorized integration directive; preserve old hash and exact existing tabs/caption/label, register only after author visual acceptance. Candidate standalone first, then integration release; hosted exact-source candidate verification and author acceptance required before milestone. No placeholder Interactive tabs now.

## I01 — Displacement to instantaneous velocity

Target Figure 4.3, append Interactive after Diagram/Animation. Reuse exact trajectory from `tools/generate_chapter04_path.py`: r(t)=(1.5+1.7t,0.8+2.8t,2.6+2.4t-1.6t²), t in seconds, positions in m (illustrative). Fixed orthographic azimuth -28°, elevation 15°. Base t=0 fixed, positive h slider 0.0001–1 s logarithmic (default 1), optional show average/tangent comparison toggle default on. r1/r2 blue, chord orange, tangent green, path neutral. Common-scale velocity comparison separate from position arrows; compute average=(1.7,2.8,2.4-1.6h), instantaneous=(1.7,2.8,2.4). Report h, average speed, instantaneous speed, error norm (four results below); clarify projected arrows versus full 3D magnitudes. No division by zero or artificial equality at finite h. Test projection linearity, chord closure, error=1.6h, monotonic convergence, reset, labels and arrow visibility at h=.0001 and 1. Acceptance: shrinking chord and converging velocity vectors clearly visible, no false claim displacement equals velocity, accepted static/animation unchanged.

## I02 — Projectile components

Target Figure 4.7, append Interactive after existing static/GIF tabs. Ideal level-ground flight, g=9.8 m/s²; defaults vx=14, vy0=14.7 m/s matching accepted GIF. Sliders vx 5–25 m/s, vy0 5–20 m/s, normalized flight fraction 0–1 (display physical t), optional play/pause and component visibility. T=2vy0/g; x=vx*t, y=vy0*t-g*t²/2; v=(vx,vy0-g*t), a=(0,-g). Fixed equal x/y spatial scale within each run; common scale for velocity components/resultant, separate acceleration scale identified in legend. Use accepted GIF colors, dashed trajectory, equal-time markers, no historical vectors. At apex vertical component zero, resultant coincides with horizontal component (distinguishable dashed overlay); offset acceleration explicitly labeled. Results t, vx, vy, speed below display. Test endpoint, apex, component sum, derivative, constant acceleration, parameter changes and reset; ensure no motion after landing, no negative y except rounding clamp at endpoint. Acceptance: arrows and signs clear through apex, consistent scales, no duplication of I03 range comparison.

## I03 — Range and drag comparison

Target Figure 4.9 append Interactive after Initial speed / Launch angle / Air resistance. Replace only legacy PhET admonition in cell 30 at accepted integration, not before. g=9.81, level ground, still air, speed 10–40 m/s default 30, angle 0–90° default 45°, drag toggle default off, coefficient fixed illustrative k=.012 m^-1 matching static generator. Always show ideal trajectory, optionally drag overlay; no wind or adjustable mass. Ideal T=2v sin(theta)/g, R=v² sin(2theta)/g, H=(v sin(theta))²/(2g). Drag state derivatives (vx,vy,-k|v|vx,-g-k|v|vy); deterministic RK4 with step <=.01 s, interpolate/refine descending ground event, bound iteration and verify half-step convergence (<0.1% range/height or 0.01 m absolute near zero). At 0° immediate ground contact, no negative trajectory; 90° zero horizontal range within tolerance. Same axes/scales for both trajectories, distinct solid/dashed styles; report range, height and flight time for each active model below display. Test complementary angles, 45° ideal maximum, zero-drag limit, drag range/height reduction for defaults, endpoint handling, convergence and reset. Acceptance: comparison isolates parameters, model assumptions visible, no universal claim drag optimum is fixed, no duplicate PhET.

## I04 — Uniform circular motion

Target Figure 4.10 append Interactive after Diagram/Animation. Radius slider 1–4 m default 2, speed 1–6 m/s default 4, phase 0–360° default 45°, optional play/pause. omega=v/r, rvec=r(cosθ,sinθ), vvec=v(-sinθ,cosθ), avec=-(v²/r)(cosθ,sinθ). Blue position, green tangent, purple inward acceleration; equal spatial scale, fixed legend, separately identified vector display scales, no force or nonuniform motion. Results omega (rad/s), ac (m/s²), period (s) under controls. Time playback phase evolves at omega, with explicit slow-motion factor if used; changing sliders pauses and preserves phase. Test constant magnitudes, dot products, inward direction, period closure, v²/r scaling, radius and speed endpoints, frame bounds. Acceptance: constant-speed direction changes clear, arrows remain legible and no misleading equal physical units.

## I05 — Relative reference frames

Standalone Explore immediately after M04 Watch, preserve Figure 4.14. Same projectile and translating cart as M04: g=9.8, vy0=9.8 m/s fixed, T=2 s. Cart speed u slider -4–4 m/s default 4, time 0–2 s default 0, optional play/pause. Ground x=ut, cart x'=0, y=y'=vy0*t-g*t²/2; ground v=(u,vy0-gt), cart v'=(0,vy0-gt); both a=(0,-g). Equal panel scales and shared clock, schematic cart, dashed blue trajectories, green velocity, purple offset acceleration. Negative u reverses ground path, zero u identical vertical trajectories; no collision modeled. Results shared t and two frame velocity vectors, acceleration in legend. Test position/velocity transform, equal acceleration, apex, negative/zero u, landing and synchronization, common scales and reset. Acceptance: cart stays stationary in its own frame, both views return to cart simultaneously, no implied acceleration change, clear notation S/S′. Keep standalone rather than pairing with general position triangle.

## I06 — optional evaluation only

Airplane/wind triangle could vary wind and airspeed to illustrate heading feasibility (crosswind magnitude <= airspeed and positive along-track ground speed); however Figure 4.16 already supports worked example and I05 teaches frame transformation. Defer I06 unless author identifies additional learning need; no implementation or integration authorization. Avoid revealing worked-example answer in a visible problem.

## Subrelease roadmap

- v1.3.10.02 I01 standalone candidate; .03 acceptance/integration.
- v1.3.10.04 I02 standalone candidate; .05 acceptance/integration.
- v1.3.10.06 I03 standalone candidate; .07 acceptance/integration and PhET removal.
- v1.3.10.08 I04 standalone candidate; .09 acceptance/integration.
- v1.3.10.10 I05 standalone candidate; .11 acceptance/integration.
- v1.3.10.12 integrated interactive audit, no I06 unless separately approved. Corrective suffixes as needed. v1.3.11 hosted integration/reading metadata and exact candidate validation; v1.3.12 final acceptance; v1.4.00 milestone only after gates.

## Hosted outstanding checks

Pinned JupyterBook 1.0.4 build unavailable locally. Verify actual rendered numbering and numrefs, static-first tabs, M01/M03 video and poster delivery and direct links, M04 standalone Watch, M02/M05 GIF playback, media responsiveness and no overflow in both themes and sidebar/mobile cases. Verify keyboard focus and tab switching, no duplicate captions/labels, no autoplay, no stale PhET after I03 integration. Run all mandatory existing hosted suites and candidate-specific scientific/browser tests; record exact source fingerprint, hosted logs and author acceptance before promotion. Recompute parsed reading metadata after final instructional integration, not this planning pass. No deployment or consolidation now.


### v1.3.10.02 — I01 standalone candidate
Implemented local displacement-tangent HTML/JS with exact Figure 4.3 trajectory and camera, positive interval .02–1 s, optional common-scale projected velocity comparison, four full-3D numerical results and reset. Existing bridge reused unchanged; no integration or acceptance yet. 50 interval samples passed chord closure, projection linearity, error=1.6h and monotonic convergence; invalid intervals rejected. 30 targeted Python tests, 13 JS suites, strict source (14 chapters, 18 inherited, zero new) and registry checks passed. Chromium navigation blocked by administrator for file and loopback HTTP; browser test supplied but responsive, keyboard, theme and embedded height checks remain pending. Author review: check shrinking chord, convergence, labels at endpoints, reset, both themes and narrow layout. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.10.02.01 — I01 presentation refinement
Author requested text toggle, velocity comparison inside the main display, simpler legend and lower interval. Candidate uses an accessible text button, common-scale inset, three legend entries and logarithmic 0.0001–1 s slider (401 settings). At minimum both speeds round to 4.061 m/s; true difference remains 0.00016 m/s. Exact trajectory and camera unchanged. 401 scientific samples and 13 JS suites passed; strict source and registry passed. Browser verification and renewed author acceptance pending. No integration or deployment; VERSION 1.3.00.


### v1.3.10.02.02 — I01 compact toggle and vector legend
Author requested fixed single-line text toggle, blue on/gray off, no underline, and single-line vector notation legend. Implemented Velocity button with aria-pressed styling, unchanged keyboard focus, and compact r1/r2, displacement/average velocity, instantaneous velocity vector symbols. No scientific, interval, inset, shared infrastructure or instructional changes. 401 samples, 32 targeted Python tests, 13 JS suites, strict source and registry passed. Browser navigation blocked by administrator; actual single-line fit and theme/keyboard behavior require renewed review. VERSION 1.3.00; no integration or deployment.


### v1.3.10.02.03 — I01 compact sidebar
Author requested larger single-line vector legend, Velocity Comp. and Reset text actions at top of controls, four unboxed results in one vertical grid, and reduced padding. Implemented 1.1rem legend, 22% sidebar with 170px minimum, stacking below 600px, and compact results. Reset remains momentary; velocity toggle retains aria-pressed. Scientific JS, notebook, accepted assets and shared infrastructure unchanged. 32 targeted Python tests, 13 JS suites (401 interval samples), strict source and registry checks passed; HTML sidebar structure checked. Chromium navigation blocked by administrator; actual layout and accessibility acceptance pending. VERSION 1.3.00; no integration or deployment.


### v1.3.10.02.04 — I01 sidebar typography and compact layout
Author authorized three borderless readouts with vector magnitude notation, orange average speed, green instantaneous speed, neutral velocity difference, larger type and compact units. Removed redundant interval result and internal title; retained slider interval display, text actions, exact model and projection. Legend 1.25rem (1.1rem at <=360px); crop 42 SVG units of unused top space without changing vector coordinates; single inset heading and shortened footer. Preserve these presentation principles for I02–I05: avoid duplicate values, use matching vector colors and mathematical labels, prioritize readable numeric typography over boxes, place text actions atop sidebar, retain responsive stacking and accessible names. Only DOM output formatting changed in JS, not scientific functions or geometry. 401 interval samples, 30 targeted Python tests, 13 JS suites, strict source (14 chapters, 18 inherited, zero new) and registry passed. Browser navigation blocked by administrator; actual layout, clipping, theme and keyboard checks remain pending. VERSION 1.3.00; no integration, deployment or consolidation.


### v1.3.10.03 — I01 acceptance and integration
Author explicitly approved all five corrective criteria for v1.3.10.02.04 and reaffirmed prior I01 criteria. Accepted HTML and JS registered byte-for-byte. Figure 4.3 retains its Diagram and Animation tabs, caption and label; appended Interactive tab using native Explore iframe and direct link. Preserve compact mathematical legend, blue/gray text toggle, text Reset, logarithmic interval, three borderless color-matched readouts, neutral difference and compact units for subsequent activities. Hosted verification remains outstanding: exact-source build, numbering/cross-references, default tab, iframe height/theme synchronization, keyboard/reset, clipping and responsive sidebar/zoom cases specified in the interactive plan. No deployment or consolidation; public VERSION 1.3.00. Next: I02 standalone candidate v1.3.10.04.

Verification: 30 targeted Python tests and 13 JavaScript suites passed (including 401 I01 interval samples); strict registry and source checks passed (14 chapters, 18 inherited findings, zero new). Prior tabs verified byte-for-byte; two deliberate interactive file mutations rejected and restored. Browser/build acceptance pending.


### v1.3.10.04 — I02 standalone candidate
Implemented projectile-components HTML/JS using Figure 4.7 defaults (14, 14.7 m/s; g=9.8), accepted green/blue/orange/purple palette, equal spatial scaling per run, velocity scale .275 and acceleration scale .3125 with offset .85 m. Controls: initial vx 5–25 (0.5 step), initial vy 5–20 (0.1 step), normalized time 0–1000, Play/Pause, Components and Reset. Parameter changes pause and retain normalized flight fraction; playback stops at landing and restarts from launch if replayed. Three color-coded unboxed velocity readouts; time displayed only at slider. Dashed path, seven equal-time markers, no historical vectors; apex zero vertical component and dashed resultant overlay. Author review: arrow clarity through apex, equal spatial scale, controls/reset/playback, legible sidebar and legend, both themes and narrow layouts. 9009 sampled scientific states, 30 targeted Python tests, 14 JS suites, strict source and registry passed. Chromium navigation blocked by administrator; 20-case browser test supplied but not passed. No integration, deployment or consolidation; VERSION 1.3.00.


### v1.3.10.04.01 — I02 fixed scale and compact layout
Incorporated preview-only duplicate marker ID correction and fixed bounds derived from maximum permitted initial velocities. Spatial and velocity scales are invariant across slider changes and playback; equal spatial scaling retained. SVG viewBox 600 × 450 rather than 600 × 390, with ground anchored near bottom. Three single-line borderless color-matched velocity results, compact units and reduced sidebar gaps. Reusable principles: do not auto-rescale magnitude-comparison activities as physical parameters change; choose interactive aspect ratio independently of static artwork; adapt result layout to control density while retaining consistent typography and colors. Scientific state function, playback, reset, accepted assets, notebook and shared infrastructure unchanged. 9009 scientific states, unique IDs and invariant bounds checks, 14 JS suites, 30 targeted Python tests, strict registry and source (14 chapters, 18 inherited, zero new) passed. Chromium file navigation blocked by administrator; 20 viewport/theme cases remain unverified. Author review pending; no integration or deployment; VERSION 1.3.00.


### v1.3.10.04.02 — I02 graphical correction
Fixed viewBox 600 × 320, top-aligned fixed bounds, independent velocity scale 1.0 (previously 0.275), smaller arrowheads and projectile marker, grouped nonbreaking result notation. Candidate only; browser and author acceptance pending.


### v1.3.10.04.03 — I02 typography and footer refinement
Legend 1.5rem, result notation 1.4rem, values 1.6rem, units 1rem, proportional subscripts and responsive narrow-sidebar sizing. Footer directly follows SVG with 6px top margin and concise wording. SVG and JavaScript unchanged; candidate only, author and hosted browser acceptance pending. Public VERSION 1.3.00; no integration or deployment.


### v1.3.10.04.04 — I02 bottom whitespace correction
Fixed SVG viewBox height 320 → 288, width 600 unchanged. Maximum downward endpoint at landing with initial vertical velocity 20 m/s: SVG y=282.134; marker tip extends 1.6 units. Remaining clearance 4.266 units plus existing 6px footer margin. No changes to JavaScript, typography, controls, scientific scales or accepted content. Candidate only; rendered browser acceptance pending. VERSION 1.3.00.


### v1.3.10.05 — I02 acceptance and integration
Author explicitly approved all three corrective criteria for v1.3.10.04.04 and reaffirmed prior scientific and graphical criteria. Registered exact HTML and JS fingerprints; appended Interactive tab to Figure 4.7, preserving existing Static figure and Animation tabs, caption and label. Fixed scales, compact single-line readouts and calculated fixed bottom clearance retained. Hosted exact-source build, cross-references, iframe resizing, theme synchronization, keyboard controls, playback and responsive viewport checks pending. VERSION 1.3.00; no deployment or consolidation.


### v1.3.10.06 — I03 standalone candidate
Implemented fixed equal spatial scale (3.2 SVG units/m), 600 × 340 viewBox, 10–40 m/s and 0–90° sliders, default 30 m/s at 45°, ideal orange solid and optional green dashed quadratic drag (k=.012 m^-1, g=9.81), level ground and still air. RK4 step .01 s with bisection of apex and descending ground events; 0° immediate contact and 90° exact zero horizontal velocity. Three compact single-line results per active model (range, height, flight time). Existing bridge unchanged. 637 parameter pairs tested with half-step convergence, complementary angles, range/height reduction and endpoint bounds; 15 JS suites, 30 targeted Python tests, strict source (14 chapters, 18 inherited, zero new) and registry passed. Chromium navigation blocked by administrator; 20 viewport/theme cases pending. Author review pending; Figure 4.9 and PhET unchanged. VERSION 1.3.00; no integration, deployment or consolidation.


### v1.3.10.06.01 — I03 axis label correction
Centered x (m) at SVG x=308.5, baseline y=347 below tick baseline y=329. Extended fixed viewBox height from 340 to 353 only; width, axes, trajectory coordinates, JavaScript, sidebar and 6px footer margin unchanged. Added rendered label bounding-box separation assertion to all 20 viewport/theme cases. 637 scientific pairs, 15 JS suites, 30 Python tests (27 subtests), strict registry and source (14 chapters, 18 inherited, zero new) passed. Browser navigation blocked by administrator; rendered separation pending. Candidate only; PhET and notebook unchanged; VERSION 1.3.00.


### v1.3.10.07 — I03 acceptance and integration
Author explicitly approved all three corrective criteria for v1.3.10.06.01 and all prior scientific and graphical criteria. Registered exact accepted HTML/JS fingerprints; appended Interactive tab to Figure 4.9, retaining all three static tabs, caption and label. Removed only superseded PhET projectile activity. I01/I02 and shared infrastructure unchanged. Strict registry and source checks passed (14 chapters, 18 inherited findings, zero new); 30 targeted Python tests, 27 subtests and 15 JS suites passed, including 637 I03 parameter combinations. Both deliberate interactive file mutations rejected and restored. Hosted exact-source build, numbering, cross-references, default tab, iframe resizing, theme synchronization, keyboard/reset, axis label separation and responsive viewport checks remain pending. Public VERSION 1.3.00; no deployment or consolidation. Next: I04 standalone candidate v1.3.10.08.


### v1.3.10.08 — I04 standalone candidate
Uniform circular motion candidate follows approved radius 1–4 m, speed 1–6 m/s, phase 0–360°, defaults 2 m, 4 m/s, 45°. Counterclockwise real-time playback, sliders pause preserving phase except explicit phase selection, visibility and reset. Fixed position 36 SVG units/m, velocity 16 units/(m/s), acceleration 4 units/(m/s²); viewBox 600×400. Blue broad translucent radial arrow, green tangent, purple dashed inward arrow to distinguish overlapping radial vectors. Three single-line results omega, ac, period. 115413 scientific states passed including orthogonality, inward direction, magnitudes, period and endpoint bounds; 16 JS suites, 30 Python tests (27 subtests), strict source (14 chapters, 18 inherited, zero new) and registry passed. Chromium loopback navigation blocked by administrator; 20 viewport/theme cases supplied but not verified. Author review required for radial overlap, minimum acceleration visibility, controls, layout and themes. No integration, deployment, consolidation or handoff; VERSION 1.3.00.


### v1.3.10.08.01 — I04 vector geometry and typography refinement
Author requested fixed reference radius at −30°, dashed instantaneous radial guide, prominent solid vectors and corrected legend. Position scale 36 unchanged; velocity 22.4 (+40%), acceleration 7 (+75%). Fixed viewBox 0 −24 600 448 accommodates full parameter range: maximum radial acceleration endpoint distance 216 units; maximum tangent endpoint distance sqrt(144²+134.4²) < 197 units. Arrowheads capped at 10 units; CSS vector notation follows I02; pointer focus outline suppressed only when not focus-visible. Scientific model and controls unchanged. 115413 scientific states, 16 JS suites, 30 Python tests (27 subtests), strict source (14 chapters, 18 inherited, zero new) and accepted registry passed. Chromium navigation blocked by administrator; rendered acceptance pending. Candidate only; no integration, deployment, consolidation or handoff. VERSION 1.3.00.


### v1.3.10.08.02 — I04 footer and alignment refinement
Shortened footer as authorized; origin O now bold 15 SVG units at (291,213). Desktop grid aligns controls safely to the SVG row center, excluding legend and footer; narrow layouts stack in original order. Reusable principle: center short control panels beside the drawing area, top-align when taller than the drawing area, and preserve mobile stacking. Exact JavaScript, vector geometry, viewBox, legend and controls preserved. Strict source (14 chapters, 18 inherited, zero new), registry, 30 Python tests (27 subtests), 16 JS suites and 115413 I04 scientific states passed. Added browser alignment assertions; Chromium navigation blocked by administrator, rendered acceptance pending. Candidate only; VERSION 1.3.00; no integration, deployment or consolidation.


### v1.3.10.08.03 — I04 compact sidebar consolidation
Legend above controls and concise note below results, eliminating separate display rows. Adaptive principle: consolidate legend and explanatory notes into the sidebar when space permits; retain readable wrapping and mobile stacking. Safe vertical centering; exact SVG and JavaScript preserved. Candidate only, author and hosted visual acceptance pending. Public VERSION 1.3.00; no integration or deployment.


### v1.3.10.09 — I04 acceptance and integration
Author explicitly approved all five corrective visual criteria for v1.3.10.08.03 and reaffirmed prior scientific and graphical criteria. Registered exact accepted HTML/JS fingerprints and appended Interactive tab to Figure 4.10, preserving Diagram, Animation, caption, label, and all other notebook cells. Adaptive sidebar alignment and consolidated legend/footer placement remain reusable principles for I05. Strict source validation: 14 chapters, 18 inherited findings, zero new; strict registry: 176 files, 16 directives; 30 targeted Python tests and all 16 JS suites passed, including 115413 I04 states. Both deliberate file mutations rejected and restored. Hosted exact-source build, numbering, cross-references, default tab, video playback, iframe resizing, theme synchronization, keyboard controls, sidebar alignment, mobile stacking and extreme vector bounds remain pending. Public VERSION 1.3.00; no deployment, consolidation or handoff. Next: I05 standalone candidate v1.3.10.10.


### v1.3.10.10 — I05 standalone candidate
Synchronized ground/cart panels, signed u=-4..4 m/s (0.1 step), t=0..2 s (0.01 step), g=vy0=9.8, shared playback, vector visibility and reset. Fixed spatial scale 12 SVG units/m, velocity and acceleration scales 4 each, 300 × 190 panel bounds, offset acceleration, stationary cart in its own frame. Adaptive sidebar with consolidated legend/footer; paired panels stack at 420px. 16,281 scientific states, 17 JS suites, 30 targeted Python tests, strict source (14 chapters, 18 inherited, zero new) and registry passed. Browser navigation blocked by administrator; 20-case test supplied, visual and hosted acceptance pending. Author review: signed velocity, simultaneous landing, equal scales, vector visibility, compactness, reset and responsive layout. No integration or deployment; VERSION 1.3.00.


### v1.3.10.10.01 — I05 graphical magnification
Author requested approximately doubled magnification. Spatial scale 24, velocity and acceleration scales 8; identical 500 × 240 fixed viewBoxes with ground at local y=150. Stack frame panels at all widths to avoid reducing magnification to fit signed motion side by side; ground lines share local coordinates, not a common screen row. Cart 48 × 15, particle radius 4.2, muted dashed paths, concise authorized footer. Acceleration offset 12 units. All 16,281 states passed endpoint and cart clearance tests; 17 JS suites, 30 targeted Python tests, strict source (14 chapters, 18 inherited, zero new) and final registry passed. Chromium navigation blocked by administrator; updated responsive checks pending. Candidate only, VERSION 1.3.00; no integration, deployment or consolidation.


### v1.3.10.10.02 — I05 asymmetric side-by-side layout and typography
Author requested nonnegative cart velocity (0–4 m/s), unequal panel widths with equal physical scaling, aligned ground lines, and selective enlargement of vector labels only. Fixed viewBoxes 296 × 240 and 76 × 240; both origins x=38, ground y=150; scales 24, 8, 8 unchanged. Desktop and narrow displays retain side-by-side frames; sidebar stacks below 700px. Legend 2.25rem, reference labels 1.6rem, existing numerical sizes retained, compact left-aligned nonbreaking pairs without spaces after commas. Reusable principles: independently calculate horizontal bounds for comparative panels with common physical scales; enlarge mathematical labels independently of numerical values; avoid distributed alignment for vector tuples. 8,241 permitted states passed, 17 JS suites and 30 targeted Python tests passed; strict source 14 chapters, 18 inherited, zero new; final registry passed. Chromium navigation blocked by administrator, so responsive visual acceptance remains pending. Candidate only; VERSION 1.3.00; no integration or deployment.


### v1.3.10.11 — I05 acceptance and integration
Author explicitly approved all six corrective visual criteria for v1.3.10.10.02 and reaffirmed prior I05 scientific acceptance. Registered exact accepted HTML/JS fingerprints and appended standalone Explore immediately after M04 Watch in Chapter 4 cell 45; Figure 4.14 directive, animation, other cells, I01–I04 and shared infrastructure unchanged. All five primary interactives integrated; I06 remains deferred. Retain asymmetric equal-scale graphical boundaries, selective mathematical typography, compact left-aligned nonbreaking vector readouts and adaptive sidebar placement. Strict source: 14 chapters, 18 inherited findings, zero new; final registry: 178 files, 16 directives; 30 targeted Python tests (27 subtests), 17 JS suites including 8241 I05 states passed; both deliberate file mutations rejected and restored. Hosted exact-source build, numbering, cross-references, Watch/Explore placement, video playback, iframe resizing, theme synchronization, keyboard accessibility, responsive layout, synchronized playback and extreme bounds remain pending. Public VERSION 1.3.00; no deployment, consolidation or handoff. Next: v1.3.10.12 integrated interactive audit.


### v1.3.10.12 — Integrated interactive audit
All five accepted HTML/JS pairs match original candidate archives exactly; integration, static accessibility markup, bridge source contracts, PhET removal and strict registry verified. 30 Python tests (27 subtests), 17 JS suites, 14 chapters/18 inherited/zero new source findings. See [integrated audit and hosted checklist](CHAPTER04_INTERACTIVE_AUDIT.md) for fingerprints, reconciled author-approved deviations and open playback visibility/reduced-motion contracts. Hosted rendering remains pending; no accepted implementation changes. VERSION 1.3.00; no deployment, consolidation or handoff. Next v1.3.11 after author disposition of open contracts.


### v1.3.10.12.01 — Hosted presentation refinement
Chapter 4 hosted presentation: neutral white / #161d25 scientific canvas independent of Explore tint; matching I01 inset; hide duplicate instructions only when embedded; adaptive 24% / 22% sidebar with existing minimum widths and mobile breakpoints. Scoped height bridge observes hidden-state changes, fonts, load and resize; retains same-origin validation. Scientific JS, notebook, earlier chapters and shared bridge unchanged. Renewed author acceptance required. Actual Chromium set_content previews at 705px in both themes; file navigation blocked by administrator, so true iframe synchronization and hosted responsive checks remain pending. Strict source 14 chapters, 18 inherited, zero new; registry passed; 30 Python tests, 27 subtests, 17 JS suites passed.


### v1.3.10.12.02 — I02 visibility
Author approved all six v1.3.10.12.01 visual criteria; hosted technical verification remains pending. I02 only: vector strokes 3.2, arrowheads 10, trajectory stroke 2.5 and opacity .8, equal-time marker radius 3.4, axis text 19 with semibold weight. Fixed geometry, scientific JavaScript, controls, canvas and other activities unchanged. Candidate requires renewed visual acceptance. Playback accessibility findings remain open.


### v1.3.10.12.03 — I03 typography
Author approved all five I02 corrective criteria. I03 SVG text 13 to 16 (+23.1%), trajectory strokes 3 to 3.6, bottom clearance increased 10 SVG units and centered x label lowered 8 units to preserve separation. Scientific JS, coordinate mapping, controls and other activities unchanged. Renewed I03 visual acceptance and hosted technical verification pending. Public VERSION 1.3.00.


### v1.3.10.12.04 — I04 graphical prominence
Author approved all five I03 visual criteria; hosted iframe height verification pending. I04 orbit stroke 1.6 to 2.4, radial guide 1.4 to 2, vector stroke 3.2 to 4, maximum arrowhead 10 to 12, particle radius 3.5 to 5. Fixed position/velocity/acceleration scales 36/22.4/7 and viewBox unchanged; reference orientation, scientific state, controls and typography preserved. Renewed visual acceptance required. VERSION 1.3.00; no deployment or consolidation.


### v1.3.10.12.05 — I01/I05 final presentation refinements
Author explicitly approved all six I04 corrective visual criteria; hosted technical verification pending. I01 axis stroke 1.5 to 2.1; I05 heading clamp .7rem/2vw/1.25rem with narrow-screen cap, trajectory stroke 1.8 to 2.2 and opacity .65 to .85. No separators added. All scientific JS, scales, controls, notebook and other activities unchanged. Four actual Chromium screenshots at 705px; I05 headings checked at eight widths (320–1920px) in both themes, no heading overflow. Strict source 14 chapters, 18 inherited, zero new; registry passed; 30 Python tests and 27 subtests; all 17 JS suites passed. Renewed I01/I05 visual acceptance pending. Hosted iframe synchronization, full accessibility and playback findings remain open. VERSION 1.3.00; no deployment or consolidation.


### v1.3.10.12.06 — Playback accessibility and corrective closure
Author explicitly approved all six I01/I05 criteria; all five Chapter 4 interactive presentations now author accepted, subject to hosted technical verification. I02/I04/I05 remain manual opt-in even when reduced motion is already preferred; a change to reduced motion pauses active playback. Hidden documents and pagehide pause without automatic restart; hidden documents cannot start playback. No changes to scientific functions, geometry, HTML, controls, reset or shared bridge. CSS-hidden iframe tabs do not necessarily change document visibility; hosted tab-switch behavior remains an open check. VERSION 1.3.00. No deployment or consolidation.


### v1.3.12 - Final Chapter 4 acceptance
Author confirms all 15 hosted criteria; workflow 52829865205 and exact Chapter 4 tree verified. Diagnostic artifact inspected; zero new source findings. See Design/CHAPTER04_ACCEPTANCE.md for acceptance reconciliation, earlier-chapter warnings and full-repository differences requiring milestone reconciliation. Historical pending visual/hosted checklist entries are superseded by author confirmation; independent browser matrix not repeated. No instructional or registry changes. VERSION 1.3.00; no deployment or consolidation.


## v1.4.00 — Chapter 4: Motion in Two and Three Dimensions milestone

Consolidates v1.3.12 acceptance on exact hosted commit `7d132328eb73e81b1e65f0adec02d5b6c59d44c2` (544 blobs; verified Git tree `482476e8eafb8b0db55215160e5fb3a04b68a702`). Four sections, 13 worked examples, nine checkpoints, six Watch videos, seven in-class and six homework exercises, accepted figures and computational plots, three Manim and two GIF animations, five primary interactives. All 15 hosted criteria author-confirmed; workflow 52829865205 successful. Optional wind interactive deferred. All instructional bytes, registry and workflows preserved from hosted source. Historical archive discrepancies resolved by retaining hosted files, including both Chapter 2 animation assets and hosted FAQ/root files; 19 absent legacy scripts not restored. Removed one tracked Python cache and ignored future caches. README retained. Historical pending entries superseded by final acceptance. Four earlier-chapter warnings and one inherited rendered link candidate remain maintenance backlog. No deployment or official release performed; milestone commit requires normal strict hosted validation before tagging. Next: Chapter 5 read-only inventory.
