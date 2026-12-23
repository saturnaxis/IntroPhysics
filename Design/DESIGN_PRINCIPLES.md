# IntroPhysics design principles

These are enduring governing standards, not a release log. Detailed procedures belong in [chapter revision rules](CHAPTER_REVISION_RULES.md), [Python style guide](PYTHON_STYLE_GUIDE.md) and [figure guide](FIGURE_GUIDE.md). Current work belongs in the development maps; historical evidence belongs in the changelog, verification records and milestone narrative.

## Worked examples: physical reasoning before computation

Use the instructor’s Chapter 2 homework solution format as the pedagogical reference, not as an error-free numerical answer key. Preserve the established `etamu-exercise` dropdown presentation and author voice.

- **The Problem:** visible blockquote, complete givens and questions; preserve meaningful measurement precision.
- **The Model:** describe the physical system, assumptions, coordinate conventions where relevant, and solution strategy in words. No equations, algebra or numerical substitution. Explain why the method applies.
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

Bridge mathematical representations to executable visualizations progressively. Explain new plotting commands and arguments before expecting independent use; teach explicit endpoints and programmatic tail-to-head addition before reusable helpers. Prefer Matplotlib for 2D and Plotly for 3D computational verification where spatial visualization benefits instruction. Use open arrowheads, physical units and proportional axis scaling. Preserve visible executed numerical and graphical outputs; Colab enables reproduction rather than replacing published results. Require homework transfer of demonstrated skills where physically appropriate. Interactive plots supplement analytical reasoning. Follow the [Python style guide](PYTHON_STYLE_GUIDE.md) for implementation and browser checks.

Keep generated Python function calls and dictionary definitions on single physical lines; never automatically wrap at 80 columns. Retain horizontal code scrolling and revise existing code only within scheduled scope.

## Disclosure and mathematical rendering

Prefer native Sphinx Design dropdowns for collapsed worked solutions, checkpoints and warnings, with the appropriate semantic color and icon. Follow existing proven structures before adding CSS. A collapsed disclosure shows only its header; expanded content retains normal spacing, warning identity, visible focus and keyboard operation. Scope overrides narrowly and preserve both themes. Display equations need vertical ink clearance for fractions, accents and delimiters while retaining horizontal scrolling for long equations; avoid nested scroll containers. Confirm actual rendered glyphs and disclosure behavior, not only synthetic fixtures.

## Incremental development and release discipline

Use Instant only and obtain explicit permission before any agentic handoff. Divide releases into bounded independently verifiable subreleases, typically four or more where warranted. Intermediate checkpoints need not be deployed; normally provide a cumulative changed-files archive relative to the previous consolidated release for a single hosted acceptance update. Deploy earlier when infrastructure or visual diagnosis requires it. Record deletions separately. Consolidate only after author acceptance; preserve accepted source and outputs. Only accepted chapter milestones receive official tags, GitHub Releases and full-source plus cumulative archives. Keep README user-facing. Preserve strict deployment gates and distinguish local, generated-book and hosted evidence. Reconcile governing documentation before new work when needed and at every milestone.
