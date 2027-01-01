# Worked-example style guide

## Current milestone — v1.3.00

See [milestone acceptance](CHAPTER03_MILESTONE_v1.3.00.md) and [Chapter 4 handoff](CHAPTER04_HANDOFF.md). Earlier release-specific status and next-step statements are historical. Preserve accepted source and output hashes; narrowly authorized candidates may deploy for hosted review, but final acceptance is required for milestone publication. Figure typography targets are conditional on clearance and geometry preservation. Responsive code presentation uses width-dependent argument-boundary wrapping, not source reformatting. Preserve original copied code and the persistent Wrap icon preference. No blanket font changes or retrospective science edits.


Use this guide with the canonical exercise/dropdown structure in CHAPTER_REVISION_RULES.md. It is the repository authority for authorial exposition; earlier external template wording requirements are superseded where they conflict. The five stages and native verification-cell convention remain unchanged.

## Problem
Preserve wording, numerical data, measurement precision, part labels and problem figures. Keep the question visible and the solution collapsed.

## Model
Describe the physical framework, relevant assumptions, coordinate origin and signs, and known conditions. Identify forces and constraints when relevant, not as a mandatory checklist for kinematics. Inline notation may define initial conditions or directions; do not perform algebra, substitutions into governing equations or calculations here.

## Math
Introduce the governing relationships in the context of the question. Explain why they apply and why a meaningful mathematical step is needed. Use a natural voice; no required sentence pattern, no ban on ordinary transitions, and no narration of routine arithmetic. Group closely related governing equations and algebra in aligned blocks. Establish the symbolic relationship before numerical substitution, which may continue in the same block. Preserve useful intermediate steps and guard digits. Label multipart answers and reuse established relations. A requested function or graph is a valid result, not every part needs a scalar. Distinguish physical roots and directions. Keep units, appropriate final precision and calculus-based rigor; do not introduce premature formalism. Use existing MyST math conventions.

## Conclusion
Answer the question and interpret the result in physical context. Discuss sign, scale, limiting behavior or a relevant comparison when useful. Do not introduce new calculations or merely repeat every line of arithmetic.

## Verification
Explain the actual computational method and how its output compares with the analytical solution. Introduce unfamiliar computational tools when useful; avoid line-by-line narration. Keep the native executable cell immediately after the exercise with visible saved output. Guard-digit output may differ in display precision from the rounded conclusion; the underlying values must agree. Use appropriate libraries rather than mandatory unused imports.

## Review
Read each example individually. Match explanatory depth to the physical and mathematical complexity, not a fixed word count. Preserve accepted content, figures, code and outputs unless an actual defect requires correction. Keep private instructional references outside the repository. Defer cross-book calculus links until the Calculus I material is complete.

## Narrative Mathematical Reasoning

The Math section is a written explanation of how to solve the physical problem, not a collection of annotated calculations. Develop connected paragraphs that explain the physical motivation for equation selection, the significance of intermediate results, and how earlier results inform later parts. Use complete sentences and integrate display equations into the argument; avoid a recurring pattern of short introductory clauses ending in colons followed by equations. Routine algebra may remain in a continuous aligned block, with symbolic relationships preceding numerical evaluation. Interpret intermediate results when they advance the solution; reserve synthesis for the Conclusion. Match explanatory depth to the problem, without mandatory sentence counts, compulsory commentary after each equation, or redundant prose. Preserve mathematical rigor, original problem data and meaningful steps. Ordinary transitions are acceptable when natural. Review each example individually for narrative continuity. Private instructional references remain outside the repository; CalculusGuide integration remains deferred.


## Analytical and computational precision

Analytical final answers follow significant-figure rules; Python verification may display additional digits. Preserve full intermediate precision and compare underlying values, not identical display rounding. In the car example, 110 km/h and 106 km/h agree under this rule (author clarification).

## Student-facing Matplotlib construction (v1.3.06.03.02)
Use `from matplotlib import rcParams` and `rcParams.update({'font.size': 20})` near the beginning of new plotting scripts. Create objects explicitly with `fig = plt.figure(figsize=(10,5),dpi=120)` and `ax = fig.add_subplot(111)` (or the appropriate subplot index/projection). Do not use `plt.subplots()`, `rc_context()` or `with` statements in student-facing plotting scripts. Prefer flat commands; indent only where programming constructs require it, such as loops and function definitions. Avoid unnecessary line breaks and semicolon chains. If global settings would affect later cells, restore the previous font size explicitly or use local `fontsize = 20`, `fontsize_large = 1.2*fontsize`, `fontsize_xlarge = 1.44*fontsize` and explicit artist sizes. Preserve accepted appearance; existing plots inheriting notebook typography must not be resized merely to enforce this rule.


## v1.4.04.02.01 — Mathematical narrative refinement

Author approved all seven review-marker design criteria. Refined only Math stages in original Markdown cells 6, 10, 12: substantive concise physical reasoning, equations integrated grammatically, symbolic-first, native align environments. All code and outputs unchanged. Permanent clarification: avoid clauses that merely announce mathematical operations; equations form part of the physical argument. Pending review inventory (not yet executable): Chapter05/newtons-laws.html, three existing example section anchors, Math stage for each, plus native verification cells for all three from v1.4.04.02; lawnmower Verification prose and Comparing Forces Verification prose also changed in .02. Marker engine deferred to .02.02. No infrastructure changes. Hosted and author acceptance pending. VERSION 1.4.00.


## Multiple-system equation grouping and LaTeX source indentation

For separate applications of Newton's second law, group each system's component equations with a labeled opening curly brace using `\left\{`, nested `aligned`, and `\right.` inside the established `align*` environment. Preserve one line per component, signed acceleration components, and meaningful narrative transitions. Use actual tabs for each nesting level in LaTeX source, align matching begin/end commands and paired delimiters, and preserve accepted content outside authorized edits. Verify hosted rendering and responsive layout.
