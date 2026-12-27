# Chapter 2 remaining figures — v1.1.10 roadmap

## Milestone status v1.2.00

Author confirmed all five final corrective hosted criteria. Source consolidation complete; historic acceptance evidence retained. See ../CHAPTER02_MILESTONE_v1.2.00.md for technical evidence limits and publication boundary. Do not reopen accepted figures or activities without specific authorization.

## v1.1.10 — Accepted figure cycle consolidation

Accepted v1.1.10.07.03 following v1.1.10.08 read-only review. All 19 hosted criteria author-confirmed; Actions #75 (4e85a0d, main, 4m 7s) successful per supplied screenshot. See [final acceptance](../CHAPTER02_HOSTED_ACCEPTANCE_v1.1.10.md) for exact criteria and evidence limits. All seven remaining figures and Example 2.8 accepted; no corrective releases required. Historical pending statements are superseded. Preserve all notebook bytes, media, reproducible sources, provenance, README and strict gates. Fresh local checks: 55 Python pass/5 skip, three JS suites/6653 science assertions, 14 chapters/18 inherited candidates/0 new. No fresh full build. Inherited warnings, rendered-link candidate and alias fixture remain backlog. Next: v1.1.11.01 read-only interactive inventory, followed by four bounded activities per Design/FigurePlans/02-interactives.md. No deployment or official release.


## v1.1.10.07 — Author preview acceptance and cumulative candidate

All seven figures accepted by the author; historical pending preview statements are superseded. Hosted acceptance is not yet established.

- Figures 2.15–2.16 (.02.01): photographic labels clear for each figure; Figure 2.15 vector labels and axes clear; Figure 2.16 arrowheads and force annotations distinguishable; both compositions and spacing acceptable.
- Figure 2.17 (.03.01): enlarged plane shading/transparency; unobscured green product; purple depth cues; label/boundary clearance; composition/framing — all accepted.
- Figure 2.18 (.04.02): explicit overall visual acceptance of common palm origin, finger alignment and shaded perpendicularity markers. Do not infer separately submitted checkbox responses.
- Figure 2.19 (.05.01): mathematical clarity; consistent positive/negative colors; equation/diagram clearance; efficient wider composition — all accepted.
- Figure 2.20 (.06.01): realistic wrench; position/force vector visibility; angle arcs/math labels; consistent geometry; composition/reduced-size readability — all accepted.
- Figure 2.21 (.06.02): exact magnitudes/reference angles; visually consistent lengths/directions; math label/arc clearance; coordinate orientation/separate origins; composition/space utilization — all accepted.

Fresh candidate audit against reconstructed consolidated v1.1.09: six Chapter 2 markdown cells changed (54, 63, 65, 66, 67, 69, zero-based); all code cells including outputs identical; extracted figure directives and name tokens identical in order; notebook schema valid. Chapter 1, Preamble, other chapters, README, workflows, dependency pins, prior figures and animations unchanged. No baseline file deletions. All six generators ran successfully in an isolated copy; all seven regenerated PNGs matched accepted raster dimensions and RGB pixels exactly. Original generated dog, hand and wrench artwork retained; source captions and alt text present for all seven, direct OpenStax links retained. Wrench generated-image provenance is in Design records rather than its unchanged caption. Annotation clearance is author-confirmed, not a new browser inspection. Python 60 tests: 55 pass, 5 skip; all three JS suites pass, 6653 science assertions; source gate 14 chapters, 18 inherited candidates, zero new. Source reading estimates remain 35 min conceptual, 45 min examples, 13 examples; counts 4591→4633 conceptual, 5133→5188 examples, 765→770 assignments; 38 outputs and 2026-12-23 revision date unchanged. Full pinned JupyterBook/Sphinx unavailable locally; parsed reading reconciliation, rendered native numbering, actual responsive visibility and hosted workflow success pending .08. Earlier alias compatibility, inherited warnings and rendered-link backlog remain. Public VERSION 1.1.10.07; no deployment, consolidation or official release.


Proposed bounded sequence; start with read-only inventory. Preserve accepted Figures 2.1–2.14, native labels, assigned geometry, examples and outputs. No automatic replacement or deployment.

| Subrelease | Scope | Acceptance gate |
|---|---|---|
| 1.1.10.01 | Inventory Figures 2.15–2.21 and source/donor rights | Exact labels, geometry, captions, assets and approved plan |
| 1.1.10.02 | Figures 2.15–2.16 dogs, toy/stick | Realistic generated backgrounds without labels; calibrated Matplotlib force overlays; preserve agents, angles and magnitudes |
| 1.1.10.03 | Figure 2.17 cross product | Right-handed geometry, plane and normal, clear angle and direction |
| 1.1.10.04 | Figure 2.18 right-hand rule | Realistic illustration; independently verify finger/thumb orientation before acceptance |
| 1.1.10.05 | Figure 2.19 cyclic unit vectors | Verify all cyclic and reversed signs; compact readable diagram |
| 1.1.10.06 | Figures 2.20–2.21 wrench and assigned vector problems | Preserve exact problem geometry; efficient framing; no solution leakage |
| 1.1.10.07 | Cumulative candidate | Reproducible assets, credits, native numbering, regression and preservation audit |
| 1.1.10.08 | Read-only hosted acceptance | Author confirmation and successful strict publication gates |
| 1.1.10 | Consolidation | Documentation-only after acceptance |

Use Instant only, request explicit permission before agentic handoff. Manim author rendering only if justified and approved; white Matplotlib assets, source-derived dark Manim style, accessible static-first layout. Keep README user-facing. Subsequent .11–12 interactives, .13–14 integration, .15 acceptance, 1.2.00 milestone.

## v1.1.10.01 — Source inventory and implementation contracts

Baseline v1.1.09; notebook cells indexed from zero. Existing source directives and captions below are transcribed verbatim for reproducibility, not proposed replacements.

### Figure 2.15 — cell 54

````text
```{figure-md} dog-pull-problem
:width: 450px
<img src="https://openstax.org/apps/image-cdn/v1/f=webp/apps/archive/20251118.192121/resources/21b8705d85d4a55c28cfdf0b9599623bca0767b5" alt="dog pull" style="max-width:50%; height:auto;">

Four dogs play a tug-of-war game with a toy. Figure Credit: OpenStax: [Algebra of Vectors](https://openstax.org/books/university-physics-volume-1/pages/2-3-algebra-of-vectors).
```
````

### Figure 2.16 — cell 63

````text
```{figure-md} dogs-stick-fig
:width: 450px
<img src="https://openstax.org/apps/image-cdn/v1/f=webp/apps/archive/20260407.195030/resources/b04e26623f616b8ab537582d325d768faa291b7c" alt="precision examples"  style="max-width:100%; height:auto;">

Three dogs are playing with a stick. Figure Credit: OpenStax: [Products of Vectors](https://openstax.org/books/university-physics-volume-1/pages/2-4-products-of-vectors).
```
````

### Figure 2.17 — cell 65

````text
```{figure-md} cross-product-fig
:width: 450px
<img src="https://openstax.org/apps/image-cdn/v1/f=webp/apps/archive/20251118.192121/resources/09287ffc5ac02dcbe2e759f44e887dd64a79188b" alt="cross product"  style="max-width:50%; height:auto;">

The vector product of two vectors is drawn in three-dimensional space. Image Credit: OpenStax: [Products of Vectors](https://openstax.org/books/university-physics-volume-1/pages/2-4-products-of-vectors).
```
````

### Figure 2.18 — cell 65

````text
```{figure-md} right-hand-rule
:width: 500px
<img src="https://upload.wikimedia.org/wikipedia/commons/7/74/Right-hand_rule_for_cross_product.png" alt="right hand rule" style="max-width:50%; height:auto;">

Image Credit: Wikipedia:right_hand_rule; User:Sepitropova
```
````

### Figure 2.19 — cell 66

````text
```{figure-md} cross-unit-vectors
:width: 500px
<img src="https://openstax.org/apps/image-cdn/v1/f=webp/apps/archive/20251118.192121/resources/c230a29700d2e7243da1d79da0e6f5eeb3542dc8" alt="cross unit vectors" style="max-width:50%; height:auto;">

(a) The diagram of the cyclic order of the unit vectors of the axes. (b) The only cross products where the unit vectors appear in the cyclic order. These products have the positive sign. (c, d) Two examples of cross products where the unit vectors do not appear in the cyclic order. These products have the negative sign. Image Credit: OpenStax: [Products of Vectors](https://openstax.org/books/university-physics-volume-1/pages/2-4-products-of-vectors)
```
````

### Figure 2.20 — cell 67

````text
```{figure-md} torque-product-fig
:width: 550px
<img src="https://openstax.org/apps/image-cdn/v1/f=webp/apps/archive/20251118.192121/resources/71b18a84c1ec9a347ae6c435fa65f619fca358bd" alt="torque product"  style="max-width:50%; height:auto;">

A wrench provides grip and mechanical advantage in applying torque to turn a nut. (a) Turn counterclockwise to loosen the nut. (b) Turn clockwise to tighten the nut. Figure Credit: OpenStax: [Products of Vectors](https://openstax.org/books/university-physics-volume-1/pages/2-4-products-of-vectors).
```
````

### Figure 2.21 — cell 69

````text
```{figure-md} vector-problems-fig
:width: 500px
<img src="https://openstax.org/apps/image-cdn/v1/f=webp/apps/archive/20250916.165151/resources/dcfeaa77f2cf474e8c4cbb1f2d6744b27fc9a996" alt="vector problems"  style="max-width:50%; height:auto;">

Image Credit: OpenStax: [Chapter 2 Problems](https://openstax.org/books/university-physics-volume-1/pages/2-problems).
```
````

## Implementation and acceptance contracts

- **.02 / 2.15:** Four named dogs, toy at common force origin, east +x/north +y. Astro 160.0 N at -55°, Balto 200.0 N at +30°, Clifford 140.0 N at +145° (standard angles). Dug unknown; show fourth dog but no calibrated Dug arrow or solved direction/magnitude in the problem figure. Use realistic unlabeled overhead background and separate exact common-scale Matplotlib inset if perspective prevents calibration. Preserve original compass-angle givens and names. Check endpoints numerically against F(cos θ,sin θ), equal scales, no solution leakage. Keep existing verification panels untouched.
- **.02 / 2.16:** Three dogs and stick, F1=(10,-20.4,2), F2=(-15,0,-6.2), F3=(5,12.5,0) N. Physical background is illustrative, not a claim that the three forces are planar. Exact 3D overlay/inset with common origin and equal physical scale; distinguish all three agents. No computed angle in problem figure; existing solution plot remains intact. Replace inaccurate alt text. Verify all signed components and that F3 is not implied to enter the requested F1/F2 angle.
- **.03 / 2.17:** Conceptual, no assigned magnitudes. Proposed illustrative A=(2,0,0), B=(1,1,0), C=(0,0,2); if separate units/scales used, state schematic. Light plane, common tails, included 45° arc, normal +z and reversed product -z in separate panel or clearly differentiated arrows. Verify dot(C,A)=dot(C,B)=0 and cross(A,B)=C; no false perspective or implied negative magnitude. Static-first white figure; animation only if separately justified.
- **.04 / 2.18:** Realistic right hand, index=A, middle=B, thumb=A×B, matching existing three-finger convention. Choose orthogonal illustrative axes; check actual right-hand anatomy, no mirrored image, extra digits or impossible pose. Overlay labels after generation; verify cross product independently and author visually approves before replacing. Current Commons author credit retained for historical source; check exact file license if adapting rather than independently generating.
- **.05 / 2.19:** Compact cyclic i→j→k→i mnemonic, positive forward and negative reverse, same-axis products zero. Preserve caption's instructional content while updating panel references to match new artwork. Verify all nine ordered basis products against numpy.cross. Do not imply the mnemonic circle is a physical plane of the three axes.
- **.06 / 2.20:** Nut pivot, R=0.25 m outward along handle, F=20.0 N; panel (a) +40° counterclockwise, (b) -45° clockwise in local axes with +z out of page. Same handle and force scale across panels; angles measured from outward R, not from inward handle or perpendicular. Do not show computed torque or maximum-angle answer in problem figure. Optional lever-arm construction only in solution or later instructional figure. Verify signed orientation, physical contact and angle arcs.
- **.06 / 2.21:** OpenStax problems page #28 and #52 match assignment expressions; #62 accessible image description gives A=10.0 at 30°, B=5.0 at 53°, C=12.0 at -60°, D=20.0 at 143°, F=20.0 at 210° (standard angles). These are provisional donor values until exact archived image is visually compared; do not substitute #37's E label. Preserve all five vectors, magnitudes, reference angles, original units (do not invent units), and +x right/+y up. Compact equal-scale layout, direct labels, angle arcs and no component/resultant answers. Verify against exact archived image before replacing; if unavailable request author screenshot and retain original. Source: https://openstax.org/books/university-physics-volume-1/pages/2-problems .
- **.07:** Cumulative candidate relative to v1.1.09; verify source scripts, background provenance and calibration, exact endpoints, native labels/order, caption links, alt text, no solution leakage, all accepted notebook outputs and Figures 2.1–2.14 unchanged, regression tests and strict gates. Keep README unchanged. Record any unverified external rights or geometry; block affected replacements.
- **.08:** Read-only hosted acceptance: exact version, successful publication gates, all seven figures desktop/mobile, captions and links, problem figures visible before solutions, math and geometry, numbering, keyboard/theme behavior where applicable, reading metadata and accepted chapters preserved. Require explicit author acceptance before consolidation.

## Donor and provenance status

Existing figure plan lists no specific CollegePhysics donor for these seven figures. Public search for CollegePhysics torque/right-hand-rule/vector material returned no matching donor page in this pass; no donor source archive was available locally. Do not infer reuse rights or geometry from a search miss. Before .02–.06, check relevant CollegePhysics vector and rotational chapters for matching artwork; record exact path, author, license and adaptation if selected. OpenStax section links are already present except Commons credit is plain text; use direct Commons file page and verified license for reused/adapted art. No original remote image pixels or exact archived 2.21 geometry independently verified in this inventory. No assets copied or generated. For new generated backgrounds record generation provenance and retain unannotated originals, calibration and reproducible overlay script. White Matplotlib, dark only Manim/posters; native numbering and existing gates unchanged.

## v1.1.10.02 — Dog force figure candidates

Figures 2.15 and 2.16 use separate illustrative generated context scenes and calibrated force diagrams. Original unannotated composite retained at Chapter02/figures/dog-scenes-original.png (OpenAI image generation, generation ID e9f39435-8da4-4c2e-97ad-74b6c7c2cc47); two equal-height crops, labels added in Matplotlib. Dog identities assigned illustratively, not calibrated photographic positions. Reproduce with python tools/generate_dog_figures.py. 2.15: three known forces 160/200/140 N at -55/30/145 degrees, equal scale, no Dug arrow or solution. 2.16: exact three given Cartesian vectors, common origin, orthographic cubic axes, filled cones, no angle solution. Native labels retained; captions distinguish context and quantitative diagram and link original OpenStax problem sections. Local PNG previews inspected. Only notebook figure directives in cells 54 and 63 changed; all other cells and outputs identical. Source classifier example words 5133→5184 due to caption revisions; update exact checkpoint regression expectation, not classification logic. Other counts unchanged. Python 51 passed/5 skipped; three JS suites passed (6653 science assertions); source check 14 chapters, 18 inherited candidates, zero new; notebook schema and geometry checks passed. Public VERSION remains 1.1.09 pending cumulative candidate. Full pinned JupyterBook build and hosted mobile rendering not checked; author acceptance pending. No deployment. Next .03 cross-product geometry.


## v1.1.10.02.01 — Dog figure readability

Author accepted artwork and quantitative geometry, requested visibility and annotation clearance. Retained original art and force arrays, adjusted label positions, cone dimensions (tip endpoints unchanged), camera (22°, −155°), axis typography and margins. Notebook, captions, native labels, outputs and public VERSION 1.1.09 unchanged. Local PNG previews generated; hosted desktop/tablet/mobile acceptance pending. Regression: 56 Python tests, 51 passed and 5 skipped; three JS suites passed, including 6653 science assertions; source check 14 chapters, 18 inherited candidates, zero new. No full build or deployment.


## v1.1.10.03 — Cross-product geometry

Author accepted all five .02.01 preview criteria: Figure 2.15 photographic labels; vector labels and axis clearance; Figure 2.16 photographic labels; arrowheads and force annotations; both figures' composition and spacing. Hosted responsive checks remain pending. Both dog figures unchanged. Figure 2.17 uses original reproducible Matplotlib artwork adapted conceptually from the linked OpenStax Products of Vectors section; A=(2,0,0), B=(1,1,0), products ±(0,0,2), included angle 45 degrees, both dot products zero. Orthographic proportional scales, shaded plane, filled cones, cropped white margins. Reproduce with `python tools/generate_cross_product.py`. Native label retained, local alt text and caption updated; only cell 65 changed, computational outputs untouched. Python 51 passed/5 skipped, three JS suites passed including 6653 science assertions; source check 14 chapters, 18 inherited candidates, zero new; notebook schema passed. Public VERSION remains 1.1.09. Preview acceptance and hosted rendering pending; no full build or deployment. Next .04 right-hand rule.


## v1.1.10.03.01 — Plane and rendering refinement

Figure 2.17 plane dimensions scaled 1.2 about center; blue-gray #8295a6 at alpha 0.35. Explicit computed_zorder=False with reversed product below plane, original vectors and forward product above. Adjusted B and angle label placement. Vector geometry, camera, cone helper, notebook and dog figures unchanged. Geometry assertions passed on regeneration; 56 Python tests (51 passed, 5 skipped), three JS suites passed including 6653 science assertions; source check 14 chapters, 18 inherited candidates, zero new. Public VERSION remains 1.1.09. Local preview only; hosted responsive rendering and full build pending. Next .04 after author acceptance.

## v1.1.10.04 — Right-hand-rule candidate

All five author-confirmed Figure 2.17 v1.1.10.03.01 visual checks recorded in CHAPTER02_FIGURE_ACCEPTANCE.md. Figures 2.15–2.17 unchanged. Figure 2.18 uses an independently generated unannotated right-hand image and reproducible mathematical overlays. Index points upper left, middle points toward viewer/lower left and thumb upper right; folded ring and little fingers visible. With camera axes right/up/toward viewer, reference directions A=(-0.8,0.5,-0.2) and B=(-0.35,-0.2,0.9) are normalized, orthogonal, and C=A×B; projected overlays use these directions. The hand is illustrative, not a calibrated 3D reconstruction. Native right-hand-rule label, instructional text, all 25 code cells/outputs, and 26 native target tokens preserved. Only the Figure 2.18 directive in cell 65 changed. Public VERSION remains 1.1.09 until cumulative candidate, consistent with .01–.03.01; no publication or consolidation. Next .05 cyclic unit-vector products after Figure 2.18 visual acceptance.

### Figure 2.18 provenance and reproducibility

Original generated right-hand artwork: `Chapter02/figures/right-hand-rule-original.png`, OpenAI image generation, asset identifier `exec-55914ce6-d58a-4e05-ab8e-c014035c614d.png` (SHA-256 95de25071c3e7a81c9dc5a4a6e15c97457d8a90190b2a70c614026510ea95778). This is new illustrative art, not an adaptation of the historic Wikimedia image pixels. Historical source: [Right-hand rule for cross product](https://commons.wikimedia.org/wiki/File:Right-hand_rule_for_cross_product.png), credited in the prior notebook to User:Sepitropova. No historic pixels reused, so no new Commons license claim. Instructional concept linked to OpenStax Products of Vectors in the caption. Reproduce with `python tools/generate_right_hand_rule.py` (requires NumPy, Matplotlib, Pillow); preserve original PNG. The overlay uses local pixel anchors and direction projections; arrow lengths do not represent physical magnitudes. No mirrored transformation applied. First generation rejected. Candidate requires author visual acceptance before cumulative publication.

## v1.1.10.04.01 — Common-origin right-hand-rule overlay

Author requested a clearer representation of perpendicularity and suggested a common origin in the palm. Retain the exact generated right-hand image. All three arrows now share one tail and follow the digit directions, using a right-handed orthonormal frame constructed from the projected landmark rays; the middle finger points toward the viewer. Two projected right-angle markers show perpendicularity of the cross product to both input vectors. White stroke halos preserve visibility over the photo; arrow lengths remain illustrative. Caption and alternative text updated; only Figure 2.18 directive changed. Figures 2.15–2.17, all computational cells and native labels preserved. Author preview acceptance pending; public VERSION remains 1.1.09. No deployment.

## v1.1.10.04.02 — Finger alignment and shaded perpendicularity markers

Move the common origin in Figure 2.18 from (860, 700) to (940, 600) image pixels, along the previous cross-product ray toward the thumb. Refit the orthonormal frame using revised finger landmarks; blue, orange and green arrows follow the index finger, middle finger and thumb. Shade the two projected right-angle squares in translucent blue and amber, with contrasting outlines and controlled depth order. The figure remains illustrative; exact perpendicularity is verified in the 3D reference frame, not from apparent angles in the photograph. Original generated photograph, notebook, captions, labels, code/outputs and Figures 2.15–2.17 remain byte-identical. Author visual and hosted acceptance pending. Public VERSION remains 1.1.09; no deployment.

## v1.1.10.05 — Cyclic unit-vector mnemonic

Author explicitly accepted Figure 2.18 in v1.1.10.04.02. Figures 2.15–2.18 are retained unchanged. Figure 2.19 now uses an original white Matplotlib mnemonic with clockwise i→j→k→i arrows, forward positive, reverse negative and same-axis zero. All nine ordered products verified against NumPy; the circle is not a physical plane. Reproduce with `python tools/generate_cyclic_unit_vectors.py`. Native label cross-unit-vectors retained, caption and alt text updated with direct OpenStax section attribution; adjacent obsolete cube reference corrected. Only notebook cell 66 changed; other cells and computational outputs unchanged. Public VERSION remains 1.1.09. Local regression: 60 tests, 55 passed, 5 skipped; three JS suites passed including 6653 science assertions; source gate 14 chapters, 18 inherited candidates, zero new. Full pinned build and hosted responsive acceptance pending. Next v1.1.10.06, wrench and assigned vectors; exact archived assignment geometry must be verified before replacement.


## v1.1.10.05.01 — Cyclic mnemonic example relations

Add the MathText examples $\hat{i}\times\hat{j}=\hat{k}$ and $\hat{j}\times\hat{i}=-\hat{k}$ to the right of the existing clockwise mnemonic, matching its positive green and negative amber text. Widen the canvas without changing the mnemonic geometry. Local 340 px raster preview inspected: labels and equations are distinct, with no clipping or overlap. Author preview acceptance pending; hosted responsive rendering and full pinned build not performed. Public VERSION remains 1.1.09. Next planned release v1.1.10.06.


## v1.1.10.06 — Wrench candidate; assigned vectors pending

Author confirmed all four Figure 2.19 criteria in .05.01: mathematical clarity, consistent colors, annotation clearance, efficient composition. Figures 2.15–2.19 retained unchanged. Figure 2.20 uses reproducible Matplotlib artwork (`python tools/generate_wrench_figure.py`), common handle length 0.25 m, equal schematic force arrow lengths for 20.0 N, signed angles +40 and -45 degrees measured from outward handle. Numerical magnitude, angle and torque sign assertions passed; no torque solution displayed. Native label retained, alt text and attribution updated. Only notebook cell 67 changed; all other cells and outputs unchanged. Figure 2.21 exact archived image retrieval failed (DNS unavailable); original directive retained unchanged pending author screenshot. Do not promote cumulative candidate until resolved. Reading example count 5184→5188 due to attribution; updated exact regression expectation only. Python 55 passed/5 skipped; three JS suites passed including 6653 science assertions; source gate 14 chapters, 18 inherited candidates, zero new; notebook schema passed. Full pinned build and hosted responsive rendering not performed. Public VERSION remains 1.1.09. No deployment or consolidation.


## v1.1.10.06.01 — Realistic wrench overlay

Figure 2.20 uses an original OpenAI-generated overhead metallic combination wrench with hex nut, retained unannotated as `Chapter02/figures/wrench-original.png` (2172 × 724 pixels). Both panels reuse the identical image with isotropic pixel calibration from nut center (246,365) to force application (1810,365), representing 0.25 m. Reproduce with `python tools/generate_wrench_figure.py`. Exact force magnitudes 20.0 N, signed angles +40° and −45°, equal schematic force-arrow lengths and torque signs verified by generator assertions. White arrow outlines improve contrast. Caption, native label and entire notebook byte-identical to .06 archive; no other figure edited. Generated artwork provenance recorded here to preserve caption unchanged. Local 700 px and 340 px previews inspected; no clipping or annotation collisions observed. Python 60 tests: 55 passed, 5 skipped; all three JS suites passed (6653 science assertions); source gate 14 chapters, 18 inherited candidates, zero new. Full pinned build and hosted rendering not performed. Author visual acceptance pending. Figure 2.21 remains unchanged pending exact source confirmation. Public VERSION remains 1.1.09. No deployment or consolidation.


## v1.1.10.06.02 — Assigned vectors

Author accepted all five Figure 2.20 criteria in .06.01: realistic artwork, vector visibility, clear arcs and labels, consistent physical geometry, and composition/reduced-size readability. Preserve Figures 2.15–2.20. Figure 2.21 source geometry confirmed by author screenshot image(20261225-224029).webp: A=10 at 30°, B=5 at 53°, C=12 at −60°, D=20 at 143°, F=20 at 210°. Original reference angles 30°, 53°, 60°, 37°, 30° retained. Separate origins rearranged for compact layout; one equal physical scale, open heads, dashed horizontal references, no solutions. Reproduce with `python tools/generate_assigned_vectors.py`. Original Matplotlib adaptation credited to OpenStax Chapter 2 Problems. Native label vector-problems-fig retained. Notebook schema and unchanged code cells/outputs verified; only one markdown cell changed. Generator magnitude and direction assertions passed. Python regression 55 passed, 5 skipped; three JS suites passed, 6653 science assertions; source gate 14 chapters, 18 inherited candidates, zero new. Local raster preview inspected; author acceptance and full pinned build/hosted responsive verification pending. Public VERSION remains 1.1.09. No deployment or consolidation. Next: v1.1.10.07 cumulative candidate after visual acceptance.


## v1.1.10.07.01 — Corrective candidate

Figure 2.21 presentation-only correction: coordinate-axis arrows share a common origin with zero shrinkage; magnitude labels omit redundant decimal zeros; A angle label lowered by 0.45 diagram units. Exact assigned geometry, colors, reference angles and notebook unchanged. Author acceptance of earlier figures retained; corrective preview and hosted acceptance pending. No deployment or consolidation. Next: v1.1.10.08 read-only hosted acceptance of the refreshed candidate.


## v1.1.10.07.02
Example 2.8 (cell 51) only: common equal physical scale, open arrows, smaller origin markers, horizontal magnitude labels retaining one decimal, signed −110° angle, separated arcs and labels. Executed plotting source with glue stub (myst_nb runtime unavailable); both stored PNG representations synchronized, glue key retained. All other notebook cells and numerical outputs identical. Raster audit of 17 other stored images: cells 19/21 legacy campsite constructions have crowded labels; cells 29/53 multi-panel verification diagrams have close resultant/segment labels near crossings; cell 68 torque verification has close lever-arm and angle annotations. Retain these pending targeted hosted review rather than change accepted outputs. Other inspected raster diagrams show no obvious label collisions at contact-sheet scale. Plotly rotation and actual browser widths not verified. No instructional prose changed.
Corrective preview and hosted acceptance pending.

## v1.1.10.07.03

Author-directed Example 2.8 layout: supplied positions, rotations and font sizes retained exactly; both PNG outputs synchronized using local Agg rendering with a MyST glue stub. Numerical geometry assertions passed. Other notebook cells unchanged. Full pinned build and hosted acceptance pending.
