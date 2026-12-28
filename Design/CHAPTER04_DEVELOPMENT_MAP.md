# Chapter 4 development map — v1.3.02.03

Baseline: v1.3.00; target v1.4.00. Author approved all seven decisions following the v1.3.01 read-only inventory. The contract is recorded; the vector kinematics pass is complete. Use Instant; no handoff or publication without explicit authorization.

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
| 1.3.02.04 | Circular and relative exposition; derivations and frames |
| 1.3.02.05 | Integrated editorial review; stable labels, no new findings |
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
