# Chapter 5 consolidated correction inventory

Version 1.4.04.05.04.03

Approved correction contract C01–C30. C01–C04 and C17, C19, C20, C22, C24, C26–C28 and C30 have hosted and author visual acceptance. C05–C10 have hosted and author acceptance. C11–C16 are implemented; hosted acceptance pending.

| Correction | State | Location and coverage |
|---|---|---|
| C01 | Accepted; hosted and author | Restore original upslope arrow and label (cell 46); exact executable-source comparison against retained preview source, rendered geometry pending. |
| C02 | Accepted; hosted and author | Select upslope positive x, outward y and downslope signed acceleration (cell 45); source and scientific checks. |
| C03 | Accepted; hosted and author | Use signed weight components and acceleration magnitude; preserve 4.1 and 3.4 m/s² (cell 45); independent arithmetic and hosted streams. |
| C04 | Accepted; hosted and author | Clarify magnitude calculations and comments (cells 45–46); preserve executable operations apart from restored axes, schematic friction and all stored outputs. |
| C05 | Accepted; hosted and author | Clarify separate systems, upslope positive x, outward positive y, relative sliding and force directions; retain equal/opposite third-law pairs (cell 53). |
| C06 | Accepted; hosted and author | Rename specialized helper and apply compact Python formatting and explicit axes construction; preserve numerical vectors, artist properties, offsets and 1080 × 480 figure (cell 54). |
| C07 | Accepted; hosted and author | Native independent computational verification with code and graphical output; explain representative vectors and separate panel scaling (cells 53–54). |
| C08 | Accepted; hosted and author | Clarify contact interactions and signed x components, equal magnitude and opposite directions on separate systems (cell 55). |
| C09 | Accepted; hosted and author | Rename specialized helper and use explicit axes; preserve contact vectors, colors, offsets and 960 × 480 figure (cell 56). |
| C10 | Accepted; hosted and author | Native independent computational verification with code and graphical output; explain representative interaction vectors and separate panel scaling (cells 55–56). |
| C11 | Implemented; hosted pending | Pulley Problem and Model |
| C12 | Implemented; hosted pending | Pulley components and symbolic solution |
| C13 | Implemented; hosted pending | Independent pulley component verification |
| C14 | Implemented; hosted pending | Pulley Python style |
| C15 | Implemented; hosted pending | Pulley verification dropdown |
| C16 | Implemented; hosted pending | Expandable one-dimensional analogy tip |
| C17 | Accepted; hosted and author | Distinguish quantum and relativistic regimes (cell 3); editorial review. |
| C18 | Withdrawn | No changes authorized. |
| C19 | Accepted; hosted and author | Qualify constant velocity in inertial frames (cell 7); editorial review. |
| C20 | Accepted; hosted and author | Use exact approved inertia transition (cell 11); editorial review. |
| C21 | Withdrawn | No changes authorized. |
| C22 | Accepted; hosted and author | Use 1-kg object (cell 29); editorial review. |
| C23 | Withdrawn | No changes authorized. |
| C24 | Accepted; hosted and author | Describe friction through relative sliding (cell 50); editorial review. |
| C25 | Withdrawn | No changes authorized. |
| C26 | Accepted; hosted and author | Use scalar vertical force balance (cell 47); scientific and editorial review. |
| C27 | Accepted; hosted and author | Balance vertical weight with upward tension components and horizontal components with one another (cell 47); retain 3900 N in unchanged example. |
| C28 | Accepted; hosted and author | State ideal massless rope and frictionless pulley assumption; derive equal symmetric tensions by equilibrium (cell 47); scientific and editorial review. |
| C29 | Withdrawn | No changes authorized. |
| C30 | Accepted; hosted and author | Correct SI unit case, net external force, horizontal surface and inertia terminology (cells 3, 11, 28, 43); editorial review. |

Acceptance requirements: preserve all 266 existing dropdown checks, 115413 scientific regression states, ten canonical FBD tests, 15 existing numerical streams and 47 image elements. Verify original skier coordinate geometry against the retained source adb7e1497fc0bb727d87dca07d7a18abad92f677, unchanged physical force geometry, unrelated graphical equivalence, exact preview provenance, snapshot retention and all 27 production fingerprints. This subrelease adds two dropdowns and 38 checks, requiring 304 total (270 worked-example, 18 helper, 16 JavaScript-disabled). The remaining pulley dropdown raises the minimum to 323 checks; separate expandable-tip checks belong to the next subrelease. Preserve exact rendered images and all numerical streams against retained baseline e59c0e300e07837cddfee1193a797d71c89359b8. No promotion.

Final subrelease: 323 verification checks plus 19 tip checks required. Preserve all 47 images and all existing numerical values against retained f63fbb0357fe26f9415fa16f6baffe8b5e6aeb40; pulley stream adds two signed component lines only. All five withdrawals remain unchanged.

.03.01: remove legacy hide-input from pulley target; correct nested browser selectors and count, extend native fixture. C11–C16 remain pending hosted acceptance.

.03.02: correct global browser inventory to distinguish 16 worked examples, one shared-class helper and one distinct tip. C11–C16 remain pending hosted acceptance.
