# Worked-example style guide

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
