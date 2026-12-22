# Chapter 2 — Vectors handoff

Baseline: accepted v1.1.00. Start v1.1.01 using Instant only; ask explicit permission before agentic handoff. Preserve Chapter 1, Preamble, all other chapters and existing URLs. Work in `Chapter02/vectors.ipynb` (single notebook). Read DESIGN_PRINCIPLES.md, CHAPTER_REVISION_RULES.md, FIGURE_GUIDE.md, DEVELOPMENT_NARRATIVE.md, DEVELOPMENT_MAP.md and FigurePlans/02-vectors.md. The supplied figure plans are historical proposals, not approved replacements; reconcile against current source and permissions.

## Proposed bounded sequence (confirm after audit)

- v1.1.01: inventory existing sections, figures, examples, checkpoints, videos, simulations and code; compare with figure plan and establish a chapter-specific roadmap. No instructional edits.
- v1.1.02: conservative copy and scientific accuracy pass; preserve scope and author voice. Review components, quadrant conventions, unit vectors, dot/cross products and notation.
- Subsequent minor releases: revise worked examples in manageable groups using the five-stage methodology; equation-free model, meaningful narrative, symbolic derivation before numbers, contextual conclusion and two-to-three-sentence verification followed by native executed Python. Reuse existing cells; use tail-to-tip plots when meaningful. Review the existing vector and LaTeX reference sections without automatically deleting them.
- Separate figure, checkpoint and media passes: preserve useful examples, native numbering, credits and accessible labels; static-first tabs only for equivalent representations. Migrate Watch and checkpoints; replace PhET only where appropriate. Use compact local activities or oPhysics where suitable.
- Final passes: scientific, numerical, responsive, accessibility and link checks; verify actual published assets and author acceptance. Update narrative after acceptance, then prepare v1.2.00 milestone.

## Continuity

Chapter 2 currently covers scalars/vectors, coordinate systems/components, vector algebra, dot/cross products, in-class problems, homework and two reference sections. Use the instructor's Chapter 2 homework as a pedagogical reference when supplied; do not copy errors or publish private assignment solutions. The Preamble homework guide and Section 1.6 already explain the methodology; link rather than repeat. Preserve the D2L-only template. Run source, Python and relevant JavaScript regressions per release; retain strict generated HTML gates and distinguish local fixtures from hosted checks. Minor releases are changed-files ZIP only; milestone packages include full source and cumulative changes. Keep README user-facing.
