# Chapter 4 — Motion in 2D and 3D handoff

## Chapter 4 current development status

The author-approved [Chapter 4 development map](CHAPTER04_DEVELOPMENT_MAP.md) governs v1.3.02.01 onward. Earlier proposed roadmap wording is historical; approval of scope does not constitute acceptance of future rendered assets. Public VERSION remains 1.3.00.

Baseline: accepted v1.3.00 full-source archive. Target milestone v1.4.00. Begin with read-only inventory, not implementation. Use Instant only; ask explicit permission before any agentic handoff. Preserve Preamble and Chapters 1–3, all accepted registry entries, shared CSS/JS, workflows and dependency pins. Do not change protected files without exact author authorization.

## Read first
- CHAPTER03_MILESTONE_v1.3.00.md, DEVELOPMENT_NARRATIVE.md, DEVELOPMENT_MAP.md
- DESIGN_PRINCIPLES.md, FIGURE_GUIDE.md, CHAPTER_REVISION_RULES.md, WORKED_EXAMPLE_STYLE_GUIDE.md, PYTHON_STYLE_GUIDE.md, READING_METADATA_GUIDE.md
- FigurePlans/04-motion-in-2d-and-3d.md and accepted-figure-registry.json
- Chapter04/motion-in-2D-3D.ipynb (44 cells, eight code cells; verify inventory before editing)

## Proposed roadmap (author approval required)
1. v1.3.01 read-only source, figure, media, reading and worked-example inventory; map stable labels, donor assets and scientific assumptions. Flag substantive science corrections for author approval; fix only authorized clear errors.
2. v1.3.02 editorial and scientific review, then bounded worked-example and computational verification releases. Preserve problem data, symbolic-first reasoning and simple calculator-style Python.
3. Figure batches: displacement/velocity/acceleration; independent projectile components; projectile applications; circular motion; relative frames and wind triangles. Use existing figure plan, verify current source before implementing. Preserve dimensions and meaningful graphical geometry; no solution leakage.
4. Author-assisted Manim and interactive batches only where instructional benefit is established. Static-first tabs; realistic assets separate from scene code; native direct render commands; author accepts renders before integration. Prefer custom JS/oPhysics over PhET.
5. Integrate checkpoints, Watch and Explore; verify actual book widths with both sidebars, compact right controls, legend above graph, value/unit together, responsive wrapping and collapsed math notes. Exact candidate hashes may deploy after strict checks; retain restoration hashes until author acceptance.
6. Final hosted review, registry reconciliation and v1.4.00 milestone. Keep README user-facing; minor releases cumulative changed-files, milestone full-source plus delta. Explicit publication authorization only after successful build/deploy and exact commit verification.

## Open maintenance backlog
Inherited source candidates and rendered-link warning, six local test skips, independent pinned build/parsed reading review, Chapter 1 interactive compliance and deferred CalculusGuide links. Do not reopen accepted chapters automatically. Use the current source inventory, not stale historical counts, when comparing reading metadata.
