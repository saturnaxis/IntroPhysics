# v1.4.00.02 — staged development preview

Baseline 7be37b514b01c0ca8c9a0e387b3e7c7fa5467954. Public VERSION remains 1.4.00. Development pushes build a non-publishing artifact using the existing strict checks. Preview configuration is applied only after source validation. No Pages permissions or deployment jobs are granted. Production workflow remains unchanged.

The assembly helper preserves every production file outside the reserved preview directory and requires preview provenance. Live publishing is intentionally gated on author authorization and verified Pages configuration. Before activation, use a single shared publisher concurrency group, trusted production artifact or generated gh-pages baseline, verify exact source and latest branch heads, and retain production bytes on preview updates. Never deploy a preview-only artifact. Main workflow must be coordinated before activating publishing, since its current whole-site deployment would erase preview. No administrative changes or live deployment authorized.

Next: validate artifact and assembly, obtain explicit authorization for publishing and necessary main workflow changes; then complete .03 caching and .04 promotion acceptance. No additional infrastructure subrelease required.

Hosted run 52838377516 passed book build and rendered checks but failed identification on index.html. Corrective implementation handles omitted closing tags, preserves redirect targets and adds focused HTML/assembly tests before the next build. Publishing remains disabled pending successful hosted evidence.

## v1.4.00.02 closure — 2026-12-30

Accepted. Corrective preview run 52839169660 succeeded at 23bb3203ed651e549db34c488a31805006272e5f; preview artifact 18276218989. Main publisher dcdee92f02f9417f290bc781596b38f3330123bd, run 52840596516, successfully assembled exact production artifact 18275002722, passed production fingerprint gate, deployed Pages and retained generated site at 5c1be97939bea55e7c06649b6b4392efd6ad9961. Milestone job skipped. Author explicitly confirmed production homepage, preview identification and preview-scoped chapter navigation. Public VERSION remains 1.4.00. Branch protection, subsequent update and failure-isolation rehearsal remain within planned v1.4.00.04; validation profiles and caching remain v1.4.00.03. No official release. Closure documentation only.

## v1.4.00.03 implementation

Development uses execution-only Jupyter Cache, exact dependency and tracked execution-input fingerprint (no broad restore prefix), clean HTML rendering and existing strict source/rendered checks. Notebook code changes invalidate the entire execution cache conservatively; prose-only notebook edits can reuse it. All JS science suites run on preview. Separate PR promotion workflow uses clean execution, final registry and core Python/JS suites; browser matrix and required-check enforcement remain outstanding. Cold/warm timing recorded in artifact; baseline production mean 253 s, median 268 s. No performance claim until measured. Existing publisher unchanged.

Cold run 52842018833: cache miss and save confirmed; build 117 s, workflow 175 s. Previous preview 252 s. Added cache regression under Design (excluded from execution key to preserve warm benchmark), fail-fast loops and promotion browser suite invocation. Warm benchmark pending. Browser coverage requires hosted execution and any fixture corrections before acceptance.

Warm run 52842848456 passed: primary cache hit, cached notebooks across 14 chapters, build 40 s versus cold 117 s, job 104 s versus cold 171 s. Draft PR #2 promotion run 52842999739 failed obsolete branch-condition assertion in test_reading_validation; updated test to recognize exact main ref and verify workflow_run success and same-repository gates. Browser validation still pending.

Promotion run 52843479471 passed the corrected publisher gate but exposed a Python 3.11 f-string syntax error in milestone_archive.py. Corrected quoting only; archive validation semantics unchanged. Browser and clean promotion build still pending.

Browser run 52844651070 passed all selected Python/JS and cache tests; compact browser failure at 320 light remains unresolved (all CSS/JS requests HTTP 200; favicon only 404). Milestone records distinguish author-accepted mobile addition layout and outstanding independent embedded checks. Explicit inventory runs 10 current standalone suites and four embedded activity batches, collects failures, uses installed Chromium, propagates embedded errors. Five historical fixture-dependent scripts are preserved and explicitly block closure pending reconciliation; no assertions relaxed. This diagnostic runner intentionally fails closed until historical coverage is resolved.

Run 52846086497: 11/14 browser invocations passed, including all 32 synthetic embedded cases. Compact layout and I01 horizontal overflow remain genuine unresolved assertions; I01 diagnostic now records viewport and overflowing elements. Projection test expected obsolete .48; accepted .05.03 correction requires .70, now asserted, plus computed contrast >=3 and opaque vector layering via projection053. Five historical fixture scripts remain explicitly blocked; no coverage waiver. No instructional assets changed.

Run 52847168603: 13/15 passed, projection contrast 3.429 light / 3.691 dark. I01 768px scrollWidth 772; author explicitly authorized extending existing compact typography breakpoint from 760 to 900px. Exact original registry hash verified; only breakpoint changed, prior hash retained. Current HTTP consistency suite ported from .05; both historical consistency scripts retained. Added existing full-circle mouse and mouse/touch precision suites with portable Chromium. Historical fixture reconciliation remains blocking until coverage is verified; compact layout assertion unchanged. No production changes.

Run 52848586423: I01 20/20 passed; 21/22 browser invocations passed. Ported remaining historical direct, limits and performance scripts to current HTTP assets; original scripts retained. Historical consistency coverage replaced by current consistency; historical comparative timing is evidence only, current mutation/time measurements retained. Compact layout now checks nonoverlapping placement (including stacked), nonnegative hint clearance, no overflow and unchanged 44px control height. Any remaining accessibility failure blocks promotion. Clean rendered validation pending.

Run 52850421556: 24/25 invocations passed, all current historical replacements passed; 100 component updates 29.1ms, zero added/removed nodes. Compact test now explicitly exercises both pointer modes, verifies media query, retains 44px coarse-pointer targets and accepted fine-pointer minimums (28 range, 36 other). No asset changes. Clean promotion build pending.

Run 52851823145: distance and addition pointer matrices passed; components 320 light touch failed height. Author authorized touch-only correction. Added activity-scoped coarse-pointer 44px minimum for numeric inputs and buttons; no model or graphics changes. Vector-components HTML was absent from file registry, so added exact corrected fingerprint and recorded prior source hash. Hosted verification pending.

## v1.4.00.03 closure

Hosted promotion run 52852901611, job 163614772051, accepted development source 667d7767f3086339ae6a08a578549d5c4eba6468: all 25 browser invocations, 48 compact pointer cases, I01 20 cases, final registry, source, scientific JS/Python, cache identity, clean build (four warnings) and rendered validation passed. Cold/warm evidence retained. Subrelease closed; public VERSION 1.4.00 unchanged. Draft PR remains unmerged. Next: v1.4.00.04 promotion/isolation acceptance per existing roadmap. Closure documentation only; tested source is the parent commit.
