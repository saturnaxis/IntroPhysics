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
