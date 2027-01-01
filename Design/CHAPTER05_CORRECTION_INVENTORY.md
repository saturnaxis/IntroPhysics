# Chapter 5 consolidated correction inventory

Version 1.4.04.05.04.01

Approved correction contract C01–C30. Implemented source changes await hosted and author acceptance. The remaining active items are pending, not withdrawn.

| Correction | State | Location and coverage |
|---|---|---|
| C01 | Implemented; hosted pending | Restore original upslope arrow and label (cell 46); exact executable-source comparison against retained preview source, rendered geometry pending. |
| C02 | Implemented; hosted pending | Select upslope positive x, outward y and downslope signed acceleration (cell 45); source and scientific checks. |
| C03 | Implemented; hosted pending | Use signed weight components and acceleration magnitude; preserve 4.1 and 3.4 m/s² (cell 45); independent arithmetic and hosted streams. |
| C04 | Implemented; hosted pending | Clarify magnitude calculations and comments (cells 45–46); preserve executable operations apart from restored axes, schematic friction and all stored outputs. |
| C05 | Pending | Two-block inclined-plane analysis |
| C06 | Pending | Two-block incline Python style |
| C07 | Pending | Two-block incline verification dropdown |
| C08 | Pending | Contact-force analysis |
| C09 | Pending | Contact Python style |
| C10 | Pending | Contact verification dropdown |
| C11 | Pending | Pulley Problem and Model |
| C12 | Pending | Pulley components and symbolic solution |
| C13 | Pending | Independent pulley component verification |
| C14 | Pending | Pulley Python style |
| C15 | Pending | Pulley verification dropdown |
| C16 | Pending | Expandable one-dimensional analogy tip |
| C17 | Implemented; hosted pending | Distinguish quantum and relativistic regimes (cell 3); editorial review. |
| C18 | Withdrawn | No changes authorized. |
| C19 | Implemented; hosted pending | Qualify constant velocity in inertial frames (cell 7); editorial review. |
| C20 | Implemented; hosted pending | Use exact approved inertia transition (cell 11); editorial review. |
| C21 | Withdrawn | No changes authorized. |
| C22 | Implemented; hosted pending | Use 1-kg object (cell 29); editorial review. |
| C23 | Withdrawn | No changes authorized. |
| C24 | Implemented; hosted pending | Describe friction through relative sliding (cell 50); editorial review. |
| C25 | Withdrawn | No changes authorized. |
| C26 | Implemented; hosted pending | Use scalar vertical force balance (cell 47); scientific and editorial review. |
| C27 | Implemented; hosted pending | Balance vertical weight with upward tension components and horizontal components with one another (cell 47); retain 3900 N in unchanged example. |
| C28 | Implemented; hosted pending | State ideal massless rope and frictionless pulley assumption; derive equal symmetric tensions by equilibrium (cell 47); scientific and editorial review. |
| C29 | Withdrawn | No changes authorized. |
| C30 | Implemented; hosted pending | Correct SI unit case, net external force, horizontal surface and inertia terminology (cells 3, 11, 28, 43); editorial review. |

Acceptance requirements: preserve all 266 existing dropdown checks, 115413 scientific regression states, ten canonical FBD tests, 15 existing numerical streams and 47 image elements. Verify original skier coordinate geometry against the retained source adb7e1497fc0bb727d87dca07d7a18abad92f677, unchanged physical force geometry, unrelated graphical equivalence, exact preview provenance, snapshot retention and all 27 production fingerprints. The three new dropdowns and minimum 323 checks plus separate expandable-tip checks belong to subsequent subreleases. No promotion.
