# IntroPhysics development narrative

**Working record through v1.0.32.02 — Chapter 1 and Preamble source revised; final hosted verification and milestone acceptance pending.** This is the story of how the book is being developed and why the design has evolved. It is not a substitute for the release history, the current work queue, or testing evidence. An accepted milestone is recorded only after the author has accepted the rendered book and outstanding issues have been resolved or explicitly dispositioned.

## Purpose and audience

IntroPhysics is the JupyterBook companion for PHYS 2425 (University Physics I), organized around the conceptual framework of OpenStax University Physics Volume 1. It is intended for high-school seniors and college freshmen and sophomores, including students taking calculus concurrently. The original author's explanations, chapter structure, terminology and instructional choices are the foundation; revisions should improve how students use the material without turning it into a different textbook. Essential physical reasoning belongs in the narrative, not in a tool, animation or hidden answer that students must open to understand the chapter.

The central goal is to develop transferable problem-solving skills. A student learns to represent a situation, identify the applicable physics, develop an equation, evaluate the result and check it. Homework is purposeful practice, analogous to athletic training: routine skills become easier with practice, even when a drill does not closely resemble an exam question. Scientific communication, mathematical notation and numerical verification are useful skills in their own right. The course does not need an additional programming curriculum or technical details beyond what the physics requires.

## How the book is built and published

The repository root is the source of truth. `_toc.yml` groups the Preamble, fourteen numbered chapter notebooks and the movie-review material. Each chapter remains in its current single notebook and retains its published URL. `_config.yml` configures Jupyter Book, MyST mathematics, notebook execution, repository/Colab launch, theme assets and local extensions. The Preamble supplies shared learning guidance and technical primers; chapter-specific explanations remain in the chapters. `Design/` and `tools/` are excluded from book compilation. The public book does not include the D2L-only homework template.

The existing build dependency list, `requirements-build.txt`, pins Jupyter Book 1.0.4.post1 and constrains NumPy below 2; the workflow uses Python 3.11 on Ubuntu 24.04. Notebooks are configured for forced execution, with the existing 600-second timeout and allow_errors setting retained. This makes the authored code and output part of the notebook workflow; it does not mean that all notebook code failures automatically fail the build, or that successful source validation establishes physical correctness.

Earlier deployment used a generated documentation directory. The v1.0.02 Pages migration replaced that pattern with `.github/workflows/pages.yml`: on pushes to main (or manual dispatch), validate the version and active sources, build with `jupyter-book build . --all`, check the rendered pages and Chapter 1 media, retain diagnostic reports, upload `_build/html` as a Pages artifact and deploy it. There is no need to commit duplicate generated `docs/` or `_build/` trees. The author confirmed the successful v1.0.02 deployment on December 21, 2026; more recent deployment and rendering claims must be tied to their actual build or author observation. See [Pages migration](PAGES_MIGRATION.md) and [verification](VERIFICATION.md).

Minor releases are deliberately small, described in [the changelog](CHANGELOG.md), and distributed as repository-relative changed-files ZIPs. Only accepted chapter milestones use versions v1.X.00, where X counts accepted chapters. The workflow creates the GitHub Release and full-source archive only after successful deployment of an eligible milestone version; it refuses to move an existing tag. The source archive omits generated directories and narration assets as specified by the workflow. Setting the milestone version is the author's acceptance signal, not just a way to trigger a release.

## Why Chapter 1 was developed in small passes

Chapter 1 (Units and Measurement) was selected as the reference implementation because it introduces the language, measurements and problem-solving habits that recur throughout the book. A broad rewrite would make regressions difficult to isolate and could obscure the instructor's voice. The roadmap therefore separates scientific corrections, reusable infrastructure, chapter-specific content changes, and rendered acceptance. Use the same phased approach for later chapters; do not convert unrelated chapters prematurely.

Early passes corrected numerical and scientific issues (logarithmic rounding, orders of magnitude, SI definitions, uncertainty and significant figures) and then audited equations, cross-references and computational results. Course narration was disabled across fourteen chapters without deleting user assets or unrelated multimedia. The book retains the option of editing its notebooks in Colab; students should predict the result of a change and run their own copy, rather than treating the rendered webpage as an editable document.

## Design choices, alternatives and lessons

### Reasoning before computation

The five-part quantitative solution (Problem → Model → Math → Conclusion → Verification) is based on the instructor's homework methodology, not a generic template for listing formulas. Keep the complete problem visible in a blockquote; the Model explains the strategy in words, before equations. The Math turns that physical reasoning into a general symbolic equation, then evaluates it with the givens at the end. Equations are grammatical parts of an explanatory narrative, not a series of disconnected steps. The Conclusion answers the question in physical context. A conceptual question uses Problem and a reasoned Conclusion when no calculation is needed.

Two inadequate extremes are terse, formula-only solutions and verbose descriptions of every algebraic step. Both can conceal weak understanding. Explain the meaningful relationships and decisions, group routine algebra, and judge the narrative by whether another reader could reproduce the reasoning. When studying for exams, practice many different models and symbolic solutions before spending time on calculator operations; complete selected numerical solutions to check units, rounding and physical sense. Required homework still uses the full method.

The verification summary explains in two or three sentences how the code checks the analytical solution and how the results compare. A new function or package needs a concise justification; unnecessary imports and duplicate code are avoided. Native Python cells follow the worked example, with code and computed output visible. This replaces fenced snippets that appear as code but cannot be run as a notebook cell. A numerical check of the same equation verifies the arithmetic; it cannot independently validate the physical model.

Section 1.6 demonstrates the physical solution process. The Preamble's Preparing Your Homework guide supplements it with annotated conceptual and quantitative examples, an explicit weak-versus-meaningful narrative comparison, Colab workflow, exam practice and submission guidance. It links to the existing combined Computational and Writing Primer's specific sections rather than duplicating them. A concise fillable template is distributed separately through D2L; after the first few assignments students can reuse a copy of their own notebook. The permanent guide is deliberately not another template students must strip instructions from.

### Checkpoints and media

Margin checkpoints were easy to overlook and constrained the reading width. The new checkpoint design places a visible question in the main text, with a collapsed Check your reasoning answer. Green scoped styling and native disclosure help distinguish conceptual self-assessment from worked examples without forcing students through extra navigation. Existing legacy checkpoints remain until their chapter revision.

Watch admonitions group instructional videos with a brief purpose, creator attribution, responsive, descriptively titled player and direct link. Explore admonitions distinguish activities with an amber filled diamond, labeled compact controls, reset and a direct new-tab link. Both use scoped styles and light/dark compatibility rather than restyling unrelated content. Keep videos when they support the text, and do not add a simulation just because it exists.

The original Chapter 1 hydrogen PhET activity was removed because the surrounding discussion met the introductory model objective. Suitable existing oPhysics activities were considered but not substituted when their instructional scope did not match. The resulting local JavaScript falling-object comparison and other activities require no kernel and are designed to complement, not replace, the analytical narrative. Keep legacy PhET dependencies for other chapters until their individual reviews.

### Figures and interactive layout

The design borrows useful conventions from the author's CollegePhysics, CalculusGuide and spock-tutorial projects while preserving IntroPhysics's own instructional voice. Reuse a donor figure only when the physical setup, notation and permissions match; keep scientific photographs and attribution, and generate original vector diagrams with reproducible source where useful. A caption should explain the important observation and credit the source, without creating an additional complicated lesson. Use native numbering, accessible alternative text and readable mathematical typesetting.

Figure 1.2 illustrated an important design tradeoff. Combining three rulers made labels too small; exact-valued labels and crowded leaders distracted from the order-of-magnitude objective. The final Length/Mass/Time tabs preserve all 36 original benchmarks and use integer exponents with logarithmic rounding. Desktop and mobile variants maintain legibility and true mathematical superscripts. Figure 1.3 uses a restaurant location reference to separate bias and scatter; Figure 1.4 clarifies significant digits and ambiguous zeros; Figure 1.5 adds a ruler illustration for a distinct measurement-resolution objective. Figure 1.1 retains its scientific imagery. The purpose of a figure determines appropriate precision and complexity, not the desire to add detail.

Where a static figure and an interactive address the same concept, use a flat static-first native tab-set with one figure label and caption. Figure 1.2 contains three static tabs plus Interactive, while Figures 1.3–1.5 use Figure/Interactive. Other activities remain standalone Explore. Students can see the essential static representation without interacting, and do not need to navigate nested tabs. This replaces redundant standalone activities when a natural pairing exists.

The Chapter 1 hotfixes exposed the difference between a source asset existing and being published correctly. The tabbed SVG directive explicitly publishes manifest assets and the rendered gate checks their references and byte identity. Direct activity links use normal new-tab anchors rather than local-file download links. Shared CSS constrains standalone width, protects right-edge padding and focus, stacks compact controls on phones, and preserves the visualization as the main focus. Content-driven iframe resizing and theme synchronization must be verified in the rendered context, not inferred from source alone.

## What Chapter 1 establishes and what remains open

The current source contains five figures (eleven local SVG variants for the revised tabbed figures), eight activities, four Watch admonitions, seven checkpoints and four canonical worked examples, plus the Section 1.6 methodology illustration. The final science and layout audits document numerical correctness, source inventory and isolated browser fixture results. They do not establish complete hosted accessibility, video playback, external asset availability or rendered mathematical accuracy. The author has not yet accepted Chapter 1 as v1.1.00. The remaining acceptance checks, including the Preamble guide, are tracked in [CHAPTER01_ACCEPTANCE.md](CHAPTER01_ACCEPTANCE.md) and the [development map](DEVELOPMENT_MAP.md).

The v1.0.32 acceptance review illustrates why figures, direct links and numerical tests alone are insufficient: the live significant-figures HTML opened correctly but its JavaScript was missing, so the activity was blank. Publication validation now includes every activity document and its executable and style dependencies, as well as the homework guide navigation and fragment targets. The live Section 1.6 heading also exposed a theme specificity issue that a source-only check missed. The author’s full Figure Credit format and useful alternative text extend to source photographs, Preamble screenshots and notebook-generated plots. Provide a direct Colab link when a launch menu is absent. Distinguish the observed older hosted version from the current source, and resolve or explicitly disposition the outstanding rendered checks before recording acceptance.

The author also identified duplicate search controls and a colored Homework heading. The presentation hotfix retains the under-logo search on wide screens while the sidebar is open, with a fallback when the sidebar is collapsed or on narrower screens. A native-heading-only background override avoids repeating per-heading fixes and preserves instructional admonition colors. Confirm these behaviors on the deployed version before accepting the milestone.

The reusable design framework is now established. Subsequent chapters should emphasize their own scientific accuracy, meaningful models, purposeful examples, checkpoint conversion and selective media rather than repeatedly redesigning shared styles. New infrastructure is justified only by a verified need, and should preserve prior accepted chapters.

## Milestone maintenance

Update this narrative after every **accepted** chapter milestone, before publishing the milestone version/tag. During a revision cycle, a concise working-status note may document material decisions, but it must not label the milestone accepted or imply verification that has not occurred. Preserve earlier rationale rather than rewriting history. For each accepted chapter append a dated milestone entry recording:

- Chapter, milestone version and accepted deployed commit or corresponding deployment evidence; author acceptance and any explicitly accepted exceptions.
- What changed, what remained deliberately unchanged, and why the changes serve the students and the book's instructional goals.
- Alternatives considered and the reasoning for the chosen approach; lessons learned or shared infrastructure refinements.
- Verification actually completed, open constraints, and implications for subsequent chapters.

Use [DESIGN_PRINCIPLES.md](DESIGN_PRINCIPLES.md) for permanent policy, [CHAPTER_REVISION_RULES.md](CHAPTER_REVISION_RULES.md) for procedural rules, [FIGURE_GUIDE.md](FIGURE_GUIDE.md) for media conventions, [DEVELOPMENT_MAP.md](DEVELOPMENT_MAP.md) for future work, [CHANGELOG.md](CHANGELOG.md) for brief release summaries, and [VERIFICATION.md](VERIFICATION.md) plus the dated audits for evidence. Do not repeat all individual release entries here. When a choice changes, explain the reason and update the appropriate governing document as well.

### Accepted milestones

None recorded yet. Complete the Chapter 1 rendered acceptance audit and record author acceptance before writing the v1.1.00 milestone entry.

The follow-up screenshot showed why testing a legacy theme fixture alone was insufficient: the current deployed theme no longer supplies the checkbox used by the first search rule. The second fix was grounded in its actual search-only top header and modern sidebar classes, preserving search beneath the logo and avoiding an empty full-width strip. Keep the layout regression fixture aligned with the real theme markup; verify the final deployed behavior before acceptance.
