# Reading metadata

## Current milestone — v1.3.00

See [milestone acceptance](CHAPTER03_MILESTONE_v1.3.00.md) and [Chapter 4 handoff](CHAPTER04_HANDOFF.md). Earlier release-specific status and next-step statements are historical. Preserve accepted source and output hashes; narrowly authorized candidates may deploy for hosted review, but final acceptance is required for milestone publication. Figure typography targets are conditional on clearance and geometry preservation. Responsive code presentation uses width-dependent argument-boundary wrapping, not source reformatting. Preserve original copied code and the persistent Wrap icon preference. No blanket font changes or retrospective science edits.


## Refreshed v1.1.06 — accepted reading metadata (2026-12-23)

Author explicitly accepted all eleven rendered criteria: Chapter 2 conceptual reading 35 min; example study 45 min and 13 examples; native line absent; placement below title; desktop two columns; mobile stacking without overflow; light/dark readability; Chapter 2 revision date; unknown dates omitted; Preamble/movie reviews unaffected; existing examples, figures and computational outputs preserved.

Final semantic acceptance .25.08 and hosted publication acceptance .26.01 precede author visual acceptance .27 and main verification .27.01. Main run 138999918351, checkout and Pages build commit 8816ff6270f2122f60fa21e3f4fa8bb4d6cd07f7, reported successful deployment at 2026-12-23 21:31:47 UTC. Main rendered gate: 14 complete parsed comparisons and exact published fragments; excluded pages unchanged in scope. Minor release: no tag or GitHub Release. Predeployment validation reported 38/38 Python tests, 180 examples and 28 estimates; main gate independently passed. Tree equivalence between validation and main commits is not established by logs alone.

Current policy: parsed document structure authoritative, source classifier preflight; explicit instructional categories precede media; mixed containers retain instructional prose. Rates 150/120 words per minute, ceiling to five minutes. Explicit revision registry only; unknown dates omitted. Exactly one responsive HTML component per active chapter, native source metadata retained, excluded pages untouched. Preserve publication gates and dependency pins. Historical audit-only and pending-acceptance entries below/above describe prior stages, not current policy.

Consolidation authorized by author. Next: v1.1.07 textbook figures, begin read-only inventory against FigurePlans/02-vectors.md and current notebook, then bounded figure batches with provenance, native numbering, caption-first static figures and responsive optional interactives. Preserve accepted worked examples and all other chapters. Remaining sequence v1.1.08–10 figures, .11–12 interactives, .13–14 integration, .15 final acceptance, v1.2.00 milestone. Two inherited Sphinx warnings, 21 source candidates and one Chapter 10 rendered link candidate remain maintenance backlog. No push or deployment performed by this consolidation.


Independent reading before class is conventional university preparation. Reading, classroom instruction, worked-example study and independent problem solving are complementary activities, not a flipped-classroom designation.

## Classification contract

Count conceptual prose, definitions, derivation explanations, formal captions and common-mistake explanations separately from worked-example problem and solution prose (including Verification prose). Exclude checkpoints and answers, assignments, reference sections, code, saved outputs and multimedia from both reading estimates. Count exercise directives, not heading spelling. Count prose words only; code lines, output records and media blocks are separate inventory units. Mathematical expressions are not prose words; no equation-time penalty is established. Do not count build-date or word-count substitutions. Supplemental Review is classified as reference pending author review.

## Implementation status

v1.1.06.22 provides an offline source classifier in `_ext/etamu_reading_metadata.py`, suitable for invocation during a future build step, not yet registered as a Sphinx extension. Run `python _ext/etamu_reading_metadata.py` for the fourteen TOC-selected chapters. The checked-in `reading-classification-audit.json` contains provisional counts and cell-index diagnostics. Nested MyST fences are handled by a source stack; legacy implicit closures are flagged, not silently treated as valid MyST. This is not a parsed MyST doctree audit. Sphinx, Docutils and MyST Parser are unavailable locally; compare against parsed nodes before publishing estimates. Source heuristics can misclassify legacy prose, HTML, math and multimedia wrappers; media block counts include nested containers and are not unique activity counts. No notebook edits are authorized to repair these issues in this pass.

## Approved bounded roadmap

- 1.1.06.22: classification prototype and inventory.
- 1.1.06.23: parsed-structure validation, estimation and chapter revision dates; provisional rates 150/120 words per minute, upward five-minute rounding.
- 1.1.06.24: responsive accessible metadata presentation.
- 1.1.06.25: all fourteen chapter integration and preservation audit.
- 1.1.06.26: cumulative deployment candidate relative to consolidated 1.1.06.
- 1.1.06.27: hosted acceptance after deployment.
- Refresh consolidated baseline after acceptance, then resume 1.1.07 figure development.

Do not replace native metadata or register a build hook until integration is verified. Preserve strict deployment gates and accepted content.

## v1.1.06.23 estimation contract

Use `estimate_minutes` with configurable conceptual/example rates (150/120 defaults), upward rounding to five minutes, zero for zero words. Invalid rates and dates fail explicitly. Run `python _ext/etamu_reading_metadata.py --conceptual-rate 150 --example-rate 120 --increment 5`. The JSON inventory includes estimates and nullable revision dates. The explicit `chapter-revision-dates.json` registry uses TOC-relative paths and ISO dates; update only on verified chapter source revision, not rebuilds or shared styling changes. Chapter 2 has an author-confirmed December 23, 2026 revision; other dates remain unknown rather than inferred from ZIP timestamps or build time. Omit unknown dates in future UI.

Nested exercise directives inherit excluded parent categories rather than overriding them. The fourteen existing prose counts are unchanged. The 21 legacy diagnostics comprise 20 implicit code closures (Chapter 4 and Chapter 10) and one implicit directive closure (Chapter 5). `reading-legacy-fence-audit.json` records CommonMark token spans from the flagged cells. CommonMark treats outer directive fences as opaque; this evidence cannot establish MyST rendering validity. Approved MyST Parser 3.0.1, Sphinx and Docutils are unavailable; installation attempt failed. Full parsed-document comparison remains required before publication. No dependency changes or build hook registration.


## v1.1.06.24 — Responsive reading metadata

Responsive inert HTML renderer using approved estimates, scoped neutral theme-aware CSS, decorative hidden SVG icons, two-column desktop and stacked narrow layouts, zero-example handling and optional semantic revision date. Existing chapter metadata and build hooks unchanged. 24 Python tests, 36 reading component browser fixtures, 12 example background and 8 equation spacing fixtures passed. Full parsed MyST validation remains a publication gate; no generated-page or hosted acceptance. Next: 1.1.06.25 integration; cumulative deployment 1.1.06.26.


### v1.1.06.25 — Audit-only build integration

Registered the reading metadata extension. The HTML build-finished hook inventories the fourteen TOC chapters and writes `_build/reading-parsed-audit.json` with independent parsed/source count comparisons and diagnostics. Preamble and movie reviews are excluded. Native metadata remains intact; publication is disabled pending actual approved-dependency MyST/Sphinx validation and semantic review of discrepancies. No notebook, CSS, dependency or deployment workflow changes. v1.1.06.26 remains conditional on validation; no deployment authorized here.


## v1.1.06.25.01 — Non-deploying parsed validation

Manual non-deploying validation workflow on non-main branches, Ubuntu 24.04/Python 3.11 and unchanged requirements. Exact commit provenance, full build, existing rendered gates, strict fourteen-chapter audit completeness and native metadata preservation; retain diagnostics even on failure. Differences require semantic review; publication remains disabled. Local: 28 Python tests (27 passed, one Docutils skip), three JS suites (6653 science assertions), source 14 chapters/21 inherited/0 new, browser fixtures 36 metadata/12 backgrounds/8 spacing passed. Hosted build not run; local Sphinx unavailable.

### Hosted procedure

Create a dedicated branch from consolidated v1.1.06 (e.g. reading-metadata-validation). Apply the cumulative ZIP at repository root and push only that branch. Do not merge or push to main. GitHub requires workflow_dispatch workflows to exist on the default branch before manual dispatch is available. Push to reading-metadata-validation to trigger validation automatically without default-branch registration. Do not push the validation package to main. Retrieve reading-parsed-audit-<commit> and optionally reading-validation-<commit> from the dedicated workflow run. A successful run confirms completeness, not semantic accuracy. Review all discrepancies before enabling publication.


## v1.1.06.25.02 — Revision registry reliability

Hosted run 138960160877 failed in the build-finished hook because Design/chapter-revision-dates.json was absent. The prior cumulative ZIP already contained the registry; the cause of its absence in the hosted checkout is unconfirmed. Preserve the registry and treat only FileNotFoundError as unknown dates. Reject malformed JSON, non-object registries, duplicate keys, unknown chapters and invalid dates with path-specific diagnostics. Audit-only publication remains disabled. Local: 30 Python tests (29 passed, one dependency skip), 14 chapters/21 inherited/0 new source candidates, three JS suites/6653 science assertions, 36 metadata/12 backgrounds/8 spacing browser fixtures passed. Sphinx unavailable; hosted parsed comparison and rendered gates remain pending. Next: non-deploying hosted validation and semantic review (v1.1.06.25.03).

## v1.1.06.25.03 — Diagnostic artifact correction

Hosted v1.1.06.25.02 build succeeded (two Sphinx warnings); uploaded logs and book-validation archive confirm missing parsed audit retention, 21 inherited source candidates, zero new, and one rendered link candidate. Chapter 1 unresolved MyST targets dimensional-analysis and unit-conversion; Chapter 10 fixed-axis-rotation.html | iframe_figures/figure_2.html. Defer these maintenance findings. Dedicated validation now triggers on pushes to reading-metadata-validation and retains manual dispatch restricted to that branch. Require nonempty parsed audit and a separate required artifact upload (missing file is an error); retain combined diagnostics even on failure. Main pages.yml unchanged. Publication remains disabled pending semantic review. Next: v1.1.06.25.04 hosted parsed audit review.


## v1.1.06.25.05 — Semantic classification refinement

Hosted v1.1.06.25.03 audit (commit d0b5f8cb0c86bd5f5b9ac61dbe459eac571ec1e8) retained in Design/reading-hosted-review-v1.1.06.25.03.json; both artifact copies match. Fourteen chapters, 180 examples agree. Chapter 4 Reference Frames is required instructional prose: narrow reference heading recognition to explicit Reference: or Supplemental Review. Recognize spaced Khan Academy and embedded media in admonitions/tabs; retain ordinary figure captions and exclude raw markup. Parsed evidence records ancestry, classes, line, reason, category, text and word count; validator requires evidence and reconciles prose totals. Raw HTML captions remain excluded; source/parsed differences require hosted review. Parsed structure proposed authoritative after acceptance. Audit-only; no publication. Local 34 Python tests (32 pass, two Docutils skips), 3 JS suites/6653 science assertions, 14 chapters/21 inherited/0 new. No local Sphinx build or browser rerun (CSS unchanged). Next v1.1.06.25.06 hosted semantic review.


v1.1.06.25.07 — Classification precedence correction. Record partial acceptance of .25.06: hosted .25.05 build and fourteen semantic comparisons passed; Chapter 4 Reference Frames restored (275 words), but Chapter 5 lost one example and 415 words and Chapter 14 lost 39 instructional words. Explicit exercise classification precedes multimedia; dedicated provider wrappers and media-only containers may exclude prose, mixed instructional containers retain prose and standalone recognized video attribution is excluded. Chapter 6 Flipping Physics descriptions account for 32+37 words; responsive-video captions are raw HTML and remain outside prose counts. Exact per-chapter baseline totals 180 examples, checked for source and parsed counts. Baseline changes require explicit review when instructional examples change. Preserve audit-only mode, rates, registry, notebooks, CSS, dependencies and workflows. Parsed structure remains proposed authoritative after hosted acceptance. Next .25.08 hosted semantic review; no publication yet.


## v1.1.06.26 — Reading metadata publication candidate

v1.1.06.26 — Reading metadata deployment candidate. Final .25.08 semantic acceptance recorded from hosted .25.07 commit 21ad1ba66918c6deb4fa3819036aa4e447e6d75c: 14 chapters, 180 examples, 72,772 conceptual words, 66,038 example words, 1,010 multimedia words. Parsed document structure authoritative; source classifier preflight only. HTML doctree-resolved hook replaces exactly one native metadata paragraph per active chapter; source notebooks unchanged. Parsed estimates and exact rendered fragments checked on both validation and Pages workflows; Pages deployment restricted to main. Rates 150/120, five-minute ceiling, explicit revision registry unchanged. Hosted publication and visual acceptance pending; use validation branch first. No deployment or consolidation authorized.

## v1.1.08 acceptance status

The combined v1.1.07–08 figure cycle is accepted; see CHAPTER02_FIGURE_ACCEPTANCE.md and VERIFICATION.md for provenance and limitations. Existing permanent rules remain in force. Earlier pending acceptance statements for these two cycles are historical. Next figure work: v1.1.09, baseline Figures 2.10–2.14.
