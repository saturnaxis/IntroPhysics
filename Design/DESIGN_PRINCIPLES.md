# IntroPhysics design principles

## Worked examples: physical reasoning before computation

Use the instructor’s Chapter 2 homework solution format as the pedagogical reference, not as an error-free numerical answer key. Preserve the established `etamu-exercise` dropdown presentation and author voice.

- **The Problem:** visible blockquote, complete givens and questions; preserve meaningful measurement precision.
- **The Model:** describe the physical system, assumptions, coordinate conventions where relevant, and solution strategy in words. No equations, algebra or numerical substitution. Explain why the method applies.
- **The Math:** translate the model into general equations, introduce each equation with explanatory prose, isolate the unknown symbolically before inserting numerical givens. For repeated components or numerical algorithms, derive the general procedure first, then evaluate with guard digits. Retain units and round only final results.
- **The Conclusion:** answer each question, interpret magnitude, direction, units and physical plausibility as appropriate. Do not merely repeat a boxed answer.
- **The Verification:** precede runnable Python with two or three sentences describing the numerical method and what agreement or graphical check is expected. Execute and compare outputs during development. A numerical repetition checks arithmetic, not the validity of the physical model. Use independent checks or plots when helpful; do not invent unnecessary computations for conceptual questions.

Purely conceptual questions may use Problem and Conclusion only, as in the instructor’s homework. Quantitative worked examples retain all five sections. Dimensional checks may use symbolic dimension exponents instead of arbitrary numerical inputs. Use NumPy and Matplotlib when useful, not as mandatory imports for elementary arithmetic. Preserve code execution conventions and existing notebook structure; fenced Python is copyable, not a native executable notebook cell.

Apply this standard to Chapter 1 before milestone acceptance and to later chapters during their individual revision passes. See [chapter revision rules](CHAPTER_REVISION_RULES.md) and [figure and interactive standards](FIGURE_GUIDE.md).

## Purposeful practice and exam preparation

Treat homework as purposeful practice, analogous to athletic training. A drill need not resemble an exam question to make routine problem-solving easier. Completing the full solution process develops transferable physics reasoning and additional skills in scientific communication, Markdown, mathematical typesetting, and Python. Additional homework effort should serve a learning purpose, not merely increase the length of a submission.

For focused exam preparation, encourage students to practice a variety of problems by developing the model in their own words and deriving a general equation for the desired quantity. Once the symbolic solution is established and checked, students can often move on to a different problem rather than repeat calculator operations. Complete selected numerical solutions to practice units, arithmetic, rounding, and interpretation. This is a study strategy, not permission to omit required homework sections.

Worked examples must exemplify the quality of reasoning expected in homework. A complete sentence before an equation is necessary but not sufficient. Explain why the chosen physical principle applies, how assumptions determine the relationships, and how those relationships lead to the general equation. Connect each new equation or meaningful transformation to the physical or mathematical idea that motivates it. Generic announcements of operations or AI-generated procedural prose do not establish understanding. Group routine algebra where appropriate; prioritize meaningful explanations over sentence counts, repetition, or artificial length. Retain the author's introductory level and narrative voice.


## Homework guidance and section headings

Section 1.6 is the student-facing reference for the homework method. It should show the visible problem blockquote and the complete Model, Math, Conclusion, and Verification workflow, including a two- or three-sentence verification method followed by a run Python code cell with visible output. Worked examples throughout the book model this method. Keep native section headings on the normal page background, including when reached through a fragment link; retain heading numbering, anchor links, table-of-contents state, and keyboard focus styling.
