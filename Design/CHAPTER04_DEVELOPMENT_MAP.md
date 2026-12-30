# Chapter 4 development map — v1.3.02.05.01

Baseline: v1.3.00; target v1.4.00. Author approved all seven decisions following the v1.3.01 read-only inventory. The contract is recorded; the explanatory-text editorial phase is complete subject to outstanding author decisions and rendered verification. Use Instant; no handoff or publication without explicit authorization.

## Inventory

`Chapter04/motion-in-2D-3D.ipynb`: 44 cells, eight executable cells (4, 7, 10, 16, 19, 24, 37, 41; zero-based), 13 exercises, nine solution dropdowns, 13 figure-md blocks and one glue figure, nine checkpoints, six YouTube directives. Prior inventory reports seven in-class and six homework problems, one PhET activity. Preserve assignments and existing roadmap. Four sections: Displacement and Velocity Vectors; Acceleration Vector (including projectiles); Uniform and Nonuniform Circular Motion; Relative Motion in One and Two Dimensions. Prerequisites: vectors, trigonometry, derivatives, integrals, quadratics and parametric motion. No new CalculusGuide dependency.

## Approved correction scope

- Vector kinematics: clear surface errors, derivative notation, consistent vector conventions; preserve author voice and conceptual sequence.
- Projectile motion: equal-height assumption for standard range, physical launch-angle domain and maximum, Figure 4.9 drag/ideal caption alignment. Keep optional calculus framing and avoid unnecessary technical expansion.
- Circular motion: use exact similar-triangle ratio of finite vector differences before the instantaneous limit; correct malformed derivative notation; distinguish signed tangential acceleration from magnitude.
- Relative motion: consistently oriented nonrotating frames and clear frame indices.
- Worked examples: retain intermediate precision, symbolic-first narrative and concise verification. Any substantive change beyond this approved scope requires separate approval. No assignments changed.

## Worked examples and computation

Review individually: Polar Orbiting Satellite; Calculating the Velocity Vector; Finding an Acceleration Vector; Finding a Particle Acceleration; A Skier; A Fireworks Projectile Explodes; The Tennis Player; Comparing Golf Shots; Creating an Acceleration of 1 g; Circular Motion of a Proton; Total Acceleration during Circular Motion; Motion of a Car Relative to a Truck; Flying a Plane in a Wind. Convert four remaining exposed solutions. Preserve problem data and five-part structure; use repository worked-example guide over conflicting legacy external template wording. Execute revised cells and independently check all 13 results. Review satellite geometry, SymPy helper, Plotly fallback, skier time scale, range plot, relative-frame triangle and airplane geometry. No automatic conversion of every fenced verification into a native cell. Preserve parameter-aware Wrap and copied source.

## Figure batches (baseline numbering)

| Figure | Stable source identifier | Development target |
|---|---|---|
| 4.1 | 3D-position-fig | Physical origin and readable projection |
| 4.2 | 3D-displacement-fig | Common origin and endpoint displacement |
| 4.3 | 3D-path-fig | Curved path and limiting tangent |
| 4.4 | independent-path-fig | Synchronized two-ball comparison |
| 4.5 | skier-fig | Physical setup and coordinate consistency |
| 4.6 | soccer-ball-fig | Physical artwork and ideal model |
| 4.7 | projectile-components-fig | Equal-time velocity components |
| 4.8 | fireworks-fig | Launch/apex geometry without answer leakage |
| 4.9 | air-resistance-fig | Ideal versus drag and launch comparisons |
| New | To be assigned | Uniform circular motion and similar triangles |
| New | To be assigned | Nonuniform radial/tangential acceleration |
| 4.10 | subscripts-fig | Physical frame notation |
| 4.11 | vector_2D_diagram (glue key) | Relative position triangle; investigate fig-vector-2D references |
| 4.12 | car-truck-relative-velocity-fig | Verify existing geometry and provenance |
| 4.13 | plane-wind-fig | Wind triangle |
| 4.14 | pebble-beach-displacement-fig | Preserve assignment artwork |

Two new numbered figures and native renumbering approved; retain existing labels. See FigurePlans/04-motion-in-2d-and-3d.md for donor leads. Seven additional visuals: 3D displacement, satellite, particle trajectory, skier, range-angle, relative-position and airplane plots. Verify donor assets and provenance before reuse. Use Chapter 3 plot targets conditionally, not blanket changes. Inspect actual output, clearance, captions, alt text and credit.

## Media and activities

M01 displacement-to-tangent; M02 independent perpendicular motions; M03 circular-motion vectors; M04 two observers of one projectile. M05 projectile velocity components optional only if static/interactive treatment insufficient. Reuse smooth arrows, separate realistic assets, native Colab render commands and posters. Author renders and accepts actual media before integration.

I01 displacement/tangent; I02 projectile components; I03 range/drag; I04 circular motion; I05 relative frames. I06 wind heading optional. Replace PhET; static-first tabs where paired, standalone Explore otherwise. Distinguish I02 temporal evolution from I03 model comparison. Reuse existing bridge, Explore, vector and free-fall components without altering protected shared files. Right controls, top legends, compact results, reset, keyboard/touch, theme and iframe synchronization. Convert seven legacy margin checkpoints and review two existing main-text checkpoints; migrate six videos to Watch. Recalculate reading metadata after instructional changes, not now.

## Release roadmap

| Release | Scope and acceptance gate |
|---|---|
| 1.3.01 | Read-only inventory; author approved |
| 1.3.02.01 | Documentation contract; exact preservation and strict validators |
| 1.3.02.02 | Complete: vector kinematics exposition; strict validators passed |
| 1.3.02.03 | Complete: projectile exposition; strict validators passed |
| 1.3.02.04 | Complete: circular and relative exposition; authorized Figure 4.7 caption fix |
| 1.3.02.04.01 | Complete: milestone publication closure gate; local regression passed |
| 1.3.02.05 | Complete: integrated editorial source review; stable labels, no new findings; author decisions pending at that release |
| 1.3.02.05.01 | Complete: author-approved parallel linear/angular equations; next v1.3.03.01 |
| 1.3.03 | Five subreleases: four section example batches and integrated numerical verification |
| 1.3.04 | Four subreleases: checkpoints, Watch, exercise presentation, reading metadata |
| 1.3.05 | Four or more vector-kinematics figure subreleases |
| 1.3.06 | Five or more projectile figure subreleases |
| 1.3.07 | Four circular figure subreleases: uniform, triangles, nonuniform, verification |
| 1.3.08 | Four or more relative-motion figure subreleases |
| 1.3.09 | Manim artwork, scenes, author renders, corrections and integration |
| 1.3.10 | Independent JS activity development and integration |
| 1.3.11 | Integrated hosted verification and registry reconciliation |
| 1.3.12 | Final acceptance and milestone readiness |
| 1.4.00 | Milestone audit, narrative, full source and cumulative delta |

Dependencies: exposition before corresponding examples/figures; artwork before animation; author render approval before media integration; static figures before paired activities; exact authorized candidates before hosted verification; final author acceptance and no open exceptions before milestone. Each batch requires source/science checks, actual visual inspection and author acceptance where relevant. Verify 1024/1280/1440/1920 px and mobile with actual book sidebars, both themes, accessibility and resizing. Preserve accepted hashes and restoration candidates; no unrelated shared changes. Public VERSION remains 1.3.00; cumulative deltas relative to that baseline; identify deletions; no release solely for successful verification. README remains user-facing.

## Outstanding dependencies

Pinned build, hosted visual review, donor provenance, independent worked-example execution, reading classification and actual Manim rendering remain pending. Optional media require demonstrated need. Inherited source findings remain intact. No deployment, commit, tag, official release or handoff.

## v1.3.02.02 — Vector kinematics editorial and scientific pass

Reviewed explanatory cells 3, 8, 11, 13 and 17 (zero-based). Edited only 3, 8, 11 and 17: position-vector terminology, displacement versus trajectory, conditional independence of component equations, simultaneous release and explicit no-drag assumption, and surface grammar. Instantaneous acceleration derivatives in cell 13 are already correct; retained unchanged. Existing velocity typography, equations, figures, captions, checkpoints, examples, assignments and native code/output cells retained. The typesetting note receives only an article correction. No new scientific scope authorized or needed; projectile range, circular derivatives and relative frames deferred to their scheduled passes. No public VERSION change or deployment.

## v1.3.02.02.01 — Author-directed pedagogical restoration

Author rejected the velocity-state rewording and coupled-equation qualifications. Restore Chapter 4 notebook cells 8 and 11 verbatim from v1.3.00, including the original state language and independence of perpendicular motions. Retain v1.3.02.02 surface corrections in cells 3 and 17 only. This supersedes the earlier editorial decisions; no other instructional changes. Public VERSION remains 1.3.00.

## v1.3.02.03 — Projectile motion editorial and scientific pass

Edited explanatory cells 20, 23 and 25 only (zero-based): corrected vertical unit vector, angle symbol consistency, lunar flight-time factor (6 rather than 1/6), missing factor 2 in calculus range derivation, equal-height wording, and minor grammar/notation. Retained the original independence framing and optional calculus derivations; clarified the existing forward launch-angle selection and distinguished stationary points from maxima without new calculus. Existing ideal-model assumptions suffice. Deferred figure 4.7 caption typo (a_x = x rather than 0), figure 4.9 ideal/drag mismatch and range plot domain to figure releases; no caption or code changes. Author review before any expanded discussion of vertical-only/downward launches, quadrant-aware inverse tangent, or drag-model qualifications. All examples, checkpoints, figures, assignments and code/output cells unchanged. Next: v1.3.02.04. Public VERSION 1.3.00.

## v1.3.02.04 — Circular and relative motion editorial and scientific pass

Corrected Figure 4.7 caption only (cell 20, author authorized: a_x = x to a_x = 0). Cell 28: repaired malformed velocity derivative, corrected finite chord magnitudes to 2r sin(Delta theta/2) and 2v sin(Delta theta/2), retaining the original similar-triangle ratio and limit derivation; minor grammar. Cells 32, 35 and 36: surface grammar only. Cell 30 reviewed unchanged. No other captions, figures, examples, assignments, code or outputs changed. Author review pending: whether to remove the dimensionally inconsistent intermediate angular equation using v_parallel in cell 30 or replace it with an explicit analogy; whether to incorporate initial phase in position/velocity/acceleration equations; whether to clarify radial acceleration as the direction-change contribution rather than literally the rate of change of direction, signed tangential component, and aligned nonrotating reference-frame assumptions. These substantive wording/model changes are not implemented. Public VERSION remains 1.3.00. No deployment or handoff.


## v1.3.02.04.01 — Milestone publication gate

Milestone closure requires explicit author acceptance, exact consolidated commit SHA, successful build and Pages deployment, immutable remote tag pointing to that SHA, and a published non-draft/non-prerelease GitHub Release with nonempty notes and both uploaded nonempty source and cumulative changed-files ZIP assets. Record workflow run URL, SHA, tag, release URL and asset evidence in VERIFICATION.md before closing the milestone or starting the next chapter. Ordinary pushes and default dispatches remain nonpublishing; skipped publication is not closure. For new milestones the publisher derives the delta from the previous milestone tag (which must exist, have the expected VERSION and be an ancestor); deletions are listed in MILESTONE-DELETIONS.txt when present. Existing incomplete releases fail verification without mutation; repair manually with explicit authorization and reverify. The API gate checks metadata and asset presence, not downloaded asset hashes; retain local archive verification and author review of notes and assets. Do not retrospectively modify accepted releases. Author reports v1.3.00 manually published before Chapter 4 commits; remote evidence not independently inspected.

Next: v1.3.02.05 integrated editorial review; no instructional changes in this patch.

## v1.3.02.05 — Integrated editorial review

Documentation-only closure of the explanatory-text editing phase; not final scientific or rendered acceptance. Reviewed cells 3, 8, 11, 13, 17, 20, 23, 25, 28, 30, 32, 35 and 36. No new author approval for the outstanding scientific candidates was supplied. Preserve cell 30 intermediate angular equation (dimensionally inconsistent if v_parallel denotes linear velocity; explicit decision still required before milestone), zero-phase assumption, tangential/radial terminology and aligned-frame assumptions. No expanded launch cases, inverse-tangent discussion or drag qualifications. Preserve author-restored cells 8 and 11 exactly as in v1.3.00; retain established roman velocity and initial-subscript conventions. Figure 4.7 caption a_x = 0 confirmed; earlier deferral superseded. All figure identifiers and numref/eq/ref occurrences unchanged from milestone; fig-vector-2D has two inherited source candidates despite its glue name, requiring rendered verification in relative-figure batch. No blanket notation rewrite. Notebook unchanged from v1.3.02.04.01; nine cells differ from milestone (3, 17, 20, 23, 25, 28, 32, 35, 36). No new instructional edits.

Figure dependencies: v1.3.05 vector figures and tangent geometry; v1.3.06 ideal/drag caption alignment (4.9), physical range-angle plot domain (cell 24), projectile component artwork (4.7 caption already fixed); v1.3.07 two approved new circular figures, native renumbering and exact chord geometry; v1.3.08 relative-frame glue reference, triangle geometry and wind figure. Preserve stable labels, assignments, donor provenance and author visual acceptance requirements. Pinned build and hosted cross-reference review remain pending.

Worked-example sequence (zero-based cells):

| Release | Scope |
|---|---|
| 1.3.03.01 | Vector kinematics: satellite (6/7), velocity (9/10), acceleration vector (14), particle acceleration (15/16), skier (18/19). |
| 1.3.03.02 | Projectile examples: fireworks (21), tennis (22), golf (26). |
| 1.3.03.03 | Circular examples: 1 g (29), proton (31), total acceleration (33). |
| 1.3.03.04 | Relative motion: car/truck (39), airplane (40/41). |
| 1.3.03.05 | Integrated independent numerical verification of all 13 examples; review outputs, precision, units, canonical dropdowns and figure dependencies. |

Use Problem/Model/Math/Conclusion/Verification, equation-free Model, narrative symbolic-first Math, concise calculator-style Python, full intermediate precision and units. Preserve original problem data and figures; flag substantive scientific changes for approval. Convert exposed solutions in 6, 9, 15, 40. Execute revised verification and compare numerical results independently; preserve unrelated native cells and stored outputs. Figure redesign remains separate. Public VERSION 1.3.00; milestone publication closure gate remains mandatory. No deployment or handoff.

## v1.3.02.05.01 — Author-approved angular kinematics analogy

Author explicitly approved the concise introductory sentence and parallel linear/angular equations in cell 30. The inconsistent intermediate equality is resolved; historical pending entries above are superseded for this issue only. No extra explanatory sentence. Other scientific candidates remain unchanged and unapproved. Next: v1.3.03.01 vector kinematics worked examples. Public VERSION 1.3.00.

## v1.3.03.01 — Vector kinematics worked examples

Reviewed five examples in cells 6, 9, 14, 15 and 18. Added canonical solution dropdowns to 6, 9 and 15; retained existing dropdowns in 14 and 18. Revised narrative and symbolic displacement, normalization and skier evaluation to retain guard digits. Simplified native velocity verification (cell 10) to match existing inline calculator and refreshed stdout; retained optional SymPy tip. Preserved all other native cells and graphical outputs, problem statements and figure blocks. Numerical checks: satellite 12509 km approximately, direction -67.5 degrees; velocity (8,3,5) km/s, speed sqrt(98); acceleration (5,4,-24) km/s², norm sqrt(617); particle turnaround 5 s, x=25 m, return x=0 at 10 s; skier position approximately (217,-88.2) m and velocity (24.4,-6.54) m/s. Skier plot uses rounded acceleration coefficients; defer synchronization to figure pass. Existing inline verification and native plots retained; native verification migration for examples 14,15,18 remains pending integrated verification. Source and final-only accepted figure checks passed; milestone tests 11 passed. No pinned build or hosted review. Public VERSION 1.3.00. Next v1.3.03.02 projectile examples.


## v1.3.03.02 — Projectile motion worked examples

Three projectile examples (cells 21, 22, 26): symbolic-first narrative, unrounded apex and catch calculations, explicit descending root, exact range-based golf trajectory coefficients. Existing problem statements, figures, dropdowns, inline verification code and all native cells preserved. Executed all three fenced Python checks using Agg; independent scalar checks agree. Native verification organization remains pending integrated review. Golf rolling explanation retained; actual rolling depends on impact and surface, not modeled here. No hosted build or deployment. Next v1.3.03.03 circular examples.


## v1.3.03.03 — Circular motion worked examples

Revised Math sections in cells 29, 31, 33 only; retained canonical dropdowns, equation-free Models, problem data, conclusions, verification code and plots. Symbolic-first radius, proton phase and perpendicular acceleration components retain guard digits. Next v1.3.03.04 relative motion; native verification migration remains pending integrated review.


## v1.3.03.04 — Relative motion worked examples

Revised Math in cells 39 and 40; added canonical collapsed airplane solution with problem figure remaining visible. Preserved both problem statements, figure blocks, Models, Conclusions, verification code, all other cells and metadata. Symbolic frame subtraction and wind cancellation retain full precision. Executed car inline calculator and airplane native cell with Agg; independent scalar checks agree: car 106.301458 km/h at 41.185925 degrees north of east (existing analytical 110 km/h is coarser rounding than Python 106 km/h); airplane 12.247324 degrees east of north, 229.532694 km/h northward, zero east-west component. Retain existing final rounding; reconcile display precision and native car verification in v1.3.03.05. Source validation: 14 chapters, 18 inherited candidates, zero new; final-only accepted figure check passed; milestone tests 11 passed. No pinned build or hosted checks. Public VERSION unchanged. Next v1.3.03.05 integrated verification of all 13 examples.


## v1.3.03.05 — Integrated verification: 13 examples have ordered sections and collapsed solution directives, 13 immediate native verification cells, ten migrated snippets and one duplicate removed. All 13 executed with Agg; independent scalar spot checks for each passed. Existing native cells and outputs retained. New outputs captured for migrated snippets. Particle example retains both original Matplotlib method and existing Plotly visualization; added numerical turnaround check. Skier plot still uses rounded coefficients; defer to figure phase. Analytical final answers follow significant-figure rules; Python verification may display additional digits. Preserve full intermediate precision and compare underlying values, not identical display rounding. In the car example, 110 km/h and 106 km/h agree under this rule (author clarification). Source validation: 14 chapters, 18 inherited candidates, zero new; final-only registry passed; 11 milestone tests passed. Pinned build and hosted checks pending. VERSION unchanged. Next: v1.3.04.01 checkpoints.


## v1.3.04.01 — Main-text checkpoint standardization

Converted seven margin checkpoints and standardized two existing main-text checkpoints in Chapter 4. All nine questions preserved verbatim at their original locations; added concise reasoning in native collapsed dropdowns using canonical tip etamu-checkpoint and etamu-checkpoint-answer classes. Eight Markdown cells changed (3, 8, 11, 19, 23, 28, 34, 40; zero-based); other cells and metadata unchanged. Source checks: 14 active chapters, 18 inherited candidates, zero new; final-only accepted-figure validation passed; 11 milestone tests passed. Targeted checks confirmed nine canonical dropdowns and exact question preservation. Pinned build, rendered keyboard, responsive and theme checks pending. No shared infrastructure or public VERSION changes. No deployment or handoff. Next: v1.3.04.02 Watch admonitions.


## v1.3.04.02 — Watch admonition standardization

Migrated six legacy YouTube blocks to canonical etamu-watch admonitions with etamu-video, descriptive contextual titles, 16:9 ratio, short instructional introductions and direct YouTube links. Preserved exact creator links, video IDs and placement in cells 5, 8, 13, 23, 34 and 47 (zero-based). All other 48 cells, metadata and surrounding text unchanged. Titles and introductions are contextual descriptions, not verified official video titles. Source validation: 14 active chapters, 18 inherited candidates, zero new; final-only accepted-figure validation exited successfully; 11 milestone tests passed. Targeted source checks confirmed six canonical blocks and no legacy YouTube directives. External availability, captions, playback, rendered responsive layout, theme and links not verified; pinned build not run. No shared infrastructure or public VERSION changes. No deployment or handoff. Next: v1.3.04.03 exercise presentation.


## v1.3.04.03 — Exercise presentation standardization

Audited all 13 exercises against Chapter 3 and the canonical native verification convention. Restored missing four-backtick dropdown closure in car/truck example (cell 48); normalized heading/fence spacing and one blockquote marker in 12 exercise Markdown cells (9, 14, 16, 20, 24, 26, 31, 35, 38, 41, 48, 50). All 42 other cells, all native code and saved outputs, problem wording, figures/captions, analytical text and significant-figure decisions preserved. Source checks confirmed 13 ordered five-stage structures, three section separators each, visible problem before dropdown, no explicit open option, matching align* delimiters, immediate native code with executed non-error outputs. Existing figure placement retained, including solution-only car/truck figure. Copy/Wrap script and configuration unchanged; actual dropdown behavior, math typography, figure layout, code association, saved output display, Copy/Wrap and responsive/theme/keyboard behavior require rendered acceptance. Pinned build not run; no numerical reexecution in this presentation-only pass. Source validator: 14 chapters, 18 inherited candidates, zero new; final-only accepted-figure check passed; 11 milestone tests passed. No deployment or handoff; VERSION 1.3.00 unchanged. Next: v1.3.04.04 reading metadata and presentation audit.


## v1.3.04.04 — Reading metadata and presentation audit

Chapter 4 source revision registered as 2026-12-28 (actual source revision in preceding subreleases, not build date); Chapter 2 and 3 dates unchanged. Existing TOC integration already includes Chapter 4. Source counts relative to v1.3.00: conceptual 3466→3476, examples 4473→4128, checkpoints 199→412, assignments 668→668, multimedia 41→125, reference 0→0, examples 13→13, code lines 624→594, output records 11→25, media blocks 13→13 (not unique media). Legacy implicit code closure diagnostic removed. Rates unchanged at 150/120 wpm, ceiling to five minutes: conceptual 25→25 min, example 40→35 min. Changes reflect accumulated editorial and exercise revisions, checkpoint reasoning, Watch introductions and native code migration; source counts are heuristic, not parsed baselines. Formal captions inherit surrounding conceptual/example/assignment category; code and outputs excluded, checkpoints and Watch excluded, assignments excluded. Source checks: nine checkpoint wrappers, six Watch wrappers, thirteen exercises with ordered headings, collapsed dropdown and immediate native code/output. No notebook or shared classifier changes; all other chapter source estimates identical. Reading tests 28 run, 23 passed, five dependency skips; source 14 chapters, 18 inherited candidates, zero new; final-only accepted figure validation passed; milestone tests 11 passed. No parsed audit artifact or pinned JupyterBook executable available locally; parsed caption classification, exact published metadata, responsive layout, dropdowns, Copy/Wrap, external video playback and rendered links remain pending hosted acceptance. Do not treat provisional estimates as accepted rendered baseline. No deployment, consolidation or handoff. VERSION 1.3.00. Next v1.3.05.01 position vector figure (4.1), bounded vector figure development per FigurePlans/04-motion-in-2d-and-3d.md.


## v1.3.05.01 — Figure 4.1 position vector candidate. Original Matplotlib orthographic schematic, ground reference O, particle P and dashed coordinate projections; azimuth −28°, elevation 15°, projected r/y separation 31.25°. Label above vector midpoint; neutral axes and thicker blue arrow. Only figure block in cell 3 replaced; all other cells and metadata preserved. SVG and PNG preview reproducible from tools/generate_chapter04_position.py. Source validator: 14 chapters, 18 inherited candidates, zero new; final-only accepted figure validation passed; 11 milestone tests passed. Candidate not accepted; author visual approval and pinned build/hosted responsive and theme checks pending. VERSION unchanged; no deployment or handoff.


## v1.3.05.02 — Figure 4.2 displacement vector

Author explicitly approved all five Figure 4.1 criteria; its generator, SVG and PNG now protected by registry file hashes. Hosted verification remains pending. Figure 4.1 directive block unchanged (SHA-256 `321b46876567a77ce3c122e211637a56dfa823f55514471cf95217335a5705f4`); block hash documented here, not automatically enforced by existing registry because cell 3 contains other figures and exposition. Figure 4.2 candidate uses same orthographic camera, ground plane, typography and blue position arrows, with orange displacement from P1 to P2 and dashed vertical projections. Original label retained; only Figure 4.2 block changed. Geometry checks passed; source validator 14 chapters, 18 inherited candidates, zero new; accepted-figure final-only check passed; 11 milestone tests passed. Figure 4.2 author acceptance, pinned build and hosted visual verification pending. VERSION unchanged. No deployment or handoff.


## v1.3.05.03 — Path difference and tangent velocity

Author explicitly accepted Figure 4.2; generator, SVG and PNG protected by registry file hashes, hosted verification pending. Figure 4.2 directive SHA-256 dfbb1804175e2ac0e51dd99488f5b1e3a90c8830d96718025a9f866615e156eb recorded but not automatically enforced. Both earlier figure blocks unchanged. Figure 4.3 candidate uses same orthographic camera, blue position vectors, orange long and short chords, gray trajectory and green analytic tangent. Original label retained; only figure block changed. Projected closure and derivative limit checks passed. Source validator: 14 chapters, 18 inherited candidates, zero new; final-only registry check passed; 11 milestone tests passed. Existing prose unchanged, including potentially ambiguous path versus displacement sentence; flag for author review. Pinned build and hosted checks pending; candidate not accepted. VERSION unchanged. No deployment or handoff.


## v1.3.05.04 — Displacement and satellite verification plots

Author explicitly accepted all five Figure 4.3 criteria; three files protected in registry, hosted verification pending. Figure 4.3 directive SHA-256 bf2169ff47a9c0b25dedfb300a834a0028c0513b2053ca07e2e62ba764846a85 recorded (not automatically enforced). Only code cells 4 and 7 and their saved graphical outputs changed; all 52 other cells unchanged, including accepted figure directives. Original 3D components retained, equal box aspect and accepted camera, fixed xy projection appended. Satellite uses Earth-centered xy orbital plane, true Earth/orbit radii, blue positions and orange displacement; original calculation prefix and stdout exactly preserved. Both cells executed locally with Agg and 16 pt rc context for previews; notebook full execution and hosted typography/layout not verified. Source validation 14 chapters, 18 inherited candidates, zero new; final-only registry check passed; 11 milestone tests passed. Candidate plots await author acceptance. VERSION unchanged. No deployment or handoff. Next v1.3.05.05 particle acceleration and skier visualizations.


## v1.3.05.05 — Particle acceleration and skier visualizations

Author accepted all five v1.3.05.04 criteria; complete cells 4 and 7 (including saved outputs) protected by existing notebook registry hashes, hosted pending. Only cells 17 and 22 changed; optional Plotly cell 18 and skier calculator cell 21 unchanged. Particle static 3D and xy projection show t=5 s, vx=0; original stdout identical. Skier uses unrounded acceleration from 2.1 m/s² and 15 degrees, equal coordinate scaling, position projections and illustrative acceleration arrows (not displacement scale). Both modified cells executed locally with Agg and explicit 20 pt context; three PNG outputs captured. Source validation 14 chapters, 18 inherited candidates, zero new; final-only registry passed; 11 milestone tests passed. Candidate visual acceptance, pinned build, hosted layout/theme/rotation and independent directive hash enforcement pending. VERSION unchanged. No deployment or handoff. Next v1.3.05.06 integrated vector-figure audit.


## v1.3.05.05.01 — Computational visualization corrections

Author rejected the preceding candidate plots. Removed redundant static 3D particle output, retained fixed xy projection and numerical stdout; changed only initial Plotly camera (eye 0.35, -1.65, 1.25; orthographic) and regenerated HTML. Restored milestone skier plot design with unrounded acceleration, equal spatial scaling, plasma, markers every 2 s including 10 s, 20 pt typography, no title or legend. OpenStax figure, calculator and all other 51 cells unchanged. Added distinct instructional roles and refinement principles. Source validation: 14 chapters, 18 inherited candidates, zero new; final-only registry passed; 11 milestone tests passed. Two Matplotlib previews generated and inspected; Plotly HTML generated but browser rendering/rotation not verified. Pinned build and hosted checks pending. Candidates await author acceptance. VERSION 1.3.00; no deployment or handoff. Next v1.3.05.06 after acceptance.


## v1.3.05.05.02 — Skier colormap correction

Author requested modified cool (#0099bb to #cc0088) instead of plasma. Only notebook cell 22 source and PNG output changed; full 0–10 s normalization, equal aspect, trajectory, marker positions and other plotting settings retained. Added colormap contrast principle. Agg execution and endpoint/normalization/aspect assertions passed. Source validation: 14 chapters, 18 inherited candidates, zero new; final-only accepted-figure validation passed; 11 milestone tests passed. All 53 other cells and accepted registry unchanged. Pinned build, hosted checks and author acceptance pending. VERSION 1.3.00; no deployment or handoff.


## v1.3.05.05.03 — Skier plot proportion correction

Author requested taller plotting area and matching colorbar height. Only notebook cell 22 changed: y limits −110 to −20 m, axes-aligned colorbar using make_axes_locatable. Equal aspect and 0–10 s normalization verified; rendered axes heights and lower boundaries agree to floating-point precision. Modified cool, trajectory, markers, typography and physical parameters retained. Actual Agg preview inspected. Strict source validation: 14 chapters, 18 inherited candidates, zero new; final-only accepted-figure validation passed; 11 milestone tests passed. All other cells and registry unchanged. Pinned build, hosted checks and author acceptance pending. VERSION 1.3.00; no deployment or handoff.


## v1.3.05.05.04 — Skier figure layout correction

Restored data-driven limits; 10 × 3.5 inch canvas, centered horizontal colorbar at 60% axes width, matched tick styling. Candidate awaits author acceptance; next v1.3.05.06 integrated audit.


## v1.3.05.06 — Integrated vector-figure audit

Author explicitly approved all five v1.3.05.05.04 criteria. Registered complete cells 17, 18 and 22; cells 4 and 7 and nine figure files remain protected. All three recorded directive hashes match and are now enforced by stable label. Integrated source audit: physical schematics, calculation plots and optional rotation have distinct roles; skier refinement retains modified cool, equal scaling, compact canvas and horizontal colorbar. Notebook unchanged. Hosted build, responsive layout and Plotly browser verification pending; ambiguous path/displacement prose remains for author review. Next v1.3.06.01 Figure 4.4 synchronized two-ball printable sequence; preserve Figure 4.5 pending separate physical schematic review.


## v1.3.06.01 — Figure 4.4 independent motion

Figure 4.4 candidate: retain red/blue paths and synchronized guides from original GIF; static SVG with six equal-time snapshots, shared release and simultaneous landing, equal spatial scale. Original GIF retained. Figure 4.5 next, author acceptance and hosted checks pending.


## v1.3.06.01.01 — Computational visualization hosted layout correction

Author explicitly reopened cells 18 and 22 only. Responsive Plotly candidate (500px height, ResizeObserver, modified cool); skier 10 × 5, automatic aspect, horizontal colorbar. Figure 4.4 candidate and all other cells unchanged. Both corrected hashes protected as pending; renewed author and hosted acceptance required before milestone. Next: hosted correction acceptance and Figure 4.4 acceptance before Figure 4.5.


## v1.3.06.01.02 — Figure 4.4 static and animation integration

Figure 4.4 uses a static-first native tab-set with the unchanged original GIF and SVG, one stable label and unchanged shared caption. During v1.3.09 evaluate M02 Manim replacement only if it adds instructional value; during v1.3.10 evaluate an Interactive tab if useful, without duplicating I02. Both corrected computational cells and Figure 4.4 remain pending acceptance.


## v1.3.06.01.03 — Figure 4.4 animation sizing correction

Reduce only the Figure 4.4 Animation tab GIF display width to 75%, retaining centered alignment, original aspect ratio, static SVG at 100%, shared caption and stable numbering. Author screenshot prompted correction. Combined author and hosted acceptance remains pending before Figure 4.5.


## v1.3.06.02 — Skier physical schematic

Author explicitly confirmed all six hosted visual criteria for v1.3.06.01.03. Protected corrected cells 18 and 22 and Figure 4.4 tab directive, generator, SVG, PNG and original GIF. Independent hosted technical logs and pinned build remain outstanding. Figure 4.5 original qualitative schematic retains lodge origin, 15-degree downhill slope and acceleration projections; course problem and verification unchanged. OpenStax textual image description inspected; original raster retrieval unavailable. Source checks: 14 chapters, 18 inherited findings, zero new; final-only registry passes; 4 accepted-figure and 11 milestone tests pass; tab width tamper and surrounding prose checks pass. Candidate awaits author acceptance. VERSION 1.3.00. No deployment.


## v1.3.06.02.01 — Reproducible Figure 4.4 animation

Authorized Figure 4.4 animation-only replacement. Matplotlib FuncAnimation/PillowWriter, static generator literal parameters read without execution or modification; 6.5 × 5 in at 120 dpi (8 × 5 trial narrowed to reduce whitespace), 41 GIF frames, 6.2 s loop, 1.0 s release and 1.3 s landing holds, six equal-time snapshots, regular ticks and compact margins. Original GIF, static assets, caption, numbering and all other cells preserved. Candidate directive and animation source/GIF hash-protected; final-only gate blocks pending renewed author and hosted acceptance. Manim replacement optional. Source check 14 chapters, 18 inherited, zero new; 4 accepted-figure tests and 11 milestone tests pass. Hosted build not checked. VERSION 1.3.00. Next: realistic layered skier artwork.


## v1.3.06.02.01.01 — Original animation style restoration

Restored original circular markers, explanatory text, dashed paths and constant green horizontal velocity and purple downward acceleration arrows. Release-relative y coordinate matches original; static physical parameters retained. 7 × 6 in, 120 dpi, 41 frames, 6.2 s loop. All frame vector endpoint assertions passed. Source validation 14 chapters, 18 inherited, zero new; accepted-figure validation passed, final-only blocked pending renewed acceptance; 4 accepted-figure and 11 milestone tests passed. Notebook and static assets unchanged. Hosted build pending. VERSION 1.3.00.


## v1.3.06.02.01.02 — Animation Annotation Refinement

Color-matched upper-left horizontal and upper-right vertical motion annotations; neutral lower-left equal-time guide note. Motion annotation font reduced from 16 to 14 pt to avoid overlap. All 41 motion frames passed rendered bounding-box checks against annotations, arrows, paths, guides and markers. GIF 840 × 720, 41 frames, 6200 ms loop, 1000/1300 ms holds unchanged. Source validation 14 chapters, 18 inherited findings, zero new; accepted-figure validation passed; final-only gate correctly blocked; 4 accepted-figure and 11 milestone tests passed. Notebook, static assets and original GIF unchanged. Renewed author and hosted acceptance pending; pinned build not run. VERSION 1.3.00. No deployment.


### v1.3.06.02.02 — Author-supplied skier artwork
Author accepted Figure 4.4 animation v1.3.06.02.01.02; generator, GIF, frames and tab-set protected; hosted verification pending. Author supplied Gemini composite for Figure 4.5, used unchanged (lossless PNG conversion), replacing candidate schematic reference only. Embedded annotations are not editable separately; layered workflow deferred for this figure by author direction. Prior candidate assets retained. VERSION remains 1.3.00.


## v1.3.06.03 — Soccer displacement schematic

Author explicitly accepted Figure 4.5 Gemini artwork and directive; hashes registered, hosted verification pending. Figure 4.6 candidate uses original Matplotlib soccer player and ideal parabolic path with displacement triangle, equal spatial scale and phi, no velocity or acceleration vectors. OpenStax source description inspected; raster unavailable. College donor artwork not retrieved. Realistic assets considered but deferred in favor of editable uncluttered schematic. Label and surrounding exposition preserved. Generator checks geometry and text bounding boxes. VERSION 1.3.00; no deployment.

### v1.3.06.03.01 — Figure 4.6 author acceptance
Author explicitly accepted the realistic ChatGPT-generated soccer artwork. Replaced only the soccer-ball-fig directive; retained previous schematic and generator. Registered exact artwork and directive hashes. Embedded annotations are a specific author-approved artwork exception, not a Matplotlib overlay; caption reconciles r, delta x and delta y with course notation. Hosted build and rendering pending. VERSION remains 1.3.00. Source validation: 14 chapters, 18 inherited findings, zero new; final-only figure validation passed; 4 accepted-figure and 11 milestone tests passed. Other 53 notebook cells unchanged. No deployment or consolidation.

## v1.3.06.03.02 — Python Coding Style Standardization
Audited all Chapter 4 code cells; changed only zero-based cells 4, 7, 17, 22. Explicit figure/axes creation, flat plotting commands, explicit rcParams update and restoration in formerly scoped cells 17/22. Existing inherited typography retained in other cells to avoid appearance changes. Stored outputs and all other cells unchanged. Authorized protected source hashes updated. Sequential execution comparison of all 18 code cells at incoming font sizes 10 and 20: 11 Matplotlib renders per run pixel-identical to predecessor, stdout and font state identical after each cell. myst_nb glue stubbed if unavailable; no hosted build or browser verification. Public VERSION 1.3.00; no deployment.


## v1.3.06.04 — Figure 4.7 candidate: original static Matplotlib velocity schematic informed by OpenStax Figure 4.12 and CollegePhysics Figure 2.17 published descriptions; donor binary not retrieved. Seven equal-time positions, constant horizontal and downward acceleration arrows, changing vertical and tangent resultant velocity, apex zero. Acceleration arrows offset for clarity, separate scale. Caption and alt updated, label retained. Author visual and hosted acceptance pending. Source check 14 chapters, 18 inherited, zero new; final accepted registry check passed; 4 accepted, 11 milestone, 1 style tests passed. VERSION 1.3.00; no deployment.

## v1.3.06.04.01 — Projectile Motion Components Animation
Author accepted static Figure 4.7; generator, SVG, preview and directive protected. New standalone Matplotlib FuncAnimation/PillowWriter GIF candidate uses static g=9.8, vx=14, vy0=14.7, fixed vector scales and colors; faint dashed path, accumulating equal-time markers, apex coincidence shown by dashed resultant over green component and explicit equation. 61 unique motion states passed vector endpoint, component sum, acceleration magnitude, text bounds and arrow/text bounding-box checks. Acceleration offset matches static convention. Release/apex/landing pauses. Static notebook unchanged; tab integration deferred to v1.3.06.04.02, interactive to v1.3.10. Source validation 14 chapters, 18 inherited, zero new; final registry, 4 accepted tests, 11 milestone tests, 1 style test passed. Hosted build pending. VERSION 1.3.00; no deployment.

### v1.3.06.04.02 — Projectile figure scaling and animation integration
Authorized Figure 4.7-only revision: common velocity and acceleration scales increased 25%, larger markers and arrowheads, 19 pt legend, compact margins. Native static-first tab-set, unchanged caption and label; interactive deferred to v1.3.10. Generated 61 motion states with arrow-to-text and endpoint assertions; renewed author and hosted acceptance pending. Public VERSION unchanged.


## v1.3.06.05 — Fireworks apex schematic
Author explicitly confirmed all five Figure 4.7 author and hosted visual criteria for v1.3.06.04.02; existing candidate hashes retained and acceptance flags cleared. Hosted technical logs and pinned build not independently verified. Figure 4.8 candidate replaces only its directive with reproducible Matplotlib artwork showing ground datum, given launch speed and angle, fuse event and nonzero horizontal velocity at apex, symbolic height only. Original source caption and problem inspected; external raster not retrieved. Schematic chosen for clarity over realistic assets. Text bounding-box and apex physics assertions passed; author and hosted acceptance pending. VERSION 1.3.00; no deployment.

## v1.3.06.05.01 — Realistic Layered Fireworks Artwork

Author authorized the Chapter 4 realistic artwork audit and purpose-driven selection rule. Adopted detailed figure dispositions in FigurePlans/04-motion-in-2d-and-3d.md: realistic 4.8, 4.10, 4.12, 4.13 and new nonuniform circular motion; hybrid new uniform circular motion with separate mathematical triangles; retain accepted 4.1–4.7, clean 4.9/4.11, assignment 4.14 and computational plots. Figure 4.12's apparent truck orientation reversal is deferred to its own release.

Figure 4.8 now uses separate original AI-generated landscape and transparent burst assets imported by a Matplotlib generator. Exact ideal trajectory, launch angle and velocity, shared velocity-arrow scale, horizontal apex velocity, symbolic height and ground datum. Old candidate SVG, PNG and generator retained. Changed only the Figure 4.8 image reference, alt text and provenance credit in notebook cell 24; caption teaching text, stable figure label, problem data, solution, every other cell and stored output unchanged. No registry change; visual acceptance pending. Next: v1.3.06.06 projectile range and air resistance after author acceptance. VERSION 1.3.00; no publication, consolidation or handoff.

## v1.3.06.06 — Figure 4.9 Projectile Range and Air Resistance

Author explicitly approved all five visual criteria for v1.3.06.05.01. Figure 4.8's landscape, burst, generator, SVG, preview and complete Markdown directive registered with exact predecessor hashes; hosted technical verification remains pending. Existing protections unchanged.

Figure 4.9 candidate: three equally scaled quantitative panels on level ground, (a) ideal trajectories at 45 degrees with speeds 20 and 30 m/s, (b) ideal 15/45/75-degree trajectories at 25 m/s, (c) ideal versus illustrative quadratic drag at 30 m/s and 45 degrees in still air. Generator uses analytical ideal kinematics and SciPy event-terminated integration for drag, k=0.012 1/m; no additional student-facing mathematics introduced. Exact equal range for complementary ideal angles, greater range at fixed 45 degrees with larger speed, and shorter/lower drag trajectory verified. Drag maximum below 45 degrees confirmed for this specific model (40.70 degrees); no universal drag angle asserted. Reconciled adjacent exposition and caption.

Range-angle native cell 29 restricted to physical 0–90 degree forward-launch domain, keeping both sine curves and highlighting pi/4; refined only associated sentences in cells 28 and 30. Retained reference to 225-degree mathematical maximum outside physical domain. Updated the cell's saved PNG output and restored incoming font state. Other cells, assignments, calculations and accepted figure outputs exact. Figure 4.9 and range-angle candidate pending author and hosted acceptance; no registry entry for unaccepted candidates. PhET replacement deferred to v1.3.10. Next: v1.3.07.01 uniform circular motion after acceptance. Public VERSION 1.3.00; no deployment, consolidation or handoff.


## v1.3.06.06.01 — Range-angle graph domain restoration

Restore full 0–2π range-angle comparison, shaded forward-launch domain, π/4 maximum. Figure 4.9 panels unchanged. Renewed author and hosted acceptance pending.


### v1.3.06.06.02

Figure 4.9 presentation reopened by author; three full-width tabs, original combined artwork retained. Range-angle cell 29 accepted and protected. Renewed Figure 4.9 acceptance pending; interactive reserved for v1.3.10; circular motion follows acceptance.


### v1.3.07.01 — Uniform circular motion
Figure 4.9 renewed author acceptance registered, including original and tab artwork; range-angle protection unchanged. New numbered disk figure uses separate AI-generated overhead asset and exact Matplotlib radial, tangent and inward vectors. Similar triangles deferred. Author visual and hosted technical acceptance pending. VERSION 1.3.00.


### v1.3.07.01.01 — Circular motion vector separation
Radius shown 60 degrees clockwise from tracked particle, same magnitude; velocity and inward acceleration unchanged. Caption distinguishes angular positions. Disk asset unchanged. Rendered preview visually inspected for label clearance and contrast; geometry assertions, source validation (14 chapters, 18 inherited, zero new), accepted-figure final gate, 3 protection tests, 11 milestone tests and Python style test passed. Renewed author and hosted acceptance pending. VERSION 1.3.00.


### v1.3.07.01.02 — Radial guide
Added a dashed radial guide from the origin to the tracked particle beneath the acceleration arrow. Other geometry unchanged. Author and hosted acceptance pending.


### v1.3.07.02 — Circular motion similar triangles
Figure 4.10 author acceptance registered with four file hashes and directive protection; hosted verification pending. New numbered schematic shows exact finite-angle displacement and velocity triangles, tangent vectors and equal angular changes. Candidate requires author and hosted acceptance. Public VERSION 1.3.00.


### v1.3.07.02.01 — Similar-triangle layout refinement
Tightened panel bounds and brought axes closer together on the existing 10 × 5 inch canvas. Vector geometry, colors, typography, caption and notebook unchanged. Geometry assertions, source validation (14 chapters, 18 inherited, zero new), final accepted-figure gate, 3 protection tests and 11 milestone tests passed. Preview visually inspected; renewed author and hosted acceptance pending. VERSION 1.3.00.


### v1.3.07.03 — Nonuniform circular motion
Figure 4.11 author acceptance registered (three files and directive). New nonuniform circular motion figure reuses protected disk asset; exact perpendicular acceleration components and resultant use common scale, with dotted parallelogram guides. Candidate author and hosted acceptance pending. Public VERSION 1.3.00.


### v1.3.07.03.01 — Acceleration annotation refinement
Moved only resultant and tangential acceleration labels closer to their arrow midpoints. Geometry, disk, notebook and protection registry unchanged. Preview visually inspected; source validation 14 chapters, 18 inherited findings, zero new; final protection gate, 3 protection tests, 11 milestone tests and 1 coding-style test passed. Renewed author and hosted acceptance pending. Public VERSION 1.3.00.


### v1.3.07.04 — Integrated circular-motion audit
Author explicitly approved all four renewed Figure 4.12 visual criteria for v1.3.07.03.01. Registered three file hashes and the complete figure-md directive; shared disk and Figures 4.10–4.11 remain protected. Circular-motion source order is 4.10 uniform, 4.11 similar triangles, 4.12 nonuniform; subsequent relative-motion figures are expected to be 4.13 subscripts, 4.14 glued relative-position triangle, 4.15 car/truck, 4.16 plane/wind, 4.17 assignment photo/map. This supersedes legacy figure numbers in the original planning inventory; stable labels remain unchanged. All three generators executed in an isolated temporary directory and geometry assertions passed. Source validation: 14 chapters, 18 inherited findings, zero new; final protection gate passed; 4 protection, 11 milestone, 12 source-validator and 1 Chapter 4 style tests passed; all 12 JavaScript suites passed. Annotation clearance accepted by author; no new quantitative contrast or collision measurements. Pinned build, rendered numbering, hosted responsive layout and cross-reference verification pending. Next: v1.3.08 relative-motion figures, beginning with frame/subscript schematic and inherited glue-reference audit. No artwork, notebook, assignments or public VERSION changes.


### v1.3.08.01 — Reference frames and subscripts
Figure 4.13 replaces the external subscripts image with a compact programmatic P/T/E equation schematic; green linked T subscripts identify the intermediate frame. Realistic vehicle assets evaluated but omitted to focus on notation rather than duplicate physical context. Existing caption retained except attribution; stable label and surrounding exposition preserved. Original external image URL retained in prior archive; image itself not independently retrieved for visual comparison. Inherited fig-vector-2D inventory: two numref uses and one glue:figure declaration with :name: fig-vector-2D, key vector_2D_diagram; source baseline counts two unresolved explicit-label candidates. No changes to glue or references; resolve in v1.3.08.02. Source validation 14 chapters, 18 inherited, zero new; final protection gate, 4 protection tests, 11 milestone tests and 1 Chapter 4 coding-style test passed. Preview visually inspected; author and hosted acceptance pending. VERSION 1.3.00.

### v1.3.08.01.01 — Reference-frame physical context and annotation refinement

Author requested a physical illustration and segmented right-angle U connector, superseding the equation-only candidate. Figure 4.13 now depicts a realistic cutaway train over stationary tracks with a separate west-walking person. Three original unannotated AI-generated assets are imported independently by the Matplotlib generator; all velocity arrows use one scale (0.36 schematic units per m/s), east positive, v_PT=-2, v_TE=+10, v_PE=+8 m/s. The P/T/E relation remains below the illustration with the two green T glyphs connected by a three-segment right-angle U. The existing caption's instructional sentences, label, native numbering, responsive width and all surrounding exposition are unchanged; only accessibility text and provenance were revised. Keep the original assets, source and outputs together on acceptance. No protection registry change until explicit author approval. Hosted technical verification and visual acceptance remain pending. Next: v1.3.08.02 relative-position triangle and inherited fig-vector-2D reference findings. VERSION 1.3.00.

### v1.3.08.02 — Figure 4.14 Relative-Position Triangle

Author explicitly approved all four Figure 4.13 visual criteria in v1.3.08.01.01. Registered exact SHA-256 for the three separate realistic assets, generator, SVG, preview and complete subscripts-fig directive; earlier protections unchanged. Hosted technical verification pending.

Figure 4.14 candidate retains original schematic positions S=(0,0), S′=(1,2), P=(4,3), equal spatial scaling and parallel translated coordinate axes. Purple frame translation (1,2), green relative position (3,1), blue resultant (4,3); exact tip-to-tail closure. Clean mathematical artwork with vector labels, neutral axes and red endpoint; original Matplotlib generator uses explicit figure/axis objects and 20-point base typography. Native figure-md retains exact case-sensitive fig-vector-2D label and both existing numref calls; only cell 45's figure directive replaced. The hidden legacy code cell 46 and its two stored output records are preserved for provenance and no longer required to render the figure. No instructional prose, equation, calculation, assignment or other cell changed. The predecessor inventory already recognized the glue label (18 actual candidates, not counting three stale allowances); retire only the two stale fig-vector-2D baseline entries, leaving the unrelated gravitational allowance untouched. Current actual findings 18, zero new. Native rendered numbering/reference behavior and responsive sizing await pinned/hosted verification. Author visual acceptance pending; do not register the candidate until accepted. Next: v1.3.08.03 car/truck relative velocity. Public VERSION 1.3.00.


### v1.3.08.03 — Car and truck relative velocity
Figure 4.14 author acceptance registered for generator, SVG, preview and complete directive; hosted verification pending. Figure 4.15 reuses separate masked overhead vehicle assets extracted from existing course artwork, with schematic intersection and programmatic velocity arrows. Both frames retain east-facing car and south-facing truck; common scale, vCE=(80,0), vTE=(0,-70), vCT=(80,70). Existing worked solution and significant figures unchanged; only figure asset, alt text and credit revised. Original artwork retained. Source validation 14 chapters, 18 inherited, zero new; accepted-figure gate, 4 protection, 11 milestone and 1 coding-style tests passed. Visual preview inspected; author and hosted acceptance pending. VERSION 1.3.00.


### v1.3.08.04 — Airplane and wind relative velocity
Author approved all four Figure 4.15 visual criteria; registered five file hashes and complete directive, hosted technical verification pending. Figure 4.16 uses a clean exact-scale mathematical triangle rather than realistic airplane and landscape assets, to prioritize the narrow heading angle and tip-to-tail construction in the visible problem. North up, east right, southwest wind 90 km/h, airspeed 300 km/h, ground track due north; heading and ground speed not numerically labeled. Original problem, solution, verification code and outputs unchanged; only plane-wind-fig directive updated, stable label retained. Geometry and text bounding-box assertions passed; preview visually inspected, quantitative contrast and hosted rendering pending. Source validation 14 chapters, 18 candidates, zero new; final accepted-figure gate, 4 protection tests, 11 milestone tests and 1 coding-style test passed. Author visual acceptance pending. Public VERSION 1.3.00.


### v1.3.08.04.01 — Airplane velocity figure layout and realistic context
Author requested a larger figure, vector-only labels, corrected theta placement, and realistic airplane/background. Supersedes the unaccepted Figure 4.16 candidate. Separate AI-generated assets: north-up transparent airplane and overhead rural landscape, imported by the Matplotlib generator. The aircraft is rotated to the air-relative heading; the velocity triangle remains exact-scale, with the wind tip-to-tail, northward ground track, theta inside the common-origin wedge, and the given 45-degree wind bearing. Only vector symbols, compass letters and angle annotations remain. A muted landscape provides contrast without distracting from the geometry. The displayed width is increased from 680 to 750 px, responsive to the content column. Existing figure label and descriptive caption retained (provenance and alt text updated); no numerical answers added. Only the Figure 4.16 directive in notebook cell 50 changed; all other cells, registry, accepted figures, assignments and public VERSION 1.3.00 preserved. Author visual acceptance and hosted technical verification remain pending; the candidate is not registered or accepted.

Validation: exact vector composition, direction, scale and aircraft rotation; theta glyph inside its sector; all label boxes within axes and nonoverlapping, with vector shaft clearance; conservative background-to-label contrast >= 4.5:1. Visually inspected the rendered PNG. Isolated regeneration produced byte-identical SVG and PNG. Source validation: 14 chapters, 18 inherited candidates, zero new; final accepted-figure gate passed. 4 protection, 11 milestone, 12 source-validator, 1 Chapter 4 style and 1 release-version tests passed; 12 JavaScript suites passed. Pinned hosted rendering, native numbering and responsive presentation remain unverified. Cumulative archive reconstruction is checked against the v1.3.00 source. No deployment, consolidation or handoff. Next following author acceptance: register Figure 4.16 and perform the integrated relative-motion figure audit (v1.3.08.05).


### v1.3.08.05 — Integrated relative-motion figure audit

The author explicitly approved all four renewed visual criteria for Figure 4.16 in v1.3.08.04.01, and confirmed the airplane heading discussion. Five file hashes (airplane and landscape assets, generator, SVG, PNG preview) and the complete `plane-wind-fig` directive are now registered; hosted technical verification remains outstanding. Existing registry entries are identical to the predecessor. Six isolated mutation probes rejected an unauthorized change to each newly protected target, and the restored copy passed.

Current native source order (supersedes the historical pre-insertion numbering in the initial inventory): 4.13 `subscripts-fig` (cell 44), 4.14 `fig-vector-2D` (cell 45), 4.15 `car-truck-relative-velocity-fig` (cell 48), 4.16 `plane-wind-fig` (cell 50), 4.17 `pebble-beach-displacement-fig` (cell 52, assignment artwork preserved). All 17 numbered source figure labels are unique; one subscripts numref and two case-sensitive fig-vector-2D numrefs resolve to their native source directives. The car/truck and airplane figures are placed in their visible problem statements; they have no explicit numref calls. The hidden original glue code and outputs remain unchanged. Actual rendered numbering and cross-reference links require the pinned hosted build (JupyterBook 1.0.4 CLI unavailable locally).

Scientific and graphical review: 4.13 shows east-positive train/person relative velocities (-2 + 10 = +8 m/s), consistently scaled arrows, aligned physical assets and the segmented U connecting the intermediate T subscripts. 4.14 closes the position triangle exactly with (1,2)+(3,1)=(4,3), parallel translated axes and equal scaling. 4.15 retains east-facing car and south-facing truck in both frames; subtracting the truck velocity gives (80,70) km/h, magnitude 106.301458... km/h and angle 41.185925... degrees north of east; approved significant-figure presentation is unchanged. 4.16 uses tip-to-tail wind addition with 300 km/h airspeed, 90 km/h southwest wind, a due-north ground track and airplane nose aligned with the air-relative heading (not the ground track); theta is between those two rays. Independent arithmetic gives 12.247324... degrees east of north and 229.532694... km/h ground speed; no computed answers are added to the problem figure. All four generators executed in an isolated tree: all eight SVG/preview outputs and the two extracted car/truck assets reproduced byte-for-byte. Inspected all four actual stored previews; geometry and built-in clearance/contrast assertions passed for 4.13, 4.14 and 4.16. For 4.15, additional rendered label bounding-box and flattened arrow-path checks found no label collision; no new quantitative contrast measurement was made. All four sources use rcParams font.size 20 and explicit figure/add_subplot, with no subplots, rc_context or with statements.

Source validation: 14 chapters, 18 inherited source candidates, zero new; final accepted-figure gate passed (156 registered files, 16 protected directives, existing notebook-cell protections unchanged). 4 protection, 11 milestone, 12 source-validator, 1 student-facing Chapter 4 style and 1 release-version test passed (29 Python tests); 12 JavaScript suites passed. The entire notebook and every accepted asset, executable cell, saved output and assignment file are byte-identical to v1.3.08.04.01. Only the registry and four development documents changed. Exact cumulative archive reconstruction relative to v1.3.00 verified (104 changed files, 508 reconstructed files, no removals). Public VERSION 1.3.00. No deployment, consolidation or handoff.

Next planned phase: v1.3.09 Manim development, beginning with M01 displacement-to-tangent. Reconcile existing reproducible Figure 4.4 and 4.7 Matplotlib animations before developing any redundant replacements; M02 replacement and M05 remain optional subject to demonstrated instructional value. Preserve all accepted static and animated presentations unless the author explicitly authorizes reopening. Pinned build, rendered numbering, responsive sidebar/mobile behavior, external attribution links and hosted technical verification remain pending.


### v1.3.09.01 — M01 displacement-to-tangent candidate
Added standalone Manim scene and Colab instructions, shared unchanged arrow helper, fixed orthographic projection and exact Figure 4.3 trajectory. Positive interval decreases from 1 to .02; chord shrinks and average velocity converges to tangent on a separate common-scale comparison. 101 interval checks and 101 static trajectory comparisons passed. Matplotlib storyboard previews only; Manim unavailable locally, actual render and dynamic clearance pending author review. No notebook or registry changes. Public VERSION 1.3.00. Retain existing Figure 4.4 and 4.7 animations; optional replacements require justification.


### v1.3.09.01.01 — M01 annotation and layout refinement
Reviewed author-supplied v1.3.09.01 MP4/poster (1920×1080, 30 fps, 11 s). Moved fixed position label into the clear wedge between z axis and r1; added arrow swatches to transient legend; enlarged projected trajectory 12% and velocity comparison 20%, shifted comparison left. Fade transient vectors, interval and obsolete legend entries during existing one-second formula transition; clear live updaters first. Physical trajectory, interval progression, palette, camera and total timing unchanged. Added self-contained Chapter04_manim.ipynb based on author’s Chapter 3 workflow, with exact embedded scene and unchanged helper. Updated geometry-only storyboards (not Manim frames). 101 interval and trajectory samples passed; 30 Python tests, 12 JS suites, strict registry and source validation (14 chapters, 18 inherited, zero new) passed. Notebook schema and embedded helper/source checked. Actual revised render and dynamic label clearance require renewed author acceptance; no integration, deployment, consolidation or handoff. Public VERSION 1.3.00.


### v1.3.09.02 — M01 acceptance and integration
Author explicitly approved all five renewed visual criteria for v1.3.09.01.01. Copied approved MP4 and poster byte-for-byte from the revised Colab render archive; ffprobe confirms H.264, 1920×1080, 30 fps, 330 frames, 11 s. Registered scene, rendering notebook and both media files; preserved shared helper and static assets. Authorized only Figure 4.3 directive replacement with native static-first Diagram/Animation tabs, same image HTML, caption and label; previous directive fingerprint retained. Responsive accessible controls, direct link and credit follow Chapter 3 conventions. Interactive tab deferred to v1.3.10. One Markdown cell changed, no code/output or other instructional changes. Strict registry and source checks passed (14 chapters, 18 inherited, zero new); 31 Python tests and 12 JS suites passed; five deliberate mutation checks passed. Pinned JupyterBook unavailable; rendered numbering, asset delivery, responsive playback and hosted technical acceptance pending. Next: evaluate M02 redundancy against accepted Figure 4.4 animation, then M03 circular motion. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.03 — M03 uniform circular motion candidate
Retain accepted M02 Figure 4.4 and M05 Figure 4.7 Matplotlib animations; no redundant replacement. Separate M03 scene uses native dashed circular path, blue radius, green tangent velocity, purple inward acceleration and fixed legend; one eight-second revolution with initial/final holds (11 seconds total). Geometry checks at 361 samples verify constant magnitudes, perpendicularity, inward acceleration, numerical derivatives, endpoint closure and vector endpoint bounds. Three Matplotlib geometry storyboards, not actual Manim frames. M01 source, helper, media, instructional notebook and static artwork unchanged. Author-authorized append-only extension of rendering notebook preserves every original cell; exact original notebook archived under Chapter04_manim_M01_accepted.ipynb with original SHA256, extended notebook separately fingerprinted for integrity (not M03 visual acceptance). Independent M03 Colab export. Strict source validation 14 chapters, 18 inherited, zero new; final registry check passed; 31 Python tests and 12 JS suites passed. Manim and pinned hosted build unavailable locally; actual rendering, dynamic annotation clearance and hosted verification pending. No integration before author approval. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.04 — M03 acceptance and integration
Author explicitly approved all five visual criteria for v1.3.09.03. Original Colab MP4 and PNG copied byte-for-byte; ffprobe confirms H.264, 1920×1080, 30 fps, 330 frames, 11 s. Registered M03 source and both media files; existing full rendering notebook fingerprint retained and acceptance recorded, including M01 archival protection. Figure 4.10 alone converted to native static-first Diagram/Animation tabs using M01 conventions; exact image HTML, caption and label preserved, previous directive fingerprint retained. Interactive tab deferred to v1.3.10. Figures 4.11–4.12 and all other instructional cells, outputs, artwork and assignments unchanged. Strict registry and source validation passed (14 chapters, 18 inherited, zero new); 30 Python tests across accepted-figure, milestone, source and Chapter 4 suites; 12 JavaScript suites; five deliberate mutation checks passed. Pinned JupyterBook unavailable: rendered numbering, cross-references, responsive playback and hosted technical verification pending. Next: M04 relative reference frames. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.05 — M04 relative reference frames candidate
Separate RelativeReferenceFrames scene: ground and uniformly translating cart, common spatial scale 0.48, u=4 m/s, vertical launch 9.8 m/s, g=9.8 m/s², flight 2 s displayed over 8 s with 1 s initial and 2 s final holds. Final state freezes just before contact; no collision modeled. Native schematic cart, dashed trajectories, green velocity and purple acceleration (offset explicitly labeled to distinguish collinear arrows). 361 synchronized samples passed Galilean transforms, numerical derivatives, equal acceleration, endpoint bounds and landing. Geometry-only Matplotlib storyboards; actual Manim rendering and dynamic clearance pending. Append-only six-cell notebook extension; all 17 original cells preserved, exact M01/M03 notebook archived with original fingerprint; extended notebook integrity fingerprint is not M04 acceptance. M01/M03 source/media and all instructional content unchanged. M02/M05 retained. Strict source validation 14 chapters, 18 inherited, zero new; final accepted-figure gate passed; targeted Python suites and 12 JS suites passed. No integration before author rendered acceptance; hosted build not run. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.05.01 — M04 legend spacing correction
Author requested legend-only correction after review of M04 Colab render. Acceleration symbol x coordinate changed from 0.50 to 0.25; text, all other scene source, scientific geometry and timing unchanged (exact source reversal verified). Updated embedded M04 source cell only; other 22 cells unchanged, schema valid. Candidate notebook integrity hash refreshed; accepted M01/M03 archival fingerprints and media unchanged. 361 Galilean geometry samples, 30 targeted Python tests, all JavaScript suites, strict registry and source checks (14 chapters, 18 inherited, zero new) passed. Renewed Colab render and author acceptance required before integration. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.06 — M04 acceptance and integration
Author explicitly approved both corrective and reaffirmed all six original M04 visual criteria. Corrected Colab MP4/poster copied byte-for-byte; H.264, 1920×1080, 30 fps, 330 frames, 11 s. Registered M04 scene and media, retained rendering notebook hash and recorded acceptance; M01/M03 archives and media unchanged. Added standalone Watch immediately after equal-acceleration derivation in cell 45, preserving Figure 4.14 and all other cells, outputs and assignments. Responsive controls, accessible description, poster, direct link and credit; no autoplay. M02/M05 retained. Strict source (14 chapters, 18 inherited, zero new) and final registry checks, 30 Python tests, 12 JS suites, 361 Galilean samples and four deliberate protected-file mutation checks passed. Pinned JupyterBook unavailable; hosted playback, responsive layout and cross-references pending. Animation source phase complete; next v1.3.10 interactive development. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.10.01 — Animation closure and interactive planning
All five animation objectives closed at source level: M01/M03/M04 accepted Manim, M02/M05 retained GIFs. Six original Colab media files byte-identical, three videos H.264 1080p30 330 frames/11 s; 23-cell rendering notebook retains exact 11/17-cell archived prefixes. Strict registry 168 files/16 directives, no unresolved exceptions; source 14 chapters/18 inherited/zero new; 31 targeted Python tests and 12 JS suites passed. See `Design/CHAPTER04_INTERACTIVE_PLAN.md` for exact fingerprints, models, controls, integration locations, accessibility, acceptance and hosted gates. I01 Figure 4.3, I02 Figure 4.7, I03 Figure 4.9 (remove PhET only at accepted integration), I04 Figure 4.10, I05 standalone after M04; I06 deferred, not authorized. Candidate/acceptance pairs .02–.11, integrated audit .12. Planning only; no instructional, media, registry or JS changes. Pinned hosted build pending. Public VERSION 1.3.00; no deployment, consolidation or handoff.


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

Verification: 30 targeted Python tests and 14 JavaScript suites passed; I02 9009 sampled states; strict registry and source passed (14 chapters, 18 inherited candidates, zero new). Both I02 file mutations rejected and restored. Hosted rendering not checked.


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
