# Chapter 3 baseline audit — v1.2.01

## v1.2.03.01 — Natural mathematical exposition (internal; public VERSION 1.2.00)

Individually revised Math sections of cells 4, 8, 11, 15, 18, 24, 27, 30, 33, 35, 38, 43, 45, 49. Removed repetitive connectors, explained equation selection and operations, combined related pursuit and booster equations, retained unrounded spaceship, impact, booster and boat intermediate values. All other sections, original problem data, figures, native code cells and 27 saved outputs are identical to v1.2.03. Source review confirms ordered sections, equation-free Models, balanced math fences, and preserved Verification narratives. Independent arithmetic checks confirm impact time 3.998187 s, booster rise 2038.735984 m and crossing speed 142.758537 m/s. Inherited precision ambiguity in problem givens and differing display precision in saved outputs remain; no code or output edits authorized. Full canonical compliance is not certified: separate numerical-evaluation blocks and exact significant-figure conventions require further review, and rendered association/playback remain unverified. No new CalculusGuide connections. Source validator, registry, 60 Python tests (6 skipped), seven JS suites passed. Pinned JupyterBook unavailable. No deployment or handoff.


## v1.2.03 — Worked examples and computational verification (internal; public VERSION 1.2.00)

Converted 14 examples to nested etamu-exercise solution dropdowns, retaining five ordered bold sections, equation-free Models, original problem text (added missing part (b) marker to booster), numerical data and numbered figures. Native executable cells remain separate from Markdown dropdowns, with visible saved outputs; rendered dropdown/code association and full sentence-level canonical formatting review remain pending. All 15 cells executed independently with Agg and captured stdout/PNG/HTML; kernel failure bypassed. Animation executed separately after combined process timeout; actual catch frame inspected alongside all 11 static plots. Saved outputs 26 → 27 (piecewise velocity now prints results). Corrected piecewise slopes, second-order endpoint differences, ramp/catch/impact/booster/boat event solutions. Existing plot design retained; minor edge label clearance and animation playback review deferred to planned figure/animation releases. No unrelated Markdown cells changed. Source validator 14 chapters, 18 inherited candidates, zero new; accepted registry passed; 60 Python tests passed, 6 skipped; seven JS suites passed. Source reading audit: 14 examples, 27 outputs, no Chapter 3 diagnostics; protected historical baselines not refreshed. Pinned JupyterBook build and hosted rendering not verified. No new CalculusGuide links, deployment, consolidation or handoff. Next v1.2.04, subject to outstanding rendered and template acceptance.

## v1.2.02.01 — Mathematical readiness (internal; public VERSION 1.2.00)

Author-directed corrective pass on v1.2.02: five explanatory cells (7, 17, 32, 42, 48) revised. All eleven prior corrected cells reviewed. Retain substantive signed-motion, displacement, stopping-distance, pursuit, free-fall and integration corrections. Use existing Calculus Note dropdown for the possible-extremum distinction, with momentary stop without reversal as the physical example; remove premature critical-point/endpoint terminology. Preserve existing evolution examples, derivative and integral equations, acceleration formulas and physical interpretations; shorten limiting-case discussion, retain distinction between abrupt acceleration change and velocity jump. Retain the accurate quadratic displacement explanation and square-root analogy. No new dropdown or CSS needed. No new CalculusGuide links. All code cells, worked examples, numbered figures/captions, checkpoints, headings, native figure references and notebook metadata unchanged from v1.2.02. Next release remains v1.2.03. No deployment or handoff.

## Provenance and inventory

Archive SHA-256 `44e51c78886d25720735bc01f1449bb85f658ee36ceec7305560ef0cdbe3d9a3`; 348 files, CRC clean, VERSION 1.2.00. All 348 original file bytes compared after packaging except explicitly listed documentation changes. Chapter 3 has 54 cells (39 markdown, 15 code), 14 exercises, no solution dropdowns, 12 checkpoints, 10 numbered figures, 11 PNG outputs and one HTML animation, 26 total outputs. Four YouTube embeds (three Khan Academy, one BBC), three Crash Course review links, no PhET. Chapter roadmap already exists and meets structural requirements. Preserve supplemental review links rather than treating them as a new chapter summary. Five in-class and six homework prompts (two conceptual). No local Chapter 3 media files beyond notebook. All ten numbered figures use remote OpenStax images; inspect actual images/rights before adaptation. No donor source fetched in this pass; donor links are proposals only.

## Exact cell inventory

| Cell | Type | Heading | Elements |
|---|---|---|---|
| 0 | markdown | Motion along 1D |  |
| 1 | markdown | Continuation / verification |  |
| 2 | markdown | Position, Displacement, and Average Velocity |  |
| 3 | markdown | Position; Displacement; Average Velocity | 3 {admonition} Checkpoint; 1 {youtube} |
| 4 | markdown | **Example Problem**: Delivering Flyers | 1 {exercise} |
| 5 | code | --- Data from the problem (time in min, position in km) ---; Segment displacements and totals; --- Plot position vs time  ---; Tight limits to remove excess whitespace | 2 outputs: stream, display_data PNG |
| 6 | markdown | Instantaneous Velocity and Speed |  |
| 7 | markdown | Instantaneous Velocity | 1 {figure-md}; 1 {admonition} Checkpoint; 1 {youtube} |
| 8 | markdown | **Example Problem**: Plotting velocity from position | 1 {exercise}; 1 {figure-md} |
| 9 | code | Time intervals (s); Corresponding velocities (m/s); Plot piecewise-constant velocity; Plot lines to connect the jumps; these are not physical; Tight limits | 1 outputs: display_data PNG |
| 10 | markdown | Speed; Calculating Instantaneous Velocity | 1 {admonition} Checkpoint; 1 {list-table} |
| 11 | markdown | **Example Problem**: Instantaneous Velocity vs. Average Velocity | 1 {exercise} |
| 12 | code | Position and velocity functions (from the analytic work); Quantities requested in the problem | 1 outputs: stream |
| 13 | markdown | Average and Instantaneous Acceleration |  |
| 14 | markdown | Average Acceleration | 1 {figure-md}; 1 {admonition} Checkpoint; 1 {list-table} |
| 15 | markdown | **Example Problem**: Racehorse Leaves the Gate | 1 {exercise}; 1 {figure-md} |
| 16 | code | Given values; Average acceleration | 1 outputs: stream |
| 17 | markdown | Instantaneous Acceleration | 1 {figure-md}; 1 {admonition} Checkpoint |
| 18 | markdown | **Example Problem**: Calculating Instantaneous Acceleration | 1 {exercise} |
| 19 | code | Analytic functions (for comparison); Time grid (uniform spacing is explicit); Sample velocity from the analytic function (this is our "measured" data stream); Central-difference acceleration from sampled velocity (independent numerical verification); a_i ≈ (v_{i+1} - v_{i-1}) / (2 dt); One-sided differences at endpoints (not central, but avoids NaNs at the plot edges); Times for annotations / tangents; Helper: find nearest index on the grid; Print comparisons at the marked times; Plot settings packed for reuse in a single loop | 2 outputs: stream, display_data PNG |
| 20 | markdown | Getting a Feel for Accelerations | 1 {list-table} |
| 21 | markdown | Motion with Constant Acceleration |  |
| 22 | markdown | Notation; Displacement and Position from Velocity | 1 {admonition} Checkpoint; 1 {youtube} |
| 23 | markdown | Solving for Final Velocity from Acceleration and Time |  |
| 24 | markdown | **Example Problem**: Calculating Final Velocity | 1 {exercise}; 1 {figure-md} |
| 25 | code | Given values; Compute final velocity; Time array (uniform spacing, intentional); Velocity as a function of time; Create the figure using object-oriented style; Labels and limits; Annotations instead of titles | 2 outputs: stream, display_data PNG |
| 26 | markdown | Solving for Final Position with Constant Acceleration |  |
| 27 | markdown | **Example Problem**: Calculating Displacement of an Accelerating Object | 1 {exercise}; 1 {figure-md} |
| 28 | code | Verification of displacement for constant acceleration; Given values; Time array (use arange for intentional spacing); Position as a function of time (x0 = 0, v0 = 0); Print final displacement; Plot position vs time; Arrows from endpoint to axes | 2 outputs: stream, display_data PNG |
| 29 | markdown | Solving for Final Velocity from Distance and Acceleration |  |
| 30 | markdown | **Example Problem**: Calculating Final Velocity | 1 {exercise} |
| 31 | code | Given values; Time-free kinematics: v^2 = v0^2 + 2 a dx, with v0 = 0; Unit conversions; Optional consistency check using dx = (1/2) a t^2 (valid because v0 = 0) | 1 outputs: stream |
| 32 | markdown | Putting Equations Together | 1 {admonition} Checkpoint; 1 {list-table} |
| 33 | markdown | **Example Problem:** Calculating Time | 1 {exercise}; 1 {figure-md} |
| 34 | code | Verification of time for an accelerating car on a freeway ramp; Given values; Time array; Position as a function of time; Find the time when x is closest to 200 m; Print numerical result; Plot position vs time; Annotate solution point | 2 outputs: stream, display_data PNG |
| 35 | markdown | **Example Problem**: Acceleration of a Spaceship | 1 {exercise} |
| 36 | code | Verification of spaceship acceleration problem; Given values; Time array; Solve for initial velocity from displacement equation; Velocity and position as functions of time; Print results; Create plots; Velocity plot; Position plot | 2 outputs: stream, display_data PNG |
| 37 | markdown | Two-Body Pursuit Problems | 1 {figure-md}; 1 {admonition} Checkpoint |
| 38 | markdown | **Example Problem:** Cheetah Catching a Gazelle | 1 {exercise} |
| 39 | code | Given parameters; Time array; Positions; Find catch time (minimum separation); Plot; Arrows from endpoint to axes | 2 outputs: stream, display_data PNG |
| 40 | code | ----------------------------; Given parameters; ----------------------------; Time array (use arange, not linspace); Positions; Catch time (exclude the starting time); Find the animation frame closest to t_catch; ----------------------------; Animation setup; ----------------------------; "Track" line; Dots (gazelle blue, cheetah orange); Catch highlight: ring + label + guide arrows; Two arrows from catch point to axes (hidden until catch); We'll draw them as line segments with arrowheads.; small vertical offset so they don't overlap visually | 2 outputs: stream, execute_result HTML |
| 41 | markdown | Free Fall |  |
| 42 | markdown | Gravity; One-Dimensional Motion Involving Gravity | 1 {admonition} Checkpoint; 1 {youtube} |
| 43 | markdown | **Example Problem**: Free Fall of a Ball | 1 {exercise}; 1 {figure-md} |
| 44 | code | Given values; Time array; Position and velocity; Find impact time (closest point to y = -98 m); Plot | 2 outputs: stream, display_data PNG |
| 45 | markdown | **Example Problem**: Rocket Booster Motion | 1 {exercise} |
| 46 | code | Given parameters (after release); Time array (use arange, not linspace); Kinematics; (a) Max height (relative + absolute); (b) Two velocity solutions at y = 1000 m; Find times where y crosses y_target (within tolerance) and keep the first crossing in each branch.; Split into rising vs falling using sign of v (positive = rising, negative = falling); Pick representative indices (first from each list); Plot v vs y, showing BOTH solutions at y_target; Create line segments for (y, v); LineCollection colored by time; Mark the two solutions; Annotations | 2 outputs: stream, display_data PNG |
| 47 | markdown | Finding Velocity and Displacement from Acceleration |  |
| 48 | markdown | Kinematic Equations from Integral Calculus | 1 {admonition} Checkpoint |
| 49 | markdown | **Example Problem**: Motion of a Motorboat | 1 {exercise} |
| 50 | code | Time array; Functions; Find stopping time; Plot setup; --- Annotations specific to each panel ---; Velocity panel arrows; Position panel reference line + arrow | 2 outputs: stream, display_data PNG |
| 51 | markdown | Supplemental Review |  |
| 52 | markdown | In-class Problems |  |
| 53 | markdown | Homework; Conceptual Problems; Problems  |  |

## Figure reconciliation

All ten labels in the existing figure plan match source, in order:

| Figure | Cell | Native label |
|---|---|---|
| 3.1 | 7 | `velocity-slope-fig` |
| 3.2 | 8 | `position-graph-fig` |
| 3.3 | 14 | `acceleration-direction-fig` |
| 3.4 | 15 | `acceleration-example-fig` |
| 3.5 | 17 | `acceleration-slope-fig` |
| 3.6 | 24 | `constant-accel-fig` |
| 3.7 | 27 | `displace-accel-fig` |
| 3.8 | 33 | `time-accel-fig` |
| 3.9 | 37 | `two-body-pursuit-fig` |
| 3.10 | 43 | `free-fall-ball-fig` |

All twelve additional planned visuals match saved outputs in cells 5,9,19,25,28,34,36,39,40,44,46,50 respectively. Cell 40 is HTML animation, not a PNG. The existing figure plan's stopping aircraft is inconsistent with the actual 40 s interval: final velocity is +10 m/s, not zero. Use trapezoidal displacement 1600 m over the stated interval; optional extrapolated stop must be explicitly separate. Figure 3.6 caption currently reveals the requested final velocity; remove answer from problem-facing artwork/caption in the authorized figure pass. Review other problem figures for leakage. Preserve labels, attribution and static-first layout; verify remote asset content before redrawing. Donor figures 1.22, 1.24, 1.11, 1.12, 1.15, 1.18 and synchronized graph pairs 1.21/1.23 remain unverified candidates.

## Scientific and instructional findings

- Cell 7: zero displacement at initial instant does not imply zero instantaneous velocity; stationary points need not be extrema. Correct grammar in definition and avoid asserting nonzero velocity at every later time.
- Cell 10: total distance is nonnegative, not necessarily positive; round trip can have zero distance if stationary.
- Cell 14: reversal does not guarantee crossing origin without initial position and sufficient time. Acceleration is rate of velocity change, not merely change. Preserve signed speed-up/slow-down explanation.
- Cell 17: zeros of acceleration are stationary velocity candidates, not necessarily extrema. Qualify derivative note accordingly.
- Cell 26: displacement contains linear and quadratic terms, not generally proportional to time squared; fix sentence fragment.
- Cell 32: divergence as interval shrinks requires fixed nonzero velocity jump; smooth motion has finite derivative. Preserve equation-selection table.
- Cell 37: pursuit cases are not exhaustive; positive relative acceleration can catch a faster leading object even when initial follower velocity is smaller. Use common clock, separation and physically admissible positive root; distinguish meeting at initial instant from catch.
- Cell 42: free fall includes upward motion under gravity alone; g is positive magnitude, acceleration component depends on axis. Clarify release vs throw.
- Cell 48: indefinite antiderivative includes arbitrary constant; sqrt(x²)=|x|. Fix duplicated 'the'. Explicit initial conditions and signed areas; no new calculus complexity.
- All 14 worked examples currently lack collapsed solution; retain visible problem/figure and separate native verification cell. Cells 16 and 19 stored stream wording differs from current code; cell 19 endpoint uses first-order backward difference while heading calls all results central difference. Reexecute in memory during .03, label endpoint method or use second-order one-sided formula; compare outputs and preserve precision.
- Cells 34,39,40,44,46,50 use sampled event selection; validate exact physical roots independently, distinguish approximate samples and use interpolation/root checks where useful. Cell 46 first within tolerance is not exact crossing. Cell 45 missing explicit (b) marker. Preserve original givens.

## Independent numerical reference checks (internal, not student-facing)

| Example cells | Reference result |
|---|---|
| 4/5 | −0.75 km, magnitude 0.75 km, −0.75/58 km/min, 3.75 km |
| 8/9 | +1, 0, −0.5 m/s on open intervals; derivative undefined at 0.5 and 1 s |
| 11/12 | 9 and 9.5 m/s |
| 15/16 | −15/1.8 = −8.333… m/s² |
| 18/19 | v = 15,20,15,−25 m/s; a = 10,0,−10,−30 m/s² |
| 24/25 | +10 m/s; 1600 m displacement |
| 27/28 | 0.5×26×5.56² = 401.8768 m |
| 30/31 | sqrt(2×26×402) = 144.582… m/s; rounded input differs from prior exact displacement |
| 33/34 | 10 s (negative root −20 s excluded) |
| 35/36 | 7133.333… and 9533.333… m/s |
| 38/39/40 | 5 s, 50 m; initial equality is not catch |
| 43/44 | positive root of 4.905t²+4.9t−98=0; approximately 4 s, −44.1 m/s |
| 45/46 | 5000+200²/(2×9.81) m; ±sqrt(200²−2×9.81×1000) m/s |
| 49/50 | v=5−t²/8; stop sqrt(40) s; x−x0=5t−t³/24, stop displacement 21.08185… m |

Assignment checks: all eleven prompts retained. In-class 1: 20.8 km east / 68 min; 2: constant 5 m/s; 3: 6500/60 m/s² and divide by 9.81; 4: use positive roots for 210 m and 340 m nose travel; 5: use upward-positive g and positive water-impact root. Homework 1: zero displacement; 2: zero velocity at apex, direction reverses, acceleration unchanged; 3: +2 and −2 m/s, equal speeds, zero average; 4: 60/18 m/s²; 5: 65²/(2×0.25), time 65/a; 6: height 0.5×9.81×2.35²−8×2.35, positive downward-launch root. No answer additions to student notebook.

## Reading and regression evidence

Chapter 3 source inventory matches recorded counts: conceptual 4572, examples 3589, checkpoints 211, assignments 472, reference 78, multimedia 0, code lines 700, outputs 26, examples 14, media blocks 8; recorded estimates 35/30 min, no revision date. Earlier Chapter 1/2 historical reading audit differs from current classifier; preserve records, compare against accepted milestone source rather than silently refreshing. All other chapter counts match historical audit. Source validation 14 active chapters, 18 inherited candidates, zero new. Registry passed. Explicit unittest modules with PYTHONPATH=tools: 66 cases, 60 pass, 6 skip; broad discovery is unsuitable because CLI browser scripts parse arguments at import. All seven Node suites passed. Python 3.13.5; pinned JupyterBook executable unavailable. No fresh pinned parsed build, browser tests, actual image visual audit, donor inspection or exact hosted artifact review. Existing Chapter 2 pending evidence remains pending. No code cells executed or saved outputs altered in this planning pass.

## v1.2.02 disposition

Main-text findings corrected in eleven cells. Original audit retained as baseline evidence. Figure-caption answer leakage, example solutions and code issues remain deferred to their authorized passes. Native reference tokens unchanged; remote targets and rendered numbering not independently checked. Source conceptual words 4741; all other counts unchanged.


## v1.2.03.02 — Authorial style alignment (internal; public VERSION 1.2.00)

Reviewed all 14 Chapter 3 worked examples individually. Consolidated the racehorse, airplane and dragster derivations, refined transitions in the remaining examples, clarified the acceleration interpretation and motorboat initial conditions. Adopted a self-contained worked-example style guide; continuous symbolic-to-numerical blocks and inline model conditions are permitted. Private instructional reference excluded. All problem statements, figures, native code and saved outputs retained. No new calculus cross-book links. Source-level structural and numerical comparison completed; display precision differences retained where values agree after rounding. Rendered dropdown association and animation playback remain pending.


## v1.2.04 — Checkpoints and multimedia (internal; public VERSION 1.2.00)

Converted all 12 Chapter 3 margin checkpoints to the accepted main-text etamu-checkpoint format with unchanged visible questions and collapsed Check your reasoning answers. Answers cover signed displacement, distance, average velocity, graph slopes, speed, acceleration direction, piecewise constant acceleration, equation selection, pursuit, gravity and signed area. Migrated four legacy embeds to etamu-watch/etamu-video with original creator links and video IDs, contextual descriptions, descriptive iframe titles, 16:9 ratios and direct YouTube fallback links. Descriptions reflect the surrounding instructional context; external video content and availability were not independently checked. Preserved all three supplemental review links. Linked the existing displacement and vector-addition reminders to Chapter 2 using local MyST notebook paths (one section anchor); target source and heading verified, rendered resolution pending. No CalculusGuide connections. Only cells 3, 7, 10, 14, 17, 22, 32, 37, 42 and 48 changed from v1.2.03.02. All 14 examples, 15 native code cells, 27 saved outputs, numbered figure blocks, assignments and other 44 cells preserved. No new infrastructure or CSS.

Local verification: notebook schema, exact prompt preservation, figure-block equality, source validator (14 chapters, 18 inherited candidates, zero new), accepted registry, 60 Python tests passed (6 skipped), seven JS suites passed. Reading classification: conceptual 4644 to 4639; checkpoints 211 to 404; multimedia 0 to 46; examples 3455, assignments 472, reference 78, code lines 690, outputs 27, examples 14 and media blocks 8 unchanged; no Chapter 3 diagnostics. Pinned JupyterBook, Sphinx, MyST and docutils unavailable; rendered dropdown association, checkpoint collapse, Watch responsiveness, external playback, rendered links and animation playback remain pending. Existing computational outputs not reexecuted because unchanged. No baseline refresh, deployment, consolidation or handoff. Next v1.2.05.

## v1.2.04.02 — Narrative mathematical reasoning (internal; public VERSION 1.2.00)

Revised the prose in all 14 Chapter 3 Math sections individually (cells 4, 8, 11, 15, 18, 24, 27, 30, 33, 35, 38, 43, 45, 49). Physical motivation, intermediate interpretation and continuity between parts replace short equation-introduction clauses. All existing display equation blocks are identical; all text outside Math sections and the other 40 cells are unchanged, including native code and saved outputs. Added the permanent narrative standard to the worked-example guide, design principles and revision rules. Private homework excluded; calculus links deferred. Local checks: notebook schema, exact display-equation comparison, cell preservation, accepted figure registry, source validation (14 active chapters, 18 inherited candidates, zero new), 68 Python tests passed and 6 skipped, seven JavaScript suites passed. Unchanged code not reexecuted. Rendered acceptance and hosted milestone hotfix confirmation remain pending. No deployment, tag changes, consolidation or handoff. Next planned implementation v1.2.05.
