# Figure and animation design standards

## Current milestone — v1.3.00

See [milestone acceptance](CHAPTER03_MILESTONE_v1.3.00.md) and [Chapter 4 handoff](CHAPTER04_HANDOFF.md). Earlier release-specific status and next-step statements are historical. Preserve accepted source and output hashes; narrowly authorized candidates may deploy for hosted review, but final acceptance is required for milestone publication. Figure typography targets are conditional on clearance and geometry preservation. Responsive code presentation uses width-dependent argument-boundary wrapping, not source reformatting. Preserve original copied code and the persistent Wrap icon preference. No blanket font changes or retrospective science edits.


## v1.1.10 — Accepted figure standards

Retain the established realistic unannotated artwork plus calibrated reproducible overlays; exact assigned geometry and equal physical scaling; transparent surface depth ordering; anatomical and projected perpendicularity verification; connected axis origins; meaningful numerical precision; readable shaft-parallel scalar labels where clearance permits; open 2D and filled conical 3D heads; reduced-size annotation clearance for numbered and worked-example diagrams alike. Keep source and stored outputs synchronized. Preserve accepted assets; verify regeneration in isolated copies. Static-first equivalent interactive tabs share native numbering and caption; standalone Explore only where not equivalent. Historical development notes below remain evidence, not new requirements.


## Connected axes and purpose-driven numerical labels

Coordinate-axis arrow bases must meet at a common origin; explicitly disable endpoint shrinkage where necessary. Omit redundant decimal points and trailing zeros in illustrative magnitude labels unless measurement precision or significant figures are instructional requirements. Preserve assigned numerical values and reference angles.

## Accepted figure standards (v1.1.09)

Current policy supersedes conflicting historical proposals: white Matplotlib figures/GIFs, open planar arrowheads and filled 3D cones; Manim only uses donor #101820, native palette and smooth filled planar/conical tips. Accepted Manim posters may serve as static companion tabs. Preserve exact endpoints and physical scales; use common dimensionless ranges and explicit equal scaling for nearly planar unit vectors, explicit ticks where necessary. Plotly minimum tick/title sizes 16/18 px. Verify actual mathematical accents in the renderer; screen-aligned separate glyphs are acceptable when combining accents fail. Place coordinate labels adjacent to large endpoint markers beneath arrowheads; use thin leaders when needed. Frame the physical origin, avoid label collisions and keep equations above playback controls. Educational construction code dropdowns must match executable source. Direct adapted-source section links in captions; retain provenance. Separate native 3D labels until alias fixture passes. Accepted Figure 2.4 white intermediate equations are a documented exception, not a new requirement.


## Refreshed v1.1.06 — accepted reading metadata (2026-12-23)

Author explicitly accepted all eleven rendered criteria: Chapter 2 conceptual reading 35 min; example study 45 min and 13 examples; native line absent; placement below title; desktop two columns; mobile stacking without overflow; light/dark readability; Chapter 2 revision date; unknown dates omitted; Preamble/movie reviews unaffected; existing examples, figures and computational outputs preserved.

Final semantic acceptance .25.08 and hosted publication acceptance .26.01 precede author visual acceptance .27 and main verification .27.01. Main run 138999918351, checkout and Pages build commit 8816ff6270f2122f60fa21e3f4fa8bb4d6cd07f7, reported successful deployment at 2026-12-23 21:31:47 UTC. Main rendered gate: 14 complete parsed comparisons and exact published fragments; excluded pages unchanged in scope. Minor release: no tag or GitHub Release. Predeployment validation reported 38/38 Python tests, 180 examples and 28 estimates; main gate independently passed. Tree equivalence between validation and main commits is not established by logs alone.

Current policy: parsed document structure authoritative, source classifier preflight; explicit instructional categories precede media; mixed containers retain instructional prose. Rates 150/120 words per minute, ceiling to five minutes. Explicit revision registry only; unknown dates omitted. Exactly one responsive HTML component per active chapter, native source metadata retained, excluded pages untouched. Preserve publication gates and dependency pins. Historical audit-only and pending-acceptance entries below/above describe prior stages, not current policy.

Consolidation authorized by author. Next: v1.1.07 textbook figures, begin read-only inventory against FigurePlans/02-vectors.md and current notebook, then bounded figure batches with provenance, native numbering, caption-first static figures and responsive optional interactives. Preserve accepted worked examples and all other chapters. Remaining sequence v1.1.08–10 figures, .11–12 interactives, .13–14 integration, .15 final acceptance, v1.2.00 milestone. Two inherited Sphinx warnings, 21 source candidates and one Chapter 10 rendered link candidate remain maintenance backlog. No push or deployment performed by this consolidation.


Apply during each chapter's figure pass, not as a blanket rewrite. The goal is a reusable visual reference for students in later chapters and laboratories.

## Design and reuse

- Start with the physical situation and the specific reasoning task. Put the physical setup beside its abstraction in matching orientation where useful. Remove decoration that competes with the physics.
- Use compact layouts, consistent scales for comparisons, direct labels, SI units, legible mathematical notation, and whitespace sufficient to distinguish objects. Use color plus line style, symbols or labels; never color alone. Check light and dark themes, phone width and projected readability.
- Prefer vector SVG for original diagrams, PNG for raster plots and JPEG for photographs. Preserve aspect ratio, avoid cropping scientific content, and avoid unnecessary raster resolution or duplicate assets. Keep source scripts and deterministic parameters for generated figures.
- Keep native `figure-md` labels and numbering; do not hard-code figure numbers. Captions should explain what to notice and why, with descriptive alt text and source/credit links. Keep problem-defining visuals visible outside solution dropdowns.
- Consult [College Physics](https://saturnaxis.github.io/CollegePhysics/home.html) first for reusable diagrams. Record donor figure, source path, creator, license and changes; reuse only when geometry, notation, assumptions and permissions match. Adapt rather than duplicate unnecessarily. Retain OpenStax attribution for adaptations; do not credit original artwork as OpenStax unless derived from it.
- Follow the [Calculus Guide](https://github.com/saturnaxis/CalculusGuide) and [SPOCK tutorial](https://saturnaxis.github.io/spock-tutorial/home.html) media conventions already recorded in DEVELOPMENT_MAP. Use static-first tabs only for equivalent representations, not unrelated content. Prefer oPhysics or custom interactives over PhET. Keep essential explanations available without scripts.

## Manim and dynamic representations

Use animation only when motion, a changing relationship or a sequence of reasoning benefits from time evolution. Define a prediction, observable change and interpretation before writing the scene. Match notebook parameters, coordinate signs, units and governing equations; distinguish illustrative timing from physical timing. Keep labels stationary where practical, avoid unnecessary camera motion, and provide pause/replay controls, a static poster or sequence, and a concise textual equivalent. No autoplay. Retain reproducible scene source and render settings; verify numerical behavior before rendering. Use compact responsive media with a direct fallback link. Preserve static figure numbering and avoid adding a second number for an equivalent animation.

## Acceptance checklist

Verify scientific content, label uniqueness, cross-references, attribution, asset existence, mobile and desktop sizing, theme contrast, keyboard operation for interactive media, and static fallback. Record source checks separately from actual rendered checks. Do not claim an observed layout without viewing it.

## Chapter 1 initial design decisions (v1.0.11 plan)

- 1.1 M51: retain the existing ESA/Webb scientific photograph and full field; improve descriptive alternative text, caption and direct image credit link. Keep responsive width and existing height constraint. Do not add an unverified angular or physical scale bar. External asset availability and image metadata require hosted review.
- 1.2: three independent logarithmic rulers for length, mass and time; adapt the visual approach of [College Physics temperature scales](https://saturnaxis.github.io/CollegePhysics/Chapter13/temperature-gases.html#fig-temperatures-universe) using the donor’s horizontal logarithmic ruler, direct benchmark labels and familiar-to-extreme examples. Donor caption and alt text reviewed; artwork not directly inspected or copied. No shared dimensional axis. Implemented in v1.0.12; original SVG and standard-library generator.
- 1.3: four equal-scale measurement panels distinguishing bias from scatter; consider a Manim sequence of repeated measurements and running mean.
- 1.4: compact significant-digit examples with explicit labels for zeros and scientific notation where trailing zeros are ambiguous.

At the time of this initial plan, Figures 1.3–1.4 were deferred to dedicated releases. They were subsequently revised, and the ruler-reading Figure 1.5 was added. The static-first interactive integrations and publication hotfixes are described below and in [DEVELOPMENT_NARRATIVE.md](DEVELOPMENT_NARRATIVE.md); rendered acceptance was subsequently confirmed by the author on 2026-12-22. The original design decisions drew on the supplied Chapter 1 figure development plan and existing project media conventions; the external donor books were not independently re-audited in that pass.

## Readability and content preservation

Retain all educationally relevant donor examples unless a documented scientific or pedagogical reason warrants removal. Use selective native tabs for closely related diagrams when a combined figure compromises readability; keep a single native figure label and caption. Use opt-in `etamu-wide-figure` sizing rather than changing global image constraints. Check label sizes at actual content width, not SVG intrinsic dimensions; provide a narrow-screen layout where needed. Four-component corrective versions are minor releases, never chapter milestones.

## Mathematical typography and annotation readability

Use reliably raised mathematical exponents and readable minus signs in axis ticks and benchmark values. Prefer MathText vector paths or equivalent typesetting with accessible text equivalents. Protect tick labels from leader lines, keep annotations local and ordered, and inspect desktop and mobile variants for collisions. Check geometry programmatically where practical; visual inspection remains necessary.

## Audience and instructional simplicity

Write for high-school seniors and college freshmen and sophomores. Preserve the author's voice, terminology, and established explanatory style. Introduce only the detail needed for the physical concept. Match numerical precision to the purpose of the figure: order-of-magnitude examples use the nearest power of ten (round the base-ten logarithm), with markers at integer exponents. Preserve educational breadth, not unnecessary precision. Keep necessary explanations and linked attribution in the native caption using the established Figure Credit style. Record advanced qualifications in development notes rather than student-facing digressions.


## Static-first figure and interactive integration

Combine a figure and an activity whenever their instructional topic and scope substantially overlap. Use one native numbered `etamu-tab-figure` wrapper, with static tabs first and Interactive last. Preserve artwork, stable label, caption and attribution outside the tabs. Avoid nested navigation and duplicate explanations. Use standalone Explore only when no closely related figure exists. Verify iframe resizing after tab activation in the rendered book.

Use source-root image directive paths inside tabbed figures (e.g. `/Chapter01/accuracy_precision.svg`) so nested parsing does not depend on the current directory. Verify all rendered image URLs resolve to published files, including hidden mobile variants. Preserve alternative text and native captions.

For Chapter 1 tabbed SVGs use `etamu-figure-image` with a source-root path, alt text and responsive class. The extension publishes the manifest assets under `_static/chapter01-figures/`; deployment must verify references and byte-identical published files. Do not bypass the gate.

## Compact interactive containment

Every local activity HTML root must opt in with `class="etamu-activity-document"`. Prefix every shared CSS selector with `:where(html.etamu-activity-document)`, including selector lists, root/body, superscripts and media queries; never rely on being inside an iframe to stop stylesheet leakage. Retain native book typography (see DESIGN_PRINCIPLES.md) while keeping compact activity typography. Run the source isolation guard and the optional `tools/audit_activity_css.py` browser audit when a Chromium runtime is available.

Use shared border-box sizing, symmetrical insets and visible focus rings. Center standalone activities within 960 px (800 px for comparison-heavy activities), cap desktop controls at 280 px, prioritize visualization at roughly 65/35, stack at 600 px, and retain 44 px coarse-pointer controls. Use a filled theme-aware Explore diamond. Resize embedded frames to content including borders, not viewport height. Test standalone and parent-container layouts independently; retain strict media gates.

For a published notebook-generated static plot, use the supported MyST-NB cell image alt metadata when applicable, describing the quantities and main pattern; do not alter the original code or add duplicate figures merely to supply alt text. Link a photograph credit to the original publisher’s record when available and use that record’s stated attribution. Verify actual rendered alt text during acceptance.

## Computational plots

Distinguish textbook figures from executable verification outputs. Follow [PYTHON_STYLE_GUIDE.md](PYTHON_STYLE_GUIDE.md) for Matplotlib 2D and Plotly 3D conventions. Inspect actual rendered label spacing, axis proportions, and interactive camera controls where applicable; a saved HTML payload alone is not proof of a working 3D scene.

## Publication-oriented figure presentation

Generated computational figures omit titles, subtitles, redundant explanatory footers and annotations that reveal conclusions. Formal numbered figures use native external captions with attribution, not embedded titles. Keep necessary physical identifiers, units, axes and geometric quantities; interpret results in Math, Conclusion or Verification prose. Use the available content width, larger responsive canvases and sufficient margins; stack panels when needed for readability. Preserve open Matplotlib arrowheads and filled Plotly arrowheads, explicit endpoints and proportional spatial axes; identify nonspatial axes or direction-only glyphs in prose. Inspect actual output at desktop and mobile content widths. See DESIGN_PRINCIPLES.md and PYTHON_STYLE_GUIDE.md.

For 3D Plotly vectors, use filled triangular mesh or conical heads with exact physical tips and proportional dimensions; retain open Matplotlib arrows for 2D. A shaft may end at the mesh base. Verify both geometry and rendered readability; do not infer WebGL acceptance from saved HTML.

Textbook engineering-pad container styling is shared CSS, not a student submission requirement. Keep computational figures on white backgrounds; assess accurate geometry, units, readability and interpretation rather than reproduction of textbook decoration.

### Plotly readability refinement (v1.1.06.19)

Use filled cones with restrained proportions (initial defaults: length 10% and base radius 3% of vector length), shared numeric fs and lw, long dashed components, white scene surfaces and subtle gray grids. Preserve exact endpoints and proportional physical axes; use camera and scene margins rather than distorting axes. Prefer uniform ambient lighting. Verify actual WebGL readability on the hosted page; HTML output alone is not visual acceptance. Matplotlib open arrows and engineering-pad styling remain unchanged.

## Illustrated backgrounds and author-assisted animation (v1.1.07.02)

Generate unannotated artwork separately from quantitative overlays. Record asset provenance, pixel anchors, physical coordinates and a uniform scale; never infer numerical geometry from generated artwork. Use Matplotlib for exact vectors, labels, compass and square grid (`ax.set_aspect("equal")`), with accessible captions and redundant visual encodings. A shared background and coordinate transform must be reused across related panels. Verify physical geometry independently of artwork; do not imply curved trail lengths are measured unless explicitly calculated. Keep authoring dependencies separate from book build dependencies. Provide Colab-ready Manim scene code using the author's Hearing_manim.ipynb workflow (standalone scripts, preview `-pql`, final `-pqh`, single-line calls); author renders MP4, then review and integrate with static fallback. Matplotlib GIFs remain the method for Cartesian and polar construction. Preserve accepted notebook outputs and reading metadata architecture.


## v1.1.07.04 — Static vector vocabulary

v1.1.07.04 — Figure 2.4 static vocabulary: six equal-scale square-grid panels with exact reference A=(2,1), B=A, 1.5A, -1.5A, -A, (-1,2), and 0.5A. Parallel means same direction per chapter; negative is equal-magnitude antiparallel; categories overlap. Open arrowheads, directly labeled vectors and equations. Original IntroPhysics diagram with OpenStax instructional attribution. Preserve vector-relations-fig and all other figure labels; only figure markup/caption in notebook cell 12 changed. Reproduce with python tools/generate_vector_relations.py. Next .07.05 Colab Manim source; .05.01 author-rendered integration; .06 cumulative candidate; .07 hosted acceptance. Local PNG inspected; 42 Python tests (38 passed, four dependency skips), 3 JS suites/6653 science assertions, 14 active chapters/21 inherited candidates/0 new. Hosted rendering, numbering and recalculated estimates pending; no deployment or consolidation.


## v1.1.07.05 — Author-assisted Figure 2.4 animation

Colab authoring notebook `tools/manim/Vectors_manim.ipynb` and standalone `tools/manim/vector_relations_manim.py` match static Figure 2.4: A=(2,1), blue #205b9b, orange #a45b13, equal-scale grid and open heads. Six relationships plus positive, negative and zero scaling; orthogonal rotation maintains magnitude. Zero vector is a point without direction. Installation copied from Hearing_manim.ipynb; isolated preview and final media directories, -pql/-pqh, final MP4 `Chapter02/figures/vector-relations.mp4` exported in `Vectors_manim-assets.zip`. Tools directory already excluded from book builds. No Manim dependency or notebook/figure integration changes. Source syntax, notebook schema, scene synchronization and single-line calls checked; 38/42 Python tests passed (4 dependency skips), three JS suites including 6653 science assertions, 14 active chapters, 21 inherited source candidates, zero new. Manim not rendered locally; visual acceptance pending author render. Next .05.01 review MP4 and integrate native tab-set, then .06 cumulative candidate and .07 hosted acceptance. No deployment or consolidation.


### v1.1.07.05.01 — Manim visual refinement
Author selected preview proportions 3/21/25 degrees/5. Reusable draw_vector uses joined open tips, rounded caps, exact centerline endpoints and proportional short-vector tips. Revised label clearance, separated initial vectors, wider square grid, neutral rotation preparation and live scalar readout. Colab re-render and visual acceptance pending; no video integrated. Static figures and build dependencies unchanged.


### v1.1.07.05.02 — Final comparison poster
Remove preparation headings; reset comparison geometry directly under the next vocabulary heading. End with six simultaneous comparison panels and a zero-vector note, held for six seconds. Export the actual final video frame as a PNG poster using FFmpeg. Author rendering and visual acceptance remain pending. Follow hearing.ipynb HTML video + myst_nb.glue(display=False) convention for subsequent integration, preserving native figure numbering and using published static asset paths. No textbook or build changes in this subrelease. Notebook schema and Python syntax checked; Manim not executed.

## v1.1.07.05.03 — Accepted Manim assets and native tab integration

Author accepted the revised Manim render and final comparison poster. Figure 2.4 uses one etamu-tab-figure with original vector-relations-fig label, static comparison first and animated transformations second. MyST glue HTML follows hearing.ipynb (remove-cell, display=False); use unnumbered glue directive inside the tab and a shared instructional caption outside. Publish the unchanged 1920×1080, 60 fps, 75.6 s MP4 and extracted 1920×1080 poster under _static/videos and _static/images, respectively. No autoplay; controls, playsinline, metadata preload, descriptive label and static fallback. Keep previous Matplotlib artwork as authoring history, not a second displayed figure. Reusable draw_vector standard: preview stroke 3, head length 21, half-angle 25 degrees, tail radius 5, rounded caps/joins, calibrated scene dimensions, exact endpoints, direction-aware labels, zero-vector point. Author-rendered source matches repository scene byte-for-byte. Existing 23 computational cells and outputs unchanged; one hidden glue cell added. Source classifier: 13 examples, 5119 example words unchanged, no diagnostics; conceptual preflight 4819→4749 because shared caption is now a directive option (parsed caption remains authoritative; hosted confirmation required). Local tests 44 total, 39 passed, five missing-dependency skips; three JS suites passed including 6653 science assertions; source 14 chapters, 21 inherited candidates, zero new. No local Sphinx/MyST build; native figure number, glue resolution, static asset publication, caption classification, responsive playback and reading estimates require hosted verification. Next .07.06 cumulative candidate, .07.07 hosted acceptance. No deployment or consolidation.


## v1.1.07.06.01–03 — Corrective deployment candidate

Serial implementation: .01 increases campsite shaft width 2.8→4.5, arrowhead scale 18→27, label size 11→13 and marker size 5→7, with rounded joins and stronger white halos. Figure 2.5 width 95%; Figure 2.6 uses three native tabs with identical square maps and one original label/caption. .02 converts all 11 Chapter 2 legacy margin checkpoints to the accepted Chapter 1 main-text tip etamu-checkpoint pattern with nested Check your reasoning disclosures; questions preserved, concise answers added. No new CSS or JS. .03 cumulative audit: all 21 labels and 23 original code cells/outputs preserved; source counts conceptual 4691, examples 5119, checkpoints 298, assignments 765, reference 312, 13 examples, no diagnostics. Caption option source-count difference requires hosted parsed verification. Python 46 tests (41 pass, five dependency skips), three JS suites pass including 6653 science assertions; source 14 chapters, 21 inherited candidates, zero new. Full hosted build and mobile acceptance pending. Candidate relative to refreshed v1.1.06; not final consolidation. Next v1.1.07.07 hosted acceptance.


v1.1.08.01: Reuse the original six-panel author Matplotlib artwork for Figure 2.7, unchanged drawing code and saved PNG. Native glue:figure uses original parallelogram-example label, descriptive caption, alt text and Billy Quarles credit. Hidden glue cell uses display=False and closes the figure; redundant OpenStax markup removed. Clarify adjacent subtraction prose to match the displayed tail-to-head construction. Source label inventory recognizes glue:figure name options. Previous v1.1.07 hosted acceptance remains pending; no deployment or consolidation. Hosted native numbering, glue resolution and parsed caption verification remain required.

## v1.1.08 acceptance status

The combined v1.1.07–08 figure cycle is accepted; see CHAPTER02_FIGURE_ACCEPTANCE.md and VERIFICATION.md for provenance and limitations. Existing permanent rules remain in force. Earlier pending acceptance statements for these two cycles are historical. Next figure work: v1.1.09, baseline Figures 2.10–2.14.

### Linked attribution and rendering-specific figure standards (v1.1.09.08.01)
Every externally adapted figure caption links directly to the relevant source section, distinguishing original artwork, adapted concepts, reused artwork and generated backgrounds. Original author artwork needs no invented external credit. Matplotlib static figures and GIFs retain white backgrounds, existing scientific colors and open 2D arrowheads; true 3D arrows use filled cones. GIF components grow continuously from their tails to exact endpoints. Dark charcoal and the Modern Physics muted palette apply exclusively to Manim animations and their associated video posters, not Matplotlib artwork. Manim shafts and filled heads must grow smoothly, with the head unveiled as the drawing reaches the tip. Frame the instructional geometry efficiently, keep labels close and legible, and reserve clearance above playback controls. Reference: https://saturnaxis.github.io/ModernPhysics/Chapter_2/special-theory-of-relativity.html.


### 1.1.09.08.05 — Manim authoring handoff

v1.1.09.08.04–05: reusable Manim-only charcoal palette and progressive shaft/conical-head geometry; revised CartesianComponents Colab authoring scene with tighter axes, larger labels and equation at screen y=-2.65. Palette approximates author-supplied Modern Physics Galilean screenshot. Existing white Matplotlib assets and all book media/notebook cells unchanged. Previous rendered scene source archived separately for provenance. New scene and helper are authoring candidates, not rendered or accepted; preview must verify clipping, label collisions, equation/control clearance, head visibility and timing. Next .08.06 author render review and integration; .08.07 Figure 2.4 migration; native 3D alias gate remains open. No deployment or handoff.


### 1.1.09.08.05.01 — Source-derived Manim style

Author-supplied STR_manim.ipynb preserved verbatim under Design/References/Manim. ReferenceFrames establishes #101820, GREY_B, BLUE_B, ORANGE, YELLOW; LightConeDisplacement supplies GREEN_C and Arrow3D proportions thickness .025, height .18, radius .064. Use native constants lazily and scale these proportions by 1.25 (basis), 1.75 (components), 2 (resultant) for readability. Retain smooth shaft/cone growth rather than donor FadeIn. Fixed-frame pre-typeset equation reveals color-matched terms as components complete, then magnitude after resultant; 44 pt, y=-2.65. White Matplotlib figures/GIFs and all published media and instructional cells unchanged. This supersedes approximate palette guidance for vector Manim scenes only; donor also contains other scene-specific backgrounds. Author preview must verify framing, cone visibility, equation clearance and labels; no local Manim render. Next .08.06 author-render review. Native figure alias gate remains open.


### v1.1.09.08.07
Figure 2.4 authoring candidate uses shared planar arrow geometry and donor palette. Existing published assets remain authoritative until author render review. Verify all six panels, zero scaling, labels, tip growth and control clearance.


### Current Manim standard (v1.1.09.08.08)
The source-derived donor palette (#101820, native Manim constants) supersedes earlier approximate colors and open-tip Manim guidance. Use shared smooth planar filled tips and 3D cones, exact endpoints, readable fixed-orientation labels and fixed-frame equations above controls. Match component colors in equations where pedagogically useful; the accepted Figure 2.4 render retains white intermediate equations. Keep Matplotlib static figures and GIFs white. The accepted Cartesian scene includes dotted xy projection and a final orbit with zoom 1.00 to 0.85. Both author renders are integrated; hosted acceptance is pending. Retain separate 3D figures until native alias compatibility is proven.


### v1.1.09.08.09 — Static figure corrections

Expose educational figure construction in collapsed code; endpoint coordinates adjacent to visible markers, leader lines only when needed; frame physical origin; use accepted Manim poster for matching static tab.


### v1.1.09.08.10 — Plotly typography

Plotly tick labels minimum 16 px, axis titles minimum 18 px; preserve geometry and numerical results. Next .11 refreshed candidate, then .09 hosted acceptance. Browser and full build pending.


### v1.1.09.08.11 — Figure presentation standard confirmation

Retain synchronized collapsed construction code, endpoint markers and nearby coordinate labels, purpose-driven origin framing, accepted Manim poster continuity, and Plotly tick/title minima 16/18 px. Hosted label clearance remains required.


### v1.1.09.08.12 — Convoy Plotly framing and mathematical typography

Use common dimensionless coordinate ranges and explicit equal physical scaling for nearly planar unit vectors; select explicit readable tick intervals and oblique framing. Verify mathematical accents in the actual interactive renderer; avoid unsupported combining glyphs and unverified MathJax. Screen-aligned annotations may use separate centered glyphs anchored to the same endpoint. Preserve exact physical geometry and numerical results.


## Rendered-size figure acceptance (v1.1.10.02.01)

Inspect composite figures at actual desktop, tablet and phone content widths in both themes. Preserve aspect ratio and full scientific content; avoid fixed-height cropping. Keep tick labels, axis titles and annotations inside the canvas with clearance. Place photographic labels away from eyes and faces; separate vector labels from shafts and tips using offsets or leaders. Verify projected arrowhead visibility without changing physical endpoints. Full-resolution inspection alone is insufficient; hosted acceptance is required.


## Transparent surfaces and foreground rendering

For static 3D diagrams with translucent surfaces, explicitly control painter order when automatic depth sorting obscures foreground geometry. Draw below-plane objects behind the surface and above-plane objects in front; preserve exact endpoints, physical scaling and depth cues. Inspect the rendered figure at intended display sizes for label and boundary collisions.

### Human anatomy and orientation in scientific figures

For generated hand gestures or other anatomical illustrations, independently inspect the original unannotated image for handedness, distinct digits and plausible joints before adding labels. A mathematically correct overlay cannot repair a mirrored or anatomically incorrect hand. For the right-hand rule, verify index = first vector, middle = second vector, thumb = cross product against a right-handed reference frame; check projected directions and depth cues. Do not infer exact three-dimensional angles from the raster image. Retain the unannotated source, reproduce labels separately, and require author preview acceptance before publication.

For a hand-based cross-product diagram, prefer a common projected origin in the palm when it clarifies the three vector directions. Derive the overlay from an orthonormal right-handed reference frame, show projected right-angle markers for the product relative to both input vectors, and use high-contrast strokes over the image. The markers indicate right angles in space, not necessarily screen-space right angles.


### Accepted composite and assigned-geometry continuity (v1.1.10.07)
Retain original unannotated generated artwork and reproducible overlays. Reuse identical calibrated backgrounds when comparing force directions. Preserve separate origins, exact assigned magnitudes and reference angles, and one physical scale; never add problem solutions to assigned diagrams. For cyclic mnemonics distinguish forward, reverse and repeated products without implying a physical plane. Retain the rendered-size, transparent-surface and anatomical verification requirements above. Reproduce accepted raster assets in an isolated copy before packaging; do not overwrite accepted artwork merely to rerun checks. Author preview acceptance does not substitute for hosted responsive verification.


### Worked-example diagram clearance (v1.1.10.07.02)
Apply rendered-size annotation clearance to embedded worked-example and verification diagrams as well as numbered figures. Use one physical scale for directly compared vectors, avoid duplicate identifiers, preserve stated measurement precision and signed angle conventions, and synchronize glue and ordinary stored outputs with executable source.

## Vector-label orientation

For isolated vector diagrams, prefer magnitude labels parallel to their shafts when clearance permits. Rotate labels into readable orientation, calibrate positions individually, and use horizontal labels when rotation would cause collisions. Preserve scalar magnitude notation and meaningful precision.

## Book-wide interactive design standards

### Layout and numerical presentation
Keep the diagram left and compact controls and feedback right on desktop and mobile. Target 28–30% control width where practical; content-size inputs, avoid redundant panels, and place related actions on one row. Preserve 44 CSS px touch targets and readable labels; do not sacrifice scientific legibility to a fixed percentage. Maximize the graph area with tight framing and complete axis/annotation clearance. Place short instructions 4–8 CSS px below the graph. Use reliable mathematical glyphs and verify actual rendered notation. Display computed quantities and synchronized numeric inputs to at most two decimal places, normalize negative zero, and retain full internal precision. Editing one field must not round unchanged quantities; representation changes must not alter state. Preserve stated measurement precision in instructional text.

### Quantitative geometry and auxiliary constructions
Use equal physical scaling where comparing Cartesian distances. Prefer numbered major ticks every two units and minor ticks every one unit for generic vector plots; retain context-calibrated grids (e.g. one-kilometer campsite). Distinguish major/minor lines and verify quantities by counting cells. Select ranges that contain all geometry, including translated vectors and parallelogram corners; lock scale during a gesture and prevent clipping. Use open planar arrowheads, readable labels, and dynamic clearance. Auxiliary geometry must remain distinguishable by color, line style and drawing order. For coincident projections use a wider translucent crimson background stroke beneath primary vectors, with contrasting dashed perpendicular and reference extensions as needed. Preserve arrowheads, signed geometry and operand order; explicitly name projected and reference operands. Suppress right-angle markers in degenerate or crowded cases. This replaces foreground projection guidance, not static 3D surface painter-order rules. Use theme-appropriate contrast and do not rely on color alone.

### Direct manipulation and efficient rendering
Where pedagogically useful, allow mouse and touch manipulation of adjustable quantities with labeled keyboard-operable numerical alternatives. Use compact segmented toggles for mutually exclusive modes with accessible selected state. Keep fixed quantities fixed. Select the nearest draggable tip without redundant selection buttons; alternate deterministically for ambiguous overlapping or zero tips (12 CSS px reference tolerance), and highlight active selection. Provide at least 44 CSS px effective touch targets. Use inverse SVG screen transforms, stable plot pointer capture, cancellation/lost-capture/blur cleanup and window-level gesture handling as needed. Scope touch-action to the interactive plot or target, leaving normal scrolling outside. Preserve continuous rotation at limits and movement through zero. Keep authoritative state local; reuse dynamic SVG nodes and coalesce pointer updates with requestAnimationFrame, flushing final state on release. Rebuild grids only when necessary. Preserve full precision, reset behavior and scientific invariants.

### Accessibility, previews and acceptance
Use labeled native controls, visible focus, keyboard alternatives, accessible selected states and meaningful diagram descriptions. Verify light/dark contrast, actual rendered annotation clearance, no overflow and readable controls at 320, 375, 768 and 1200 CSS px, including iframe resize and theme propagation. Test mouse and emulated touch, then require physical mobile author acceptance for direct manipulation. Provide executable conversation previews where supported and standalone HTML using the actual implementation; identify simplified previews explicitly. Preview acceptance does not replace repository, iframe or hosted validation. Record evidence and limitations in verification records, not permanent standards. Preserve static-first figure/interactive tab sets and direct standalone links; do not integrate until authorized.

### Feedback hierarchy and visual balance
Use complementary feedback rather than duplicating editable quantities. Format synchronized inputs and computed displays to two decimals without rounding internal state. Remove redundant headings before reducing text size. Use the available control-column height purposefully, emphasizing primary computed quantities. A compact result row below the graph is appropriate when it separates inputs from outcomes. Preserve accessible controls and quantitative geometry; compactness must not compromise readability.

### Direct manipulation first
Provide meaningful direct graphical interaction wherever pedagogically appropriate. Manipulate independent quantities, not calculated outcomes. Retain precise keyboard-accessible numerical inputs. Use sliders for controlled single-parameter comparisons, especially magnitude at fixed direction. Mouse and touch must provide equivalent continuous feedback.

### Effective coordinate utilization

Coordinate limits and independent-variable bounds must be coordinated to maximize usable plotting area while preserving equal physical scaling, readable ticks, and clearance for extreme endpoints, arrowheads and annotations. Reserve outer framing space without changing the quantitative grid.

### Numerical presentation and exact state
Format computed and synchronized values to at most two decimal places, normalize a rounded negative zero to zero, and use explicit undefined direction for a zero vector. Formatting is not a state update: preserve untouched exact quantities and do not reparse displayed rounded values when switching representations or committing an unchanged field. Permit transient input text during editing and restore the last valid state on invalid commit. Use accessible pressed buttons for small mutually exclusive choices where practical; preserve readable labels and activity-specific calibrated grids.


### Rendering verification
Reuse dynamic SVG elements where topology permits, avoid unchanged attribute writes, coalesce pointer moves per animation frame, and flush the final pointer position on release. Measure DOM churn separately from elapsed time and frame delivery; reduced churn alone does not establish faster rendering. Require physical mobile acceptance.

### Alpha-composited graphical contrast

Evaluate essential translucent graphical marks using their composited foreground and actual background colors in both themes, not the opaque source color alone. Target at least 3:1 for essential non-text geometry and 4.5:1 for ordinary text. Inspect overlapping marks, grid intersections and focus indicators separately; preserve primary vector visibility through layering. Record computed contrast and require rendered author acceptance for visual corrections.


### Numerical synchronization and outer label clearance
Re-entering an unchanged rounded display value must preserve the authoritative full-precision state. Verify text bounding boxes against the SVG viewport at representative sizes, in addition to visually inspecting collisions and composited contrast.


## Integration verification and packaging

Static-first native numbered tab-sets retain one figure label and caption, existing media, and matching accessible standalone links. Combined activities whose scope exceeds a figure caption use one standalone Explore. Verify actual same-origin iframe sizing, theme synchronization and tab activation in rendered book, not only inline previews. Run existing full source-validation command before packaging each interactive subrelease; retain strict gates and report unavailable checks. See Chapter 2 integration contract for release-specific details.

### Reading classification for interactive figures

Instructional captions retain their inherited reading category when moved into numbered tab figures. Explicit `etamu-explore` wrappers classify optional prompts and links as multimedia within conceptual or worked-example content. Compare source and parsed inventories separately; never silently revise accepted reading baselines.


## Accepted figure immutability

After explicit author visual acceptance, protect figure source, assets, stored graphical outputs, captions, labels, attribution and presentation settings. Integration, re-execution and global styling are not authorization to revise a figure. Require figure-specific author authorization and renewed visual acceptance before replacing a baseline. Never regenerate accepted hashes automatically. Compare against historical archives, not a potentially regressed deployment. Verify rendered dimensions and annotation clearance in the hosted build; identical source and output bytes do not prove identical presentation. Preserve graph dimensions when reorganizing controls; group related editable quantities and resultant feedback in compact rows.


### Compact control panels and mobile placement

Keep editable controls together in the desktop control column; use content-sized numeric inputs rather than full-width fields, reserving space for signs, decimal points and accepted display precision. Group related vector inputs side by side with each vector's quantities stacked. Keep complementary read-only results with the controls when they improve comparison without requiring more graph space. On narrow screens, move the entire panel beneath the graph instructions as a wide compact block. Remove redundant legends when labeled graph marks already identify vectors. Retain accessible names, visible focus and 44 px touch targets. Do not shrink the accepted desktop plot or change quantitative geometry to accommodate controls; verify responsive sizing separately.

### Rendering-state isolation for accepted figures

Re-execution must reproduce accepted visual presentation, not only stored bytes. Keep figure-specific Matplotlib settings scoped with rc_context where necessary; never rely on inherited mutable typography. Exercise render-time regression at the actual display call under alternate inherited settings, retaining scientific geometry and saved outputs. An explicitly requested restoration may carry a documented narrow candidate exception with original archival hashes intact; verify the exact permitted source transformation and require renewed rendered acceptance before promoting it to a new accepted baseline. Do not globally reset typography or regenerate accepted baselines to suppress failures.

## Measurement-Centered Graph Design (v1.2.05)

When teaching graph reading or experimental reasoning, emphasize discrete measurement markers and use thinner, fainter model curves. Identify illustrative samples as simulated rather than experimental observations. Retain full computational resolution independently of display sampling. Never draw solid vertical connections across discontinuities; use gaps or distinct dashed transition guides. Use open endpoints where the derivative is undefined. Continuous analytical curves remain appropriate when the function itself is the focus. Distinguish tangent and secant constructions from the model.

## Graph Typography and Tick Readability (v1.2.05.01)

Use relative font sizes `large` or `x-large` for graph labels, legends and annotations; axis labels default to `fs = 'x-large'`. Use `tick_params(axis='both', which='major', labelsize='large', length=6, width=3, direction='out')` and `tick_params(axis='both', which='minor', length=3, width=2, direction='out')`. Enable minor ticks only when useful. Resolve crowding by layout or tick density, not shrinking labels. Check actual rendered width. Preserve accepted figure protections and measurement-centered design.


### Graph typography, instructional discovery and motion sequences (v1.2.05.02)

Use a 20-point Matplotlib base font (`plt.rcParams.update({'font.size': 20})`), relative large or x-large labels, and outward major ticks (length 6, width 3) and minor ticks (length 3, width 2) where appropriate. Resolve crowding by layout and tick density. Preserve instructional discovery: problem figures and captions must not disclose the requested interpretation or result. Use compact spatially aligned motion sequences, with progressive opacity and separate forward/return rows when positions repeat. Keep vector labels opaque. Before release, render the canvas and check text bounding boxes for clipping and overlap using `tools/check_graph_layout.py`; inspect actual artwork for collisions with arrows, curves and illustrations. Check desktop and mobile rendered widths before hosted acceptance. Do not alter accepted artwork without authorization.

### Authorial plotting style (v1.2.05.03)
Use `from matplotlib import rcParams` and `rcParams.update({'font.size': 20})` for student plots. Define simple top-level `fs = 'x-large'`, `ms = 8`, `lw = 2`, `s = 50` and apply explicitly where relevant. Marker sizes are minima for data points; secondary guides may be thinner. Prefer procedural, readable single-line calls and explicit physical calculations, not configuration dictionaries or unnecessary wrappers. Preserve numerical methods and outputs. The author's publication script is a style reference only, not repository content.

### Caption-led figures and compact quantitative axes (v1.2.05.03.02)

Do not add figure or subplot titles (including suptitles): the caption describes the figure. Retain informative axis labels, legends and necessary panel identifiers. Select explicit, regular major tick intervals and useful minor intervals that let students read plotted values and events directly; use actual minor locators in addition to tick styling. Keep the established relative font sizes and outward tick geometry. Choose tight physical axis limits without arbitrary percentage margins or empty space; retain only the clearance needed to avoid clipping endpoint marks and arrows or obscuring text and annotations. Do not sacrifice a physically meaningful reference or a necessary part of the plotted model to reduce padding. Tangents should be visibly different from the faint model curve and have their correct slope. Extend each tangent segment by half a display-sample interval beyond the immediate neighboring displayed sample times (one on either side), giving a total span of three display intervals for an interior tangent centered on a sample. Clip to the physical domain at endpoints. Use adequate stroke width to make the short segment visible. In tangent/secant diagrams choose a nonhorizontal tangent point when a horizontal tangent would coincide with the secant triangle’s horizontal leg. Keep tangent and secant visually distinct. Use thick, solid, contrasting tangent segments consistently, including Exercise 3.5; keep secants dashed and model curves faint where appropriate. Inspect actual rendered figures for label, curve, marker and border collisions. Accepted artwork remains protected; the scheduled Chapter 1–2 typography-only migration retains its exact original axis limits unless separately authorized.

For native student-facing single-panel Matplotlib plots, standardize on `fig = plt.figure(figsize=(10,5),dpi=120)` followed by `ax = fig.add_subplot(111)`; keep layout handling separate when needed. Use the same width and a taller 10 × 9 inch canvas for two stacked quantitative panels, so the labels remain legible. Preserve the explicit base font, marker, line and tick settings. Source artwork with a special physical layout may retain its justified proportions; accepted figures are exempt from unapproved geometry changes.


## Realistic artwork refinement before animation (v1.2.06.01)

Where it improves physical context, use reusable realistic isolated illustrations as a visual layer, with all scientific geometry, arrows, units, coordinate conventions and labels generated independently and reproducibly. Do not ask an image generator to encode quantitative data or text. Preserve the image aspect ratio, anchor measured positions explicitly and distinguish schematic samples from experimental measurements. Use progressive opacity for repeated states when useful, and retain sufficient contrast to identify early states. Keep captions, native labels and discovery boundaries; use no decorative plot titles. Check rendered text bounds, line-to-label clearance, physical orientation, asset provenance and mobile readability. Keep original and extracted assets and their generation/composition source together, and require figure-specific author acceptance before locking. Plan this artwork refinement before Manim authoring so animations can reuse the same physical context; acceptance checks do not themselves increment a version.
