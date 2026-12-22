# IntroPhysics design principles

## Worked examples: physical reasoning before computation

Use the instructor’s Chapter 2 homework solution format as the pedagogical reference, not as an error-free numerical answer key. Preserve the established `etamu-exercise` dropdown presentation and author voice.

- **The Problem:** visible blockquote, complete givens and questions; preserve meaningful measurement precision.
- **The Model:** describe the physical system, assumptions, coordinate conventions where relevant, and solution strategy in words. No equations, algebra or numerical substitution. Explain why the method applies.
- **The Math:** translate the model into general equations, integrate equations grammatically into the explanatory prose, isolate the unknown symbolically before inserting numerical givens. For repeated components or numerical algorithms, derive the general procedure first, then evaluate with guard digits. Retain units and round only final results.
- **The Conclusion:** answer each question, interpret magnitude, direction, units and physical plausibility as appropriate. Do not merely repeat a boxed answer.
- **The Verification:** precede a separate native Python notebook cell with two or three substantive sentences describing how the code performs the numerical calculation and how its result or graphical check compares with the analytical solution. When a new function or package is introduced, give a one-sentence justification for its purpose; group closely related functions where practical and omit unused imports. Execute the cell during development, compare the result, and retain the visible computed output. A numerical repetition checks arithmetic, not the validity of the physical model. Use independent checks or plots when helpful; do not invent unnecessary computations for conceptual questions.

Purely conceptual questions may use Problem and Conclusion only, as in the instructor’s homework. Quantitative worked examples retain all five sections. Dimensional checks may use symbolic dimension exponents instead of arbitrary numerical inputs. Use NumPy and Matplotlib when useful, not as mandatory imports for elementary arithmetic. Keep the verification explanation inside the worked-solution dropdown; place the native Python cell immediately after it, with visible code and output. Reuse an existing matching code cell rather than duplicate it; do not also include the code as a fenced Markdown block. Keep encouragement to experiment with the executable examples separate from Verification summaries, preferably in a concise margin note near the homework methodology or where appropriate. Encourage students to predict how an input change will affect the result, run the cell in Jupyter or Colab, and compare with the general equation. The published book shows the precomputed output; the notebook is the executable version.

Apply this standard to Chapter 1 before milestone acceptance and to later chapters during their individual revision passes. See [chapter revision rules](CHAPTER_REVISION_RULES.md) and [figure and interactive standards](FIGURE_GUIDE.md).

## Purposeful practice and exam preparation

Treat homework as purposeful practice, analogous to athletic training. A drill need not resemble an exam question to make routine problem-solving easier. Completing the full solution process develops transferable physics reasoning and additional skills in scientific communication, Markdown, mathematical typesetting, and Python. Additional homework effort should serve a learning purpose, not merely increase the length of a submission.

For focused exam preparation, encourage students to practice a variety of problems by developing the model in their own words and deriving a general equation for the desired quantity. Once the symbolic solution is established and checked, students can often move on to a different problem rather than repeat calculator operations. Complete selected numerical solutions to practice units, arithmetic, rounding, and interpretation. This is a study strategy, not permission to omit required homework sections.

Worked examples must exemplify the quality of reasoning expected in homework. Every equation belongs to the narrative: it may complete a sentence or be followed by a continuation defining a quantity, explaining a consequence, or relating it to the next step. Punctuate displayed equations as part of the sentence. Explain why the chosen physical principle applies, how assumptions determine the relationships, and how those relationships lead to the general equation. Each paragraph should advance the reasoning rather than repeat a preceding section or describe what the notation already shows.

The objective is meaningful, proportionate explanation, not a separate declarative sentence for every algebraic line. Group routine algebra within a single equation block; explain non-obvious operations and each new physical or mathematical idea. Simple problems may warrant a short narrative, but do not use generic procedural phrases as a substitute for reasoning. More involved problems require enough explanation to make the strategy reproducible. Avoid padding, formulaic prose, repeated definitions, and arbitrary sentence counts (except for the explicit Verification summary). Retain the author's introductory level and narrative voice.


## Homework guidance and section headings

Section 1.6 is the student-facing reference for the homework method. It should show the visible problem blockquote and the complete Model, Math, Conclusion, and Verification workflow, including a two- or three-sentence verification method followed by a run Python code cell with visible output. Worked examples throughout the book model this method. Keep native section headings on the normal page background, including when reached through a fragment link; retain heading numbering, anchor links, table-of-contents state, and keyboard focus styling.


## Unit conversion and physical reasonableness

Treat conversion factors as fractions equal to one, keep units attached to numerical values, and explain why the unwanted unit must appear on the opposite side of the multiplying fraction. Apply the same numerator/denominator bookkeeping to derived units and connect it to dimensional analysis; different units may represent the same dimension. In conversions of a single unit, larger to smaller units gives more pieces and a larger numerical magnitude, whereas smaller to larger gives fewer pieces and a smaller magnitude. For compound units check each factor independently. A sensible numerical magnitude is a complementary check, not a substitute for checking units. Interactive example selectors should use concise labels, apply the chosen preset immediately, and synchronize their selection with manual controls rather than require a separate apply button.
