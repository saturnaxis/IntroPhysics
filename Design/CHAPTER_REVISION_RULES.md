# JupyterBook Chapter Revision Rules

## Chapter 4 current development status

The author-approved [Chapter 4 development map](CHAPTER04_DEVELOPMENT_MAP.md) governs v1.3.02.01 onward. Earlier proposed roadmap wording is historical; approval of scope does not constitute acceptance of future rendered assets. Public VERSION remains 1.3.00.

## Current milestone — v1.3.00

See [milestone acceptance](CHAPTER03_MILESTONE_v1.3.00.md) and [Chapter 4 handoff](CHAPTER04_HANDOFF.md). Earlier release-specific status and next-step statements are historical. Preserve accepted source and output hashes; narrowly authorized candidates may deploy for hosted review, but final acceptance is required for milestone publication. Figure typography targets are conditional on clearance and geometry preservation. Responsive code presentation uses width-dependent argument-boundary wrapping, not source reformatting. Preserve original copied code and the persistent Wrap icon preference. No blanket font changes or retrospective science edits.


## Refreshed v1.1.06 — accepted reading metadata (2026-12-23)

Author explicitly accepted all eleven rendered criteria: Chapter 2 conceptual reading 35 min; example study 45 min and 13 examples; native line absent; placement below title; desktop two columns; mobile stacking without overflow; light/dark readability; Chapter 2 revision date; unknown dates omitted; Preamble/movie reviews unaffected; existing examples, figures and computational outputs preserved.

Final semantic acceptance .25.08 and hosted publication acceptance .26.01 precede author visual acceptance .27 and main verification .27.01. Main run 138999918351, checkout and Pages build commit 8816ff6270f2122f60fa21e3f4fa8bb4d6cd07f7, reported successful deployment at 2026-12-23 21:31:47 UTC. Main rendered gate: 14 complete parsed comparisons and exact published fragments; excluded pages unchanged in scope. Minor release: no tag or GitHub Release. Predeployment validation reported 38/38 Python tests, 180 examples and 28 estimates; main gate independently passed. Tree equivalence between validation and main commits is not established by logs alone.

Current policy: parsed document structure authoritative, source classifier preflight; explicit instructional categories precede media; mixed containers retain instructional prose. Rates 150/120 words per minute, ceiling to five minutes. Explicit revision registry only; unknown dates omitted. Exactly one responsive HTML component per active chapter, native source metadata retained, excluded pages untouched. Preserve publication gates and dependency pins. Historical audit-only and pending-acceptance entries below/above describe prior stages, not current policy.

Consolidation authorized by author. Next: v1.1.07 textbook figures, begin read-only inventory against FigurePlans/02-vectors.md and current notebook, then bounded figure batches with provenance, native numbering, caption-first static figures and responsive optional interactives. Preserve accepted worked examples and all other chapters. Remaining sequence v1.1.08–10 figures, .11–12 interactives, .13–14 integration, .15 final acceptance, v1.2.00 milestone. Two inherited Sphinx warnings, 21 source candidates and one Chapter 10 rendered link candidate remain maintenance backlog. No push or deployment performed by this consolidation.


Use these rules when revising a full chapter of the IntroPhysics JupyterBook.

These rules are organized into phases. Complete each phase in order. Do not combine phases unless explicitly instructed. The purpose is to avoid unnecessary rewriting, preserve the author's existing voice, and make improvements in a controlled way.

---

## Phase 0: Establish the Current Baseline

Before editing, treat the user-provided chapter file as the current baseline.

Requirements:

- Preserve the current chapter structure unless the user explicitly requests reorganization.
- Preserve existing section order, headings, figures, examples, exercises, and references unless they are broken or noncompliant.
- Do not revert wording, labels, figure choices, captions, or formatting back to earlier assistant-generated versions.
- For a standalone revision, append a local version number or descriptive suffix to the output filename. For an IntroPhysics repository release, retain canonical source paths and identify the version in the changed-files ZIP and VERSION instead.
- Do not provide a ZIP package unless explicitly requested.

---

## Phase 0.5: Chapter Roadmap Pass

Each chapter should begin with a short `Chapter roadmap` admonition immediately after the chapter title and before the first major section.

Required style:

````markdown
```{admonition} Chapter roadmap
:class: tip

[Opening paragraph that introduces the chapter's main conceptual purpose in 2–3 sentences.]

As you read, focus on three questions:

1. [Question about the first major conceptual task.]

2. [Question about the second major conceptual task.]

3. [Question about the third major conceptual task.]

[Closing sentence that previews how the chapter's ideas will be used.]
```
````

Roadmap rules:

- Use the admonition title exactly as `Chapter roadmap`.
- Use `:class: tip`.
- Keep the roadmap short and student-facing.
- Use one opening paragraph, a three-question numbered list, and one closing sentence.
- The three questions should highlight the main reasoning habits students need in the chapter, not summarize every section.
- Do not include equations unless absolutely necessary.
- Do not include references, videos, figures, or links inside the roadmap.
- Place the roadmap before the first numbered section.
- Do not use the roadmap to introduce new technical definitions that are not explained later in the chapter.
- Keep the tone consistent with previous IntroPhysics roadmap blocks.

---

## Phase 1: Main Text Typo Pass Only

The first revision phase is a limited typo and surface-error pass on the main explanatory text.

Allowed changes:

- Correct spelling errors.
- Correct obvious grammar errors.
- Correct obvious punctuation errors.
- Correct broken inline math formatting.
- Keep displayed equations integrated into the surrounding narrative and use ordinary MyST display-math syntax, without extra blank-line markup or manual spacing adjustments. Follow the mathematical spacing and single scroll/clearance layer standard in DESIGN_PRINCIPLES.md; fix verified layout issues in scoped CSS rather than rewriting instructional mathematics.
- Correct clear typographical mistakes in units, symbols, or references.
- Fix broken MyST syntax only when it prevents rendering.

Not allowed:

- Do not rewrite the main explanatory text for style.
- Do not shorten, expand, or reorganize paragraphs.
- Do not change the pedagogical framing.
- Do not alter technical explanations unless there is a clear typo or error.
- Do not add new examples, checkpoints, videos, or links in this phase.

When uncertain whether something is a typo or a rewrite, leave it unchanged and flag it for review.

---

## Phase 2: Worked Example / etamu-exercise Pass

The second phase updates worked problems using the canonical `etamu-exercise` style.

Follow [DESIGN_PRINCIPLES.md](DESIGN_PRINCIPLES.md) for the permanent five-stage methodology. Quantitative worked examples must use the full dropdown format; purely conceptual questions may use Problem and Conclusion only.

`````markdown
````{exercise}
:class: etamu-exercise

**The Problem**

> [Problem statement]

```{dropdown} Show worked solution
:color: secondary
:icon: pencil
:class-container: etamu-dropdown
:class-title: etamu-dropdown-title
:class-body: etamu-dropdown-body

**The Model**

...

---

**The Math**

...

---

**The Conclusion**

...

---

**The Verification**

...

```
````
`````



## Natural Mathematical Exposition (v1.2.03.01)

Standardize the five-stage worked-example organization, not its prose. Introduce each mathematical block with a complete, substantive sentence explaining the physical relationship, goal, or operation. Combine related algebraic steps in `align*` when they represent one physical idea; do not insert repetitive connectors between equations. Derive symbolically before numerical evaluation, name the quantity being evaluated, retain intermediate precision, and round final results appropriately. Preserve meaningful intermediate steps, mathematical depth, and authorial voice. Review examples individually rather than applying global phrase replacements. The [Worked-example style guide](WORKED_EXAMPLE_STYLE_GUIDE.md) governs exposition and supersedes conflicting earlier external template wording rules. The five-stage structure and native verification-cell convention remain mandatory. Symbolic-to-numerical evaluation may share an aligned block; closely related governing equations may be grouped. Inline notation may define physical conditions in Models without calculations.

### Native Verification Cells and Fence Depth

For every worked example that requires computational verification, place the two- or three-sentence Verification narrative inside the worked-solution dropdown. The corresponding Python code belongs in a separate native notebook code cell immediately after the exercise Markdown cell, outside both the exercise and dropdown. Retain visible code and computed output in the published chapter, and execute and check that output during revision.

- If a matching native code cell already exists, reuse it and remove any redundant fenced Python copy. If only a fenced snippet exists, migrate it into a native code cell with its executed output. Preserve the method, comments, numerical results, and plots.
- With a native code cell, the exercise Markdown typically needs a four-backtick outer fence and a three-backtick dropdown fence, as in the canonical template above. If an unrelated nested directive or literal demonstration needs a code fence, increase outer fence depths appropriately. Do not put a redundant Python code fence inside the Verification narrative.
- Students should be able to open the chapter notebook in Jupyter or Colab, execute the native cells, change inputs where meaningful, and compare results with their analytical reasoning. Clearly distinguish the published output from a running notebook. Do not fabricate computations for purely conceptual questions.
- Apply this migration to later chapters during their individual revision passes; leave legacy examples unchanged until their pass.

### Problem Statement Rules

- Copy the problem statement as directly as possible.
- All values, symbols, and vectors must be written in math mode using `$ $`.
- Preserve trailing zeros whenever they convey measurement precision; remove only demonstrably nonessential formatting zeros.
  - Example: write `$100\ {\rm m}$` instead of `$100.0\ {\rm m}$`.
  - Example: write `$25\ {\rm m/s}$` instead of `$25.00\ {\rm m/s}$`.
- Preserve wording and structure.
- Do not otherwise paraphrase.
- Preserve stated measurement precision and enforce appropriate significant figures in the solution.

### Model Rules

The Model is a narrative description of the physical system and assumptions.

Requirements:

- Identify the governing physical framework and explain why it applies to this problem.
- Describe assumptions and idealizations, and explain their consequences for the solution strategy where relevant.
- State the coordinate system and sign conventions.
- Define vector directions explicitly using the chosen coordinate system.
- State which direction each important force, velocity, acceleration, or constraint points.
- Identify relevant forces and constraints when they are part of the physical model.
- Preserve any direct URL references already present in the problem or model unless they are broken.
- Do not perform numerical substitution.
- Do not include algebra.

Useful direction-language pattern:

> We choose $+\hat{i}$ to point [direction] and $+\hat{j}$ to point [direction]. With this coordinate choice, [force/vector] points in the $+\hat{i}$ direction, [force/vector] points in the $-\hat{i}$ direction, and [force/vector] points in the $+\hat{j}$ or $-\hat{j}$ direction.

The Model must not:

- Reference parts **(a)**, **(b)**, etc.
- Include displayed governing equations or algebra. Inline notation defining conditions is permitted.
- Include calculations.

### Math Rules

All derivations must follow a narrative-first structure. The equations are part of the narrative, not isolated blocks preceded by procedural announcements.

- Explain why a governing relationship applies, how it follows from the Model, and why it leads to the next meaningful mathematical step or general solution. For conversions, use fractions equal to one, explain the orientation and cancellation of units in their numerators and denominators, and check whether a conversion to a larger or smaller unit changes the numerical magnitude in the expected direction (consider compound units separately). Connect this bookkeeping to dimensional analysis; for dimensional checks, connect dimensions to the physical quantity. For mechanics, explain coordinate choices, constraints, and force balances as appropriate.
- Integrate every inline or displayed equation grammatically into a sentence. An equation may complete a sentence or continue into a clause (e.g., a comma followed by "where" to define a variable, or "which" to interpret a dimensional result). Use punctuation on the final line of a display equation as required by the sentence. Do not require a sentence to end immediately before each display.
- Do not substitute generic announcements such as "Using the equation," "Solving for the variable," or "Substituting the values gives" for the reasoning that connects the mathematics. Prefer context-specific explanations and transitions.
- Explain each new physical or mathematical idea once. Avoid repeating the Model in the Math, repeating the same relationship before and after an equation, describing arithmetic that is already apparent from the expression, or merely restating the final answer in the Conclusion.
- Group routine algebra in one aligned block when it develops a single idea. Explain the meaningful operation or goal, not each line individually. The narrative should be detailed enough that a student can reconstruct the strategy for a similar problem. Use fewer sentences for straightforward problems and fuller explanations when the reasoning warrants them; do not impose an arbitrary sentence count or make examples terse simply to be concise.

Force setup requirements:

- List all forces in words before equations.
- Justify resolving forces into components.
- Connect the component equations explicitly to Newton's second law.

Formatting rules:

- Inline math: `$...$`
- Single displayed equation: `$$...$$`
- Multi-line derivations: `align*`
- Never use `\[ ... \]`.
- Use `\,` or `\ ` spacing where needed in math mode.
- Use `{\rm ...}` for units.
- Use $\hat{i}$, $\hat{j}$, and $\hat{k}$ for unit vectors.

Equation structure rules:

- One physical idea per equation block.
- Do not stack unrelated equations without explanation.
- Combine multiple lines in a single `align*` block when they are purely algebraic manipulations of the same physical equation.
- Do not combine steps that introduce a new physical assumption, a new force balance, or a new governing principle.

Algebra rules:

- Always state the goal before solving.
- Explain the mathematical purpose of non-obvious operations (e.g., why division or elimination isolates the desired quantity); allow routine algebra to follow within the same equation block.
- Derive the general equation and isolate the unknown before substituting numerical givens. For repeated components or numerical algorithms, establish the general procedure before evaluation.

Numerical rules:

- Use $g = 9.81\ {\rm m/s^2}$.
- Scientific notation is used only if $|x| \ge 10^4$ or $|x| < 0.01$.
- Correct significant figures are required in final results.
- Intermediate steps should retain extra precision.

Multi-part rules:

- Label solution parts explicitly in bold: **(a)**, **(b)**, etc.; keep problem-statement part labels and question text unbolded.
- Explain the physical reasoning and introduce the equations for each part without repeating an already-established derivation.
- Derive the governing equation once.
- Reuse equations across parts rather than re-deriving them.
- Each part must answer the requested quantity, function or graph, with units where applicable.
- For constant velocity, acceleration is zero; constant speed alone does not imply zero acceleration in general.

### Conclusion Rules

Requirements:

- State final numerical result(s).
- Include correct units and significant figures.
- Provide a brief physical interpretation.
- Connect the result back to the model and assumptions; explain why the result makes sense rather than merely declaring that it is reasonable.
- Do not introduce new calculations.

### Verification Rules

The Verification provides computational confirmation using Python; reserve it for the actual computational method and comparison with the analytical solution, not generic encouragement to run code.

Requirements:

- Include a 2–3 sentence explanation of how the code performs the numerical method and how its computed result agrees with (or differs from) the analytical solution inside the dropdown. Execute the separate native code cell during development, compare the result, and retain its visible output. If agreement is not exact, explain why (e.g., numerical resolution or rounding).
- When a new Python function or package is introduced, give a concise one-sentence justification of why it is needed for the calculation, grouping closely related functions when practical. Do not repeatedly explain established functions or include unused imports. Add a sentence when necessary rather than omit essential reasoning.
- Use a single native code cell per verified example (reuse an existing matching cell); do not duplicate it in the Markdown. Use a separate, concise and comfortably readable margin note to encourage opening the page in Colab, predicting an input change, and editing/running a personal copy without changing the published book; do not repeat this instruction in each Verification summary.
- The computational method must mirror the analytical method.
- Do not introduce new physics.
- Do not provide line-by-line code explanation.

Output rules:

- All printed outputs must be complete sentences.
- Apply correct rounding before printing.
- Do not print raw numerical output or raw arrays without explanation.

Python rules:

- Use NumPy when useful; prefer Matplotlib for 2D and Plotly for 3D where spatial inspection benefits instruction. Follow [PYTHON_STYLE_GUIDE.md](PYTHON_STYLE_GUIDE.md) for explicit endpoints, open Matplotlib arrows and filled Plotly arrows, physical scaling, single-line calls and dictionaries, and output checks. Omit unnecessary imports.
- Prefer object-oriented plotting.
- Omit computational plot titles, subtitles, answer annotations and redundant explanatory footers; retain necessary physical labels and use external captions for formal figures.
- Use descriptive variables, logical sections, whitespace and purposeful comments; retain single-line function calls and dictionaries.
- Define important variables with inline comments that identify the physical quantity and units.

Example:

```python
g = 9.81 # acceleration due to gravity (m/s^2)
m = 15.0 # mass of the object (kg)
```

- If a NumPy or package function may vary across versions, use feature detection or a clear fallback when practical.

Example:

```python
if hasattr(np, "trapezoid"):
    h_numeric = np.trapezoid(integrand, v)
else:
    h_numeric = np.trapz(integrand, v)
```

---

## Phase 3: Figure and Caption Pass

The third phase checks figure blocks and restores or adds captions where needed. Follow [FIGURE_GUIDE.md](FIGURE_GUIDE.md) for approved custom replacements, reuse, attribution and animation standards. The OpenStax URL and caption rules below apply to retained OpenStax figures, not original replacements.

Use `figure-md` blocks for figures.

Required style:

````markdown
```{figure-md} tension-problem-fig
<img src="https://openstax.org/apps/image-cdn/v1/f=webp/apps/archive/20251118.192121/resources/e5808e660ad64c3be7985ff3bd220cfe3b484a75" alt="different tension problem" style="max-width:70%; height:auto;">

A traffic light is suspended from two wires. (b) Some of the forces involved. (c) Only forces acting on the system are shown here. The free-body diagram for the traffic light is also shown. (d) The forces projected onto vertical and horizontal axes. The horizontal components of the tensions must cancel, and the sum of the vertical components of the tensions must equal the weight of the traffic light. (e) The free-body diagram shows the vertical and horizontal forces acting on the traffic light. Image Credit: OpenStax: [Solving Problems with Newton's Laws](https://openstax.org/books/university-physics-volume-1/pages/6-1-solving-problems-with-newtons-laws).
```
````

Figure rules:

- Use the original OpenStax image URL when available.
- Preserve the relevant OpenStax figure content in the caption.
- Include a concise instructional sentence when needed to connect the figure to the current example.
- Always include image credit and a direct link to the relevant OpenStax University Physics Volume 1 section.
- Use descriptive `alt` text.
- Use responsive image sizing such as `style="max-width:70%; height:auto;"`, adjusted as needed for the figure.
- Do not rewrite all figure captions for style during this phase unless the user explicitly requests a caption-polish pass.
- If a figure was removed accidentally, restore the `figure-md` block in the appropriate location.

---

## Phase 4: Checkpoint Question Pass

Place formative checkpoints in the main text after the relevant concept. Keep the question visible and provide a collapsed **Check your reasoning** dropdown with a concise conceptual explanation. Use the green tip identity, accessible keyboard controls and light/dark contrast. Target misconceptions and remove redundant or low-value prompts. Do not hide the question or use margin placement. The CSS and directive template are established in v1.0.09; convert Chapter 1 in v1.0.10 and other chapters during their own revisions. Until conversion, preserve existing margin checkpoints.


### Canonical checkpoint template (v1.0.09)

`````markdown
````{admonition} Checkpoint
:class: tip etamu-checkpoint

[Visible conceptual question.]

```{dropdown} Check your reasoning
:class-container: etamu-checkpoint-answer

[Concise answer and explanation of the reasoning.]
```
````
`````

Use native sphinx-design dropdowns without `:open:`. Do not add the legacy `margin` or `checkpoint` classes, or the gold worked-example dropdown class. Keep the question outside the dropdown. No custom JavaScript is required. Use longer outer fences if nested content requires them. Test keyboard Tab, Enter and Space, focus visibility, collapsed initial state, narrow viewport wrapping, and explicit light/dark themes before rendered acceptance. Existing margin checkpoints are unchanged until conversion.

## Phase 5: Video Suggestion Pass

The fifth phase adds videos only where they directly support student learning.

Preferred creators:

- Khan Academy
- The Organic Chemistry Tutor
- CrashCourse
- Dot Physics

Video rules:

- Use videos for step-by-step guidance, misconception correction, or conceptual reinforcement.
- Do not overload the chapter with videos.
- Prefer one video near a major conceptual transition rather than several videos in a row.
- Place videos after the relevant idea has been introduced, not before students have the needed vocabulary.
- Do not insert videos inside worked-example dropdowns.
- Use the Watch style for new or migrated videos; leave legacy embeds until their chapter migration.
- Keep the creator link in the heading, a descriptive player title, a direct video link, and a brief explanation in the author's established voice.
- Prefer captioned videos; verify playback, captions and links before accepting the chapter. Essential explanations belong in the book, not exclusively in a video.

Required style:

`````markdown
````{admonition} Watch: [**Creator Name**](creator-channel-url)
:class: etamu-watch

Write one short sentence explaining what the video reinforces.

```{etamu-video} VIDEO_ID
:title: Descriptive video title
:ratio: 16:9
```

[Watch on YouTube](https://www.youtube.com/watch?v=VIDEO_ID)
````
`````

Placement guidance:

- Put a free-body-diagram video after the problem-solving strategy section.
- Put a friction video after static and kinetic friction have been defined.
- Put a centripetal-force video after centripetal acceleration and the inward-force misconception have been introduced.
- Put a drag or terminal-speed video after the drag-force model has been introduced.
- Avoid placing videos immediately before a worked example unless the video is meant as explicit preparation for that example.

---

## Phase 6: Previous-Chapter Connection Pass

The final phase adds direct links to previous chapter material.

Purpose:

- Help students connect specific current ideas to earlier tools.
- Do not summarize previous chapters.
- Do not add long review paragraphs.
- Use short parenthetical references or short notes only.

Rules:

- Add links only where the current topic directly depends on earlier material.
- Use direct URLs to the live JupyterBook pages when possible.
- Prefer links to the specific section or anchor rather than the homepage.
- Keep references brief and parenthetical.

Preferred style:

```markdown
This uses the same vector-component reasoning introduced in [Chapter 2](DIRECT_URL).
```

or

```markdown
The work calculation depends on the dot product between force and displacement (see [Chapter 2](DIRECT_URL)).
```

or

```markdown
Once Newton's second law gives the acceleration, the motion can be found using the kinematics tools from [Chapter 3](DIRECT_URL).
```

Examples of useful chapter connections:

- Vector components → Chapter 2.
- Dot products used in work and energy → Chapter 2.
- Constant-acceleration kinematics → Chapter 3.
- Projectile motion and vector acceleration → Chapter 4.
- Circular motion and centripetal acceleration → Chapter 4.
- Free-body diagrams and Newton's laws → Chapter 5.
- Normal force, tension, and weight as common forces → Chapter 5.

Do not add links merely because a word appears in an earlier chapter. Add a link only when it helps students recognize that a current method is reusing an earlier idea.

---

## Final Validation Pass

After all phases are complete, perform a final validation check.

Check that:

- Main text was not rewritten beyond typo corrections unless explicitly requested.
- All worked examples follow the canonical `etamu-exercise` format.
- Quantitative chapter worked examples have the required section order: Problem → Model → Math → Conclusion → Verification. Conceptual examples may use Problem → Conclusion. The visible, annotated methodological demonstrations in the Preamble and Section 1.6 serve as student-facing references rather than additional chapter exercise dropdowns.
- All Math equations form grammatical parts of the narrative with appropriate punctuation; each new relationship has substantive reasoning. The narrative is proportionate, avoids repetitive definitions and procedural filler, and groups routine algebra where practical.
- General equations precede numerical evaluation; the symbolic solution is suitable for focused exam practice.
- Direct students to the homework template on D2L only, without a public template asset or Drive URL. Advise using it on the first few assignments, then reusing copies of their own prior assignments and updating all content. Refer to the Preamble Preparing Your Homework guide for annotated examples, Colab workflow, technical primer links and submission guidance; avoid duplicating it across chapters.
- Homework examples model complete scientific communication and verification; focused exam practice may stop after a checked symbolic solution, with selected problems evaluated numerically.
- No Math section uses vague phrases such as “Substituting the numerical values gives.”
- All Python outputs print complete sentences.
- Backtick fence depths are correct for the Markdown exercise and dropdown.
- Verification uses a separate, visible native notebook code cell immediately after the worked example, with executed output and no duplicate fenced copy. Existing matching cells are reused; code and results are verified.
- Important Python variables include inline comments with physical meaning and units.
- Figure blocks render with valid `figure-md` syntax.
- Converted checkpoints use main-text visible questions and collapsed reasoning answers; legacy margin checkpoints are allowed only pending their scheduled conversion.
- New or migrated videos use the canonical Watch admonition, titled responsive player and direct link.
- Cross-chapter references are brief, direct, and useful.
- The revised notebook builds without MyST syntax errors.
- At each accepted chapter milestone, record author acceptance and actual rendered checks or explicitly accepted exceptions, update DEVELOPMENT_NARRATIVE.md with the major decisions, alternatives and lessons, reconcile affected Design documents, then prepare the milestone version. Do not mark a chapter accepted merely because local source and numerical checks pass.

## Audience and instructional simplicity

Write for high-school seniors and college freshmen and sophomores. Preserve the author's voice, terminology, and established explanatory style. Introduce only the detail needed for the physical concept. Match numerical precision to the purpose of the figure: order-of-magnitude examples use the nearest power of ten (round the base-ten logarithm), with markers at integer exponents. Preserve educational breadth, not unnecessary precision. Keep necessary explanations and linked attribution in the native caption using the established Figure Credit style. Record advanced qualifications in development notes rather than student-facing digressions.


## Explore demonstrations

Use a short prompt and a local, self-contained activity only when interaction improves understanding. Use native controls with labels, keyboard operation, visible focus, a Reset button restoring the initial state, and readable output. Keep controls compact and place them beside the visual on wide screens and below it on narrow screens. Avoid unnecessary complexity; keep essential explanations in the notebook. No autoplay or kernel requirement. Use the shared bridge for resizing and theme synchronization; direct opening must also work. Local HTML and assets belong under `_static/interactives/`. Use relative URLs appropriate to the chapter depth.

Canonical standalone template (replace example path and title):

````markdown
```{admonition} Explore: Activity title
:class: etamu-explore

Try changing the indicated quantity and observe what happens.

<iframe class="etamu-interactive" src="../_static/interactives/activity.html" title="Activity title" loading="lazy"></iframe>

<a class="etamu-activity-link" href="../_static/interactives/activity.html" target="_blank" rel="noopener noreferrer">Open interactive in a new tab <span aria-hidden="true">↗</span></a>
```
````

For a static figure and activity with substantially the same instructional topic and scope, always use the existing `etamu-tab-figure` wrapper with its stable label and caption, a native `tab-set`, static `tab-item` first and interactive `tab-item` last. If multiple static tabs already exist, append the interactive to that flat tab-set rather than nesting tabs. Keep the single caption and label outside the tab-set. Reserve standalone Explore blocks for activities without a closely related figure. Nest the Explore block inside the interactive tab with appropriately longer outer fences. Do not group unrelated activities or duplicate figure numbering. Verify resizing after tab activation, direct links, keyboard operation, reset, mobile layout and both themes in a built book.

Activity HTML includes `<script src="bridge.js" defer></script>` (adjust relative path) and wraps all visible content in `id="etamu-activity"`. Avoid viewport-height-dependent content sizing to prevent resize feedback. Use CSS `color-scheme` and explicit theme selectors with a system-theme fallback. The bridge does not implement activity-specific reset or controls; each activity must supply them.

Use a literal HTML anchor for direct activity navigation, not a MyST local-file link or download role. Match its relative URL to the iframe; require target="_blank", rel="noopener noreferrer", and no download attribute. Keep assets in the published static directory. For nested tabbed images use Sphinx source-root paths (e.g. `/Chapter01/accuracy_precision.svg`) in image directives, not raw image HTML. Validate generated image URLs and activity links before deployment. Custom Watch and Explore title glyphs replace the theme glyph; checkpoints retain the theme glyph.

### Interactive layout and notation

Load the shared `_static/interactives/layout.css` after activity-specific styles. Mark the activity HTML root with `class="etamu-activity-document"` and scope every shared rule (including root/body, superscripts, selector lists and media queries) to `:where(html.etamu-activity-document)`. Never mark a book page or set global book typography from activity CSS. Retain the native CollegePhysics reading metrics and compact activity styling as distinct contexts; validate both. Use zero-minimum grid tracks and shrinkable controls, consistent inset padding, compact intrinsic-width action buttons and a visualization-first single column at 600 px or below. Keep a visible focus indicator and native labels. Use true superscripts, upright unit symbols, and fractions only where division is meaningful; do not display a measured quantity over one. Explain cancellation once and preserve non-color cues. Keep the activity surface distinct but visually integrated with Explore in both themes. Test all activities at narrow and wide iframe widths, including long selections and reset behavior. These conventions follow the established CalculusGuide compact-control approach.

## Compact interactive containment

Use shared border-box sizing, symmetrical insets and visible focus rings. Center standalone activities within 960 px (800 px for comparison-heavy activities), cap desktop controls at 280 px, prioritize visualization at roughly 65/35, stack at 600 px, and retain 44 px coarse-pointer controls. Use a filled theme-aware Explore diamond. Resize embedded frames to content including borders, not viewport height. Test standalone and parent-container layouts independently; retain strict media gates.

### Rendered acceptance and publication dependencies

Validate each activity HTML document and its declared local JavaScript and stylesheet dependencies, including shared files, for source existence, publication and byte identity. Open the actual activity and test initialized output, selection and reset in both embedded and standalone contexts. Check actual rendered cross-reference targets and native heading styling after fragment navigation. Use descriptive alternative text for notebook-generated static figures via MyST-NB image metadata where supported; provide direct Colab navigation rather than relying only on launch-menu availability. Record source checks, synthetic fixtures, actual local builds and hosted observations separately; require current deployment evidence and author acceptance at chapter milestones.

## Disclosure and equation acceptance

Use the native Sphinx Design warning dropdown convention demonstrated by Chapter 2 Common Mistake and Component Matching Rule. Check that closed disclosures occupy only the header, expanded content retains spacing, and keyboard focus and both themes work. Preserve display-equation vertical clearance and horizontal scrolling; inspect actual fractions, accents and delimiters in the rendered book. See [DESIGN_PRINCIPLES.md](DESIGN_PRINCIPLES.md).

## Accepted reference implementation

Use Chapter 1 at v1.1.00 as the reference for subsequent revisions. Historical audit pending notes are superseded by the final author acceptance record, not by a claim of independent hosted testing. Follow [CHAPTER02_HANDOFF.md](CHAPTER02_HANDOFF.md) and the current chapter development map for the next bounded revision cycle.

## Release verification sequence

Implementation subreleases require available local checks, not hosted acceptance. Package a cumulative deployment candidate relative to the last consolidated release after local regression testing; document environmental limitations without weakening deployment gates. The author deploys that candidate before hosted acceptance. Verify the deployed version, workflow results and rendered criteria in a separate acceptance step; obtain explicit author approval. Consolidate only after successful hosted verification and approval. Milestone audits and strict deployment gates remain mandatory.

## Publication-oriented worked examples

Use neutral problem statements: no selective bolding of question text or part labels. Preserve wording, mathematical notation, data and references; retain bold instructional section headings and solution part labels. Computational figures are title-free by default: omit titles, subtitles, answer annotations and redundant explanatory footers. Retain only physical identifiers, necessary geometric quantities, axis labels and units; use captions outside formal textbook figures and place interpretation in Math, Conclusion or Verification prose. Use larger responsive displays, adequate label clearance, open Matplotlib arrows and filled Plotly arrows with explicit endpoints and proportional Cartesian scaling for spatial axes. Distinguish nonspatial axes and force-direction glyphs from physical distances. Organize Python with descriptive variables, logical sections, whitespace and purposeful comments; keep function calls and dictionary definitions on single physical lines. Inspect actual outputs and hosted desktop/mobile layouts.

Worked-example containers and expanded/collapsible solutions use the classic engineering-pad CSS palette: #FFF8CE body, #F0EFC7 header, #54834A border, #45653A icon, #151515 header text and weight 800. Dark mode uses accessible muted olive-neutral equivalents; explicit book theme takes precedence over OS preference. Preserve border geometry, numbering, padding, typography, equation spacing, neutral problem blockquotes, code styling and white computational figure outputs. No paper gridlines, textures or holes. Common-mistake disclosures retain their existing styling. Textbook colors, borders, icons and typography are presentation choices, not student submission requirements; assess physical reasoning, mathematical correctness and readable scientific figures instead.

For 3D Plotly vectors, use filled triangular mesh or conical heads with exact physical tips and proportional dimensions; retain open Matplotlib arrows for 2D. A shaft may end at the mesh base. Verify both geometry and rendered readability; do not infer WebGL acceptance from saved HTML.

### Plotly readability refinement (v1.1.06.19)

Use filled cones with restrained proportions (initial defaults: length 10% and base radius 3% of vector length), shared numeric fs and lw, long dashed components, white scene surfaces and subtle gray grids. Preserve exact endpoints and proportional physical axes; use camera and scene margins rather than distorting axes. Prefer uniform ambient lighting. Verify actual WebGL readability on the hosted page; HTML output alone is not visual acceptance. Matplotlib open arrows and engineering-pad styling remain unchanged.

## Illustrated backgrounds and author-assisted animation (v1.1.07.02)

Generate unannotated artwork separately from quantitative overlays. Record asset provenance, pixel anchors, physical coordinates and a uniform scale; never infer numerical geometry from generated artwork. Use Matplotlib for exact vectors, labels, compass and square grid (`ax.set_aspect("equal")`), with accessible captions and redundant visual encodings. A shared background and coordinate transform must be reused across related panels. Verify physical geometry independently of artwork; do not imply curved trail lengths are measured unless explicitly calculated. Keep authoring dependencies separate from book build dependencies. Provide Colab-ready Manim scene code using the author's Hearing_manim.ipynb workflow (standalone scripts, preview `-pql`, final `-pqh`, single-line calls); author renders MP4, then review and integrate with static fallback. Matplotlib GIFs remain the method for Cartesian and polar construction. Preserve accepted notebook outputs and reading metadata architecture.

## v1.1.08 acceptance status

The combined v1.1.07–08 figure cycle is accepted; see CHAPTER02_FIGURE_ACCEPTANCE.md and VERIFICATION.md for provenance and limitations. Existing permanent rules remain in force. Earlier pending acceptance statements for these two cycles are historical. Next figure work: v1.1.09, baseline Figures 2.10–2.14.


## Accepted figure immutability

After explicit author visual acceptance, protect figure source, assets, stored graphical outputs, captions, labels, attribution and presentation settings. Integration, re-execution and global styling are not authorization to revise a figure. Require figure-specific author authorization and renewed visual acceptance before replacing a baseline. Never regenerate accepted hashes automatically. Compare against historical archives, not a potentially regressed deployment. Verify rendered dimensions and annotation clearance in the hosted build; identical source and output bytes do not prove identical presentation. Preserve graph dimensions when reorganizing controls; group related editable quantities and resultant feedback in compact rows.

### Rendering-state isolation for accepted figures

Re-execution must reproduce accepted visual presentation, not only stored bytes. Keep figure-specific Matplotlib settings scoped with rc_context where necessary; never rely on inherited mutable typography. Exercise render-time regression at the actual display call under alternate inherited settings, retaining scientific geometry and saved outputs. An explicitly requested restoration may carry a documented narrow candidate exception with original archival hashes intact; verify the exact permitted source transformation and require renewed rendered acceptance before promoting it to a new accepted baseline. Do not globally reset typography or regenerate accepted baselines to suppress failures.

## Narrative Mathematical Reasoning

The Math section is a written explanation of how to solve the physical problem, not a collection of annotated calculations. Develop connected paragraphs that explain the physical motivation for equation selection, the significance of intermediate results, and how earlier results inform later parts. Use complete sentences and integrate display equations into the argument; avoid a recurring pattern of short introductory clauses ending in colons followed by equations. Routine algebra may remain in a continuous aligned block, with symbolic relationships preceding numerical evaluation. Interpret intermediate results when they advance the solution; reserve synthesis for the Conclusion. Match explanatory depth to the problem, without mandatory sentence counts, compulsory commentary after each equation, or redundant prose. Preserve mathematical rigor, original problem data and meaningful steps. Ordinary transitions are acceptable when natural. Review each example individually for narrative continuity. Private instructional references remain outside the repository; CalculusGuide integration remains deferred.


## Analytical and computational precision

Analytical final answers follow significant-figure rules; Python verification may display additional digits. Preserve full intermediate precision and compare underlying values, not identical display rounding. In the car example, 110 km/h and 106 km/h agree under this rule (author clarification).

## Student-facing Matplotlib construction (v1.3.06.03.02)
Use `from matplotlib import rcParams` and `rcParams.update({'font.size': 20})` near the beginning of new plotting scripts. Create objects explicitly with `fig = plt.figure(figsize=(10,5),dpi=120)` and `ax = fig.add_subplot(111)` (or the appropriate subplot index/projection). Do not use `plt.subplots()`, `rc_context()` or `with` statements in student-facing plotting scripts. Prefer flat commands; indent only where programming constructs require it, such as loops and function definitions. Avoid unnecessary line breaks and semicolon chains. If global settings would affect later cells, restore the previous font size explicitly or use local `fontsize = 20`, `fontsize_large = 1.2*fontsize`, `fontsize_xlarge = 1.44*fontsize` and explicit artist sizes. Preserve accepted appearance; existing plots inheriting notebook typography must not be resized merely to enforce this rule.



## v1.4.02 — Cognitive efficiency and computational dynamics (author approved)

- Externalized reasoning: use simple drawings, diagrams and written equations as external memory to reduce demands on working memory.
- Symbolic-first mathematics: isolate unknowns symbolically before substituting numerical values; apply to all worked examples where applicable.
- Cognitive efficiency: avoid unnecessary arithmetic, repeated substitutions and intermediate rounding; use symbolic encoding as an analogy to dictionary-based compression, not a claim about machine-learning embeddings.
- Progressive abstraction: move from physical sketch to isolated diagram, mathematical model and computational representation.
- System-based reasoning: identify interactions, isolate each system, choose axes, sum external forces by component, solve symbolically and verify; repeat for additional systems.
- Computational reproducibility: teach a stable reusable draw_fbd interface for student notebooks; hand sketches support thinking and computational diagrams communicate and verify models.

Prioritize direct reuse of scientifically appropriate author-created CollegePhysics artwork and animation with local assets and provenance; preserve accepted assets and interfaces. New media only where justified.


## v1.4.04.02.01 — Mathematical narrative refinement

Author approved all seven review-marker design criteria. Refined only Math stages in original Markdown cells 6, 10, 12: substantive concise physical reasoning, equations integrated grammatically, symbolic-first, native align environments. All code and outputs unchanged. Permanent clarification: avoid clauses that merely announce mathematical operations; equations form part of the physical argument. Pending review inventory (not yet executable): Chapter05/newtons-laws.html, three existing example section anchors, Math stage for each, plus native verification cells for all three from v1.4.04.02; lawnmower Verification prose and Comparing Forces Verification prose also changed in .02. Marker engine deferred to .02.02. No infrastructure changes. Hosted and author acceptance pending. VERSION 1.4.00.
