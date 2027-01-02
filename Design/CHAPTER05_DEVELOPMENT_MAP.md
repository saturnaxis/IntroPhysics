# Chapter 5 development map — Newton's Laws of Motion

Author-approved scope, 2026-12-30. Baseline cb05b6f4dffc62cc1ef01408dee9541f77f6183f. Public VERSION 1.4.00; target milestone v1.5.00. Preserve nine sections, 16 examples, 29 figure references, 14 checkpoints, 8 video placements, 15 assigned problems, earlier chapters, registry, all 25 comprehensive browser invocations, caching and strict publication gates. Use protected development and hosted preview; explicit approval for promotion and release.

| Release | Scope |
|---|---|
| v1.4.01 | Read-only inventory and approved roadmap |
| v1.4.02 | Editorial corrections, Work Smart Not Hard tip, symbolic encoding demonstration, system loop; hosted acceptance pending |
| v1.4.03 | Audit 13 draw_fbd definitions, canonical function, tutorial and starter notebook, acceptance |
| v1.4.04 | All 16 worked examples, symbolic-first audit, FBD and numerical verification |
| v1.4.05 | Checkpoints, Watch, reading metadata and assignment instructions |
| v1.4.06 | CollegePhysics media reuse |
| v1.4.07 | Remaining force, inertia and third-law figures |
| v1.4.08 | Common forces, coupled systems, incline normal-force correction and visual problem-solving sequence |
| v1.4.09 | Reused animation and justified new inertia animation; other animations optional; pulley deferred |
| v1.4.10 | Five activities: FBD builder with Python code, net force, system boundaries, incline, Hooke's law; remove PhET |
| v1.4.11 | Hosted responsive and instructional verification |
| v1.4.12 | Final scientific, pedagogical and computational acceptance |
| v1.4.13 | Unit 1 worked-example verification audit, bounded corrections and clean-preview acceptance |
| v1.5.00 | Protected milestone promotion and Chapter 6 handoff |

## Donor assets

CollegePhysics Chapter 3, source Chapter04/dynamics.ipynb: skater-forces.png, skater-fbd.png, skater_force_motion.gif (Figure 5.1 tabs); FBD_diagram.png (5.2); FBD_3rdLaw_diagram.png (5.12); Normal_force_diagram.png (5.16). Retain shared incline artwork. Verify donor commit, provenance, checksums, scientific geometry, licensing and accessibility before importing. Do not mistake remote OpenStax images for original donor artwork.

## v1.4.02 scope and acceptance

Changed Markdown cells 3, 5, 20, 22, 44, 47, 48, 52 only. All code cells, stored outputs, assignments, figure labels and assets preserved. Correct inertia description, mismatched simulation heading, coupled-block reference, relative friction wording, tightrope caption and unclear force-resultant wording. Introduce external memory, symbolic encoding and a symbolic-first incline demonstration; reinforce the loop in 5.7. Defer computational incline correction to figure pass, canonical function to v1.4.03, full example audit to v1.4.04, actual media and interactive integration to later releases. Hosted validation and author rendered acceptance pending. No production promotion.


## v1.4.02.01 — Equation alignment correction

v1.4.02 hosted technical acceptance: focused run 52873632487 and publisher 52873821860 passed; exact preview SHA verified, notebook cache hit, 31-second build, all 27 production fingerprints unchanged. Author approved six instructional criteria: instructional voice, external-memory explanation, symbolic compression analogy, problem-solving loop, inclined-plane demonstration, and student draw_fbd expectations. Rendered presentation remains pending after author identified four left-aligned equations. Convert only those four standalone blocks in cell 3 to native unnumbered align* environments, consistent with Chapters 1–4; preserve existing multi-line align* block and all equation bodies, prose, code, assignments and assets. No global CSS change. Corrective hosted validation and visual acceptance pending. Next v1.4.03.01 after acceptance.


## v1.4.03.01 — Canonical draw_fbd inventory and interface proposal

v1.4.02.01 closed: author explicitly approved all seven criteria; focused run 52875106046 and publisher 52875348233 passed, exact SHA 52c2af6517addf8d26dcccbd8563254cc9e60d12, 37-second build with cache hit, all 27 production fingerprints unchanged. Generated HTML verified all five align* blocks. Public VERSION 1.4.00.

Inventory (zero-based cells): 7 car, 11 mower, 13 comparison, 15 rocket, 18 soccer, 28 stone, 34 cart combined, 36 cart reduced, 40 incline, 42 skier, 49 stacked blocks, 51 contact, 53 pulley. Five signatures: basic (7,11,13,18,28); chain_label (15,34,36); colors (40,42,51); colors/offsets (53); colors/offsets/label_offsets (49). Existing differences include fixed/autoscaled limits, marker placement, label data/point offsets, axes visibility, chain arrows, colors and hidden global x_hat dependency in cell 49. zip silently truncates mismatched lists. Cell 40 normal magnitude mismatch; cell 42 triples friction for display; cell 18 components and resultant must not be counted together; cell 53 independent panel scales; cell 11 resultant-only diagram; cell 15 chain is vector addition rather than ordinary FBD. Defer figure-specific corrections to approved example/figure phases.

Proposed student API draw_fbd(ax, forces, labels, note='', *, colors=None, offsets=None, label_offsets=None, limits=None, show_axes=False, scale=1.0). Actual force vectors in N, uniform positive scale only; equal aspect; origin-centered arrows; explicit optional display offsets and point label offsets; no global variables, no mutation, no figure creation/show, no implicit summation. Keep coordinate overlays and vector addition separate. Legacy positional fifth argument is ambiguous (chain_label versus colors); preserve old definitions until individually migrated, support explicit keyword compatibility or adapters, do not claim identical output from new defaults. Validate finite Nx2 vectors, lengths, colors, offsets, positive scale; zero vectors omit arrow with documented behavior; limits include tails/tips and label clearance; shared limits for comparable panels. Test endpoints, signs, ratios, zero, diagonal, invalid inputs, repeated forces, offsets, shared scales, axes and label bounds; test independent execution and no mutation; numerical equilibrium, third-law and incline checks; preserve existing stored outputs until authorized figure migration. Student plotting convention explicit figure/add_subplot, rcParams font.size 20, no title. Proposed bounded phases .03.02 helper and tests, .03.03 copyable tutorial/starter notebook, .03.04 hosted acceptance; migration in .04 and figure phases with author approval. No implementation authorized yet. Documentation-only inventory; no infrastructure change.


## v1.4.03.02 — Canonical draw_fbd implementation

Author approved all seven interface decisions. Added Chapter05/draw_fbd.py and tools/test_draw_fbd.py; nine headless regression methods cover geometry, zero vectors, offsets, shared limits, invalid inputs, mutation, rendered labels, incline and equilibrium/third-law examples. Added one invocation to existing focused scientific regressions; no new workflow or browser invocation. Limits and label offsets are explicit; automatic placement is not a general collision solver. Legacy definitions and outputs untouched. Hosted acceptance pending. Tutorial and starter notebook deferred to v1.4.03.03. VERSION remains 1.4.00.


## v1.4.03.02.01 — Source formatting correction

Author reiterated existing Python style requirements: single physical lines for function declarations, calls and dictionaries regardless of length; responsive wrapping is presentation only. Apply existing Python, worked-example, chapter revision and permanent design guides before each Chapter 5 change. Flatten continuation lines in the new helper and tests only; no algorithm, notebook, asset or workflow changes. Hosted acceptance pending.


## v1.4.03.03 — Student draw_fbd tutorial and starter notebook

v1.4.03.02.01 hosted acceptance: preview 52880360617, publisher 52880764999, nine tests passed, 125-second build with new cache saved, exact SHA 45def52e9df6438e3779606aee147242b413a359, all 27 production fingerprints unchanged. Added downloadable self-contained docs/draw_fbd_starter.ipynb (excluded from book navigation/build by existing docs exclusion), linked from existing FBD section Markdown cell 47 only. Copyable helper matches canonical source; symbolic-first sliding-block example, explicit 20-point plotting, numerical verification and reuse guidance. Cleaned two incidental spaces; added tenth regression method executing all starter code cells, checking source parity, numerical output, font, label bounds and vector endpoints. No legacy code/output, assignment, artwork, registry, workflow or VERSION change. Hosted execution and download/render acceptance pending; no local Python execution via connector. Next v1.4.03.04.


## v1.4.03.04.01 — Colab notebook accessibility

v1.4.03.04 technical acceptance: focused run 52881788158 and publisher 52882309909 passed, ten tests in 0.454 s, 172-second build with new cache saved, exact SHA ea911f2c90ba7273f1bb72064cb5beae14b2eaee, all 27 production fingerprints unchanged; published download byte-identical. Author requested Colab accessibility refinement before final visual acceptance. Add official badge and File → Save a copy in Drive instructions in Markdown cell 47 only. Source link targets main; existing preview identification rewrites only the exact starter href in Chapter05/newtons-laws.html to development. Add scoped regression to existing preview tests. No new workflow, dependency, authentication, or infrastructure; direct download retained. Starter and canonical Python unchanged. Conservative cache identity may change because existing preview tool/test changed. Hosted verification and author visual acceptance pending. VERSION 1.4.00.


## v1.4.03.04.02 — Final canonical FBD and Colab acceptance

Author explicitly approved all six final visual and instructional criteria, including original tutorial and canonical helper requirements. Accepted source 1fa851c7e99fd3fc07d919f6dde77265ebaafe53; focused run 52883710803 (22 steps, three preview tests and ten FBD tests passed, 164-second build, new cache saved); publisher 52884208238; retained gh-pages fad61cfedb22a381b9741a46940bd345d075b824. Exact preview SHA, official badge markup, development href, production-default source href, Drive-copy instructions, byte-identical download and all 27 production root fingerprints verified. Known stale development label unchanged. No production promotion.

## v1.4.04.01 — Read-only worked-example inventory and proposed migration

All 16 examples retain five stages. Markdown/native code indices: 6/7 car equilibrium; 10/11 mower; 12/13 comparison; 14/15 sled; 17/18 soccer; 19/none car mass; 20/21 several forces; 27/28 stone; 32/none stationary package; 33/34 cart 1; 35/36 cart 2; 41/42 skier; 44/none tightrope; 48/49 stacked blocks; 50/51 contact; 52/53 pulley. Three fenced verification blocks need native cells; 12 example legacy helpers plus separate cell 40 helper. Consulted Python, worked-example, revision, permanent design and chapter map guides. Proposed .02 examples 1–3; .03 examples 4–7; .04 examples 8–11; .05 examples 12–13; .06 examples 14–16; .07 cumulative hosted and author acceptance. Each batch requires approved scope, exact source/outputs comparison, independent execution, numerical and graphical verification, focused preview and author visual review. Distinguish resultants/decomposition from physical forces, retain schematic units where no magnitudes supplied, common scales for comparisons, no invented problem data, preserve full precision, native visible verification, single-line calls and explicit 20-point Matplotlib construction. Keep cell 40 incline normal-force correction in figure phase unless separately authorized. Canonical helper reuse strategy requires approval; avoid hidden network imports and repeated helper definitions. No migration authorized or performed; documentation-only record, VERSION 1.4.00.


## v1.4.04.02 — Equilibrium and introductory force comparisons

Author approved seven migration criteria. Scope: examples 1–3, original cells 7, 10, 11, 12, 13 only. First verification cell contains exact canonical helper source before use; subsequent migrated comparison reuses it. Later legacy definitions remain temporarily and will be removed in their authorized batches. Mower symbolic-first derivation and separate resultant diagram; car equilibrium and horizontal comparison use shared limits and representative arbitrary units, visible vector sums, 20-point typography with explicit restoration, single-line calls. Revised code outputs cleared to avoid stale graphics; hosted execution/render and author acceptance pending. Unrelated cells, outputs, assignments, assets, registry, workflow and VERSION unchanged. No local execution via connector.


## Development-only review markers — approved principle, implementation pending

Author approved a bounded exception to the preview infrastructure freeze: granular temporary review markers for changed instructional regions, removed after explicit acceptance. Keep notebook/source content clean. Use explicit Design/ACTIVE_REVIEW.json inventory (proposed), stable page/section anchors and bounded region identifiers; apply only to generated development HTML in existing preview_site.py identify after normal checks. Use standard-library HTML parsing with source-position edits, no full HTML reserialization, no automatic Git diff, no new dependency/workflow. Require unique exact targets, reject missing/ambiguous/unsafe paths and overlapping regions, preserve dropdowns/anchors/numbering, use theme-aware amber outline and small text label, no forced dropdown opening or layout shifts. Scope styling to marked preview pages. Empty inventory produces no review markup; accepted entries removed by normal development commit and fresh preview publication, not [skip ci]. Existing production build never calls identify; add fail-closed empty inventory and marker absence checks to existing comprehensive promotion and production validation paths, preserve all existing gates and 25 browser invocations. Test targeting, malformed inventory, removal, idempotence, light/dark and narrow layouts, production isolation and unchanged 27 production fingerprints. No implementation authorized yet; author approval required for exact design.

Chapter 5 sequence: v1.4.04.02.01 concise substantive mathematical narrative correction (first three examples only); .02.02 review-marker implementation and initial inventory; .02.03 hosted and author acceptance; .02.04 remove accepted markers and verify clean published preview; then v1.4.04.03. Retain public VERSION 1.4.00. No promotion or official release.


## v1.4.04.02.01 — Mathematical narrative refinement

Author approved all seven review-marker design criteria. Refined only Math stages in original Markdown cells 6, 10, 12: substantive concise physical reasoning, equations integrated grammatically, symbolic-first, native align environments. All code and outputs unchanged. Permanent clarification: avoid clauses that merely announce mathematical operations; equations form part of the physical argument. Pending review inventory (not yet executable): Chapter05/newtons-laws.html, three existing example section anchors, Math stage for each, plus native verification cells for all three from v1.4.04.02; lawnmower Verification prose and Comparing Forces Verification prose also changed in .02. Marker engine deferred to .02.02. No infrastructure changes. Hosted and author acceptance pending. VERSION 1.4.00.


## v1.4.04.02.02 — Temporary development review markers

Narrative run 52888456207 and publisher 52888652996 passed; exact preview SHA b06f14c and 27 production root fingerprints verified. Active inventory contains eight regions. Standard-library parser locates unique existing section IDs, direct solution stage boundaries and native code cells; inserts preview-only outlines and dropdown indicators without source reserialization. Fresh builds required for removal; duplicate, overlapping, missing and unsafe targets fail. Empty inventory and marker absence required in existing promotion and production build checks. No new workflows or dependencies. Hosted tests and author visual acceptance pending. Homework reference informs future student-level exposition and reproducible verification; private solutions not committed. VERSION 1.4.00.


## v1.4.04.02.04 — Accepted review marker removal

Author explicitly approved all ten final acceptance criteria for v1.4.04.02.03, including mathematical narrative, three worked-example diagrams and numerical verifications, all eight review regions, dropdown indicators, theme compatibility, responsive layout and student expectations. Accepted source 7889bed340cc67c1f82cf895e1b467aad3afc82c; focused run 52889983760 (22 successful steps, six preview tests, ten draw_fbd tests, eight regions, 147-second cold-cache build and saved cache); publisher 52890415987; retained gh-pages 6235bcc2da5c43cc70ef6da12705d024785e2390; exact preview provenance and 27/27 production root fingerprints verified. Published numerical outputs verified. Prior HTML comparison was not byte-identical due to build-generated script ordering and equation IDs; author visual acceptance now explicit. Removed all eight accepted entries from ACTIVE_REVIEW.json, retaining reusable marker engine and production guards. Normal CI-triggering commit; clean-preview hosted verification required before v1.4.04.03. No instructional, executable, artwork, assignment, registry, workflow or cache changes. VERSION 1.4.00. No promotion or official release.


## v1.4.04.03 — Newton's second law and vector calculations

Clean-preview acceptance: 52891425418 and 52891598121 passed; six preview and ten FBD tests, 31-second cache hit, zero markers, identical numerical streams, exact SHA 8d1f94e and 27 production fingerprints. Migrated only original cells 14/15, 17/18, 19 (new native code immediately following), 20/21. Concise physical Math and Verification prose; canonical FBD reuse for sled and several forces; separate thrust addition and soccer resultant projections; signed scalar mass verification; actual force proportions and 20-point plotting. Twelve active review regions. Changed code outputs cleared for hosted execution. All other cells preserved including accepted examples and assignments. Student expectations follow previously reviewed private homework reference; no private solutions committed. No workflow or engine changes. Hosted execution and author acceptance pending. VERSION 1.4.00.

### Verification presentation correction (same subrelease)

Hosted focused run 52892783084 passed on 09f5a5cda9b408a17f2a9e09ea2305e3c5baad97: six preview tests, one cache-key test, ten draw_fbd tests, Chapter 5 executed in 2.46 seconds, 120-second cold-cache book build, cache retained, twelve review regions. Publisher 52893182124 passed, downloaded exact artifact 18300730749 with matching digest, retained gh-pages a612bc149a3a8097e2f736353d8f9fd23a6290e0; comparison with the preceding retained commit shows 62 changed paths, all under preview/. Published numerical streams verified. Before author acceptance, correct incomplete print sentences, add physical quantities and units in comments, and explain analytical agreement; Several Forces displays guard digits rather than Python tie-to-even rounding of -8.25 to -8.2. No change to analytical solutions, diagrams, review inventory, other cells, public VERSION, or validation infrastructure. Consulted the current PHYS2425 homework template; the previously reviewed private reference was not independently reacquired. Fresh focused hosted validation and author review required for the corrected source.

### Author-directed visual preservation correction

Corrected hosted source bec083f33b9b1359d0ac0865111b432a025a3b21 passed focused run 52893934824 (six preview tests, one cache test, ten draw_fbd tests, 175-second build, twelve regions); publisher 52894449957 retained 9d89ac9988fc85af9bba92274ae9b68ce1ec7c60 with preview-only changes. Author rejected the redesigned sled diagram and directed preservation of the original style and minor code-only migration for the other examples. Restore the original single-panel schematic and all four tip-to-tail thrust vectors with the canonical helper's explicit offsets, original illustrative lengths, visible friction and force-sum note; label it not to scale in Verification prose. Restore the soccer ball's original resultant/component arrow geometry, axes, note and plot dimensions, explicitly distinguish components from separate external forces; restore Several Forces to its original calculator-style code without the added graphic. Retain Mass of a Car native signed scalar verification and guard digits for Several Forces. Preserve numerical physics, all Math and Problem text, unrelated cells and original artwork, review inventory, helper API, workflow, registry and VERSION. Apply the visual-preservation rule to later example migrations. Fresh hosted and author acceptance required.


### v1.4.04.03.01 — Mathematical presentation and persistent preview identification

Apply compact equation grouping and decimal notation to the current four-example batch. Preview-only sticky provenance header and existing footer use the active review revision and exact tested SHA; production assembly unchanged. Retain twelve review regions. Hosted and author acceptance pending.


### v1.4.04.03.02 — Targeted preview regression coverage

Author explicitly approved all nine v1.4.04.03.01 visual criteria. Preserve notebook and review inventory unchanged. Introduce independent Design/DEVELOPMENT_VERSION provenance and executable header markup, version validation and production isolation assertions in the existing preview suite. Browser scrolling, zoom, theme and numerical boundary coverage remain outstanding; do not claim comprehensive acceptance. Prior published provenance verified at 31474b9398c422e935cdc25a57b6ac9d76e343e2; 62 changed paths all under preview/; publisher logs and fingerprint count not independently retrieved.


### v1.4.04.03.03 — Final presentation regression coverage

Add numerical notation boundary policy tests, empty-review provenance and production exclusion fixture, and 18 Chromium rendered-preview cases covering viewport, CSS zoom, theme, deep links, scrolling and header link hit testing. Existing comprehensive invocations unchanged. Hosted acceptance pending. CSS zoom is a layout stress test, not native browser zoom; contrast and navigation overlap need further checks. Prior publisher logs unavailable through source-SHA lookup; retained site comparison verified 55 preview-only changes and unchanged graphical paths.


### v1.4.04.03.04 — Clean-preview acceptance

Author approved all nine presentation criteria for v1.4.04.03.01. Hosted v1.4.04.03.03 acceptance: exact source 1645f02c0e5ebc5d1b30f2b911e9e1c91c81df5e, run 52992372212, 8 preview tests, 10 FBD tests, 2 presentation tests, 18 Chromium cases passed; 12 rendered regions. Published commit e2f0b5a5427698220c153c0289be1c2f17914ee8 matched source provenance, 15 unchanged Chapter 5 image references, zero changed image paths, 55 preview-only changed paths. Publisher logs and 27 fingerprint evidence remain unavailable; no comprehensive milestone acceptance claimed. Clear accepted regions, retain persistent preview header, and require clean rendered output whenever inventory is empty before artifact upload. No instructional or graphical changes. Hosted clean-preview acceptance pending.


## v1.4.04.04 — Weight, third law and system boundaries

Prior clean-preview acceptance: source 26935b78f47728e72614375bb47949f37d3169c2, run 52993898450, 8 preview, 2 presentation, 10 FBD and 18 Chromium cases passed; 28-second cached build; retained site 837583fa53d8b1f95103f63e3070a8f5de9220ce, zero review regions, 15 unchanged graphical references, 13 unchanged numerical blocks, zero production paths changed. Publisher logs and 27 fingerprints deferred to milestone acceptance. Author approved all seven implementation criteria for examples 8–11. Revised Math and Verification only, three legacy helper migrations retaining schematic geometry, native package equilibrium verification without unsupported scale force balance, stone 208 N graphical annotation, cart 52.5 N guard digits and 53 N final. Twelve review regions. Hosted and author acceptance pending; no infrastructure or public VERSION changes.


### v1.4.04.04.01 — Explicit force summation

Author requires the Math sections to emulate the introductory seven-step problem-solving loop, with one equation line per component including signed forces, mass–acceleration and zero conditions. Permanent design constraint added. Revised only Math sections of examples 8–11; all code, outputs, figures and other notebook cells unchanged from 0d78fec2d108af95e2f2459814c4b852a7a2244c. Retain twelve active review regions for the unaccepted batch. Earlier accepted examples remain protected pending author-approved corrections; sled lacks explicit vertical balance, soccer uses vector rather than explicit component equations, mass example lacks explicit summation, parked/moving car uses vector equilibrium, Several Forces already complies. Hosted and author acceptance pending. Publisher evidence remains deferred to milestone acceptance.


### v1.4.04.04.02 — Earlier example force-summation compliance

Author explicitly approved Math-only corrections to six previously accepted examples: Newton's First Law car, lawnmower, comparing forces, sled, soccer ball and mass of a car. Both component equations now appear for each modeled case, using one line per component and explicit zero conditions. Given resultant components are used without inventing individual forces. Symbolic solutions and substantive reasoning retained; all numerical answers unchanged. Several Forces already complies and is untouched. Source cell comparison confirms only cells 6, 10, 12, 14, 17 and 19 changed, Math sections only. Retain twelve pending review regions and add six Math-only regions (18 total). No workflow, graphical, code or public VERSION changes. Hosted and author acceptance pending; publisher fingerprint evidence deferred to milestone acceptance.


### v1.4.04.04.03 — Student-facing verification and independent checking

Author approved Verification prose-only revisions across all eleven migrated examples and permanent design constraint. Source comparison confirms only Markdown cells 6, 10, 12, 14, 17, 19, 21, 28, 33, 35, 37 changed, Verification prose only. All Math, Python, outputs and figures unchanged. Eight numerical checks recompute from original data; three qualitative checks (Newton's First Law car, Comparing Forces, Stationary Object) use representative forces selected to illustrate equilibrium or acceleration and are not independent quantitative tests. Lawnmower's reconstructed force is an algebraic consistency check, not independent evidence, but its initial acceleration is independently recomputed. No numerical cell copies analytical intermediate values; no code correction required for arithmetic independence. Qualitative examples could be extended to test alternative force choices if author requests; no code changes authorized here. Retain eighteen pending review regions and add seven Verification-only regions (25 total). Hosted and author acceptance pending; all workflows and public VERSION unchanged; publisher evidence deferred to milestone acceptance.


## v1.4.13 — Unit 1 verification consistency audit (planned)

Author requested a retrospective audit following the permanent student-facing verification constraint introduced in v1.4.04.04.03. Schedule after Chapter 5 final acceptance and before v1.5.00 milestone promotion, without interrupting current Chapter 5 batches. Confirm Unit 1 boundaries from the actual book TOC (expected Chapters 1–4; include any other Unit 1 worked examples identified there). Audit every worked example against the permanent verification principle: recompute from original data without copying analytical intermediates; compare at appropriate precision; use two or three natural sentences (never four or more) explaining the computational approach, comparing and synthesizing results and conveying confidence or limitations; vary openings and include useful function explanations or analytical pitfalls where appropriate; distinguish qualitative illustrations, arithmetic checks and model validation; avoid instruction-oriented troubleshooting, developer-facing summaries and boilerplate. Inventory exact notebook, section anchor, cell, existing prose/code, deficiency, proposed correction and protected assets; classify compliant, prose-only, code correction required, or missing verification. Present findings and bounded chapter batches for author approval before editing. Correct only necessary passages; obtain explicit approval for changes to previously accepted code, figures, outputs or mathematical content. Preserve accepted graphical presentation, numerical results unless a separately approved scientific correction is necessary, assignments, registry, public VERSION, preview infrastructure and all regression gates. Use targeted review inventory, focused hosted execution, numerical/source comparisons, author acceptance and clean-preview removal for each batch; require comprehensive validation before milestone promotion. Record coverage and unresolved exceptions in milestone acceptance. No Unit 1 instructional edits authorized by this roadmap update alone.


### v1.4.04.04.04 — Verification synthesis and confidence

Recovery run 53004100507 passed all 38 required tests, 25 review regions and a 29-second cached build at 4c0e4f60c5fd617dc93a0db4d0ee8e4c96e80801. Publisher 53004669058 deployed and retained exact provenance at a39438a45dc4a07af3eb2f309c5e6bba63d40b0b. Author refined Verification to one computational-approach sentence followed by two or three synthesis/comparison/confidence sentences. Revised eleven Verification paragraphs only; all Math, code, outputs and graphics unchanged. Updated permanent principle and Unit 1 audit. Retain all 25 review regions. Await hosted and author acceptance; do not advance development, including documentation-only commits, before publisher deployment and retention complete. Public VERSION and all regression gates unchanged.


### v1.4.04.04.05 — Natural Verification Narrative

Hosted .04 acceptance: run 53005496826 passed all 38 required tests, 25 review regions, 42-second cached build; publisher 53006019075 retained exact candidate e26e349660f261ffa095d79f132d9366a016b479 at 01945e60ce30d7c63054892becc98c3beb86d23c. All 14 numerical blocks and 47 image elements identical; 57 preview-only paths changed, no production or image asset paths changed; production fingerprint gate passed, individual 27 values not independently enumerated. Author requested natural, nonformulaic two-to-three-sentence Verification narratives with useful function explanations and analytical pitfalls where appropriate. Revised eleven Verification paragraphs only; permanent principle and Unit 1 audit updated. Preserve all 25 regions, Math, code, outputs, graphics, public VERSION and regression gates. Defer clean preview to v1.4.04.04.06 after hosted and author acceptance; no development advancement before successful publication and retention.


### v1.4.04.04.06 — Clean Preview

Cumulative hosted and author acceptance: v1.4.04.04.05 source 6d6ca3cbfb7e810478034a7ee2cd84a5200823ba; preview run 53007047820 passed 8 preview, 2 presentation, 10 FBD and 18 Chromium tests (38/38), 33-second cached build, 25 review regions; publisher 53007498341 deployed and retained exact provenance at de17344ca334be827b13cb9f80513d10498870c3. All eleven rendered Verification passages comply with the natural two-to-three-sentence standard (three two-sentence and eight three-sentence passages); function explanations and analytical pitfalls checked. All 14 numerical output blocks and 47 HTML image elements identical to preceding accepted publication; 57 preview-only paths changed, zero production or graphical asset paths changed. Production fingerprint assembly gate passed; individual 27 values not independently enumerated. Author explicitly approved all eight acceptance criteria, including prior Math and graphical presentation, on 2026-12-31. Close cumulative review of the eleven examples; clear all 25 accepted review regions (10 Math, 11 Verification, 4 Code). No instructional notebook, executable code, stored output, graphic, workflow or public VERSION changes. Retain persistent preview provenance header. Require hosted 38/38 tests, cache reuse, empty inventory, zero review outlines, labels, dropdown indicators and review stylesheet, exact published provenance, unchanged numerical and graphical content, production isolation and successful publisher retention before advancing to v1.4.04.05 (Skier and Tightrope). No development advancement, including documentation-only commits, before publication and retention complete. No production promotion or official release.


### v1.4.04.04.07–09 — Computational verification dropdowns (author-approved 2026-12-31)

Clean .06 accepted: preview 53008124561, publisher 53008563926, retained a0b72df399accac02c2048c50b6ad05cd463aa9b, 38/38 tests, 31-second cache hit, empty inventory, no review markup, exact provenance, identical image elements and numerical outputs, 55 preview-only changed paths, no production or graphical asset paths. Production assembly gate passed; individual 27 fingerprints not separately enumerated.

.07 prototype Cart Part 2 only: native independent collapsed dropdowns; explicit source marker and Sphinx doctree grouping; preserve code, stored outputs, graphics and order; remove obsolete hide-input tag only. Test default concealment, visible problem, independent toggles, prose/code/numerical/graphical containment, expanded appearance, no redundant hiding, Jupyter/Colab execution, keyboard/accessibility, no initial flash, figure numbering, wrapping/responsiveness and unaffected other cells. Extend existing browser suite and presentation tests; retain all prior gates. Hosted and author acceptance before migration. .08 migrate remaining ten accepted examples, including multiple outputs. .09 cumulative acceptance and clean preview before .04.05 Skier and Tightrope. Unit 1 v1.4.13 audit now includes independent dropdowns, output concealment, executability and preserved graphics alongside narrative compliance. Complex output fixtures and full responsive/author acceptance remain required. No promotion or official release.


### v1.4.04.04.07.01 — Native dropdown document-tree integration

Hosted .07 failed in build 53009952762 after 21/39 required tests passed; browser cases skipped, publisher 53010145779 skipped, retained .06 unchanged. Exact installed sphinx-design 0.8.0 source (v0.8.0 dropdown.py) confirms design_component=dropdown and container_classes hold custom classes before HTML transformation. Correct recognition, preserve original cell nodes without transferring placeholder classes, diagnose ancestor and cell mismatch, reject duplicate markers. Replace synthetic attributes and add actual MyST-NB/Sphinx exercise/dropdown HTML integration fixture with stored stream and PNG outputs. Fixture uses execution off to isolate rendering; actual notebook execution and responsive checks remain hosted requirements. No notebook, code, asset, workflow or production changes. Expected 40 tests (8+4+10+18). All fifteen acceptance criteria retained; no migration before hosted publication, retention and author acceptance.


### v1.4.04.04.07.02 — Explicit notebook cell association

Hosted .07.01 run 53010735955 failed in the real integration fixture (11/40 passed, 1 failed, 28 skipped); publisher 53010849478 skipped. MyST-NB v1.2.0 core/render.py render_nb_cell_code creates nodes.container with nb_element=cell_code and cell_index from token metadata, appending to current_node during parsing; sphinx_.py parses and renders before doctree-read. Keep doctree-read before sphinx-design HTML post-transform. Use explicit zero-based index in marker (Cart Part 2 cell 38; fixture cell 1), unique native cell lookup, document order, duplicate and hidden-cell rejection, available-index diagnostics. No sibling or section assumption. Only marker argument changes in notebook; executable code and outputs unchanged. All 40 tests and fifteen criteria remain mandatory; hosted and author acceptance before migration.


### v1.4.04.04.07.02 — Prototype acceptance (2026-12-31)

Author explicitly approved all eight visual checks. Hosted run 53012260805 passed 40/40 (8 preview, 4 presentation including actual MyST fixture, 10 FBD, 18 responsive browser cases), 168-second build, one review region. Publisher 53013266081 successfully deployed and retained 07752f9aad33969ba183c3094a63d3439f57ee74, exact source 5f1d1b51ac54867857a6a44362ee18210fc16334 and version .07.02. Compared retained .06: 47/47 identical HTML image elements, 14/14 identical stream blocks, 56 preview-only changed paths, zero production paths. Production main f13d13bef57ea128838c29bcdd924bf843130b71 unchanged; assembly gate passed. Cache-hit field blank, do not claim hit. Limitations: Colab and screen-reader sessions not executed; initial flash inferred from native closed HTML, not frame-by-frame observed; CSS zoom not native browser zoom; individual 27 production fingerprints not enumerated; figure numbering/reference audit and full nonprototype presentation comparison remain to be completed. Author visual acceptance closes prototype only; preserve active review region until cumulative clean preview. No migration authorized.

### v1.4.04.04.08 — Bounded migration plan (awaiting explicit author approval)

- .08.01 Stable association and coverage: replace positional index with a unique semantic key in code-cell metadata (e.g. etamu_verification_id: ch05-cart-part-2), matched against MyST-NB 1.2.0 cell_metadata on native cell_code nodes. Notebook has no existing cell IDs in target cells; do not add tags or depend on position. Explicit matching marker, one-to-one association, same document, following marker, same intended example/source boundary; reject missing, duplicate, wrong-type, hidden, orphaned or cross-example associations. Verify source notebook pairing independently before build, including insertion/reordering of unrelated cells and wrong-target rejection. Only Cart Part 2 marker and metadata may change. Keep original code and outputs. Extend actual MyST fixture for multiple stream/display/figure outputs, ordinary neighboring cells, stable association after index shift, negative cases; retain 40 baseline tests and 18 responsive combinations, report added tests explicitly. Add rendered DOM checks for all outputs, no duplicates, no hide controls, native semantics and accessible names, figure anchors/references, code wrap and unaffected neighboring examples. Test initial concealment with JS disabled and early load; native zoom, screen reader and Colab manual checks or explicitly documented outstanding limitations; do not claim automated equivalents. Require hosted publication, retention and author confirmation of unchanged prototype before migration.
- .08.02 First batch: car first law (Markdown/code 6/7), lawnmower (10/11), comparing forces (12/13), sled (14/15), soccer ball (17/18), mass of car (19/20). Review exact source and rendered output inventory before editing; independent dropdowns and semantic keys only, remove obsolete hide-input tags where present. Preserve all instructional text, code, outputs, graphics and problem figures. Six section review regions plus retained prototype as appropriate. Hosted tests, exact provenance, retained publication and author acceptance before next batch.
- .08.03 Second batch: Several Forces (21/22), Lifting a Stone (28/29), Stationary Object (33/34), Cart Part 1 (35/36). Same scope and gates; include multi-output checks wherever present. Keep previous accepted examples protected. Extend browser checks to all eleven examples across all eighteen combinations; report actual case and assertion counts.
- .09 Cumulative acceptance and clean preview: reconcile all fifteen criteria per example; compare notebook source excluding authorized presentation markup/metadata, all numerical outputs, image elements and asset hashes, figure anchors/references and nonmigrated cells; verify exact preview provenance, production isolation, 27 fingerprint gate evidence, empty review inventory and absence of review styling after author approval. Retain comprehensive validation gates and public VERSION 1.4.00; no production promotion. Then resume .04.05 Skier/Tightrope. Unit 1 audit remains scheduled at v1.4.13.

Each implementation batch requires explicit approval, successful hosted publication and retention before advancing development (including documentation-only commits). This plan is not implementation authorization.


### v1.4.04.04.08.01 — Stable cell association and acceptance coverage

Author approved bounded plan. Cart Part 2 only: semantic marker and metadata, source pairing validator and native doctree matching, source/rendered index cross-check, reject cross-heading/intervening code, duplicate, orphan, wrong-type and hidden associations. Actual MyST fixture shifts index with ordinary neighboring cells and includes multiple streams and images. Add one source association test and one JS-disabled browser case; expected 42 total (8+5+10+18+1). Existing 40 retained. Manual Colab, screen reader, native zoom, frame-by-frame loading, full figure reference and nonprototype comparison remain outstanding; no claim of execution before hosted acceptance. No migration before author confirmation.


### v1.4.04.04.08.01 — Hosted and author acceptance

Run 53016840843 passed 42/42, build 111 s (cache hit not confirmed); publisher 53017567362 deployed and retained 9911c65d0e80a28d506e6e9c3dff6ac7e65fc184, exact source 0ceffa846f9e1cb53d6d9550d26c618e0455390d. Author approved all three confirmation checks. Exact dropdown HTML identical, 47 image elements and 14 stream blocks identical, 56 preview-only paths, no image or production paths changed. Manual Colab, screen reader, native zoom, frame-by-frame loading, comprehensive figure numbering and nonprototype rendered comparison remain outstanding; individual 27 fingerprints not enumerated.

### v1.4.04.04.08.02 — Migration Batch A

Author authorized six examples only (6/7, 10/11, 12/13, 14/15, 17/18, 19/20). Split native dropdowns with semantic metadata, remove obsolete hide-input only, preserve all prose via reversible markup comparison, code and outputs and non-target cells via parsed equality. Seven active section regions including prototype. Extend existing 18 responsive cases with six example checks each (108 additional example/case checks, not separate browser invocations); retain 42 baseline checks. Expected one generated image per first five examples and none for mass. Hosted and author acceptance required before batch B. No production promotion.


### v1.4.04.04.08.02.01 — Batch A test-only correction

Hosted run 53022464272 passed 8 preview, 5 presentation and 10 FBD tests, full build (119 s), seven associations and seven review regions. All 18 responsive configurations and 108 nested Batch A checks completed before line 92 failed: the JavaScript-disabled test incorrectly expected one page-wide dropdown after migration to seven. Publisher 53023618507 skipped; retained preview remains v1.4.04.04.08.01 at 9911c65d0e80a28d506e6e9c3dff6ac7e65fc184. Correct the test to require seven page-wide dropdowns and check each section independently, including native collapsed state, unique cell containment and concealment. Emit completion diagnostics per responsive configuration and per JS-disabled example. Retain 42 baseline invocations and 108 nested checks; JS-disabled case now covers seven examples. No notebook, asset or workflow changes. Hosted acceptance and author review remain required before Batch B.


### v1.4.04.04.08.02.02 — Reusable FBD helper presentation

Hosted Batch A correction 53024649800 passed 42/42, 108/108 and seven JS-disabled checks; publisher 53026544141 retained 1e2e7b26492cd6c8fb98f10f6617a3304666506f; 47 images and 14 streams identical, zero production or asset paths changed. Author acceptance remains pending. Author requested reusable draw_fbd in Section 5.1.2. Split the existing first example code immediately before its plotting imports, insert unchanged helper and imports in a native collapsed success dropdown nested in a tip before the first example. Exact concatenation preserves original code and execution order; all other cells unchanged. Eight semantic IDs; seven worked-example review regions retained (helper has no new section heading). Extend 18 responsive cases and JS-disabled case to helper, preserve all prior checks. Hosted output comparison and author acceptance required; prior limitations remain. Batch B not migrated.


### v1.4.04.04.08.02.03 — Correct helper section placement

Hosted .02 run 53027612148 passed 42 baseline, 108 Batch A, 18 helper responsive and eight JS-disabled checks; publisher 53028956947 retained cd8a1dad34cd6113fa5f51f7bf1636f1f2dbd191, 47 images and 14 streams identical, zero production or image paths changed. Author approved six Batch A examples but rejected helper placement. Rendered HTML showed helper in Newton's 1st Law and Equilibrium rather than Vector Notation for Force. Move the two unchanged helper cells to immediately after the Vector Notation for Force text and before Newton's 1st Law. Exact reverse permutation confirms all notebook cells unchanged. Assert source heading and nearest rendered section in all responsive and JS-disabled cases. Add eighth review region for vector-notation-for-force. Retain six author approvals; helper acceptance pending hosted publication. No Batch B migration or production promotion.


### v1.4.04.04.08.03 — Migration Batch B

Author explicitly approved all three helper criteria and previously six Batch A examples. Hosted .02.03 run 53029801468 passed 42 baseline, 108 Batch A, 18 helper responsive, eight JS-disabled checks and exact parent section assertions; publisher 53031188652 retained ec3637d0219dd060ab2c08e55a88001cc05410bd. Exact preview provenance, 47 images and 14 streams identical, 56 preview-only changed paths, no production or asset changes. Migrate only Several Forces, Lifting a Stone, Forces on a Stationary Object and Force on the Cart Part 1 to independent native verification dropdowns; preserve all code and outputs and all non-target cells. Twelve semantic IDs including helper; 180 Batch A/B nested checks plus 18 prototype checks, 18 helper checks and twelve JS-disabled concealment checks. Twelve review regions. Hosted acceptance and four Batch B author checks pending. Direct Google Colab fresh-runtime Run all and modified-force diagram regeneration are mandatory before Chapter 5 milestone, in addition to outstanding manual accessibility and native zoom checks. No promotion.


### v1.4.04.04.08.04.01 — Timing instrumentation and baseline registration

Author accepted all four Batch B visual criteria and approved .08.04.01–06 roadmap. Final .08.03 hosted acceptance: run 53035985107 and publisher 53037302325, retained 7d4f10542c7c1bcf1a1bc5884156a5e1f84b0900; 42 baseline, 198 worked-example, 18 helper, 12 semantic and JS-disabled checks, 12 review regions; 47 images and 14 streams unchanged, 56 preview-only paths, zero production changes. Authoritative baseline in Design/PREVIEW_PERFORMANCE_BASELINE.json. Add stage checkpoints and serial per-configuration timing (18 responsive plus one JS-disabled), separate always-upload timing artifact. No eligibility, cache algorithm, scheduling, instructional or production workflow changes. Checkpoint intervals include runner overhead; initial checkout and post-job cleanup not measured by checkpoint script; publisher remains measured from hosted logs because its active workflow is on main. Instrumentation itself changes conservative cache identity. Hosted verification pending. Next .02 two-worker scheduling (>=35% browser reduction), .03 cache refinement, .04 dependency-aware selection, .05 three representative hosted trials, .06 consolidation, .09 cumulative comprehensive acceptance. Direct Colab and manual accessibility gates remain mandatory.


### v1.4.04.04.08.04.02 — Two-worker browser scheduling

Final .01 acceptance: run 53038210429, publisher 53039576934, retained 1d71515dae8c95a6b1eb8be5695c3c3ba48959c4. Artifact 18360771848 independently downloaded, SHA-256 3023a6fc02a38b800b7cb9881806d628293e396b1f7cba55949d970d2b8eaad1 matched; 12 checkpoints and 19 unique successful records. Serial browser stage 410.515505 s, target <=266.84 s. Preserve exact assertions; isolate each case in subprocess with ephemeral server and separate diagnostics; two workers by default, PREVIEW_BROWSER_WORKERS=1 sequential fallback; longest-first from accepted timings, deterministic manifest-order reporting, strict aggregate failure, 180 s per case timeout. No production changes. Hosted verification pending. After optimization .08.05.01 audit eleven revised examples for author Python style, .08.05.02 approved corrections, .08.05.03 numerical and graphical equivalence; compact aligned lists, explicit figure/axes and rcParams standards; preserve protected graphics and require authorization for changes. Apply to remaining examples and Unit 1 audit. Mandatory direct Colab execution remains.


### v1.4.04.04.08.04.02.01 — Scheduler safety verification

Hosted .02 performance acceptance: run 53043134903, publisher 53044036722, retained 451f4688116e55a5cec5390c3d0178d75f2d0fc5; artifact 18363070494 digest 7a1d6a5c5413c7128e1ecf343f51c709688cd9ea8a5302660d1085bd01c510fd. Browser wall time 220.13 s vs 410.52 s (46.38% reduction), 19/19 cases, 198 worked-example and 18 helper combinations, 12 concealment checks; 55 preview-only paths, unchanged numerical/graphical outputs. Add 13 fast scheduler contract tests to mandatory preview source validation: success, nonzero exit, simulated timeout, missing/malformed/duplicate/wrong-provenance/wrong-case/failed records, sequential fallback, deterministic parallel reporting, aggregate worker exceptions and failures, invalid worker count. Mock child process boundary to avoid expensive browser repetitions; real browser suite unchanged. No cache or scheduling changes. Hosted test execution pending; timeout test simulates subprocess timeout rather than real elapsed timeout. Preserve .08.05 style audit and direct Colab gate.


### v1.4.04.04.08.04.03 — Execution cache refinement

Final scheduler acceptance: run 53047066276, publisher 53047965111, retained d0ebc81399a1827e08cb92d3cac596d6c0cb2b75; 13 safety tests, 19 cases, 45.93% reduction, 47 images and 14 streams unchanged, 55 preview-only paths. Cache v2 deliberately cold on first run; exact reviewed browser/test file exclusions only, retain existing Design and workflow exclusions, normalize only explicit code presentation metadata and hide tags, preserve unknown tags/metadata, code order, notebook format, configuration, extensions, data, dependencies and Python version. No broad CSS or tools exclusion. Three test methods including positive and negative subcases. Outer cache identity does not guarantee Jupyter Cache internal hits; verify warm hosted presentation-only trial and scientific invalidation before acceptance. No rendered HTML caching or eligibility changes. Style audit .08.05.01–03 and direct Colab gate preserved.


### v1.4.04.04.08.04.03.01 — Warm-cache verification trial

Cold v2 acceptance: run 53048316180, publisher 53049251197, retained 788d246e412c14d24f88b08aca444be25b564d7c, timing artifact 18363864870 (SHA-256 3ece9569f62ed751f33752742270ca57ea10f74905b089b4aacdb2dab0229eea). Three cache tests, 13 scheduler tests and 42 baseline regressions passed; 47 images and 14 streams unchanged, 55 preview-only paths. Cold build 131 s; v2 cache saved. Trial adds only collapsed:false to helper code cell metadata (index 5), reversible by deleting that field; no source/output change. Require exact key notebook-v2-Linux-aeded50b4389d34093e7e7d69d82292e5a69356d7f900b32543bcbb120d04fb4, restored cache and explicit Jupyter Cache reuse including changed notebook, full browser and scientific validation, identical outputs and successful publisher retention. No acceptance based solely on outer cache hit. If key or internal reuse differs, diagnose before advancing. Style audit and mandatory direct Colab acceptance unchanged.

### v1.4.04.04.08.04.03.02 — Cache diagnosis and pre-release browser validation (1 of 3)

Trial .03.01 at c3ddd50dca5b7d2d2053119cf250411c91e8fdb4 remains a partial result. Run 53050848018 restored the exact cold v2 key. Build time fell from 131 to 43 s with 25 cached loads. Chapter 5 executed in 3.18 s as ID 18. The browser matrix took 259 s. Publisher 53051613713 retained preview artifact 18364727980 at 6fec36f with 56 preview-only paths, identical 47 image elements and 14 output streams.

Jupyter Cache 0.6.1 create_hashed_notebook includes all code metadata by default and removes non-code cells. The outer v2 key ignores collapsed. Restore the exact cold helper metadata and set only jupyter.source_hidden=false on the opening Markdown cell. Remove that field and its empty jupyter object to restore the cold notebook. Test both identities and code invalidation without changing cache policy.

In a disposable candidate checkout with build requirements and Playwright Chromium installed, run the normal preview configuration, build and identification before issuing the subrelease.

```bash
set -e
python tools/preview_site.py configure
jupyter-book build . --all
python tools/preview_site.py identify _build/html "$(git rev-parse HEAD)" --review Design/ACTIVE_REVIEW.json
python tools/run_preview_browser.py --preflight
```

The command checks the manifest SHA and development version and writes isolated diagnostics in a fresh temporary directory. All 18 viewport, zoom and theme combinations and the JavaScript-disabled case remain mandatory. This local check cannot authorize publication. Keep all hosted checks until the second stage binds trusted evidence to exact content and the third verifies reuse and fallback. No dependency selection. Preserve comprehensive validation, Python style audit and mandatory direct Colab acceptance.

Require the cold v2 key, explicit Chapter 5 cache ID 5 reuse, all regressions, unchanged images and streams, exact provenance and preview-only retention before closure.

### v1.4.04.04.08.04.03.03 — Pre-release browser evidence (2 of 3)

Warm-cache closure at 05a3326530b835f67481df007a5304d6624edf42. Run 53052600811 restored the exact cold v2 identity with 26 cached loads, Chapter 5 ID 5 and zero executions. Build 34 s, browser 220 s. Publisher 53053258838 retained preview artifact 18365729367 at ef86a91 with 56 preview-only paths, 47 identical images and 14 identical streams.

The existing full hosted matrix now uses the standalone --preflight command. It fingerprints the checked-out commit and tree, version, workflow and validation inputs, Playwright and Chromium versions and all rendered file paths and bytes before and after testing. Isolated diagnostics include evidence.json only after all 19 cases pass. Hosted validation rechecks the candidate and downloaded preview, then records the immutable preview-html ID and archive digest in preview-evidence.json. Keep the preview-evidence artifact separate from the site.

No evidence grants a skip here. Future reuse must independently authenticate the successful GitHub run, repository, branch, workflow revision, attempt, exact candidate and artifact identities and full matrix. Local JSON is diagnostic only. Missing, stale or invalid evidence requires full testing. Keep all publication gates, comprehensive invocations, Python style audit and mandatory direct Colab acceptance. No dependency selection.

### v1.4.04.04.08.04.03.04 — Accelerated development preview and fallback (3 of 3)

Evidence acceptance at 9838298388b5720ad43494312a5d608031fdeb4e. Run 53054445440 tested 19 cases and matched all 457 downloaded files. Evidence 18367555517 bound preview 18367112610. Publisher 53055228825 retained 69a1ca4. All 55 paths were preview-only with 47 images and 14 streams preserved.

Push the candidate commit first to preview-preflight. Wait for Browser preflight (no deployment) to succeed. Fast-forward development to that exact SHA without rebasing or editing. A direct development push remains supported through the full validation path. Never force either branch. Both workflows use the same validation job. The publisher continues to require the development run.

Development verifies the same-repository push, workflow, branch, first successful attempt, exact SHA and tree, execution key, scripts, browser versions, all cases, archive IDs and SHA-256 digests, every rendered file and preview manifest. Restore the exact tested artifact and reading audit only after verification. Repeat source, scientific, rendered, phone and JavaScript-disabled checks and compare the re-uploaded preview. Retain original and consuming run identities separately. Unavailable or invalid preflight evidence triggers the full build and browser matrix. Failed validation blocks publication. Compare time after the development push separately from total candidate time.

No changes to comprehensive checks, production, style audit, mandatory direct Colab acceptance or official VERSION.

The first reuse trial authenticated run 53055997278 but development run 53057086854 stopped at the required Chapter 1 activity byte comparison. Preserve the validated pre-identification HTML in producer evidence, reconstruct and fingerprint that tree before repeating rendered checks, then reapply identification and require the exact browser-tested tree before smoke testing and upload. No gate relaxation.

### v1.4.04.04.08.05.01 — Python style audit of eleven revised examples

Accelerated preview verified at 871c2829b4a25864fec21409942456adc202f9e9. Preflight 53057374682 passed all 19 browser cases. Development 53058090560 authenticated the artifact, repeated rendered checks and passed both smoke cases. Publisher 53058323364 retained b282572 with 55 preview-only changes, 47 identical images and 14 identical streams. The development job took 121 s versus 401 s previously. Preflight added 365 s. The measured saving applies to the wait after issuing the subrelease.

[Python style audit](CHAPTER05_PYTHON_STYLE_AUDIT.md) records six proposed cleanups and five examples to retain. No student-facing changes. Require author selection before .08.05.02, numerical and graphical equivalence in .08.05.03 and direct Colab acceptance before closure.

### v1.4.04.04.08.05.02 — Approved Python cleanup in six worked examples

Audit .01 accepted for the six changes at d6ed714724308e9786814fa9a1a8e6fd12c29abd. Preflight 53061703740, development 53062547256 and publisher 53062805475 retained 75a6e52 with 55 preview-only paths, 47 identical images and 14 identical output streams.

Only the following zero-based verification cell sources changed. Six Section markers locate the examples because the computational cells are nested in native verification dropdowns.

| Cell | Change |
|---|---|
| 13 | Remove the unused lawnmower NumPy import. |
| 17 | Name the four schematic vectors and label offsets. Keep four thrust arrows and visible friction. |
| 20 | Name the ordered soccer-ball vectors, labels and offsets. |
| 31 | Name both stone vectors, compact the list and use raw formatted strings for the two force annotations. |
| 38 | Compact both System 1 lists. |
| 40 | Align System 2 list spacing and calculate acceleration from the named System 1 inputs at full precision. |

Preserve the shared helper, remaining examples, accepted schematic scales, fonts, geometry and output formatting. Compare hosted images and streams to 75a6e52. Keep .08.05.03 numerical and graphical equivalence and direct Colab acceptance separate.


### v1.4.04.04.08.05.02.01 — Advisory incremental validation scope

Author rejected preflight splitting as an end-to-end optimization. Identify candidate changes before pushing, independently recompute on GitHub, and preserve full milestone coverage. This first bounded release adds a conservative advisory planner: exact known documentation paths, chapter-local code-source edits with cell indices and verification IDs, full fallback for unknown paths, metadata, structure, prose, assets and shared inputs. No browser skip authorized yet; chapter-local classification requires rendered dependency and output preservation checks before activation. This infrastructure candidate itself requires full validation. Next .02.02 activates safe selection and removes redundant preflight requirement, with measured total turnaround. Preserve Python equivalence and direct Colab acceptance.


Corrective candidate for .08.05.02.01: parse actual NUL-delimited Git diff, reject malformed records, reconcile exact base, paths and classification against committed inventory; real temporary Git repository tests cover modification, deletion, spaces, empty diff and mismatches. Selection remains advisory; no browser coverage reduced. Hosted acceptance required before activation.


### v1.4.04.04.08.05.02.02 — Single development workflow and incremental browser scope

Corrective run 53066808196 and publisher 53067645028 passed, retained d20e696. Remove preflight push trigger and artifact reuse round trip from development; preserve source, scientific, rendered and publication checks. Reconcile inventory and require exact retained parent and push-before identity for reduced selection. Recognized documentation skips browser installation and execution; code-only changes outside Chapter 5 receive affected-page desktop/tablet/phone light/dark smoke checks; Chapter 5 and unknown/shared changes retain the existing full 19-case preview matrix. This is conservative chapter-level selection, not example-level selection or a substitute for comprehensive milestone validation. Infrastructure change requires full matrix. Measure a subsequent ordinary candidate before claiming speedup. Python equivalence and direct Colab remain pending.


Documentation-only timing trial: hosted infrastructure acceptance run 53067981012 and publisher 53068847680 retained exact aa74663. Full fallback passed; cached build 38 seconds. This trial changes only this development record and the declared inventory, expects zero browser cases and no browser installation, with all other gates preserved. Measure validation through publisher retention before claiming improvement.


### v1.4.04.04.08.05.02.03 — Bounded example-level browser selection

Documentation-only trial 53069374272 and publisher 53069639838 passed in 204 s versus 522 s, zero browser cases and 26 cached notebook loads. For Chapter 5 code-only edits with known verification IDs, require AST equivalence and matching retained rendered image elements, stream blocks and referenced local image bytes before limiting existing browser assertions to affected examples. Shared helper, unknown IDs, changed AST or outputs and mismatched provenance retain full fallback. All 18 configurations and JS-disabled case remain for affected examples; comprehensive default unchanged. Infrastructure candidate requires full validation; actual targeted timing requires a subsequent trial. Direct Colab and Python equivalence remain pending.


Bounded example-level timing trial following successful 53070325539 and publisher 53071127113: add spaces around division in Mass of a Car only. Require identical AST, rendered streams and image bytes, targeted example selection and exact retention. Compare elapsed time with 522 s full and 204 s documentation-only baselines. Mandatory Colab acceptance remains outstanding.


### v1.4.04.04.08.05.02.04 — Bounded whitespace browser reuse

Trial 53071369002 / publisher 53072067108 retained 70fd884, 437 s versus 522 s; 47 images and 14 streams identical, 56 preview-only paths. Permit browser reuse only for known example IDs, exact retained parent, equivalent AST and token stream, unchanged line count and indentation, changed lines at most 80 characters, and preserved rendered outputs and image bytes. Other formatting retains targeted checks, now using two-worker scheduler. This is a bounded risk-based presentation policy, not proof of pixel equivalence. Scientific execution cache remains conservative: AST equivalence alone cannot guarantee execution reuse (source introspection and tracebacks). Infrastructure candidate requires full fallback; benchmark subsequent trial. Preserve comprehensive milestone and Colab gates.


Whitespace-only trial after successful run 53072752709 and publisher 53073584286, retained 71e0dfd: add one space before the existing Mass of a Car inline comment. Require identical AST and tokens, unchanged outputs, zero browser cases, exact provenance and measured elapsed time. Preserve comprehensive milestone and Colab acceptance.


### v1.4.04.04.08.05.02.05 — Notebook cache isolation groundwork

Whitespace trial 53073845270 / publisher 53074351002 retained c4c0629: 330 s, zero browser checks, 47 image elements and 14 streams identical, 56 preview-only paths. Add per-notebook execution fingerprints and shared dependency namespace with executable isolation tests. Unknown executable notebook dependencies remain global; no unsafe restore-prefix activation. Existing v2 workflow remains authoritative until cross-notebook dependency audit and native cache record invalidation are verified. This is groundwork, not yet an executable-notebook cache speedup. Preserve milestone and mandatory Colab gates.


### v1.4.04.04.08.05.02.06 — Development notebook restoration

Baseline d18b8b2. Inventory every tracked notebook in notebook-dependencies.json before preview configuration. The 26 book notebooks comprise Chapters 1–14, five Preamble notebooks and seven movie reviews. Chapters 11, 12 and 14, the reviews and three Preamble notebooks have no substantive Python. Figures primer and homework execute independently. Chapter 13 conditionally reads Chapter13/Earth_Western_Hemisphere.jpg. Shared tracked assets, tools, workflows, configuration, Python and installed packages bind the restore prefix. Auxiliary notebooks are shared in full. Chapter 5 writes inclined_FBD.png and Chapter 10 writes the embedded _static/plotly/omega_3d.html and Plotly iframe files. Evict both producers on every restore and require fresh execution and files.

Only reviewed code with unchanged syntax structure apart from numeric constants, comments or formatting qualifies for selective reuse. New dependency shapes require fresh execution and review before updating the baseline. Each restored record must belong to the same notebook and execution fingerprint. Native Jupyter Cache performs its own match. Changes to cache logic trigger an isolated homework calculation and two executable control chapters in a temporary book. Keep full milestone coverage, mandatory Colab acceptance, accepted graphics, style audit and production workflows unchanged.

Hosted audit 53077002272 / publisher 53077836876 (ab5b857). All 41 tracked notebooks accounted for. The 15 excluded auxiliary notebooks are seven old chapter copies (7–13), the draw_fbd starter, six tools/manim sources and one Design reference. The old rotation and gravitation copies also write Plotly files and read the Earth image respectively. Manim sources use local media, archives, commands and notebook magics. No auxiliary notebook is eligible for selective restoration. The isolated trial recomputed 6.00 m/s while Chapters 1 and 7 reused native records. All 198 worked-example checks passed.

Follow-up within .06. The retained preview lacked Chapter 10's notebook-relative iframe even after execution. Stage the referenced generated Plotly HTML and the companion static embed before rendered checks. Require matching file bytes. No notebook or artwork edits.

Cold verification at 662ba827, run 53078097362 and publisher 53078923182, retained d894250. The 128 s build saved the v3 cache. Both Plotly HTML files were verified in the retained preview. Nine cache tests, the isolated numeric trial, 115413 scientific states, 10 draw_fbd tests and 198 worked-example checks passed. This documentation-only follow-up tests a fresh runner against that saved cache. Require actual MyST-NB hits for the 11 independent executable notebooks and fresh executions of both file producers. Exclude empty-code hits from the performance claim. Author Colab acceptance remains required.


### v1.4.04.04.08.05.02.07 — Performance consolidation

Close the bounded infrastructure optimization phase on accepted 2c9b51d359095e21ab1b51a43cde1d5420a15f52. Cold run 53078097362 / publisher 53078923182 retained d894250; warm run 53079129507 / publisher 53079440953 retained 9a7bc7a09b3aef8c60a7dcfc5636a1c90b86ef6b. Runner log boundaries (queue before validation excluded): cold validation 479.951 s, transition 8.917 s, publisher 72.250 s, total 561.117 s; warm validation 164.596 s, transition 11.007 s, publisher 61.980 s, total 237.583 s. Warm build 48 s versus cold 128 s (62.5% reduction). Warm publication 54.5% faster than historical 522 s comprehensive benchmark; scopes differ, so this is not a like-for-like comprehensive speed claim. Earlier documentation-only 204 s, targeted formatting 437 s and whitespace-only 330 s trials remain recorded. Warm logs confirm native cache hits and only Chapters 5 and 10 executed; do not count empty-code hits as substantive execution savings. The isolated numerical edit recomputed homework at 6.00 m/s while Chapters 1 and 7 reused native records. Both Plotly embeds retained; 47 Chapter 5 image elements and 14 numerical streams preserved. Nine cache tests and comprehensive fallback were verified in the cold trial; warm documentation-only selection skipped Chromium. All 41 tracked notebooks audited. No further infrastructure change authorized.

The permanent preview policy below supersedes the earlier preflight reuse proposal: one development validation workflow, independent Git diff reconciliation against the declared pre-push inventory and retained parent, conservative full fallback, v3 notebook cache isolation and generated-file regeneration. This documentation-only consolidation requires hosted validation, exact preview provenance and publisher retention before advancing. Next .08.05.03 final Python style and numerical/graphical equivalence, then .09 cumulative dropdown acceptance and clean preview. Mandatory direct Colab execution remains outstanding; no production promotion or official release. Public VERSION remains 1.4.00.

### v1.4.04.04.08.05.02.07.01 — Consolidation inventory correction

Hosted run 53079912931 passed 48 preliminary tests but rejected the declared none scope: DESIGN_PRINCIPLES.md is not in the explicit documentation allowlist and therefore requires full coverage. Preserve the classifier and its strict reconciliation. This follow-up changes only recognized documentation and declares its exact immediate-parent inventory. The retained preview predates the failed consolidation; require conservative full fallback for the retained-parent mismatch, successful hosted validation and publisher retention before closure. No instructional or executable changes.

### v1.4.04.04.08.05.03 — Python equivalence acceptance

Performance optimization closed: validation 53080646666, preview artifact 18378755297 (SHA-256 2f47dd3720c56e53cf193b4a8096e877a99a9e2d286b1daaf9a386bd69e726fc), publisher 53081359110, retained 467d6ec6a49fb6406af6364b62e13ca81bc8bf61. Exact manifest, full retained-parent fallback, 57 infrastructure/cache tests, 115413 scientific states, 10 helper tests, 198 worked-example checks and 40 s warm build accepted. Production comparison against f64069056b49152e8a740204b5e6acbf3b3c4ac8 has zero changed paths outside preview; individual 27 fingerprints not separately recomputed.

Compare original audit notebook 871c2829b4a25864fec21409942456adc202f9e9 to 91be9cdcd5e702df12de3e7e40ae62e26d4de34c: only cells 13, 17, 20, 22, 31, 38, 40 differ; six approved cleanups plus Mass of a Car whitespace. All eleven stored outputs, notebook metadata, helper and remaining cells identical. Compare original audit preview b282572 to 467d6ec: all 14 rendered stream blocks and 47 complete image elements identical, no changed local image paths, all 58 changed paths preview-only. Both Chapter 10 generated Plotly HTML files match the accepted warm snapshot 9a7bc7a09b3aef8c60a7dcfc5636a1c90b86ef6b after normalization of UUIDs and exact preview version/full and abbreviated commit identifiers. No plot data or layout edits. External image bytes not independently checked. Full-precision formulas reviewed by source inspection; independent same-environment per-cell execution and pixel comparison not performed in this connector-only review. Legacy protected cells outside the eleven-example scope retain existing style exceptions; no unauthorized edits. Mandatory direct Colab acceptance remains open. Do not claim final equivalence closure until outstanding execution evidence is accepted. Documentation-only candidate; no infrastructure changes or promotion.

### v1.4.04.04.08.05.03 — Final acceptance (2027-01-01)

Hosted validation 53083074098, preview 18379067231 (SHA-256 5e98e3384d3d45d9c24558246974f6f3815238581a60e066a43ed76245d224e0), publisher 53083311800, retained 5d5ae8e23330919ec473094e8b3d2eddfadd8d2d. Exact provenance and production assembly gate passed; 76 changed paths versus production baseline all preview-only. Individual 27 fingerprints not separately enumerated. Documentation-only browser omission correctly selected. Author supplied chapter05_equivalence_report.json: baseline 871c2829b4a25864fec21409942456adc202f9e9 (blob 1f2f356f443f32df0b60e97d64765f085d828cad), candidate 9a91f0ef84271b4f3e0147ab39acfe640dba7e8f (blob 727ae868cd9773e8caa9e51eec41d8a7cba5d2d7); Python 3.13.18, NumPy 2.4.6, Matplotlib 3.10.0. All six reported checks for each of eleven cells passed (66/66), eight figures match dimensions, RGBA pixels and geometry, helper six checks passed, helper_error null, passed true. Author explicitly confirmed successful complete Chapter 5 execution in a separate fresh Colab runtime and authorized .09. Accept paired execution and close Python equivalence. Report reviewed as supplied evidence, not independently rerun here.

### v1.4.04.04.09 — Cumulative dropdown acceptance and clean preview

Author authorized proceeding after Colab acceptance. Earlier prototype and both migration batches accepted visually; retain all eleven independent verification dropdowns and helper dropdown, all instructional source and executable code unchanged. Clear the six remaining accepted Section review regions only. ACTIVE_REVIEW.json is outside the documentation allowlist: declare full coverage, require fresh full Chapter 5 browser matrix, 198 example checks, 18 helper checks and 12 JS-disabled checks, scientific and presentation regressions, exact retained publication, empty inventory and no review styling. Compare all 14 streams, 47 image elements, local assets, figure anchors/references and unaffected content against accepted retained baseline. Native zoom, screen-reader and frame-by-frame initial flash checks remain separate manual limitations; do not claim completion without evidence. Preserve persistent provenance header, comprehensive milestone gates, public VERSION 1.4.00 and production isolation. Hosted and final clean-preview acceptance pending; do not advance to .04.05 until accepted.

### v1.4.04.04.09 — Final acceptance

Author approved clean preview. Validation 53149130705 passed 18 responsive configurations, 198 example checks, 18 helper checks and 12 JS-disabled checks; publisher 53150173097 retained 8c57286a544134057f732e72fc2b128eae388c8c. Exact provenance, empty inventory, no review styling, 14 streams, 47 images and 29 figure anchors preserved; 56 preview-only paths versus previous snapshot. Production gate passed; individual 27 fingerprints not separately enumerated. Native zoom, screen reader and frame-by-frame flash remain manual limitations.

### v1.4.04.05 — Skier and Tightrope

Author authorized two examples. Original cells 45, 46, 48 revised; new executable tightrope cell inserted at 49; all other cell objects and notebook metadata unchanged. Both component balances shown, symbolic-first; skier results 4.1 and 3.4 m/s²; tightrope 3900 N (unrounded 3939.499442900745 N). Independent native verification dropdowns and two Section review regions. Preserve skier stored output and original artist geometry; separate schematic friction from actual force without changing arrow length. Retain local legacy plotting helper because canonical helper changes marker and label geometry; protected incline cell 44 unchanged. Tightrope retains existing problem figure; no new plot. Full fallback for structural/Markdown changes; existing comprehensive gates unchanged. Hosted execution, figure preservation, dropdown checks for both new examples and author acceptance pending; existing browser matrix may cover only prior eleven, do not claim new example coverage without evidence. No production promotion.

### v1.4.04.05.01 — Verification coverage reconciliation

Run 53151782777 failed test_source_association (4/5 presentation tests passed, 8/8 preview tests passed): expected inventory omitted ch05-skier and ch05-tightrope. Publisher 53151940564 skipped; retained 8c57286a544134057f732e72fc2b128eae388c8c unchanged. Correct exact association set to 14, extend existing responsive and JS-disabled fixtures to both new sections, verify skier two acceleration streams and one image, tightrope tension and vertical balance with zero images. Preserve all prior assertions, 18 responsive cases and helper checks; expected 234 example, 18 helper and 14 JS-disabled checks. Update scheduler summary only; no scheduling or gate changes. Audited incremental anchor map: deliberately leave new identifiers outside formatting-only eligibility, so unknown identifiers fall back to full coverage. No instructional notebook or asset edits. Two review regions retained. Full classification required for test changes and unmatched retained parent. Hosted execution and publication pending; no local Python execution via connector. Repository-wide search is default-branch-only; audit limited to exact candidate workflow and directly related fixtures. No production promotion.

### v1.4.04.05.02 — Targeted Python style compliance

Author approved both rendered examples in .01. Validation 53153569696 and publisher 53154592912 passed; retained ece5f5b92378c1df0f4ddb00c71c485f0376df8d, preview artifact 18407608342 digest f0dfd5678ebb73efe48a9c010c25c8e4ecffa5358f990849fe380340297f522b. 14 associations, 234 example checks, 18 helper checks, 14 JS-disabled checks, 115413 scientific states and 10 FBD tests passed. All 47 image elements and 14 prior streams unchanged; new tightrope stream 3900 N and 686.7 N balance. No local image changes versus .09; 58 preview-only paths; production gate passed. Both rendered Section markers and stylesheet verified in retained HTML. Only skier code cell 46 revised: remove separator comments, compact named force vectors, single-line artist calls, rename local helper draw_skier_fbd to avoid shadowing canonical helper. Retain original inherited font configuration, canvas, explicit artist properties, force order, operations and stored outputs. Later legacy examples define their own helpers; no later dependency on skier helper identified. Tightrope and all other cells unchanged. No canonical migration or graphical redesign. Full validation selected; require exact rendered streams and images, all 266 dropdown checks, two review regions and direct Colab acceptance. Connector-only source review cannot establish executable equivalence before hosted run. Native zoom, screen reader, initial flash and individual production fingerprints remain separate limitations. No promotion.

### v1.4.04.05.03 — Authorized skier coordinate correction

Author approved .02 hosted technical acceptance and explicitly authorized only the skier positive x-axis arrow and label correction. Baseline validation 53156845622, publisher 53157892694, retained adb7e1497fc0bb727d87dca07d7a18abad92f677; 15 streams and 47 image elements identical to .01, no local image changes, both review markers verified, 266 dropdown checks passed. Change exactly two source lines in cell 46: use existing downslope unit vector wx_dir for positive x arrow, place label below arrow midpoint region to avoid the origin and weight arrow. Preserve axis origin, arrow length, y-axis, all force vectors, angle markers, canvas, numerical operations, stored outputs and every other cell. Independent coordinate arithmetic: origin (0.5,0.2), tip approximately (0.046846,-0.011309), displacement length 0.5, dot with outward normal zero and dot with downslope unit vector 0.5. Label placement requires rendered visual review. Stored image remains historical until execution; hosted build must regenerate it and verify only authorized image changes, identical 15 streams, all 266 dropdown checks, both review markers, exact provenance and production isolation. Direct Colab and author visual acceptance pending. Full validation; no infrastructure or production changes.


### v1.4.04.05.04.01 — Skier and chapter-wide editorial corrections

Source parent 1b1e371f80d7a616b029dccf3277c4c945e2616e; retained acceptance baseline adb7e1497fc0bb727d87dca07d7a18abad92f677 (preview-source identifies 7e1dd74c927449cc40353923a122a203b2c7caf3). Implement C01–C04, C17, C19, C20, C22, C24, C26–C28 and C30. C05–C16 remain pending; C18, C21, C23, C25 and C29 are withdrawn. See `CHAPTER05_CORRECTION_INVENTORY.md` for item-level scope and evidence. Source preflight: only notebook cells 3, 7, 11, 28, 29, 43, 45, 46, 47 and 50 change; all 61 cells retained, all cell metadata and stored outputs identical, C05–C16 cells and assignments identical. Skier executable source excluding comments exactly matches the retained preview source; the original upslope arrow and label are restored. Independent arithmetic gives downslope magnitudes 4.145885147676262 and 3.395885147676262 m/s² and tightrope tension 3939.499442900745 N. Source associations remain 14. Full established validation selected; retain 266 dropdown checks, 115413 scientific states, ten canonical FBD tests, 15 rendered streams, 47 image elements, unrelated graphical equivalence, exact preview provenance, retention and 27 production fingerprints. Hosted and visual acceptance pending. Review sections expanded from the skier and tightrope examples to their containing Normal Force and Tension sections and six other affected sections, avoiding overlapping regions. No infrastructure or production changes.


### v1.4.04.05.04.02 — Two-block examples

Author explicitly approved hosted technical and visual acceptance of .01, source d14196a4cbe79bb6c0ffe830d049417c244b6507, validation 53188427584, publisher 53189577337, retained e59c0e300e07837cddfee1193a797d71c89359b8. Verified all 266 dropdown checks, 115413 scientific states, 10 FBD tests, 15 identical rendered streams, 47 identical image elements including byte-identical restored skier, eight review regions, exact candidate artifact digest and 27 production fingerprints. Direct Colab remains separately pending. Implement C05–C10 only in cells 53–56; C11–C16 remain pending and five withdrawals remain unchanged. Clarify inclined-plane directions and relative friction, contact pair signed components and separate system assignments. Rename local helpers, compact schematic code, use explicit figure/axes construction with unchanged dimensions and artist parameters. Preserve diagram geometry; each panel has separate scale, so equal vector magnitudes are not inferred by comparing screen lengths. Add two native independent verification associations with no numerical streams, and preserve all 14 existing associations. Extend full 19-case browser matrix to 270 worked-example checks, 18 helper checks and 16 JavaScript-disabled concealment checks (304 total). Source fixture also verifies actual paired vectors and helper isolation. All notebook cells outside 53–56 and all stored outputs unchanged. Full hosted validation and exact comparison of all 47 images, 15 streams and 27 production fingerprints against .01 required before technical acceptance. Replace accepted review inventory with two section markers. No production or infrastructure gate changes.


### v1.4.04.05.04.03 — Coupled pulley example

Author accepted .02 (validation 53192098706, publisher 53193453435, retained f63fbb0357fe26f9415fa16f6baffe8b5e6aeb40). Implement C11–C16 only in cells 57–58: signed components, scalar equation addition, independent vector sums, isolated helper, native verification and nested analogy tip. Require 323 verification checks plus 19 tip checks, 115413 scientific states, ten FBD tests, 47 identical images, existing numerical values plus two signed component lines, exact provenance and 27 production fingerprints. Hosted execution pending. No production promotion.


### v1.4.04.05.04.03.01 — Pulley dropdown correction

Run 53198504526 failed source association: legacy hide-input tag on ch05-pulley. Remove only that tag; preserve source and stored outputs. Audit nested summary selectors, count 16 example dropdowns separately from helper, assert signed stream outputs and native tip toggling. Extend actual MyST fixture with nested tip. Retain 323 verification and 19 tip checks, all scientific and publication gates. Retained .02 unchanged. Hosted acceptance pending.


### v1.4.04.05.04.03.02 — Browser inventory correction

Run 53202602254 passed eight presentation tests, 115413 scientific states, ten FBD tests and book build; failed JS-disabled global count at line 165. Accepted .02 notebook helper markup explicitly includes etamu-verification-dropdown and etamu-fbd-helper-dropdown. Assert 17 total verification dropdowns, 16 excluding helper, one intersection, one distinct pulley tip and no tip/verification overlap. Preserve all individual concealment and tip assertions, 323 verification and 19 tip checks. No notebook, asset, scheduler or gate changes. Full hosted validation and retained comparison pending.


### v1.4.04.05.05 — Consolidated correction acceptance (2027-01-01)

Author explicitly approved .03.02 hosted technical and visual acceptance including C11–C16. Accepted source 77669d12ec0cdbd966fe60ac66a3415155e049ce, validation 53204924608, publisher 53206018373, retained fff7178e211d0cb637c5166e235782b2750eb017. All 25 authorized corrections accepted and five withdrawn unchanged. See correction inventory for exact comparison evidence and limitations. Clear final pulley review region; preserve notebook, assets, tests and gates. Full clean-preview validation required because ACTIVE_REVIEW changes. Direct fresh Colab execution remains open before milestone.

Next v1.4.05: College Physics content reconciliation, initially read-only inventory and targeted reuse proposal. Preserve University Physics worked problems and accepted computational figures. Review CollegePhysics Chapter04/dynamics.ipynb and relevant Chapter05 spring artwork: skater scene/FBD/motion tab-set, wagon isolation, swimmer interaction, normal-force artwork; explicit system selection and abstraction to FBD. Retain University geometry and problem givens; do not import elevator, quantitative friction laws, drag, centripetal motion or other Chapter 6 material. Inspect actual assets, attribution, scientific geometry and readability before reuse; unresolved skater resultant caption/arrow distinction requires author review. Separate redundancy consolidation (v1.4.06), original figures (v1.4.07), checkpoints/Watch (v1.4.08), JS interactives (v1.4.09), integrated acceptance (v1.4.10), milestone (v1.5.00). No new content integration in this closure. Proceed only after hosted clean-preview acceptance and author authorization.


## v1.4.04.06.02 — Pulley mathematical narrative and typesetting

Author approved the v1.4.04.06.01 audit: retain M01, M03, M05, M06, M08, M13, M15; refine M02, M04, M07, M09, M10, M11, M12, M14 in the subsequent pass; correct M16 now. M16 Math only: coherent narrative, native align* acceleration block, labeled braced component groups, complete horizontal balance for m2, tab indentation. Preserve nested tip, conclusion, verification, code and figures. Hosted acceptance pending. Public VERSION remains 1.4.00.


### v1.4.04.06.02.01 — Validation scheduling
Bounded Math-only changes with unchanged suffix, metadata and verified rendered outputs may use five targeted browser cases on exact-parent pushes. Manual dispatch retains the full matrix for explicit acceptance. Unknown changes fall back to full. Chapter 5 cache signature uses the exact accepted source baseline; other notebooks retain their historical baseline and file producers regenerate. Infrastructure activation itself requires full validation. Measure subsequent editorial preview separately; 2–3 minute target not yet demonstrated. Production workflows unchanged.

### v1.4.04.06.02.02 — Faster previews and stricter builds
Development pushes run a 5-case browser sample (every width, zoom and theme, plus JavaScript disabled) with the same assertions; manual preview runs and pull requests to main run all 19 cases. Supersedes the v1.4.04.06.02.01 rule that unknown changes run the full matrix on push. The execution cache now compares each notebook's file footprint (imports, file and process calls, file names, unparsed cells) instead of its full code structure: a changed notebook re-runs alone, and a changed footprint still disables restoration for every notebook. Workflow files no longer enter the cache namespace. Checkout omits old file contents. `allow_errors` is false and `nb_execution_raise_on_error` is true in `_config.yml`, so preview, promotion and production builds all stop on a failing cell; `allow_errors: false` alone only logged a warning. Instructional content unchanged. Hosted acceptance pending. VERSION 1.4.00.


### v1.4.04.06.03 — Math narrative refinements
Eight bounded prose refinements M02, M04, M07, M09, M10, M11, M12 and M14. Equations and executable cells unchanged. Explicit regression acceptance deferred to v1.4.04.06.04.


### v1.4.04.06.04 — Consolidated Math acceptance
Author accepted M02, M04, M07, M09, M10, M11, M12, M14 and the Block on the Table equation layout. Hosted editorial run 53236968444 and publisher 53237350157 passed for 07a94bcf6cec6c92c349403d7518659e5444312b; eight targets, five sampled cases, exact cache hit, 115413 scientific states, 27 unchanged production fingerprints. Build 155 to 50 s (67.7% reduction); preview 349 to 224 s (35.8% reduction). Full 19-case manual development dispatch and final equivalence acceptance remain required before v1.4.05. No instructional or workflow changes in this consolidation.


## v1.4.05.01 — Checkpoint audit and roadmap reconciliation
The original release table is authoritative; conflicting historical handoff sequences are superseded. v1.4.05 covers Checkpoints, Watch, reading metadata and assignment instructions; v1.4.06 covers CollegePhysics media reuse. Donor inventory closed without separate release: all six assets already listed, donor e6ca1a8358290ffcaf5d1cc5b2a404c8ec623590. v1.4.04.06.04 accepted: manual run 53239231525, publisher 53240108321, 19 browser cases, 115413 scientific states, 27 production fingerprints. Audited 14 Checkpoints; refined ten, retained four; all non-Checkpoint content and code unchanged. Existing classifier conservatively selects full scope for non-Math Markdown; retain safeguards and existing push sampling. Explicit full regression acceptance at v1.4.05.04.


## v1.4.05.02 — Watch admonitions
Author accepted v1.4.05.01; preview 53241272958, publisher 53241612504, retained f9f3a768da3ad6d953662a22a212764969687cca. Fourteen rendered Checkpoints, 15 identical numerical blocks, 47 identical image references, 27 production fingerprints, 5 sampled browser cases, 115413 scientific states; exact cache hit, 37 s build, 190 s preview. Convert eight existing video blocks to Chapter 4 Watch convention, preserving IDs, channel links, placement and captions as introductory prose; descriptive titles, 16:9 ratio and direct fallback links. No other notebook content changed. External playback not independently verified. Hosted acceptance pending; full regression deferred to v1.4.05.04.


## v1.4.05.03 — Reading metadata and assignment instructions
Author accepted v1.4.05.02; preview 53241945027, publisher 53242357193, retained 0571e928b99d058c672fb5674cceae66b13e9430. Eight Watch containers, 14 identical Checkpoints, 15 identical numerical blocks, 47 identical image references, unchanged media bytes, 27 production fingerprints, 5 sampled browser cases, 115413 scientific states and ten FBD tests; exact cache hit, 47 s build, 236 s preview. Existing published reading estimates 50/45 minutes and 16 examples; preserve native metadata and parsed classification policy. Register verified Chapter 5 source revision 2027-01-02. Add concise learning guidance under In-class Problems and Homework, preserving all 15 problem blocks and all other cells; no submission policies added. Existing classifier conservatively selects full scope; push sampling retained. Hosted acceptance pending; full regression deferred to v1.4.05.04.


## v1.4.05.03.01 — Assignment guidance withdrawal
Author directed that assignment instructions appear only in Chapter 1. Withdraw both newly added paragraphs; Chapter 5 notebook restored byte-for-byte to accepted v1.4.05.02. Preserve Chapter 5 revision registry entry and all 15 assigned problems. Supersedes assignment guidance addition in v1.4.05.03. Hosted acceptance pending.


## v1.4.05.04 — Consolidated acceptance preparation

Author approved C01–C04 and graphical equivalence. Accepted v1.4.05.02 source 05e60a57d9819a642b8bd96589e87b2ff7cc7fc4, retained 0571e928b99d058c672fb5674cceae66b13e9430; corrected v1.4.05.03.01 source d6f10c89dcb8a9d443cad083cec641b4e03703a4, retained 4d3d4f20f72fdce1f59e6421178631ccf73e6029, preview 53299483527, publisher 53299893415. Notebook byte-identical, 15 assigned problems, 14 Checkpoints, eight Watch admonitions, 15 numerical blocks preserved; 27 production fingerprints identical. Reading estimates 50/45 minutes, 16 examples, revision January 2 2027; repeated assignment guidance withdrawn (Chapter 1 only).

C01: package logs show Pillow 13.0.0 to 13.1.0, unchanged listed other package versions. Registry under Design/ excluded from execution identity; exact notebook payload hash 50d72f82bf04b281b0058f54fb9cdb44bf25d6117b86190d33e0f8dc9294c2b8 unchanged. Shared namespace 861249bc… to eafb1c70…; pip freeze participates in identity. Runs 53241945027, 53298480832, 53299483527: hit/miss/hit, build 47/136/36 s. No dependency or cache policy changes.

C02: read-only comparison of actual retained PNG bytes, paired by ordered HTML image references, deduplicated 14 changed references to 13 assets. DEFLATE decoding and PNG row-filter reconstruction yielded identical 8-bit RGBA arrays for every pair, zero differing channel values and zero maximum deviation. Dimensions in reference order: 1134x552, 1080x552, 1152x414, 824x424, 292x464, 396x453, 552x464, 552x464, 468x468, 468x468, 993x468, 939x468, 828x417. Non-IDAT chunk bytes compared for G10–G13 only, identical; G01–G09 chunk types and lengths identical, payload equivalence not checked. Browser visual inspection not repeated. Pixel equivalence author-approved; encoding-related differences accepted, exact encoder causality not independently isolated.

C03/C04: reading metadata and Chapter 1-only assignment instructions accepted; permanent preview-first batched policy recorded in DESIGN_PRINCIPLES.md. Documentation-only cycle; no instructional, dependency or validation changes. C05 pending: explicit development workflow_dispatch comprehensive Chapter 5 matrix (19 configurations), scientific states, canonical FBD tests, numerical and graphical equivalence, exact artifact provenance, retention and 27 production fingerprints. Routine push is not comprehensive acceptance. No promotion or official release.


## v1.4.06 — CollegePhysics media reuse

Author-approved bundle: M01a original, M01b purple text correction (solid resultant retained), M01c original GIF and approved caption, M02 exact approved v2 PNG, M03 exact approved v3 PNG, M04 original and approved caption. M05 deferred. M06 attribution and accessibility integrated; M07 C05 closed by author approval of run 53302517436 and publisher 53303377004, retained 7ab408128e6f5936cb597119ec1b9e47a6e1b9d1: 19 configurations, 115413 scientific states, 131733 signed-area states, ten FBD tests, 155 unchanged assets and 27 production fingerprints. Staging acceptance 796b6b9200aeffa57045a4b9dd876ff4a196f9f9: 14/14 SHA-256 matches; final staging 3de49fbfd73d3802fd2aea75733f3734b10795c3 removed test.txt. Donor e6ca1a8358290ffcaf5d1cc5b2a404c8ec623590; three original donor blobs matched exactly. Source package retained under Design/media/v1.4.06 with original directory structure. M02 reconstructed script is an editing reference, not a pixel-equivalent generator; authoritative PNG must never be overwritten automatically. M01b and M03 use supplied WebP references. Existing figure labels and numbering retained using native etamu-tab-figure for Figure 5.1. Only Markdown cells 3, 34, 43 changed; all code, outputs, examples and assignments unchanged. Minor figure-reference wording adjusted to match new artwork. No CollegePhysics instructional prose imported. Original normal-force artwork does not visibly depict sag; surrounding explanation retained. Hosted validation pending; no production promotion.

## v1.4.06.01 — M01 animation label correction

Author authorized relocation of the resultant force label to eliminate overlap. Original layered generator unavailable; exact v1.4.06 M01c GIF retained as the pinned reconstruction input. Recreated the occluded lettering and restored its original location using the same shaft and static background, then placed the label upper-left of the resultant. No change to vector endpoints, motion, timing, dimensions, captions, notebook, remaining assets, worked examples or assignments. Local verification: 45/45 frames and durations, 11 opening frames pixel-identical, 15,269 changed pixels confined to old/new label patches, minimum measured clearance 9.63 px. Source, independent verifier and provenance retained under Design/media/v1.4.06.01/. Corrected GIF SHA-256 57d67f9bff04d06de66f4320998c21dc653767ee604173a174527ed00122abb5. Hosted preview and author visual acceptance pending; comprehensive milestone validation unchanged. No promotion.


## v1.4.07.01 — Force, inertia and third-law figure audit

Author authorized progression and closure of v1.4.06.01. Hosted acceptance reported development 53332442957, publisher 53333042818, retained 5c6054f636f0eb92f781998a223643341a7576d4, 27 unchanged production fingerprints, five sampled browser cases and exact corrected GIF. Prior local 45-frame evidence retained; hosted frame verifier not rerun. Author progression is acceptance to proceed, not a new independent visual inspection. Full 19-case matrix remains required before promotion.

Source inventory at a13de2b713f1ddbead82936815ce77d1b2d210d0, zero-based notebook cells. Proposals only; no image or notebook edits. Remote image pixels were not inspected in this audit; geometry and visual quality require inspection before author approval of replacement.

| Target | Cell / anchor | Proposed treatment |
|---|---|---|
| F07-A | 3 / student-force-fig | Clarify full student system versus reduced torso model; distinguish contact and gravitational forces; retain donor until geometry inspected. |
| F07-B | 7 / hockey-puck-fig | Retain contextual image; propose separate inertia comparison showing reduced friction, not a forward sustaining force; animation deferred to v1.4.09. |
| F07-C | 7 / car-net-force-fig | Compare parked and constant-velocity states with zero net force; distinguish velocity arrows from force arrows. |
| F07-D | 11 / car-ext-force-fig | Inspect force/acceleration directions; propose explicit system boundary and meaningful caption (currently attribution only). |
| F07-E | 11 / fbd-force-fig | Equal applied horizontal force, different masses and accelerations; distinguish horizontal-only model from complete FBD; consistent arrow scale. |
| F07-F | 34 / runner-reaction-fig | Separate runner-on-ground and ground-on-runner arrows on distinct bodies; equal lengths, opposite directions, clear labels. |
| F07-G | 35 / scale-reaction-fig | Inspect only; protected worked example. Any future approved redraw must distinguish scale/package and Earth/package pairs from balanced forces on package. |
| F07-H | 37 / cart-reaction-fig | Inspect only; protected worked example and coupled-system scope reserved for v1.4.08. Preserve system boundaries and givens. |

Preserve Figure 5.1 tabs, wagon, swimmer and normal-force donor assets; preserve all other example figures (mower, car comparison, sled, four forces), computational outputs, assignments and figure anchors. Common forces, incline, tension, spring and coupled-system artwork deferred to v1.4.08; JS to v1.4.10. Proposed next batch v1.4.07.02: inspect actual six non-example remote images, then submit bounded visual proposals with attribution, alt text, responsive sizing, vector geometry and source retention for author approval. No replacement authorized by this audit. Public VERSION unchanged; no gate changes or promotion.


## v1.4.07.02 — Figure correction proposals (draft; author visual review pending)

Apply the permanent hybrid figure standard in DESIGN_PRINCIPLES.md (1eb6bc5246b8775c3be9fd2925d56ca42ce85d94). Reconciled the six candidate anchors against Chapter05/newtons-laws.ipynb (blob 0614ab8b92f786a917f125406e2eeb7fe6c25d45). The OpenStax images remain external; pixel-level inspection is unavailable through the connected GitHub interface. The following are original composition specifications, not claims of defects observed in existing artwork or acceptance of rendered replacements.

| Target | Proposed realistic scene and programmatic overlay | Scientific/visual acceptance |
|---|---|---|
| F07-A | Seated student at a desk, feet planted, hands resting; separate neutral-background reduced torso model. Matplotlib contact arrows at the chair, floor and table contacts and weight at center of mass; preserve C, F, T, w notation. | Identify the full student system; ensure stationary whole-student resultant is zero under depicted assumptions. Explicitly label reduced torso representation rather than implying omitted forces vanish. Check actual contact posture and arrow anchors. |
| F07-B | Retain current air-hockey contextual photo pending visual review; propose a two-condition static comparison with the same realistic table and puck, equal initial speeds and equal elapsed-time intervals. | Air off: diminishing velocity and friction opposite motion; air on: nearly equal velocity intervals and much smaller resistance, no sustained forward force. Distinguish velocity from force. Do not add an animation here; defer to v1.4.09. |
| F07-C | Same realistic car on the same level road in parked and steady straight-line driven states; matching profile and scale. Programmatic forces and a separately placed velocity vector only for the moving state. | Vertical support balances weight in each panel. Parked level car without other horizontal loads has no horizontal forces; driven steady car has equal traction and resistance. No zero-length arrows or implication that motion requires net force. Preserve existing conceptual caption questions. |
| F07-D | Three aligned panels: two students pushing a car containing its driver; equivalent center-of-mass FBD/resultant on neutral background; same car pulled by a tow truck. Use a dashed system boundary for car and driver only; overlay w, N, f, F1, F2, resultant and acceleration as appropriate. | External push/traction and resistance directions agree with source text. Equal vertical magnitudes; positive rightward net force; larger tow net force produces larger rightward acceleration for same mass. Keep individual collinear forces distinguishable by labels/offset presentation without misrepresenting directions. Retain (a), (b), (c) references; add substantive caption explaining system boundary, FBD and comparison. |
| F07-E | Realistic player passing basketball versus same player pushing stalled SUV; clean paired horizontal-only FBDs and separate acceleration indicators. | Equal representative horizontal net force arrows on common force scale; larger mass has smaller acceleration. Do not imply complete FBDs are identical: vertical forces are intentionally excluded from this horizontal comparison. No invented numerical givens; indicate representative schematic magnitudes. Retain (a), (b), (c) structure and surrounding math. |
| F07-F | Realistic runner at push-off on level track, with paired close-up views of the same shoe-ground contact; overlay horizontal interaction components on distinct bodies. | Runner-on-ground points backward and ground-on-runner forward, exactly equal magnitudes; force labels identify agent and recipient. Explicitly limit to horizontal components at propulsive stance, not full contact force or every running phase. Preserve existing panel references. |

Disposition: F07-A/C/D/E/F proposed for original replacements, F07-B contextual image provisionally retained with comparison proposal; confirm after actual donor artwork inspection and author previews. F07-G/H and all other accepted assets remain protected. Preserve six figure anchors, numbering, existing panel references and surrounding instructional content; caption/alt updates only after explicit approval. New images must use separate realistic unannotated art and calibrated programmatic Matplotlib overlays with consistent existing semantic colors, fonts and readable math labels; source and provenance retained under a versioned Design/media directory. Record original-image attribution for retained/adapted donor content; distinguish original artwork from adapted OpenStax concepts. Supply descriptive alt text, responsive max-width and height:auto, preserve aspect ratios and verify smallest hosted presentation. Validate geometry, label clearance and distinct force/velocity encodings before author acceptance. No generated artwork, notebook change, official release, promotion or new validation run in this draft; development version remains v1.4.07.01 until the next approved bundled implementation. Actual external image inspection and rendered visual proposals remain outstanding.


## v1.4.07.03 — Bundled force, inertia and third-law figure implementation

Author approved F07-A–F visual concepts and revised Wagon-style two-row, three-column F07-D/E (realistic scene, isolated system, FBD; vectors overlaid on objects). Created six local PNGs with programmatic Matplotlib overlays, retaining four unannotated artwork sheets as canonical JPEG inputs, renderer, exact SHA-256 manifest and verifier under Design/media/v1.4.07.03/. F07-A full-student equilibrium and reduced torso model, F07-B air-on/off static comparison (animation remains deferred), F07-C parked versus steady motion, F07-D same mass/different net force, F07-E same horizontal net force/different mass, F07-F equal opposite horizontal contact components. Original conceptual OpenStax links retained; old remote image pixels not inspected through connector. Only Markdown cells 3, 7, 11 and 34 changed: six anchors unchanged, direct local responsive image links, captions, alt text and D panel reference reconciliation. All other cells, executable code, stored outputs, worked examples, existing assets, assignments and shared workflows unchanged. Six PNGs independently rerendered twice with byte-identical output and local visual inspection; all ten artwork/publication blob hashes verified. Author preview approval does not constitute final rendered acceptance. Development preview requires conservative full mode with existing push sampling; comprehensive 19-case milestone gate remains mandatory. Hosted provenance, responsive testing, regression and production isolation acceptance pending. No promotion or official release.


## v1.4.07.03.01 — Author figure corrections

Author approved the five bounded local previews: 5.3b effective torso support uses C_eff with explicit distinction from whole-student chair force C; 5.4 puck and friction arrow raised to improve visibility, unchanged motion intervals; 5.5 scene-only parked/constant-velocity comparison (velocity vector retained), with preceding exposition, caption and alt text no longer giving force balance away before the worked example; 5.6a parallel push arrows offset for clarity in all three panels, same lengths/directions; 5.13 both third-law arrows thickened with high-contrast white edging, unchanged endpoints and equal/opposite geometry. Only three Markdown cells (3, 7, 11) and five figure PNGs changed. Figure 5.7 byte-identical, worked examples and all code/output cells unchanged, all figure anchors preserved. Original unannotated artwork retained in v1.4.07.03; corrected executable renderer, SHA-256 manifest and verifier in Design/media/v1.4.07.03.01/. All six local final renders matched the approved preview bytes, five changed Git blobs matched local SHA-1, sixth unchanged. The prior manifest describes the historical v1.4.07.03 publication, not the current five corrected PNGs. Hosted technical and author visual acceptance remain pending; existing comprehensive milestone checks and production isolation unchanged. No promotion or official release.
