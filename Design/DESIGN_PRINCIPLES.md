# IntroPhysics design principles

## Chapter 4 current development status

The author-approved [Chapter 4 development map](CHAPTER04_DEVELOPMENT_MAP.md) governs v1.3.02.01 onward. Earlier proposed roadmap wording is historical; approval of scope does not constitute acceptance of future rendered assets. Public VERSION remains 1.3.00.

## Current milestone — v1.3.00

See [milestone acceptance](CHAPTER03_MILESTONE_v1.3.00.md) and [Chapter 4 handoff](CHAPTER04_HANDOFF.md). Earlier release-specific status and next-step statements are historical. Preserve accepted source and output hashes; narrowly authorized candidates may deploy for hosted review, but final acceptance is required for milestone publication. Figure typography targets are conditional on clearance and geometry preservation. Responsive code presentation uses width-dependent argument-boundary wrapping, not source reformatting. Preserve original copied code and the persistent Wrap icon preference. No blanket font changes or retrospective science edits.


## Natural Mathematical Exposition (v1.2.03.01)

Standardize the five-stage worked-example organization, not its prose. Introduce each mathematical block with a complete, substantive sentence explaining the physical relationship, goal, or operation. Combine related algebraic steps in `align*` when they represent one physical idea; do not insert repetitive connectors between equations. Derive symbolically before numerical evaluation, name the quantity being evaluated, retain intermediate precision, and round final results appropriately. Preserve meaningful intermediate steps, mathematical depth, and authorial voice. Review examples individually rather than applying global phrase replacements. The [Worked-example style guide](WORKED_EXAMPLE_STYLE_GUIDE.md) governs exposition and supersedes conflicting earlier external template wording rules. The five-stage structure and native verification-cell convention remain mandatory. Symbolic-to-numerical evaluation may share an aligned block; closely related governing equations may be grouped. Inline notation may define physical conditions in Models without calculations.


## Mathematical Readiness and Progressive Disclosure (v1.2.02.01)

OpenStax University Physics is the instructional baseline. Target high-school seniors through college sophomores, typically concurrently enrolled in Calculus I. Maintain university-level calculus-based rigor, mathematical notation, derivations, symbolic reasoning, challenging applications and authorial voice. Mathematical readiness concerns sequencing, not reduced difficulty. Correct substantive scientific or computational errors; do not introduce formal qualifications or exceptional cases merely for mathematical exhaustiveness. Introduce techniques when physically motivated, with sufficient local explanation. Use existing collapsed admonitions selectively for self-contained mathematical subtleties that aid physical understanding; do not hide essential assumptions or derivations. Do not add CalculusGuide connections until its Calculus I chapters are complete; then review both books in a coordinated integration pass. This is not a prerequisite for IntroPhysics milestones.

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


These are enduring governing standards, not a release log. Detailed procedures belong in [chapter revision rules](CHAPTER_REVISION_RULES.md), [Python style guide](PYTHON_STYLE_GUIDE.md) and [figure guide](FIGURE_GUIDE.md). Current work belongs in the development maps; historical evidence belongs in the changelog, verification records and milestone narrative.

## Worked examples: physical reasoning before computation

Use the instructor’s Chapter 2 homework solution format as the pedagogical reference, not as an error-free numerical answer key. Preserve the established `etamu-exercise` dropdown presentation and author voice.

- **The Problem:** visible blockquote, complete givens and questions; preserve meaningful measurement precision.
- **The Model:** describe the physical system, assumptions, coordinate conventions where relevant, and solution strategy in words. Inline notation may define physical conditions; no displayed governing equations, algebra or numerical substitution. Explain why the method applies.
- **The Math:** translate the model into general equations, integrate equations grammatically into the explanatory prose, isolate the unknown symbolically before inserting numerical givens. For repeated components or numerical algorithms, derive the general procedure first, then evaluate with guard digits. Retain units and round only final results.
- **The Conclusion:** answer each question, interpret magnitude, direction, units and physical plausibility as appropriate. Do not merely repeat a boxed answer.
- **The Verification:** precede a separate native Python notebook cell with two or three substantive sentences describing how the code performs the numerical calculation and how its result or graphical check compares with the analytical solution. When a new function or package is introduced, give a one-sentence justification for its purpose; group closely related functions where practical and omit unused imports. Execute the cell during development, compare the result, and retain the visible computed output. A numerical repetition checks arithmetic, not the validity of the physical model. Use independent checks or plots when helpful; do not invent unnecessary computations for conceptual questions.

Purely conceptual questions may use Problem and Conclusion only, as in the instructor’s homework. Quantitative worked examples retain all five sections. Dimensional checks may use symbolic dimension exponents instead of arbitrary numerical inputs. Use NumPy and the appropriate plotting library when useful, not as mandatory imports for elementary arithmetic. Keep the verification explanation inside the worked-solution dropdown; place the native Python cell immediately after it, with visible code and output. Reuse an existing matching code cell rather than duplicate it; do not also include the code as a fenced Markdown block. Keep encouragement to experiment with the executable examples separate from Verification summaries, preferably in a concise margin note near the homework methodology or where appropriate. Encourage students to predict an input change, then open the page in Colab and edit and run their own copy without changing the published book. Keep the margin note short, readable, and visually distinct from the worked verification. The published book shows precomputed output; the notebook is the executable version.

Chapter 1 is the accepted reference implementation as of v1.1.00; apply this standard to later chapters during their individual revision passes. See [chapter revision rules](CHAPTER_REVISION_RULES.md) and [figure and interactive standards](FIGURE_GUIDE.md).

## Purposeful practice and exam preparation

Treat homework as purposeful practice, analogous to athletic training. A drill need not resemble an exam question to make routine problem-solving easier. Completing the full solution process develops transferable physics reasoning and additional skills in scientific communication, Markdown, mathematical typesetting, and Python. Additional homework effort should serve a learning purpose, not merely increase the length of a submission.

For focused exam preparation, encourage students to practice a variety of problems by developing the model in their own words and deriving a general equation for the desired quantity. Once the symbolic solution is established and checked, students can often move on to a different problem rather than repeat calculator operations. Complete selected numerical solutions to practice units, arithmetic, rounding, and interpretation. This is a study strategy, not permission to omit required homework sections.

Worked examples must exemplify the quality of reasoning expected in homework. Every equation belongs to the narrative: it may complete a sentence or be followed by a continuation defining a quantity, explaining a consequence, or relating it to the next step. Punctuate displayed equations as part of the sentence. Explain why the chosen physical principle applies, how assumptions determine the relationships, and how those relationships lead to the general equation. Each paragraph should advance the reasoning rather than repeat a preceding section or describe what the notation already shows.

The objective is meaningful, proportionate explanation, not a separate declarative sentence for every algebraic line. Group routine algebra within a single equation block; explain non-obvious operations and each new physical or mathematical idea. Simple problems may warrant a short narrative, but do not use generic procedural phrases as a substitute for reasoning. More involved problems require enough explanation to make the strategy reproducible. Avoid padding, formulaic prose, repeated definitions, and arbitrary sentence counts (except for the explicit Verification summary). Retain the author's introductory level and narrative voice.


## Homework guidance and section headings

Section 1.6 is the student-facing reference for the physics problem-solving method. The Preamble page Preparing Your Homework provides the reusable annotated solutions, Colab workflow, targeted Markdown/LaTeX/Python primer links, exam strategy and submission guidance. Cross-reference the two pages with stable labels instead of repeating the technical instructions in every chapter. The Preamble is a permanent public reference, not a fillable template. It should show the visible problem blockquote and the complete Model, Math, Conclusion, and Verification workflow, including a two- or three-sentence verification method followed by a run Python code cell with visible output. Worked examples throughout the book model this method. Direct students to the homework template on D2L without publishing the template or its Drive URL in the public book. Use the template for the first few assignments and encourage students to duplicate their own completed notebook thereafter, updating all problems, solutions, code, and identifying information. Keep template guidance brief and just in time; reuse established formatting to reduce errors and focus effort on physics. Keep native section headings on the normal page background, including when reached through a fragment link; retain heading numbering, anchor links, table-of-contents state, and keyboard focus styling.


## Unit conversion and physical reasonableness

Treat conversion factors as fractions equal to one, keep units attached to numerical values, and explain why the unwanted unit must appear on the opposite side of the multiplying fraction. Apply the same numerator/denominator bookkeeping to derived units and connect it to dimensional analysis; different units may represent the same dimension. In conversions of a single unit, larger to smaller units gives more pieces and a larger numerical magnitude, whereas smaller to larger gives fewer pieces and a smaller magnitude. For compound units check each factor independently. A sensible numerical magnitude is a complementary check, not a substitute for checking units. Interactive example selectors should use concise labels, apply the chosen preset immediately, and synchronize their selection with manual controls rather than require a separate apply button.

## Development narrative and milestone acceptance

Maintain [DEVELOPMENT_NARRATIVE.md](DEVELOPMENT_NARRATIVE.md) as the enduring account of how and why the book is developed. Update it after each accepted chapter milestone and before publishing the milestone version, including evidence of acceptance, significant decisions and alternatives, lessons for later chapters and any accepted exceptions. Document the current state honestly; never equate source checks with hosted acceptance. Keep the narrative distinct from the changelog, roadmap, verification records and governing standards.

## Publication and rendered acceptance

An activity page loading is not proof that its JavaScript and styles were published. Validate published HTML, script and stylesheet dependencies against source bytes; test initialized output and controls, not merely the presence of the iframe. Verify rendered guide and primer links reach the actual page/section IDs. Include meaningful alt text for Preamble illustrations and notebook-generated static plots, using supported cell metadata when appropriate. Provide a direct Colab link when the launch menu is unavailable. Test native fragment headings in both themes against the actual theme cascade, and record whether the deployed version is current.

## Navigation and heading presentation

Prefer one visible search control on a wide screen: the primary-sidebar search below the logo while the sidebar is open. Preserve a reachable header search when the sidebar is collapsed or absent and on narrow screens, and retain the search dialog and keyboard shortcut. Use the theme’s own responsive breakpoint and sidebar state; do not remove other toolbar controls or the contents navigation. Native section and subsection headings, including homework and fragment targets, use the normal page background in both themes. Restrict any theme override to actual headings so semantic admonition titles and focus indicators retain their visual identity.

For a theme-generated top header that contains only a duplicate desktop Search control, remove the entire redundant strip rather than leaving its empty height. Verify the actual deployed sidebar state mechanism; support current hidden/squeezed classes and treat a legacy checkbox as optional. If future navigation adds meaningful controls to that header, revisit the scoped rule rather than hiding them.


## Typography consistency and CSS isolation

Use the author's CollegePhysics JupyterBook as the reference for the main reading experience. Preserve native theme typography (16 px body text and unitless 1.65 line height at the default browser settings; 26.4 px computed line height), heading hierarchy, and normal reading width. Respect browser zoom and user font settings; do not force fixed global text sizes or introduce compensating overrides for a leaking stylesheet.

JupyterBook may include CSS anywhere under `_static` in the parent document. Shared activity-specific styles must therefore be opt-in, even if the activity normally runs in its own iframe. Mark the activity HTML root with `class="etamu-activity-document"` and scope every shared selector, including root/body, controls, mathematical superscripts, selector lists and media-query rules, to `:where(html.etamu-activity-document)`. Keep that marker off all book pages. Activity-specific inline CSS remains confined to its own document. Preserve the compact 14 px activity body text and 1.4 line height, rather than imposing these on the book. Actual browser comparisons must distinguish the parent page from the embedded and standalone activity. Require source and rendered isolation guards; inspect light/dark, narrow/wide layouts, mathematical rendering and native controls before acceptance.

## Build dependency stability

Treat requirements-build.txt as the authoritative record of the seven author-approved build package pins. Preserve these pins across instructional releases; obtain explicit author approval before changing any of them. Test dependency changes separately and verify hosted build and rendered acceptance, including the accepted Chapter 1 appearance. Unpinned transitive dependencies may still vary; do not claim a fully locked environment. Preserve strict deployment gates.

## Computational visualization and Python source

Bridge mathematical representations to executable visualizations progressively. Explain new plotting commands and arguments before expecting independent use; teach explicit endpoints and programmatic tail-to-head addition before reusable helpers. Prefer Matplotlib for 2D and Plotly for 3D computational verification where spatial visualization benefits instruction. Use open Matplotlib arrowheads and filled Plotly arrowheads, physical units and proportional axis scaling. Preserve visible executed numerical and graphical outputs; Colab enables reproduction rather than replacing published results. Require homework transfer of demonstrated skills where physically appropriate. Interactive plots supplement analytical reasoning. Follow the [Python style guide](PYTHON_STYLE_GUIDE.md) for implementation and browser checks.

Keep generated Python function calls and dictionary definitions on single physical lines; never automatically wrap at 80 columns. Retain horizontal code scrolling and revise existing code only within scheduled scope.

## Disclosure and mathematical rendering

Prefer native Sphinx Design dropdowns for collapsed worked solutions, checkpoints and warnings, with the appropriate semantic color and icon. Follow existing proven structures before adding CSS. A collapsed disclosure shows only its header; expanded content retains normal spacing, warning identity, visible focus and keyboard operation. Scope overrides narrowly and preserve both themes. Display equations need vertical ink clearance for fractions, accents and delimiters while retaining horizontal scrolling for long equations; avoid nested scroll containers. Confirm actual rendered glyphs and disclosure behavior, not only synthetic fixtures. Equations are part of the narrative, not isolated paragraphs: use compact and consistent display spacing without inserting decorative blank lines or redundant nested padding. Use CollegePhysics as the typography reference at matching zoom and viewport. Keep one vertical ink-clearance and horizontal-scroll owner (the outer math wrapper where present); use compact display margins (currently 0.3em) and preserve standalone display clearance. Do not change inline math or ordinary prose typography to compensate. Check tall fractions, accents, integrals, delimiters, numbered equations and long displays inside and outside dropdowns in both themes and on narrow screens.

## Incremental development and release discipline

Use Instant only and obtain explicit permission before any agentic handoff. Group related implementation work into substantive, bounded, independently verifiable releases. Combine phases when explicitly authorized while preserving their internal order and acceptance criteria. Routine successful source, scientific, browser and hosted checks, and author acceptance alone, do not increment the version; record evidence in VERIFICATION.md and relevant acceptance records. Create corrective releases only when actual changes are required. Keep distinct gates for author rendering, visual acceptance and publication; never combine work in a way that bypasses those gates. Intermediate checkpoints need not be deployed; normally provide a cumulative changed-files archive relative to the previous consolidated release for a single hosted acceptance update. Deploy earlier when infrastructure or visual diagnosis requires it. Record deletions separately. Consolidate only after author acceptance; preserve accepted source and outputs. Only accepted chapter milestones receive official tags, GitHub Releases and full-source plus cumulative archives. Keep README user-facing. Preserve strict deployment gates and distinguish local, generated-book and hosted evidence. Reconcile governing documentation before new work when needed and at every milestone.

## Release verification sequence

Implementation subreleases require available local checks, not hosted acceptance. Package a cumulative deployment candidate relative to the last consolidated release after local regression testing; document environmental limitations without weakening deployment gates. The author deploys that candidate before hosted acceptance. Verify the deployed version, workflow results and rendered criteria in a separate acceptance step; obtain explicit author approval. Consolidate only after successful hosted verification and approval. Milestone audits and strict deployment gates remain mandatory.

## Publication-oriented worked examples

Use neutral problem statements: no selective bolding of question text or part labels. Preserve wording, mathematical notation, data and references; retain bold instructional section headings and solution part labels. Computational figures are title-free by default: omit titles, subtitles, answer annotations and redundant explanatory footers. Retain only physical identifiers, necessary geometric quantities, axis labels and units; use captions outside formal textbook figures and place interpretation in Math, Conclusion or Verification prose. Use larger responsive displays, adequate label clearance, open Matplotlib arrows and filled Plotly arrows with explicit endpoints and proportional Cartesian scaling for spatial axes. Distinguish nonspatial axes and force-direction glyphs from physical distances. Organize Python with descriptive variables, logical sections, whitespace and purposeful comments; keep function calls and dictionary definitions on single physical lines. Inspect actual outputs and hosted desktop/mobile layouts.

Worked-example containers and expanded/collapsible solutions use the classic engineering-pad CSS palette: #FFF8CE body, #F0EFC7 header, #54834A border, #45653A icon, #151515 header text and weight 800. Dark mode uses accessible muted olive-neutral equivalents; explicit book theme takes precedence over OS preference. Preserve border geometry, numbering, padding, typography, equation spacing, neutral problem blockquotes, code styling and white computational figure outputs. No paper gridlines, textures or holes. Common-mistake disclosures retain their existing styling. Textbook colors, borders, icons and typography are presentation choices, not student submission requirements; assess physical reasoning, mathematical correctness and readable scientific figures instead.

For 3D Plotly vectors, use filled triangular mesh or conical heads with exact physical tips and proportional dimensions; retain open Matplotlib arrows for 2D. A shaft may end at the mesh base. Verify both geometry and rendered readability; do not infer WebGL acceptance from saved HTML.

### Plotly readability refinement (v1.1.06.19)

Use filled cones with restrained proportions (initial defaults: length 10% and base radius 3% of vector length), shared numeric fs and lw, long dashed components, white scene surfaces and subtle gray grids. Preserve exact endpoints and proportional physical axes; use camera and scene margins rather than distorting axes. Prefer uniform ambient lighting. Verify actual WebGL readability on the hosted page; HTML output alone is not visual acceptance. Matplotlib open arrows and engineering-pad styling remain unchanged.

## Reading metadata — independent preparation

See [READING_METADATA_GUIDE.md](READING_METADATA_GUIDE.md) for the approved 1.1.06.22–27 cycle and permanent classification rules. Independent pre-class reading is conventional college preparation; distinguish conceptual reading from example study. Preserve accepted instruction. Classification prototype complete; parsed validation pending before publication.


v1.1.06.25.07 — Classification precedence correction. Record partial acceptance of .25.06: hosted .25.05 build and fourteen semantic comparisons passed; Chapter 4 Reference Frames restored (275 words), but Chapter 5 lost one example and 415 words and Chapter 14 lost 39 instructional words. Explicit exercise classification precedes multimedia; dedicated provider wrappers and media-only containers may exclude prose, mixed instructional containers retain prose and standalone recognized video attribution is excluded. Chapter 6 Flipping Physics descriptions account for 32+37 words; responsive-video captions are raw HTML and remain outside prose counts. Exact per-chapter baseline totals 180 examples, checked for source and parsed counts. Baseline changes require explicit review when instructional examples change. Preserve audit-only mode, rates, registry, notebooks, CSS, dependencies and workflows. Parsed structure remains proposed authoritative after hosted acceptance. Next .25.08 hosted semantic review; no publication yet.


## v1.1.06.26 — Reading metadata publication candidate

v1.1.06.26 — Reading metadata deployment candidate. Final .25.08 semantic acceptance recorded from hosted .25.07 commit 21ad1ba66918c6deb4fa3819036aa4e447e6d75c: 14 chapters, 180 examples, 72,772 conceptual words, 66,038 example words, 1,010 multimedia words. Parsed document structure authoritative; source classifier preflight only. HTML doctree-resolved hook replaces exactly one native metadata paragraph per active chapter; source notebooks unchanged. Parsed estimates and exact rendered fragments checked on both validation and Pages workflows; Pages deployment restricted to main. Rates 150/120, five-minute ceiling, explicit revision registry unchanged. Hosted publication and visual acceptance pending; use validation branch first. No deployment or consolidation authorized.

## Illustrated backgrounds and author-assisted animation (v1.1.07.02)

Generate unannotated artwork separately from quantitative overlays. Record asset provenance, pixel anchors, physical coordinates and a uniform scale; never infer numerical geometry from generated artwork. Use Matplotlib for exact vectors, labels, compass and square grid (`ax.set_aspect("equal")`), with accessible captions and redundant visual encodings. A shared background and coordinate transform must be reused across related panels. Verify physical geometry independently of artwork; do not imply curved trail lengths are measured unless explicitly calculated. Keep authoring dependencies separate from book build dependencies. Provide Colab-ready Manim scene code using the author's Hearing_manim.ipynb workflow (standalone scripts, preview `-pql`, final `-pqh`, single-line calls); author renders MP4, then review and integrate with static fallback. Matplotlib GIFs remain the method for Cartesian and polar construction. Preserve accepted notebook outputs and reading metadata architecture.


### v1.1.07.05.01 — Manim visual refinement
Author selected preview proportions 3/21/25 degrees/5. Reusable draw_vector uses joined open tips, rounded caps, exact centerline endpoints and proportional short-vector tips. Revised label clearance, separated initial vectors, wider square grid, neutral rotation preparation and live scalar readout. Colab re-render and visual acceptance pending; no video integrated. Static figures and build dependencies unchanged.


### v1.1.07.05.02 — Final comparison poster
Remove preparation headings; reset comparison geometry directly under the next vocabulary heading. End with six simultaneous comparison panels and a zero-vector note, held for six seconds. Export the actual final video frame as a PNG poster using FFmpeg. Author rendering and visual acceptance remain pending. Follow hearing.ipynb HTML video + myst_nb.glue(display=False) convention for subsequent integration, preserving native figure numbering and using published static asset paths. No textbook or build changes in this subrelease. Notebook schema and Python syntax checked; Manim not executed.

## v1.1.07.05.03 — Accepted Manim assets and native tab integration

Author accepted the revised Manim render and final comparison poster. Figure 2.4 uses one etamu-tab-figure with original vector-relations-fig label, static comparison first and animated transformations second. MyST glue HTML follows hearing.ipynb (remove-cell, display=False); use unnumbered glue directive inside the tab and a shared instructional caption outside. Publish the unchanged 1920×1080, 60 fps, 75.6 s MP4 and extracted 1920×1080 poster under _static/videos and _static/images, respectively. No autoplay; controls, playsinline, metadata preload, descriptive label and static fallback. Keep previous Matplotlib artwork as authoring history, not a second displayed figure. Reusable draw_vector standard: preview stroke 3, head length 21, half-angle 25 degrees, tail radius 5, rounded caps/joins, calibrated scene dimensions, exact endpoints, direction-aware labels, zero-vector point. Author-rendered source matches repository scene byte-for-byte. Existing 23 computational cells and outputs unchanged; one hidden glue cell added. Source classifier: 13 examples, 5119 example words unchanged, no diagnostics; conceptual preflight 4819→4749 because shared caption is now a directive option (parsed caption remains authoritative; hosted confirmation required). Local tests 44 total, 39 passed, five missing-dependency skips; three JS suites passed including 6653 science assertions; source 14 chapters, 21 inherited candidates, zero new. No local Sphinx/MyST build; native figure number, glue resolution, static asset publication, caption classification, responsive playback and reading estimates require hosted verification. Next .07.06 cumulative candidate, .07.07 hosted acceptance. No deployment or consolidation.

## v1.1.08 acceptance status

The combined v1.1.07–08 figure cycle is accepted; see CHAPTER02_FIGURE_ACCEPTANCE.md and VERIFICATION.md for provenance and limitations. Existing permanent rules remain in force. Earlier pending acceptance statements for these two cycles are historical. Next figure work: v1.1.09, baseline Figures 2.10–2.14.

### Linked attribution and rendering-specific figure standards (v1.1.09.08.01)
Every externally adapted figure caption links directly to the relevant source section, distinguishing original artwork, adapted concepts, reused artwork and generated backgrounds. Original author artwork needs no invented external credit. Matplotlib static figures and GIFs retain white backgrounds, existing scientific colors and open 2D arrowheads; true 3D arrows use filled cones. GIF components grow continuously from their tails to exact endpoints. Dark charcoal and the Modern Physics muted palette apply exclusively to Manim animations and their associated video posters, not Matplotlib artwork. Manim shafts and filled heads must grow smoothly, with the head unveiled as the drawing reaches the tip. Frame the instructional geometry efficiently, keep labels close and legible, and reserve clearance above playback controls. Reference: https://saturnaxis.github.io/ModernPhysics/Chapter_2/special-theory-of-relativity.html.


### 1.1.09.08.05 — Manim authoring handoff

v1.1.09.08.04–05: reusable Manim-only charcoal palette and progressive shaft/conical-head geometry; revised CartesianComponents Colab authoring scene with tighter axes, larger labels and equation at screen y=-2.65. Palette approximates author-supplied Modern Physics Galilean screenshot. Existing white Matplotlib assets and all book media/notebook cells unchanged. Previous rendered scene source archived separately for provenance. New scene and helper are authoring candidates, not rendered or accepted; preview must verify clipping, label collisions, equation/control clearance, head visibility and timing. Next .08.06 author render review and integration; .08.07 Figure 2.4 migration; native 3D alias gate remains open. No deployment or handoff.


### 1.1.09.08.05.01 — Source-derived Manim style

Author-supplied STR_manim.ipynb preserved verbatim under Design/References/Manim. ReferenceFrames establishes #101820, GREY_B, BLUE_B, ORANGE, YELLOW; LightConeDisplacement supplies GREEN_C and Arrow3D proportions thickness .025, height .18, radius .064. Use native constants lazily and scale these proportions by 1.25 (basis), 1.75 (components), 2 (resultant) for readability. Retain smooth shaft/cone growth rather than donor FadeIn. Fixed-frame pre-typeset equation reveals color-matched terms as components complete, then magnitude after resultant; 44 pt, y=-2.65. White Matplotlib figures/GIFs and all published media and instructional cells unchanged. This supersedes approximate palette guidance for vector Manim scenes only; donor also contains other scene-specific backgrounds. Author preview must verify framing, cone visibility, equation clearance and labels; no local Manim render. Next .08.06 author-render review. Native figure alias gate remains open.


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


## Explicit milestone publication authorization

Public VERSION identifies the accepted chapter baseline, not authorization to publish a new release. Ordinary main pushes and default manual dispatches never publish milestones. After author acceptance and consolidation, explicitly dispatch the main Pages workflow with publication enabled, exact accepted version and full commit SHA. Successful build and deployment remain prerequisites; verify exact source and immutable remote tag identity. Never force or move tags; reruns leave existing releases unchanged. See MILESTONE_RECOVERY.md for current procedure.

## Narrative Mathematical Reasoning

The Math section is a written explanation of how to solve the physical problem, not a collection of annotated calculations. Develop connected paragraphs that explain the physical motivation for equation selection, the significance of intermediate results, and how earlier results inform later parts. Use complete sentences and integrate display equations into the argument; avoid a recurring pattern of short introductory clauses ending in colons followed by equations. Routine algebra may remain in a continuous aligned block, with symbolic relationships preceding numerical evaluation. Interpret intermediate results when they advance the solution; reserve synthesis for the Conclusion. Match explanatory depth to the problem, without mandatory sentence counts, compulsory commentary after each equation, or redundant prose. Preserve mathematical rigor, original problem data and meaningful steps. Ordinary transitions are acceptable when natural. Review each example individually for narrative continuity. Private instructional references remain outside the repository; CalculusGuide integration remains deferred.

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

## External realistic Manim assets (v1.2.07.01)
Use separately supplied transparent PNG illustrations for realistic physical objects, animals and apparatus when native geometry cannot represent them adequately. Reuse existing candidate/accepted assets without modifying them. Keep graphs, trajectories, vectors, labels, axes and simple geometry native to Manim or Python. Do not embed Base64 artwork in authoring notebooks. Provide an external asset bundle and explicit missing/invalid-file validation before rendering; no silent schematic fallback. Document provenance, illustrative scale and pose limitations. Realistic artwork refinement precedes animation development; author rendering and acceptance precede integration.


### v1.2.07.02 - Standalone Manim helper cell
The Colab notebook writes smooth_arrows.py in a dedicated %%writefile cell after asset validation and before scene preparation. Helper and scene source are unchanged. Continue using the v1.2.07.01 asset ZIP. Notebook schema and Python syntax validated; rendering and hosted acceptance remain pending.

## Code as Instruction — screen-conscious programming (v1.2.07.03)
Student-facing verification teaches transferable programming skills as well as physics. Keep logically complete blocks visible on one screen whenever practical: code that cannot be seen together is harder to read, parse and debug. This is a design objective, not a fixed line limit. Use straightforward for loops for common operations, avoid redundant commands and unnecessary abstractions, and use at most one blank line between logical sections. Keep meaningful comments, explicit physical calculations, established plotting constants and single-line calls. Review AI-generated code by a human before use or deployment for scientific correctness, readability, efficiency and maintainability; successful execution alone is insufficient. Introduce techniques selectively through contextual Tip admonitions. Preserve accepted graphical appearance and numerical results; compare executed outputs before publication.

### Manim rendering efficiency and direct author workflow (v1.2.07.04)
Construct persistent objects and update position or geometry rather than rebuilding them every frame. Retain always_redraw when changing dashed lengths require regenerated dash patterns. Preserve shared arrow geometry and zero-velocity behavior. Default final video to 1080p30 Cairo with normal caching; use independent direct Manim commands for native last-frame PNG and MP4, dedicated %%writefile cells and grouped export. Do not invoke FFmpeg explicitly for posters (Manim may use encoding dependencies internally). Review actual rendered appearance and benchmark in the author runtime before acceptance.

### Manim dynamic clearance and output portability
Check moving artwork, arrows and labels across their entire trajectories, including endpoints and reversals. Align stacked graph plotting bounds; keep labels clear of curves and adjacent panels. Use author-tested dependency pins, explicit output names and recursive discovery independent of internal Manim paths; reject missing, empty and duplicate deliverables before packaging. Validate actual renders before integration.

### Accepted Manim media and presentation (v1.2.07.06)
Author-approved rendered animations are immutable assets: retain exact video/poster bytes, authoring notebook, executable scene source, shared helper and artwork. Register the integrated presentation cells with the accepted-figure registry. Use native controls, inline playback, metadata preload, responsive width, direct video link and Watch attribution. Pair with a static-first native numbered figure when the subject matches; keep answer-revealing animations after worked verification. Any later change to protected presentation cells requires explicit authorization; hosted integration acceptance remains separate from author acceptance of the media.

## Display-First Interactive Layout (v1.2.08.01)
At sufficient width use 75% display, 20% right controls and 5% separation, with vertically aligned columns. Place one to three numerical results at the bottom of the control column; four or more occupy a full-width row below both columns. Reset belongs above controls or alongside toggles. Prefer text-only native toggle buttons: blue active text, readable gray inactive text, unchanged white/light or matching dark panel background, no border or switch graphic. Use pressed-state semantics, visible focus and adequate touch targets. Prefer exclusive text selections to dropdowns for small option sets. Stack on narrow screens rather than squeeze controls. Apply to new activities; audit existing accepted presentations separately without unauthorized changes.


## v1.2.10.01 — Hosted asset and sizing correction (public VERSION 1.2.00)
Author approved revised Display-First standard: top-aligned 75:20 desktop target, compact labels, controls and readouts, four or more results full-width, responsive stacking when readability requires, no internal iframe scrolling. Preserve touch targets and text-only toggles. Layout implementation deferred to .02 signed motion/free fall, .03 signed area, .04 shared slope, .05 combined audit/reacceptance. Hosted screenshots show missing cart/building and scrollbars in all five presentations. Raw SVG image URLs pointed outside _static to chapter artwork not guaranteed to be published at original paths by Sphinx. Copy exact accepted PNG bytes into _static/interactives/artwork and reference locally; originals unchanged. Child bridge previously measured root bottom without trailing margins; Chapter 3 activity reports include root/body bottom margins and report again on load/font readiness. Actual hosted causes and scrollbar elimination require rendered confirmation. Parent origin/source validation unchanged. Add build-output dependency gate before deployment. Self-contained previews must verify embedded bytes, repository-relative tests must resolve assets, published checks must inspect actual build tree and browser image loads, iframe heights, theme, tabs and resizing. Two HTML hash exceptions authorized, registry unchanged until author reacceptance; strict gate intentionally fails candidate. No notebook, scientific JS, artwork geometry or presentation edits. No deployment or handoff.


## v1.2.10.06 — Sidebar-aware responsive candidate
Four shared HTML implementations (five presentations) retain side-by-side layout at iframe widths >=480px, with a 156px minimum control column and 20% target, remaining width for display and up to 5% gap. Below 480px stacking permitted. Actual repository custom.css sets Explore iframe width calc(100% - 12px), border-box, and 1px border; nested tabs consume additional width. Pinned Sphinx Book Theme 1.1.4 CSS is unavailable locally; no exact upstream sidebar dimensions or rendered content maximum can be certified. Preview harness uses actual custom.css plus explicitly estimated shell dimensions, selectable browser widths 1024/1280/1440/1920 and 320/375/480, independent sidebar states and nested tabs. Require actual hosted measurements of iframe width, layout, overflow, height, theme and accessibility with both sidebars open and collapsed before final acceptance. Minimize vertical space as functional requirement; full-width standalone preview insufficient. CSS-only authorized exceptions for four HTML files; accepted registry unchanged, deployment intentionally blocked until reacceptance. No scientific JS, SVG markup, artwork or notebook changes.


## Hosted Verification Before Final Acceptance
Separate deployment authorization from final visual acceptance. Explicitly authorized candidates may deploy after exact candidate-hash validation, with accepted restoration hashes retained unchanged. Pin the permitted paths, scope and authorization record; reject unlisted drift and changes to candidate hashes without renewed authorization. Preserve all other source, scientific, asset and cell checks. Hosted review must use the actual built book with both sidebars, nested tabs and Explore padding; standalone previews are insufficient. Pending candidates prohibit milestone consolidation and publication. Promote accepted hashes only after explicit author approval, close the exception and restore final-only validation. Historical descriptions of blocked candidates are superseded by this protocol.

## Responsive Code Presentation and graph layout
Wrap Python visually at the available cell width by default. Provide a keyboard-accessible Wrap toggle beside Copy with a shared, locally remembered preference. Preserve indentation, original line breaks, notebook source and clipboard text. Never impose an 80-column rewrite. Use hanging continuation indents where supported.

Place the legend above its graph. Reserve the control panel for controls. In bottom result cards, put the label above the value and keep each number with its unit. Reflow cards before splitting a measurement. Check with both sidebars, inside tabs, and on mobile. Hidden equations must contribute no spacing to closed notes. Verify ink clearance after expansion.

Prefer visual breaks between complete arguments with indented continuations. Recalculate on resize and preserve source text. Use a solid blue active wrap control with a white glyph.

## v1.2.10.07 — Final Chapter 3 author acceptance
Author confirmed all eight final acceptance criteria for v1.2.10.06.04 on 2026-12-28. Promoted exactly four authorized HTML hashes, retained historical restoration hashes, closed responsive exceptions and retired the active authorization fingerprint. Protected accepted code-wrap.js, custom.css and all Chapter 3 notebook cells; no instructional or presentation implementation changed. Future shared CSS changes require explicit scope and acceptance. Final-only validation required. Chapter 1–2 typography inventory: Design/CHAPTER01_02_TYPOGRAPHY_PLAN.md; planning only, no earlier figures changed. Public VERSION remains 1.2.00. No deployment, consolidation or handoff.

## Pedagogical sequencing and author-approved simplifications

Preserve deliberate introductory wording and state-vector framing. Do not introduce qualifications or terminology from later chapters merely to generalize a statement; in Chapter 4 retain the original independence of perpendicular motions and defer coupled-equation terminology to Chapter 5 or later. Flag concerns for author review rather than overriding accepted pedagogical wording. Author direction v1.3.02.02.01.


## Milestone publication closure gate

Milestone closure requires explicit author acceptance, exact consolidated commit SHA, successful build and Pages deployment, immutable remote tag pointing to that SHA, and a published non-draft/non-prerelease GitHub Release with nonempty notes and both uploaded nonempty source and cumulative changed-files ZIP assets. Record workflow run URL, SHA, tag, release URL and asset evidence in VERIFICATION.md before closing the milestone or starting the next chapter. Ordinary pushes and default dispatches remain nonpublishing; skipped publication is not closure. For new milestones the publisher derives the delta from the previous milestone tag (which must exist, have the expected VERSION and be an ancestor); deletions are listed in MILESTONE-DELETIONS.txt when present. Existing incomplete releases fail verification without mutation; repair manually with explicit authorization and reverify. The API gate checks metadata and asset presence, not downloaded asset hashes; retain local archive verification and author review of notes and assets. Do not retrospectively modify accepted releases. Author reports v1.3.00 manually published before Chapter 4 commits; remote evidence not independently inspected.


## Analytical and computational precision

Analytical final answers follow significant-figure rules; Python verification may display additional digits. Preserve full intermediate precision and compare underlying values, not identical display rounding. In the car example, 110 km/h and 106 km/h agree under this rule (author clarification).

## Distinct instructional roles and refinement over replacement (v1.3.05.05.01)

Physical schematics establish the situation and model; computational plots communicate calculated results; interactive visualizations enable exploration beyond static figures. Avoid redundant representations unless each offers a distinct instructional benefit. Preserve existing effective visualization designs and make only justified accuracy, readability and presentation refinements. Keep verification code approachable. Accepted assets remain protected.


## Colormap contrast (v1.3.05.05.02)

Choose colormap endpoints and intermediate colors with sufficient contrast against the plotting background, especially for small scatter markers. Avoid pale endpoints that obscure data. Preserve the physical normalization when changing the color range; use a colorbar when hue encodes a numerical variable. Review actual rendered markers before author acceptance.


## Colorbar alignment (v1.3.05.05.03)

Colorbars should align with their associated plotting axes and should not dictate figure proportions. Preserve physically meaningful spatial scaling and verify alignment after rendering.


## v1.3.05.05.04 — Skier figure layout correction

Choose figure dimensions to fit physical geometry rather than artificially expanding coordinate limits. Compact horizontal colorbars may sit above the graph when appropriate; align with the axes, preserve normalization, and match graph typography and major/minor outward tick styling. The standard 10 × 5 canvas remains the default, with justified compact exceptions. Verify rendered spacing and clipping.


## v1.3.05.06 — Integrated vector-figure audit

Accepted Markdown figure directives are protected by stable label and exact block hash, including artwork reference, options, alt text, caption and credit, without freezing surrounding exposition. Existing executable-cell and file protections remain. The validator rejects missing, duplicate, renamed, unclosed or altered protected figure-md blocks. Author acceptance does not substitute for hosted verification.


## v1.3.06.01.01 — Computational visualization hosted layout correction

Responsive computational outputs: size interactive plots to their content container, not viewport; observe container changes including sidebar toggles, preserve controls and colorbar clearance. Purpose-driven aspect ratios: use equal scaling when geometry is instructional; computational coordinate graphs may use independent scales for readability, retaining data-driven limits and labeled axes.


## v1.3.06.01.02 — Figure 4.4 static and animation integration

Retain effective existing animations in static-first figure tab-sets. Replace with Manim only when justified by instructional benefit; preserve numbering, attribution and accepted assets.


### Reproducible animations (v1.3.06.02.01)

Prefer Matplotlib for straightforward animated graphs and motion diagrams; use Manim when scene composition or mathematical storytelling adds instructional value. Retain editable source, explicit export settings and compact margins. Preserve accepted static assets and synchronize physical parameters.


### Preserve instructional elements in regenerated animations

Retain effective original vector semantics, colors, explanatory wording and visual conventions when regenerating an animation. Verify constant vector magnitude and direction across frames where the physical model requires it.

## Student-facing Matplotlib construction (v1.3.06.03.02)
Use `from matplotlib import rcParams` and `rcParams.update({'font.size': 20})` near the beginning of new plotting scripts. Create objects explicitly with `fig = plt.figure(figsize=(10,5),dpi=120)` and `ax = fig.add_subplot(111)` (or the appropriate subplot index/projection). Do not use `plt.subplots()`, `rc_context()` or `with` statements in student-facing plotting scripts. Prefer flat commands; indent only where programming constructs require it, such as loops and function definitions. Avoid unnecessary line breaks and semicolon chains. If global settings would affect later cells, restore the previous font size explicitly or use local `fontsize = 20`, `fontsize_large = 1.2*fontsize`, `fontsize_xlarge = 1.44*fontsize` and explicit artist sizes. Preserve accepted appearance; existing plots inheriting notebook typography must not be resized merely to enforce this rule.

## Purpose-driven realistic artwork selection (v1.3.06.05.01)

Prefer realistic layered artwork when recognizing the physical environment, object, apparatus or observer helps students construct a mathematical model. Generate unannotated backgrounds and isolated foreground objects separately. Construct all scientific geometry, vectors, axes, labels and quantitative annotations programmatically. Keep clean mathematical schematics and computational verification plots when realism would distract from the instructional objective. Calibrate asset anchors and spatial scaling explicitly; the illustration is not measured data. Use adequate contrast without unnecessary text outlines. Preserve already accepted artwork, including explicitly approved composite-art exceptions. Complete justified realistic artwork before animation development so the assets can be reused.

**Permanent hybrid figure style (author-directed, v1.4.07 onward).** Apply a consistent visual language across future chapter revisions: realistic foreground objects and apparatus, realistic contextual backgrounds only where physically or pedagogically useful, and independently generated Matplotlib-style scientific overlays. Use reproducible Matplotlib rendering for static overlays wherever practicable and matching native programmatic overlays for animations and interactives. Keep arrows, vector origins and directions, relative magnitudes where quantitative, mathematical labels, axes, angle markers and other annotations scientifically controlled rather than baked into generated artwork. Use consistent typography, semantic vector colors, line weights and arrowheads; prioritize contrast, label clearance and legibility at actual responsive display sizes. Use uncluttered neutral backgrounds for standalone free-body diagrams and plots. Preserve separate unannotated art, provenance, calibrated anchors and executable overlay source; use approximate previews for author approval before bundled implementation. This principle guides new or explicitly authorized revised figures; it does not authorize retrospective changes to accepted assets, worked examples or scientific content.


## v1.3.06.06.01 — Range-angle graph domain restoration

Preserve mathematical context when restricting physical domains: show complete mathematical behavior when it supports instruction, and distinguish the physically relevant interval with subtle shading rather than truncating essential comparisons.


### v1.3.06.06.02

Use native tab-sets for related comparison plots when stacked panels compromise readability; retain common scales and one shared caption.


### v1.3.10.12.01 — Hosted presentation refinement
Chapter 4 hosted presentation: neutral white / #161d25 scientific canvas independent of Explore tint; matching I01 inset; hide duplicate instructions only when embedded; adaptive 24% / 22% sidebar with existing minimum widths and mobile breakpoints. Scoped height bridge observes hidden-state changes, fonts, load and resize; retains same-origin validation. Scientific JS, notebook, earlier chapters and shared bridge unchanged. Renewed author acceptance required. Actual Chromium set_content previews at 705px in both themes; file navigation blocked by administrator, so true iframe synchronization and hosted responsive checks remain pending. Strict source 14 chapters, 18 inherited, zero new; registry passed; 30 Python tests, 27 subtests, 17 JS suites passed.


## v1.4.02 — Cognitive efficiency and computational dynamics (author approved)

- Externalized reasoning: use simple drawings, diagrams and written equations as external memory to reduce demands on working memory.
- Symbolic-first mathematics: isolate unknowns symbolically before substituting numerical values; apply to all worked examples where applicable.
- Cognitive efficiency: avoid unnecessary arithmetic, repeated substitutions and intermediate rounding; use symbolic encoding as an analogy to dictionary-based compression, not a claim about machine-learning embeddings.
- Progressive abstraction: move from physical sketch to isolated diagram, mathematical model and computational representation.
- System-based reasoning: identify interactions, isolate each system, choose axes, sum external forces by component, solve symbolically and verify; repeat for additional systems.
- Computational reproducibility: teach a stable reusable draw_fbd interface for student notebooks; hand sketches support thinking and computational diagrams communicate and verify models.

Prioritize direct reuse of scientifically appropriate author-created CollegePhysics artwork and animation with local assets and provenance; preserve accepted assets and interfaces. New media only where justified.


## Development-only review markers — approved principle, implementation pending

Author approved a bounded exception to the preview infrastructure freeze: granular temporary review markers for changed instructional regions, removed after explicit acceptance. Keep notebook/source content clean. Use explicit Design/ACTIVE_REVIEW.json inventory (proposed), stable page/section anchors and bounded region identifiers; apply only to generated development HTML in existing preview_site.py identify after normal checks. Use standard-library HTML parsing with source-position edits, no full HTML reserialization, no automatic Git diff, no new dependency/workflow. Require unique exact targets, reject missing/ambiguous/unsafe paths and overlapping regions, preserve dropdowns/anchors/numbering, use theme-aware amber outline and small text label, no forced dropdown opening or layout shifts. Scope styling to marked preview pages. Empty inventory produces no review markup; accepted entries removed by normal development commit and fresh preview publication, not [skip ci]. Existing production build never calls identify; add fail-closed empty inventory and marker absence checks to existing comprehensive promotion and production validation paths, preserve all existing gates and 25 browser invocations. Test targeting, malformed inventory, removal, idempotence, light/dark and narrow layouts, production isolation and unchanged 27 production fingerprints. No implementation authorized yet; author approval required for exact design.

Chapter 5 sequence: v1.4.04.02.01 concise substantive mathematical narrative correction (first three examples only); .02.02 review-marker implementation and initial inventory; .02.03 hosted and author acceptance; .02.04 remove accepted markers and verify clean published preview; then v1.4.04.03. Retain public VERSION 1.4.00. No promotion or official release.


## v1.4.04.02.01 — Mathematical narrative refinement

Author approved all seven review-marker design criteria. Refined only Math stages in original Markdown cells 6, 10, 12: substantive concise physical reasoning, equations integrated grammatically, symbolic-first, native align environments. All code and outputs unchanged. Permanent clarification: avoid clauses that merely announce mathematical operations; equations form part of the physical argument. Pending review inventory (not yet executable): Chapter05/newtons-laws.html, three existing example section anchors, Math stage for each, plus native verification cells for all three from v1.4.04.02; lawnmower Verification prose and Comparing Forces Verification prose also changed in .02. Marker engine deferred to .02.02. No infrastructure changes. Hosted and author acceptance pending. VERSION 1.4.00.

## Worked-example graphical preservation during helper migration (author-directed)

Migrating duplicate `draw_fbd` definitions to the canonical helper is a minimal implementation change, not permission to redesign the example. Preserve the original pedagogical role, graphical style, geometry, panel count, figure dimensions, labels, annotations, axis visibility and readable schematic arrows. Preserve illustrative lengths for preexisting not-to-scale diagrams when they make physical reasoning visible; explicitly distinguish schematic lengths from numerical force values. Do not convert such diagrams to quantitative scale, collapse separately identified vectors into resultants, introduce new plots, or alter accepted figures without figure-specific author authorization. True quantitative diagrams must retain physical vector proportions and correct units. Use the helper's existing keyword options, not local redefinitions or changes to shared infrastructure; retain the original computational method with only necessary accuracy, execution and formatting corrections. Verify rendering and obtain author acceptance before continuing.


## Numerical notation and compact mathematical derivations

Use regular decimal notation for zero and final magnitudes from 0.001 through 10,000 inclusive; use scientific notation otherwise. Apply to signed quantities by absolute magnitude and to Python verification outputs. Preserve significant figures and intermediate precision; clarify ambiguous trailing zeros in prose. Group routine symbolic rearrangement, substitution and evaluation on the same aligned line when readable; reserve line breaks for meaningful steps or responsive width constraints. Preserve accepted graphics and computational methods.


### Explicit force summation and procedural completeness (permanent)

Worked examples applying Newton's laws must emulate the chapter's A problem-solving loop: identify interactions, isolate each system, retain external forces, choose axes, sum forces in x and y for each system, solve symbolically, then substitute values and interpret the result. In planar problems explicitly write both component equations, including zero acceleration and directions with no forces. Use one line per component whenever practical, combining the summation symbol, signed contributing force terms, mass–acceleration term and zero condition where applicable (e.g. $\sum F_y=N-w=ma_y=0$). Separate establishing the physical equations from solving the unknown. Repeat for additional systems. For genuinely three-dimensional problems include the relevant third component. For supplied resultant vectors, identify the resultant components rather than inventing individual forces. Do not sacrifice procedural completeness or substantive physical reasoning for brevity; group routine algebra only. Explain the physical implications of the equations and system boundaries. Author acceptance must check this constraint, not merely numerical correctness. Previously accepted graphical assets and worked examples remain protected; audit and obtain author approval for any retroactive changes.


### Student-facing verification and independent checking (permanent)

Verification is a deliberate second calculation to interrupt acceptance of first-pass calculator, transcription, sign and rounding errors. Use two or three natural textbook sentences, never four or more. Open by explaining the computational approach, integrating the result and comparison with the analytical answer where natural; synthesize what the agreement or disagreement tells us about confidence or limitations. Vary openings and sentence structure across examples. Where pedagogically useful, explain a newly introduced Python or NumPy function, identify a specific analytical pitfall, or connect the result to physical reasoning. These are opportunities for meaningful discussion, not a mandatory sentence-by-sentence checklist; confidence may be conveyed through a specific check rather than a repeated explicit confidence phrase. Use natural student-facing exposition, not instructions to enter values or troubleshoot hypothetical mistakes, developer-facing summaries, repetitive boilerplate or line-by-line narration. Recompute from original problem data without copying analytical intermediate results. Connect results to physical direction, magnitude, balance or system boundaries when useful. Agreement from a separate evaluation of the same equations increases confidence in arithmetic, not independently in the validity of the physical model; inverse checks using the same computed quantity establish internal consistency only. For qualitative problems with no numerical inputs, clearly identify representative magnitudes and explain that the computation illustrates the condition rather than independently measuring or proving it. Numerical disagreement reduces confidence and warrants investigation. Never claim that a schematic diagram quantitatively verifies force magnitudes. Audit actual verification code against these requirements; obtain author approval before changing protected code or graphics.


### Independent worked-example verification dropdowns (permanent)

Keep problem statements and essential problem figures visible. Analytical Model, Math and Conclusion and computational Verification use independent initially collapsed native dropdowns. The computational dropdown contains the unchanged Verification narrative, executable Python presentation and all numerical and graphical outputs; no answer-revealing output outside it or flash during loading. Preserve executable notebook order, Colab compatibility, accepted graphics, numbering, responsive wrapping and accessibility. Do not substitute cell-tag hiding. Explicit source boundaries and fail-closed grouping are required. Migrate only author-approved examples; audit earlier chapters in Unit 1.

Direct Google Colab execution acceptance is mandatory before the Chapter 5 milestone: open the actual notebook in Colab, run all cells in a fresh runtime, modify force vectors and regenerate a free-body diagram, and confirm correct numerical and graphical outputs. Rendered HTML checks do not substitute for this execution check.


## Development preview performance and conservative validation (permanent)

Use a single development validation workflow; do not require a separate browser preflight run for ordinary subreleases. Identify changes before pushing and independently reconcile the actual Git diff, declared inventory, push base and retained preview parent on the runner. Only recognized documentation changes may omit browser installation and checks directly. Known chapter-local changes may receive affected-page checks; known Chapter 5 verification IDs may receive targeted checks only with the implemented AST and retained output/image comparisons. The bounded whitespace exemption additionally requires equivalent tokens, unchanged line count and indentation, and changed lines within 80 characters. Unknown paths, shared dependencies, changed scientific structure, missing evidence or provenance mismatch require conservative full fallback. Preserve all source, scientific, rendered and publication gates and all 25 comprehensive milestone browser invocations. Reduced preview coverage never substitutes for comprehensive milestone validation.

Use v3 native notebook execution cache restoration only within the audited shared namespace. Bind tracked shared inputs, configuration, workflows, assets, tools, Python and installed packages, and auxiliary notebook content; preserve exact ordered code payload fingerprints and unknown metadata. The reviewed dependency-shape comparison permits numeric constants and formatting/comments without treating them as identical execution payloads. Unreviewed shapes or invalid manifests disable restoration; evict changed, unmatched and file-producing records and require native Jupyter Cache matching. Chapter 5 regenerates inclined_FBD.png; Chapter 10 regenerates the static omega_3d.html and notebook-relative Plotly iframe HTML, which must be staged and checked before publication. Chapter 13's Earth image is a shared tracked dependency. Auxiliary notebooks are not selectively restored. Reaudit new dependencies before enabling reuse; never infer safety merely from an outer cache hit. The 41-notebook audit and isolated numerical trial are recorded in the Chapter 5 development map. Preserve accepted outputs, exact preview provenance, production fingerprint gates and mandatory direct Colab acceptance. Measure validation through publisher retention, distinguish cold/warm and coverage scopes, and avoid further infrastructure expansion without explicit author approval.


### Preserve instructional progression and purposeful reinforcement

Preserve the progression from physical intuition to formal mathematical reasoning. Retain approachable explanations unless a substantive edit has a demonstrable scientific, computational or pedagogical benefit. Purposeful reinforcement supports new applications, representations or levels of understanding; consolidate unnecessary repetition of an established procedure. Establish canonical procedures before applying them to increasingly sophisticated systems. Redundancy consolidation remains a separate development phase.


## Preview-first development and batched implementation (permanent)

Separate instructional refinement from repository implementation. Present approximate in-chat previews of proposed prose, mathematics, code, figures and interactive layouts as appropriate. Maintain a pending change inventory with stable identifiers; incorporate author corrections without individual commits, version increments or hosted builds. After author approval, bundle approved changes into one development cycle immediately before hosted acceptance. Approximate previews never substitute for executable, scientific, graphical, responsive or publication validation. Preserve existing acceptance gates, protected assets and production isolation. Record approved changes and evidence during bundled implementation. Additional cycles are warranted only for unresolved implementation defects requiring correction. General assignment instructions appear only in Chapter 1; do not repeat them in later chapters.
