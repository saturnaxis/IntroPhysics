# Chapter 1 simulation audit

## PhET inventory (v1.0.18 baseline)

Counts are source activity blocks, not unique URLs. Chapter 1 hydrogen atom models (one iframe) removed in v1.0.19. The surrounding Bohr-model discussion is sufficient for the introductory learning objective.

| Active chapter | Activities | Dependency |
|---|---:|---|
| 4 | 1 | Projectile motion iframe |
| 5 | 3 | Forces and motion (directive and iframe), Hooke's law directive |
| 7 | 1 | Energy skate park iframe |
| 9 | 1 | Collision lab iframe |
| 10 | 1 | Ladybug revolution link |
| 11 | 1 | Torque link |
| 12 | 1 | Balancing act iframe |
| 13 | 2 | Gravity and orbits, my solar system iframes |

Eleven active blocks remain in eight chapters. Chapters 2, 3, 6, 8 and 14 have no PhET source matches. The inactive Chapter13/gravitation-old.ipynb contains two additional blocks. Keep `_ext/responsive_video.py` and its registered `phet` directive until the remaining users are migrated. No other chapter or extension changed. Historical design documentation may retain references.

## oPhysics review

Reviewed the public [catalog](https://www.ophysics.com/index.html) and candidate descriptions. Tom Walsh permits nonprofit educational use and identifies GeoGebra as the simulation platform. This is not a blanket license to redistribute source assets.

| Candidate (direct page) | Instructional fit | Decision |
|---|---|---|
| [Hydrogen Energy Levels](https://www.ophysics.com/m1.html) | Energy-level diagram, not a comparison of models | Defer to modern physics; no replacement embed |
| [Uniform Acceleration in One Dimension](https://www.ophysics.com/k6.html) | Adjustable car motion; does not compare model assumptions | Defer to kinematics |
| [Density Lab Using Buoyancy](https://www.ophysics.com/fl5.html) | Density calculation using buoyant force | Defer to fluids; too much prerequisite physics |

The three pages were retrieved through web search and expose GeoGebra links. Actual iframe permissions, cross-origin behavior, keyboard access, screen-reader support, touch layout and live applet operation were not tested. Do not approve an embed until those checks pass. Retain direct page links for any future adopted activity. No dedicated introductory measurement or significant-figures activity was identified in the catalog reviewed.

## Custom activity recommendations (not implemented)

Use small local JavaScript activities only when they add value beyond existing figures and checkpoints. Prioritize order-of-magnitude rounding, model selection (compare a falling object with and without air resistance without requiring drag equations), repeated measurements and ruler reading. Prefixes, unit conversion, dimensions and significant figures can use short prediction/check interactions if they improve on existing exercises; reassess redundancy before implementation. Keep the existing release sequence, but permit a documented no-addition decision for redundant activities. Do not imply that a simulation replaces experimental evidence. Use concise prompts, labeled keyboard controls, reset, responsive sizing, textual results and static alternatives. Establish Explore infrastructure in v1.0.20 before adding activities.
