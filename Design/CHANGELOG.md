# IntroPhysics revision history

## v1.4.04.02.01 — Mathematical narrative refinement

Author approved all seven review-marker design criteria. Refined only Math stages in original Markdown cells 6, 10, 12: substantive concise physical reasoning, equations integrated grammatically, symbolic-first, native align environments. All code and outputs unchanged. Permanent clarification: avoid clauses that merely announce mathematical operations; equations form part of the physical argument. Pending review inventory (not yet executable): Chapter05/newtons-laws.html, three existing example section anchors, Math stage for each, plus native verification cells for all three from v1.4.04.02; lawnmower Verification prose and Comparing Forces Verification prose also changed in .02. Marker engine deferred to .02.02. No infrastructure changes. Hosted and author acceptance pending. VERSION 1.4.00.


## Development-only review markers — approved principle, implementation pending

Author approved a bounded exception to the preview infrastructure freeze: granular temporary review markers for changed instructional regions, removed after explicit acceptance. Keep notebook/source content clean. Use explicit Design/ACTIVE_REVIEW.json inventory (proposed), stable page/section anchors and bounded region identifiers; apply only to generated development HTML in existing preview_site.py identify after normal checks. Use standard-library HTML parsing with source-position edits, no full HTML reserialization, no automatic Git diff, no new dependency/workflow. Require unique exact targets, reject missing/ambiguous/unsafe paths and overlapping regions, preserve dropdowns/anchors/numbering, use theme-aware amber outline and small text label, no forced dropdown opening or layout shifts. Scope styling to marked preview pages. Empty inventory produces no review markup; accepted entries removed by normal development commit and fresh preview publication, not [skip ci]. Existing production build never calls identify; add fail-closed empty inventory and marker absence checks to existing comprehensive promotion and production validation paths, preserve all existing gates and 25 browser invocations. Test targeting, malformed inventory, removal, idempotence, light/dark and narrow layouts, production isolation and unchanged 27 production fingerprints. No implementation authorized yet; author approval required for exact design.

Chapter 5 sequence: v1.4.04.02.01 concise substantive mathematical narrative correction (first three examples only); .02.02 review-marker implementation and initial inventory; .02.03 hosted and author acceptance; .02.04 remove accepted markers and verify clean published preview; then v1.4.04.03. Retain public VERSION 1.4.00. No promotion or official release.


## v1.4.04.02 — Equilibrium and introductory force comparisons

Author approved seven migration criteria. Scope: examples 1–3, original cells 7, 10, 11, 12, 13 only. First verification cell contains exact canonical helper source before use; subsequent migrated comparison reuses it. Later legacy definitions remain temporarily and will be removed in their authorized batches. Mower symbolic-first derivation and separate resultant diagram; car equilibrium and horizontal comparison use shared limits and representative arbitrary units, visible vector sums, 20-point typography with explicit restoration, single-line calls. Revised code outputs cleared to avoid stale graphics; hosted execution/render and author acceptance pending. Unrelated cells, outputs, assignments, assets, registry, workflow and VERSION unchanged. No local execution via connector.


## v1.4.03.04.02 — Final canonical FBD and Colab acceptance

Author explicitly approved all six final visual and instructional criteria, including original tutorial and canonical helper requirements. Accepted source 1fa851c7e99fd3fc07d919f6dde77265ebaafe53; focused run 52883710803 (22 steps, three preview tests and ten FBD tests passed, 164-second build, new cache saved); publisher 52884208238; retained gh-pages fad61cfedb22a381b9741a46940bd345d075b824. Exact preview SHA, official badge markup, development href, production-default source href, Drive-copy instructions, byte-identical download and all 27 production root fingerprints verified. Known stale development label unchanged. No production promotion.

## v1.4.04.01 — Read-only worked-example inventory and proposed migration

All 16 examples retain five stages. Markdown/native code indices: 6/7 car equilibrium; 10/11 mower; 12/13 comparison; 14/15 sled; 17/18 soccer; 19/none car mass; 20/21 several forces; 27/28 stone; 32/none stationary package; 33/34 cart 1; 35/36 cart 2; 41/42 skier; 44/none tightrope; 48/49 stacked blocks; 50/51 contact; 52/53 pulley. Three fenced verification blocks need native cells; 12 example legacy helpers plus separate cell 40 helper. Consulted Python, worked-example, revision, permanent design and chapter map guides. Proposed .02 examples 1–3; .03 examples 4–7; .04 examples 8–11; .05 examples 12–13; .06 examples 14–16; .07 cumulative hosted and author acceptance. Each batch requires approved scope, exact source/outputs comparison, independent execution, numerical and graphical verification, focused preview and author visual review. Distinguish resultants/decomposition from physical forces, retain schematic units where no magnitudes supplied, common scales for comparisons, no invented problem data, preserve full precision, native visible verification, single-line calls and explicit 20-point Matplotlib construction. Keep cell 40 incline normal-force correction in figure phase unless separately authorized. Canonical helper reuse strategy requires approval; avoid hidden network imports and repeated helper definitions. No migration authorized or performed; documentation-only record, VERSION 1.4.00.


## v1.4.03.04.01 — Colab notebook accessibility

v1.4.03.04 technical acceptance: focused run 52881788158 and publisher 52882309909 passed, ten tests in 0.454 s, 172-second build with new cache saved, exact SHA ea911f2c90ba7273f1bb72064cb5beae14b2eaee, all 27 production fingerprints unchanged; published download byte-identical. Author requested Colab accessibility refinement before final visual acceptance. Add official badge and File → Save a copy in Drive instructions in Markdown cell 47 only. Source link targets main; existing preview identification rewrites only the exact starter href in Chapter05/newtons-laws.html to development. Add scoped regression to existing preview tests. No new workflow, dependency, authentication, or infrastructure; direct download retained. Starter and canonical Python unchanged. Conservative cache identity may change because existing preview tool/test changed. Hosted verification and author visual acceptance pending. VERSION 1.4.00.


## v1.4.03.03 — Student draw_fbd tutorial and starter notebook

v1.4.03.02.01 hosted acceptance: preview 52880360617, publisher 52880764999, nine tests passed, 125-second build with new cache saved, exact SHA 45def52e9df6438e3779606aee147242b413a359, all 27 production fingerprints unchanged. Added downloadable self-contained docs/draw_fbd_starter.ipynb (excluded from book navigation/build by existing docs exclusion), linked from existing FBD section Markdown cell 47 only. Copyable helper matches canonical source; symbolic-first sliding-block example, explicit 20-point plotting, numerical verification and reuse guidance. Cleaned two incidental spaces; added tenth regression method executing all starter code cells, checking source parity, numerical output, font, label bounds and vector endpoints. No legacy code/output, assignment, artwork, registry, workflow or VERSION change. Hosted execution and download/render acceptance pending; no local Python execution via connector. Next v1.4.03.04.


## v1.4.03.02.01 — Source formatting correction

Author reiterated existing Python style requirements: single physical lines for function declarations, calls and dictionaries regardless of length; responsive wrapping is presentation only. Apply existing Python, worked-example, chapter revision and permanent design guides before each Chapter 5 change. Flatten continuation lines in the new helper and tests only; no algorithm, notebook, asset or workflow changes. Hosted acceptance pending.


## v1.4.03.02 — Canonical draw_fbd implementation

Author approved all seven interface decisions. Added Chapter05/draw_fbd.py and tools/test_draw_fbd.py; nine headless regression methods cover geometry, zero vectors, offsets, shared limits, invalid inputs, mutation, rendered labels, incline and equilibrium/third-law examples. Added one invocation to existing focused scientific regressions; no new workflow or browser invocation. Limits and label offsets are explicit; automatic placement is not a general collision solver. Legacy definitions and outputs untouched. Hosted acceptance pending. Tutorial and starter notebook deferred to v1.4.03.03. VERSION remains 1.4.00.


## v1.4.03.01 — Canonical draw_fbd inventory and interface proposal

v1.4.02.01 closed: author explicitly approved all seven criteria; focused run 52875106046 and publisher 52875348233 passed, exact SHA 52c2af6517addf8d26dcccbd8563254cc9e60d12, 37-second build with cache hit, all 27 production fingerprints unchanged. Generated HTML verified all five align* blocks. Public VERSION 1.4.00.

Inventory (zero-based cells): 7 car, 11 mower, 13 comparison, 15 rocket, 18 soccer, 28 stone, 34 cart combined, 36 cart reduced, 40 incline, 42 skier, 49 stacked blocks, 51 contact, 53 pulley. Five signatures: basic (7,11,13,18,28); chain_label (15,34,36); colors (40,42,51); colors/offsets (53); colors/offsets/label_offsets (49). Existing differences include fixed/autoscaled limits, marker placement, label data/point offsets, axes visibility, chain arrows, colors and hidden global x_hat dependency in cell 49. zip silently truncates mismatched lists. Cell 40 normal magnitude mismatch; cell 42 triples friction for display; cell 18 components and resultant must not be counted together; cell 53 independent panel scales; cell 11 resultant-only diagram; cell 15 chain is vector addition rather than ordinary FBD. Defer figure-specific corrections to approved example/figure phases.

Proposed student API draw_fbd(ax, forces, labels, note='', *, colors=None, offsets=None, label_offsets=None, limits=None, show_axes=False, scale=1.0). Actual force vectors in N, uniform positive scale only; equal aspect; origin-centered arrows; explicit optional display offsets and point label offsets; no global variables, no mutation, no figure creation/show, no implicit summation. Keep coordinate overlays and vector addition separate. Legacy positional fifth argument is ambiguous (chain_label versus colors); preserve old definitions until individually migrated, support explicit keyword compatibility or adapters, do not claim identical output from new defaults. Validate finite Nx2 vectors, lengths, colors, offsets, positive scale; zero vectors omit arrow with documented behavior; limits include tails/tips and label clearance; shared limits for comparable panels. Test endpoints, signs, ratios, zero, diagonal, invalid inputs, repeated forces, offsets, shared scales, axes and label bounds; test independent execution and no mutation; numerical equilibrium, third-law and incline checks; preserve existing stored outputs until authorized figure migration. Student plotting convention explicit figure/add_subplot, rcParams font.size 20, no title. Proposed bounded phases .03.02 helper and tests, .03.03 copyable tutorial/starter notebook, .03.04 hosted acceptance; migration in .04 and figure phases with author approval. No implementation authorized yet. Documentation-only inventory; no infrastructure change.


## v1.4.02.01 — Equation alignment correction

v1.4.02 hosted technical acceptance: focused run 52873632487 and publisher 52873821860 passed; exact preview SHA verified, notebook cache hit, 31-second build, all 27 production fingerprints unchanged. Author approved six instructional criteria: instructional voice, external-memory explanation, symbolic compression analogy, problem-solving loop, inclined-plane demonstration, and student draw_fbd expectations. Rendered presentation remains pending after author identified four left-aligned equations. Convert only those four standalone blocks in cell 3 to native unnumbered align* environments, consistent with Chapters 1–4; preserve existing multi-line align* block and all equation bodies, prose, code, assignments and assets. No global CSS change. Corrective hosted validation and visual acceptance pending. Next v1.4.03.01 after acceptance.


## v1.4.02 — Chapter 5 editorial and scientific corrections

Author-approved external-memory tip, symbolic-first demonstration, system-based loop and limited corrections. Revised roadmap and permanent principles recorded. Code, assignments, assets and public VERSION unchanged. Hosted acceptance pending.


## v1.4.00 — Chapter 4: Motion in Two and Three Dimensions milestone

Consolidates v1.3.12 acceptance on exact hosted commit `7d132328eb73e81b1e65f0adec02d5b6c59d44c2` (544 blobs; verified Git tree `482476e8eafb8b0db55215160e5fb3a04b68a702`). Four sections, 13 worked examples, nine checkpoints, six Watch videos, seven in-class and six homework exercises, accepted figures and computational plots, three Manim and two GIF animations, five primary interactives. All 15 hosted criteria author-confirmed; workflow 52829865205 successful. Optional wind interactive deferred. All instructional bytes, registry and workflows preserved from hosted source. Historical archive discrepancies resolved by retaining hosted files, including both Chapter 2 animation assets and hosted FAQ/root files; 19 absent legacy scripts not restored. Removed one tracked Python cache and ignored future caches. README retained. Historical pending entries superseded by final acceptance. Four earlier-chapter warnings and one inherited rendered link candidate remain maintenance backlog. No deployment or official release performed; milestone commit requires normal strict hosted validation before tagging. Next: Chapter 5 read-only inventory.


## v1.3.02.02 — Vector kinematics editorial and scientific pass

Reviewed explanatory cells 3, 8, 11, 13 and 17 (zero-based). Edited only 3, 8, 11 and 17: position-vector terminology, displacement versus trajectory, conditional independence of component equations, simultaneous release and explicit no-drag assumption, and surface grammar. Instantaneous acceleration derivatives in cell 13 are already correct; retained unchanged. Existing velocity typography, equations, figures, captions, checkpoints, examples, assignments and native code/output cells retained. The typesetting note receives only an article correction. No new scientific scope authorized or needed; projectile range, circular derivatives and relative frames deferred to their scheduled passes. No public VERSION change or deployment.


## v1.3.02.01 — Approved Chapter 4 development contract (internal; public VERSION 1.3.00)

Author approved all seven inventory decisions: four-section organization, bounded scientific/editorial corrections, two new numbered circular-motion figures, four primary Manim animations, five primary JS activities, preservation of assignments and accepted Chapters 1–3, and v1.3.02–v1.3.12 roadmap. See [Chapter 4 development map](CHAPTER04_DEVELOPMENT_MAP.md). Documentation only; no instructional, registry, infrastructure or VERSION changes. Optional fifth animation and sixth interactive remain conditional. No deployment or handoff.


## v1.3.00 — Chapter 3: Motion Along a Line milestone

Consolidates accepted v1.2.11.04. Chapter 3: 14 worked examples, narrative symbolic-first solutions, 15 computational cells, main-text checkpoints, Watch/Explore, realistic illustrations, three accepted Manim animations and five signed-kinematics interactive presentations. Sidebar-aware controls, legends above graphs, two-line result boxes, collapsed-note spacing and parameter-aware responsive Python wrapping are retained. Chapter 1 unchanged; Chapter 2 typography accepted only in cells 38, 41, 49, 53; rejected trials 10, 24, 29, 33 retained. Author accepted all eight Chapter 3 and seven typography criteria. Hosted workflow #108 (main, a15e2ea, 3m14s) successful per author screenshot; individual logs not independently inspected. All candidate exceptions closed; accepted registry unchanged. Historical pending statements describe earlier candidates, not current author acceptance. Next: Chapter 4 read-only inventory. No deployment or official release performed.


## v1.2.03.01 — Natural mathematical exposition (internal; public VERSION 1.2.00)

Individually revised Math sections of cells 4, 8, 11, 15, 18, 24, 27, 30, 33, 35, 38, 43, 45, 49. Removed repetitive connectors, explained equation selection and operations, combined related pursuit and booster equations, retained unrounded spaceship, impact, booster and boat intermediate values. All other sections, original problem data, figures, native code cells and 27 saved outputs are identical to v1.2.03. Source review confirms ordered sections, equation-free Models, balanced math fences, and preserved Verification narratives. Independent arithmetic checks confirm impact time 3.998187 s, booster rise 2038.735984 m and crossing speed 142.758537 m/s. Inherited precision ambiguity in problem givens and differing display precision in saved outputs remain; no code or output edits authorized. Full canonical compliance is not certified: separate numerical-evaluation blocks and exact significant-figure conventions require further review, and rendered association/playback remain unverified. No new CalculusGuide connections. Source validator, registry, 60 Python tests (6 skipped), seven JS suites passed. Pinned JupyterBook unavailable. No deployment or handoff.


## v1.2.03 — Worked examples and computational verification (internal; public VERSION 1.2.00)

Converted 14 examples to nested etamu-exercise solution dropdowns, retaining five ordered bold sections, equation-free Models, original problem text (added missing part (b) marker to booster), numerical data and numbered figures. Native executable cells remain separate from Markdown dropdowns, with visible saved outputs; rendered dropdown/code association and full sentence-level canonical formatting review remain pending. All 15 cells executed independently with Agg and captured stdout/PNG/HTML; kernel failure bypassed. Animation executed separately after combined process timeout; actual catch frame inspected alongside all 11 static plots. Saved outputs 26 → 27 (piecewise velocity now prints results). Corrected piecewise slopes, second-order endpoint differences, ramp/catch/impact/booster/boat event solutions. Existing plot design retained; minor edge label clearance and animation playback review deferred to planned figure/animation releases. No unrelated Markdown cells changed. Source validator 14 chapters, 18 inherited candidates, zero new; accepted registry passed; 60 Python tests passed, 6 skipped; seven JS suites passed. Source reading audit: 14 examples, 27 outputs, no Chapter 3 diagnostics; protected historical baselines not refreshed. Pinned JupyterBook build and hosted rendering not verified. No new CalculusGuide links, deployment, consolidation or handoff. Next v1.2.04, subject to outstanding rendered and template acceptance.

## v1.2.02.01 — Mathematical readiness (internal; public VERSION 1.2.00)

Author-directed corrective pass on v1.2.02: five explanatory cells (7, 17, 32, 42, 48) revised. All eleven prior corrected cells reviewed. Retain substantive signed-motion, displacement, stopping-distance, pursuit, free-fall and integration corrections. Use existing Calculus Note dropdown for the possible-extremum distinction, with momentary stop without reversal as the physical example; remove premature critical-point/endpoint terminology. Preserve existing evolution examples, derivative and integral equations, acceleration formulas and physical interpretations; shorten limiting-case discussion, retain distinction between abrupt acceleration change and velocity jump. Retain the accurate quadratic displacement explanation and square-root analogy. No new dropdown or CSS needed. No new CalculusGuide links. All code cells, worked examples, numbered figures/captions, checkpoints, headings, native figure references and notebook metadata unchanged from v1.2.02. Next release remains v1.2.03. No deployment or handoff.

## v1.2.02 — Conservative Chapter 3 source corrections (internal; public VERSION 1.2.00)

Eleven explanatory Markdown cells corrected (3, 7, 10, 14, 17, 26, 29, 32, 37, 42, 48). Correct displacement summation and distance, derivative definitions and extrema, westward acceleration signs and units, stopping distance, constant-acceleration limits, pursuit with a shared clock, free-fall signs and integration constants. Preserve roadmap, headings, native references, figure/caption blocks, checkpoints, all 14 worked examples, 15 code cells and 26 saved outputs. Source validation: 14 chapters, 18 inherited candidates, zero new; accepted registry passed; 66 Python cases (60 pass, 6 skip), seven JS suites passed. Source conceptual count 4572 → 4741 (35 → 35 minutes at 150 wpm); all other Chapter 3 counts unchanged. No protected reading baseline refreshed. Pinned JupyterBook and rendered reference validation unavailable; external links not independently checked. Next: v1.2.03 worked examples and computational verification. No deployment or handoff.


## v1.2.01 — Chapter 3 planning (internal; public VERSION 1.2.00)

Canonical archive verified: 348 files, CRC clean, SHA-256 matches handoff. Source validation 14 chapters, 18 inherited candidates, zero new; accepted registry passed; 60 Python tests passed / 6 skipped; seven Node suites passed. See [inventory](CHAPTER03_AUDIT.md) and [consolidated roadmap](CHAPTER03_DEVELOPMENT_MAP.md). Routine checks and author acceptance no longer require version increments. Documentation only; no publication or instructional changes. Pinned build, hosted evidence, donor asset inspection and browser acceptance remain pending. Next: v1.2.02 conservative copy/science pass.


## v1.2.00 — Chapter 2: Vectors milestone consolidation

Author explicitly accepted all five hosted corrective criteria for v1.1.12.07.02.08 on December 27, 2026, including reported Actions success, both restored figures, vector addition desktop/mobile and overall content continuity. All prior author acceptance records retained. Prepare milestone source, preserve all accepted content and strict deployment gates. Registry retains both original and restored hashes, now records explicit acceptance and protects all 73 Chapter 2 cells. Fresh regression: 60 Python tests passed, 6 skipped; seven scientific JS suites passed; 14 chapters, 18 inherited candidates, zero new. All fourteen source reading inventories reconcile (only four authorized font-isolation code lines differ). Exact hosted workflow logs, pinned parsed build and native embedded/security fixture evidence not independently available; see [milestone review](CHAPTER02_MILESTONE_v1.2.00.md). No deployment, tag or official release initiated. Next: read-only Chapter 3 inventory following FigurePlans/03-motion-along-1d.md.


## v1.1.12.07.02.08 — Final corrective candidate

Cumulative vector addition layout corrections, protected-figure registry and scoped restoration of four-dog and wrench verification typography. Original source and output hashes retained as archival evidence; no other notebook cells changed. Local source, scientific and rendering-state regressions passed; hosted corrective acceptance and pinned build review remain pending. Public VERSION 1.1.10.

## v1.1.12.07 — Chapter 2 interactive deployment candidate

# v1.1.12.07 — Cumulative deployment candidate

Apply the root-relative ZIP over the last uploaded v1.1.10.07.03 candidate. Public VERSION remains 1.1.10. No official release or consolidation. The author skipped isolated validation; do not upload its workflow. If already present, manually delete `.github/workflows/chapter02-integration-validation.yml` only. Retain pages.yml, reading-validation.yml, rendered audit and embedded regression scripts.

Fresh tests: 14 chapters, 18 inherited source candidates, zero new; four scientific suites (207556 assertions plus distance cases); Python 35 passed, 5 skipped; four-cell integration audit passed, conceptual 4893 and examples 5188 unchanged under corrected classifier. All 67 historical standalone confirmations retained. Pinned build, parsed metadata and actual embedded browser checks remain pending; previous 32 embedded attempts blocked. No accepted baseline replacement. See CHAPTER02_HOSTED_ACCEPTANCE_v1.1.12.07.01.md. Review standard Actions run and exact commit; run retained audits against matching rendered build separately. No deployment initiated.

Archive comparison uses reconstructed consolidated tree overlaid with exact last-upload candidate archive, not a live Git checkout. Deletion manifests from earlier releases are not replayed; inspect actual Git diff before committing.


## v1.1.10 — Accepted figure cycle consolidation

Accepted v1.1.10.07.03 following v1.1.10.08 read-only review. All 19 hosted criteria author-confirmed; Actions #75 (4e85a0d, main, 4m 7s) successful per supplied screenshot. See [final acceptance](CHAPTER02_HOSTED_ACCEPTANCE_v1.1.10.md) for exact criteria and evidence limits. All seven remaining figures and Example 2.8 accepted; no corrective releases required. Historical pending statements are superseded. Preserve all notebook bytes, media, reproducible sources, provenance, README and strict gates. Fresh local checks: 55 Python pass/5 skip, three JS suites/6653 science assertions, 14 chapters/18 inherited candidates/0 new. No fresh full build. Inherited warnings, rendered-link candidate and alias fixture remain backlog. Next: v1.1.11.01 read-only interactive inventory, followed by four bounded activities per Design/FigurePlans/02-interactives.md. No deployment or official release.


## v1.1.10.07.03 — Author-directed vector labels

Author-directed Example 2.8 layout: supplied positions, rotations and font sizes retained exactly; both PNG outputs synchronized using local Agg rendering with a MyST glue stub. Numerical geometry assertions passed. Other notebook cells unchanged. Full pinned build and hosted acceptance pending.

## v1.1.10.07.02 — Worked-example figure cleanup

Example 2.8 (cell 51) only: common equal physical scale, open arrows, smaller origin markers, horizontal magnitude labels retaining one decimal, signed −110° angle, separated arcs and labels. Executed plotting source with glue stub (myst_nb runtime unavailable); both stored PNG representations synchronized, glue key retained. All other notebook cells and numerical outputs identical. Raster audit of 17 other stored images: cells 19/21 legacy campsite constructions have crowded labels; cells 29/53 multi-panel verification diagrams have close resultant/segment labels near crossings; cell 68 torque verification has close lever-arm and angle annotations. Retain these pending targeted hosted review rather than change accepted outputs. Other inspected raster diagrams show no obvious label collisions at contact-sheet scale. Plotly rotation and actual browser widths not verified. No instructional prose changed.

## v1.1.10.07.01 — Final figure cleanup

Figure 2.21 presentation-only correction: coordinate-axis arrows share a common origin with zero shrinkage; magnitude labels omit redundant decimal zeros; A angle label lowered by 0.45 diagram units. Exact assigned geometry, colors, reference angles and notebook unchanged. Author acceptance of earlier figures retained; corrective preview and hosted acceptance pending. No deployment or consolidation.

## v1.1.10.07 — Remaining Chapter 2 figure deployment candidate

Seven author-accepted replacements (Figures 2.15–2.21), reproducible artwork and exact assigned geometry. Fresh candidate audit against reconstructed consolidated v1.1.09: six Chapter 2 markdown cells changed (54, 63, 65, 66, 67, 69, zero-based); all code cells including outputs identical; extracted figure directives and name tokens identical in order; notebook schema valid. Chapter 1, Preamble, other chapters, README, workflows, dependency pins, prior figures and animations unchanged. No baseline file deletions. All six generators ran successfully in an isolated copy; all seven regenerated PNGs matched accepted raster dimensions and RGB pixels exactly. Original generated dog, hand and wrench artwork retained; source captions and alt text present for all seven, direct OpenStax links retained. Wrench generated-image provenance is in Design records rather than its unchanged caption. Annotation clearance is author-confirmed, not a new browser inspection. Python 60 tests: 55 pass, 5 skip; all three JS suites pass, 6653 science assertions; source gate 14 chapters, 18 inherited candidates, zero new. Source reading estimates remain 35 min conceptual, 45 min examples, 13 examples; counts 4591→4633 conceptual, 5133→5188 examples, 765→770 assignments; 38 outputs and 2026-12-23 revision date unchanged. Full pinned JupyterBook/Sphinx unavailable locally; parsed reading reconciliation, rendered native numbering, actual responsive visibility and hosted workflow success pending .08. Earlier alias compatibility, inherited warnings and rendered-link backlog remain. Public VERSION 1.1.10.07; no deployment, consolidation or official release.


## v1.1.09 — Coordinate figures and vector visualization

Consolidates accepted Cartesian and polar construction stages/GIFs, quadrant endpoint labels, 3D basis framing, Manim vector relationships and component construction, Figure 2.7 code dropdown, linked figure credits, and readable Plotly typography and convoy coordinate framing. Author-confirmed hosted acceptance complete. Accepted instructional content and media unchanged.


## v1.1.09.08.12 — Convoy Plotly framing and mathematical typography

Convoy Plotly: existing common ranges [-0.1, 1.1] retained; explicit cube aspect, linear ticks 0.5, camera (1.55,-1.85,1.35), orthographic. Replace combining v-hat with two centered screen-aligned scene annotations at exact endpoint, xshift 12, yshift 22/33. Executed source stdout identical; stored HTML scene synchronized from executed figure; original trace geometry, CDN and config retained. Drone and forces source executed for audit; drone has shorter z range (0.6 vs 2.5 north span), forces z span 16 vs 33 x span; no combining accents in their labels. No other graph changed without rendered evidence. Browser label clearance and rotation remain pending for all three. Python 51 passed/5 skipped, three JS suites/6653 science assertions, 14 chapters/18 inherited candidates/0 new. Author confirmed prior workflow and nine visual items; Plotly and final continuity item pending. New candidate requires hosted acceptance before consolidation.

## v1.1.09.08.11 — Refreshed cumulative deployment candidate

Refreshed cumulative candidate relative to v1.1.08; includes .09 static corrections and .10 Plotly typography. Final quadrant and basis PNGs inspected: endpoint labels clear, basis origin shifted inward, z title near right edge. Figure 2.7 dropdown exactly matches executable source; glue PNG unchanged (text representation normalized). All three Plotly stored traces, config, stdout and layout except tick/title fonts equal v1.1.08; 20 other existing code cells unchanged, one new video glue cell. All 26 extracted directive target/name tokens preserved in order (including glue and table names). Both author MP4/posters and STR donor byte-identical. Python 51 passed/5 skipped, three JS suites/6653 science assertions, 14 chapters/18 inherited candidates/0 new. Full hosted build, playback clearance and native alias compatibility pending. Next v1.1.09.09 read-only hosted acceptance; no deployment or consolidation.

## v1.1.09.08.10 — Plotly typography

Increase all three Chapter 2 Plotly scene tick fonts to 16 and axis titles to 18; preserve data and numerical outputs. Hosted review pending.

## v1.1.09.08.09 — Static figure corrections

Restore code dropdown, endpoint labels and markers, larger basis labels and negative y reference; use accepted Manim poster. Hosted review pending.

## v1.1.09.08.08 — Cumulative deployment candidate

Supersedes the earlier v1.1.09.08 candidate; apply the cumulative archive to consolidated v1.1.08. Both author-rendered Manim assets are integrated (Figures 2.4 and 2.14); Figures 2.10–2.12 retain white static/GIF artwork, 2.13 and 2.14 retain separate native labels. Exact donor #101820 and native palette supersede screenshot approximations; smooth filled planar/conical tips, readable labels, fixed-frame equations and final orbit/projection are the accepted authoring approach. The original STR reference is byte-identical. Synchronize the Cartesian Colab embedded helper with the shared helper (planar additions only; 3D implementation unchanged). All 24 existing Chapter 2 code cells and outputs match v1.1.08; one hidden video glue cell added. No instructional changes in this candidate. Source review: linked OpenStax credits, white corners on all 11 coordinate static/GIF assets, GIF frame counts 40/70, author exports match published MP4/posters and scene sources. Python 56 tests, 51 passed, 5 skipped; three JS suites passed, 6653 science assertions; 14 chapters, 18 inherited source candidates, zero new. Sphinx unavailable: alias compatibility, rendered numbering, playback clearance and hosted gates remain pending. See Design/CHAPTER02_HOSTED_ACCEPTANCE_v1.1.09.08.08.md. Next v1.1.09.09 read-only hosted acceptance, then v1.1.09 consolidation only after approval. No deployment or consolidation.

## v1.1.09.08.07.01 — Figure 2.4 render integration

Integrate byte-identical Figure 2.4 author MP4 and poster from Vectors_manim-assets(2).zip. Both exported Python sources match repository byte-for-byte. H.264 1920×1080, 60 fps, 77.6 s. Reviewed four-second sampled frames and full poster; six relationships, scalar transitions, zero point and final comparison satisfactory. Initial, orthogonal and scalar equations remain white; final comparison terms are color-coded. Browser control clearance and continuous-frame review remain outstanding. Python 56 tests (51 pass, 5 skipped); all three JS suites pass (6653 science assertions). No instructional notebook, Matplotlib, GIF or other media changes. Next .08 cumulative deployment candidate; no deployment or consolidation.

## v1.1.09.08.07 — Figure 2.4 Manim migration

Authoring-only migration to #101820, BLUE_B/ORANGE, subdued grid, shared progressive planar filled tips, larger final comparison labels and raised equations. Preserve all six relationships, scalar transitions and zero point. Existing media unchanged; author preview and integration pending.

## v1.1.09.08.06 — Author-rendered Cartesian animation integration

Replace existing Figure 2.14 MP4 and poster with byte-identical author assets from Cartesian3D_manim-assets(2).zip. Scene source matches v1.1.09.08.05.03 exactly; shared helper not supplied in export, retained from repository. H.264 1920×1080, 60 fps, 25.95 s. Two-second sampled frames and poster reviewed: dotted xy projection, final orbit separation and axis clearance satisfactory; initial resultant briefly overlaps y-axis as expected. Browser playback controls, continuous frame clearance and hosted build remain unverified. Existing figure labels, static tab, instructional cells and white Matplotlib assets unchanged. Next .07 Figure 2.4 Manim migration. No deployment or consolidation.


## v1.1.09.08.05.03 — Orbit zoom clearance

During the final three-second orbit, interpolate camera zoom from 1.00 to 0.85 while retaining elevation 68 degrees, azimuth -48 to -20 degrees, fixed-frame equation and five-second hold. Author reported z-axis clipping. Preview entire orbit; clearance not verified locally. Python syntax, notebook schema and embedded scene consistency checked. Full regression suite not rerun; no instructional or published media changes.

## v1.1.09.08.05.02 — Horizontal projection and camera orbit

Add a neutral gray short-dash dotted horizontal projection from (0,0,0) to (4,3,0) after resultant completion. Orbit camera azimuth from -48 to -20 degrees over 3 seconds, preserving elevation 68 degrees, zoom 1 and fixed-frame equation; hold final view 5 seconds. Proposed angle requires author preview for separation, clipping and labels. No Manim render available locally. Existing published media and Matplotlib assets untouched.

## v1.1.09.08.05.01 — Source-derived Manim style

Author-supplied STR_manim.ipynb preserved verbatim under Design/References/Manim. ReferenceFrames establishes #101820, GREY_B, BLUE_B, ORANGE, YELLOW; LightConeDisplacement supplies GREEN_C and Arrow3D proportions thickness .025, height .18, radius .064. Use native constants lazily and scale these proportions by 1.25 (basis), 1.75 (components), 2 (resultant) for readability. Retain smooth shaft/cone growth rather than donor FadeIn. Fixed-frame pre-typeset equation reveals color-matched terms as components complete, then magnitude after resultant; 44 pt, y=-2.65. White Matplotlib figures/GIFs and all published media and instructional cells unchanged. This supersedes approximate palette guidance for vector Manim scenes only; donor also contains other scene-specific backgrounds. Author preview must verify framing, cone visibility, equation clearance and labels; no local Manim render. Next .08.06 author-render review. Native figure alias gate remains open.

Version validation initially rejected the requested sixth numeric field. Extend the bounded grammar from two to three optional two-digit suffixes; retain exact descriptive changelog and HTML gates. Regression tests reject malformed and overlong versions. Partial equation shows component sum only; resultant equality and magnitude appear after resultant construction.

## v1.1.09.08.05 — Dark Manim authoring handoff

v1.1.09.08.04–05: reusable Manim-only charcoal palette and progressive shaft/conical-head geometry; revised CartesianComponents Colab authoring scene with tighter axes, larger labels and equation at screen y=-2.65. Palette approximates author-supplied Modern Physics Galilean screenshot. Existing white Matplotlib assets and all book media/notebook cells unchanged. Previous rendered scene source archived separately for provenance. New scene and helper are authoring candidates, not rendered or accepted; preview must verify clipping, label collisions, equation/control clearance, head visibility and timing. Next .08.06 author render review and integration; .08.07 Figure 2.4 migration; native 3D alias gate remains open. No deployment or handoff.

## v1.1.09.08.03 — Linked credits and coordinate figure corrections

- .01: Linked attribution and rendering-specific design standards.
- .02: Polar label placement and continuous Cartesian/polar GIF drawing.
- .03: Compact 3D basis and clearer component construction.
- Manim revisions and hosted acceptance pending.

## v1.1.09.08 — Coordinate-system deployment candidate (merge deferred)

Reconstructed consolidated v1.1.08 and applied .09.01, .09.01.01, .09.06 and .09.07 in order. Sphinx/docutils integration cannot be exercised locally (Sphinx unavailable). The existing etamu-tab-figure directive registers a single label; no unverified alias or raw HTML anchor is introduced. Keep Figure 2.13 (3D-Cartesian-example) separate from Figure 2.14 (3D-components-example, static and animated tabs). Both native labels and all 24 explicit labels in the Chapter 2 inventory retain their original order; no downstream renumbering. Source scan of chapter notebook Markdown found no explicit ref/numref to either 3D label or hard-coded Figure 2.10–2.21 references. External bookmarks still matter. The three-tab merge is deferred, not accepted or completed. A real Sphinx fixture must establish both fragment IDs and both numref results on one numbered figure before any merge; then audit subsequent numbering and parsed metadata. No extension or validation gate changes in this candidate.

All 24 pre-existing code cells (including prior glue) match consolidated v1.1.08 exactly; one new hidden video glue cell. Corrected geometric problem paragraph remains continuous. Uploaded corrected MP4, poster and Manim source match repository assets byte-for-byte. Notebook schema valid. README, dependency pins and workflows unchanged. Local regression: 51 Python tests, 46 passed and five skipped; three JavaScript suites passed (6,653 science assertions plus control checks); 14 active chapters, 18 inherited source candidates, zero new. Chapter 2 source classification: conceptual 4591, examples 5133, checkpoints 298, assignments 765, reference 312, 13 examples. Parsed hosted classification remains authoritative. No local full HTML build or native glue/alias verification.

Next v1.1.09.09 read-only hosted acceptance: verify exact source version, successful build/deployment, Figures 2.10–2.12 static/GIF tabs, Figure 2.13 basis, Figure 2.14 static/video tabs, both native targets and unchanged downstream numbering, video playback/poster, mobile/keyboard/light-dark readability, all 13 Chapter 2 examples and prior outputs, all 14 parsed metadata comparisons and 180 book examples. Record separate-figure fallback explicitly; do not mark merge accepted. No deployment, consolidation or handoff performed.


## v1.1.09.07 — Author-rendered animation integration

Author corrected render integrated byte-identically: H.264 1920×1080, 60 fps, 17 s. Final poster and nine sampled frames reviewed; z label visible, resultant label separated, basis labels present. Figure 2.14 static-first tabs retain original label; Figure 2.13 remains separate pending native alias verification. Hidden glue cell follows accepted Figure 2.4 pattern. Existing computational cells and outputs unchanged. Hosted glue, playback, numbering, metadata and mobile checks pending; next v1.1.09.08.

## v1.1.09.06 — Coordinate figures and 3D authoring handoff

Serial .02 Cartesian static tabs/GIF; .03 quadrant diagram; .04 polar static tabs/GIF; .05 separate 3D static replacements retain both labels because local Sphinx alias verification unavailable; .06 Colab authoring notebook and scene. GIFs use discrete progressive stages with held final stage. Manim not rendered locally. Combined figure and video integration pending alias verification and author assets. No accepted computational cells changed. Next .07 author render review and integration.

## v1.1.09.01.01 — Geometric problem paragraph flow

Remove forced Markdown line breaks from the opening paragraph of the geometric vector worked problem. Preserve wording, equations, separate (a)–(c) lines, figure and all computational cells. Next planned release remains v1.1.09.02.

## v1.1.09.01 — Coordinate-system inventory

Completed read-only source inventory and rendered CollegePhysics donor review. See [coordinate-system implementation contract](FigurePlans/02-coordinate-systems.md) for exact illustrative fixtures, labels, source resource IDs, progressive tabs, 3D alias/renumbering risk, Colab storyboard and serial gates. Figures 2.1–2.9 and all notebook cells/assets unchanged. Donor raw source and original remote artwork not visually verified; no assets copied. Next .02 Cartesian construction tabs and GIF; .05 merge conditional on native alias and numbering verification. No deployment or consolidation.

## v1.1.08 — Accepted combined figure cycle

Author acceptance on December 23, 2026 covers Figures 2.4–2.9, native numbering, mobile readability, all eleven converted checkpoints, computational outputs and reading metadata. Figure 2.6 final centered 80% image width explicitly accepted. Figures 2.1–2.3 retained. v1.1.08.06 was a read-only acceptance audit; no files or separate deployed version. The author confirmed successful deployment of v1.1.08.05. Hosted main run 51491122324, checkout 4b557a1a82c52a7c1841fc2d83e01fb4ba649698, build completed 2026-12-24 02:27:41 UTC (December 23 local). HTML version check returned 1.1.08.05; 14 active chapters, 18 inherited source candidates, zero new, one inherited rendered candidate; 14 complete parsed comparisons and exact published fragments, excluded pages unchanged. Both validation and Pages artifacts uploaded successfully. Deployment completion is author-confirmed, not independently observed in the supplied build-job log. Live screenshot confirms 35 min conceptual reading, 45 min worked-example study, 13 examples and December 23 revision date. The parsed audit gate passed; individual parsed node evidence for this run was not supplied for independent reinspection. Two inherited Chapter 1 MyST warnings (dimensional-analysis, unit-conversion) and Node action deprecations remain maintenance backlog.

Local consolidation checks: version and release notes passed; 49 Python tests (44 passed, five dependency skips), three JavaScript suites passed including 6,653 science assertions; source validation 14 chapters, 18 inherited candidates, zero new. Full local hosted HTML build not rerun.

This intermediate consolidation changes only VERSION and Design records relative to the accepted candidate. Preserve notebook cells, assets, reading extension, dependency pins, README and strict publication gates. Historical pending statements below describe earlier stages and are superseded by this acceptance record. No push, deployment, tag or official GitHub release performed. Next v1.1.09.01: read-only inventory of baseline Figures 2.10–2.14 and CollegePhysics donor construction tabs, then bounded coordinate-system figure revisions. Preserve both reference targets when planning the 3D merge; audit resulting numbering. Chapter 2 milestone remains v1.2.00.


## v1.1.08.05 — Geometric figure cumulative candidate

Serial subreleases: v1.1.08.02 adds reproducible static tail-to-head construction; v1.1.08.03 adds Matplotlib GIF and native static-first tab-set; v1.1.08.04 replaces the assigned problem illustration with exact equal-scale vectors (10 cm at 35°, 7 cm at −110°, 8 cm at 30°), without resultants. v1.1.08.05 audits cumulative changes. Figure 2.8 components are illustrative because no numerical values are specified; original external image could not be retrieved for exact visual matching. Preserve D→A→C→B order, original labels, all code cells and outputs. GIF has a held final frame and static alternative; hosted image collection, playback, numbering, caption classification and mobile readability remain pending. Reproduce with `python tools/generate_geometric_figures.py`. Previous v1.1.07 final acceptance remains pending. Next v1.1.08.06 hosted acceptance; no deployment or consolidation.


## v1.1.08.01 — Original parallelogram glue figure

v1.1.08.01: Reuse the original six-panel author Matplotlib artwork for Figure 2.7, unchanged drawing code and saved PNG. Native glue:figure uses original parallelogram-example label, descriptive caption, alt text and Billy Quarles credit. Hidden glue cell uses display=False and closes the figure; redundant OpenStax markup removed. Clarify adjacent subtraction prose to match the displayed tail-to-head construction. Source label inventory recognizes glue:figure name options. Previous v1.1.07 hosted acceptance remains pending; no deployment or consolidation. Hosted native numbering, glue resolution and parsed caption verification remain required.

## v1.1.07.06.04 — Figure 2.6 display sizing

v1.1.07.06.04: Author confirms all other visual corrections, including checkpoints; Figure 2.6 alone requires approximately 20% smaller maps. Use native unnumbered image directives with 80% width and centered alignment in all three tabs; preserve assets, alt text, shared caption and label. Final viewport fit and hosted workflow evidence remain pending.

## v1.1.07.06.03 — Corrective deployment candidate

Serial implementation: .01 increases campsite shaft width 2.8→4.5, arrowhead scale 18→27, label size 11→13 and marker size 5→7, with rounded joins and stronger white halos. Figure 2.5 width 95%; Figure 2.6 uses three native tabs with identical square maps and one original label/caption. .02 converts all 11 Chapter 2 legacy margin checkpoints to the accepted Chapter 1 main-text tip etamu-checkpoint pattern with nested Check your reasoning disclosures; questions preserved, concise answers added. No new CSS or JS. .03 cumulative audit: all 21 labels and 23 original code cells/outputs preserved; source counts conceptual 4691, examples 5119, checkpoints 298, assignments 765, reference 312, 13 examples, no diagnostics. Caption option source-count difference requires hosted parsed verification. Python 46 tests (41 pass, five dependency skips), three JS suites pass including 6653 science assertions; source 14 chapters, 21 inherited candidates, zero new. Full hosted build and mobile acceptance pending. Candidate relative to refreshed v1.1.06; not final consolidation. Next v1.1.07.07 hosted acceptance.


## v1.1.07.06 — Cumulative figure deployment candidate

Compared against refreshed consolidated v1.1.06 reconstructed from milestone and consolidated archives. All 21 figure labels/order, 23 original code cells and saved outputs preserved; two original markdown cells changed only for Figures 2.4–2.6, one hidden glue cell added. Accepted MP4 and poster byte-identical to supplied assets. Candidate changes campsite image markup from raw HTML to native Markdown images to support Sphinx asset collection; caption and alt text retained. Reading extension, dependencies, CSS, README and deployment workflows unchanged. Source classifier before markup normalization: conceptual 4739→4749, examples 5119, checkpoints 167, assignments 765, reference 312, 13 examples, no diagnostics; source counts are not authoritative. Hosted parsed caption and media classification remain pending. Local Python 44 tests, 39 passed, five dependency skips; three JS suites passed including 6653 science assertions; source 14 chapters, 21 inherited candidates, zero new. Full Sphinx/MyST build unavailable locally. See CHAPTER02_FIGURE_ACCEPTANCE.md for ten hosted checks. Next v1.1.07.07 hosted acceptance; no push, deployment or consolidation performed.


## v1.1.07.05.03 — Accepted Manim assets and native tab integration

Author accepted the revised Manim render and final comparison poster. Figure 2.4 uses one etamu-tab-figure with original vector-relations-fig label, static comparison first and animated transformations second. MyST glue HTML follows hearing.ipynb (remove-cell, display=False); use unnumbered glue directive inside the tab and a shared instructional caption outside. Publish the unchanged 1920×1080, 60 fps, 75.6 s MP4 and extracted 1920×1080 poster under _static/videos and _static/images, respectively. No autoplay; controls, playsinline, metadata preload, descriptive label and static fallback. Keep previous Matplotlib artwork as authoring history, not a second displayed figure. Reusable draw_vector standard: preview stroke 3, head length 21, half-angle 25 degrees, tail radius 5, rounded caps/joins, calibrated scene dimensions, exact endpoints, direction-aware labels, zero-vector point. Author-rendered source matches repository scene byte-for-byte. Existing 23 computational cells and outputs unchanged; one hidden glue cell added. Source classifier: 13 examples, 5119 example words unchanged, no diagnostics; conceptual preflight 4819→4749 because shared caption is now a directive option (parsed caption remains authoritative; hosted confirmation required). Local tests 44 total, 39 passed, five missing-dependency skips; three JS suites passed including 6653 science assertions; source 14 chapters, 21 inherited candidates, zero new. No local Sphinx/MyST build; native figure number, glue resolution, static asset publication, caption classification, responsive playback and reading estimates require hosted verification. Next .07.06 cumulative candidate, .07.07 hosted acceptance. No deployment or consolidation.


## v1.1.07.02 — Shared campsite background and calibration

Author-approved figure plan supersedes earlier proposals; see FigurePlans/02-vectors.md. Added original AI-generated watercolor/ink background and authoring-only calibration script. No notebook edits or rendered integration in this subrelease. See FigurePlans/02-campsite-calibration.md. Next .07.03 Matplotlib overlays; .07.04 vocabulary; .07.05 author-assisted Manim code and .05.01 integration; .07.06 cumulative candidate; .07.07 hosted acceptance. Preserve Figures 2.1–2.3, all accepted examples and outputs, reading metadata and build gates. No deployment or consolidation.

## Refreshed v1.1.06 — accepted reading metadata (2026-12-23)

Author explicitly accepted all eleven rendered criteria: Chapter 2 conceptual reading 35 min; example study 45 min and 13 examples; native line absent; placement below title; desktop two columns; mobile stacking without overflow; light/dark readability; Chapter 2 revision date; unknown dates omitted; Preamble/movie reviews unaffected; existing examples, figures and computational outputs preserved.

Final semantic acceptance .25.08 and hosted publication acceptance .26.01 precede author visual acceptance .27 and main verification .27.01. Main run 138999918351, checkout and Pages build commit 8816ff6270f2122f60fa21e3f4fa8bb4d6cd07f7, reported successful deployment at 2026-12-23 21:31:47 UTC. Main rendered gate: 14 complete parsed comparisons and exact published fragments; excluded pages unchanged in scope. Minor release: no tag or GitHub Release. Predeployment validation reported 38/38 Python tests, 180 examples and 28 estimates; main gate independently passed. Tree equivalence between validation and main commits is not established by logs alone.

Current policy: parsed document structure authoritative, source classifier preflight; explicit instructional categories precede media; mixed containers retain instructional prose. Rates 150/120 words per minute, ceiling to five minutes. Explicit revision registry only; unknown dates omitted. Exactly one responsive HTML component per active chapter, native source metadata retained, excluded pages untouched. Preserve publication gates and dependency pins. Historical audit-only and pending-acceptance entries below/above describe prior stages, not current policy.

Consolidation authorized by author. Next: v1.1.07 textbook figures, begin read-only inventory against FigurePlans/02-vectors.md and current notebook, then bounded figure batches with provenance, native numbering, caption-first static figures and responsive optional interactives. Preserve accepted worked examples and all other chapters. Remaining sequence v1.1.08–10 figures, .11–12 interactives, .13–14 integration, .15 final acceptance, v1.2.00 milestone. Two inherited Sphinx warnings, 21 source candidates and one Chapter 10 rendered link candidate remain maintenance backlog. No push or deployment performed by this consolidation.


## v1.1.06.26 — Reading metadata deployment candidate

v1.1.06.26 — Reading metadata deployment candidate. Final .25.08 semantic acceptance recorded from hosted .25.07 commit 21ad1ba66918c6deb4fa3819036aa4e447e6d75c: 14 chapters, 180 examples, 72,772 conceptual words, 66,038 example words, 1,010 multimedia words. Parsed document structure authoritative; source classifier preflight only. HTML doctree-resolved hook replaces exactly one native metadata paragraph per active chapter; source notebooks unchanged. Parsed estimates and exact rendered fragments checked on both validation and Pages workflows; Pages deployment restricted to main. Rates 150/120, five-minute ceiling, explicit revision registry unchanged. Hosted publication and visual acceptance pending; use validation branch first. No deployment or consolidation authorized.

## v1.1.06.25.07 — Classification precedence correction

v1.1.06.25.07 — Classification precedence correction. Record partial acceptance of .25.06: hosted .25.05 build and fourteen semantic comparisons passed; Chapter 4 Reference Frames restored (275 words), but Chapter 5 lost one example and 415 words and Chapter 14 lost 39 instructional words. Explicit exercise classification precedes multimedia; dedicated provider wrappers and media-only containers may exclude prose, mixed instructional containers retain prose and standalone recognized video attribution is excluded. Chapter 6 Flipping Physics descriptions account for 32+37 words; responsive-video captions are raw HTML and remain outside prose counts. Exact per-chapter baseline totals 180 examples, checked for source and parsed counts. Baseline changes require explicit review when instructional examples change. Preserve audit-only mode, rates, registry, notebooks, CSS, dependencies and workflows. Parsed structure remains proposed authoritative after hosted acceptance. Next .25.08 hosted semantic review; no publication yet.

## v1.1.06.25.05 — Semantic classification refinement

Hosted v1.1.06.25.03 audit (commit d0b5f8cb0c86bd5f5b9ac61dbe459eac571ec1e8) retained in Design/reading-hosted-review-v1.1.06.25.03.json; both artifact copies match. Fourteen chapters, 180 examples agree. Chapter 4 Reference Frames is required instructional prose: narrow reference heading recognition to explicit Reference: or Supplemental Review. Recognize spaced Khan Academy and embedded media in admonitions/tabs; retain ordinary figure captions and exclude raw markup. Parsed evidence records ancestry, classes, line, reason, category, text and word count; validator requires evidence and reconciles prose totals. Raw HTML captions remain excluded; source/parsed differences require hosted review. Parsed structure proposed authoritative after acceptance. Audit-only; no publication. Local 34 Python tests (32 pass, two Docutils skips), 3 JS suites/6653 science assertions, 14 chapters/21 inherited/0 new. No local Sphinx build or browser rerun (CSS unchanged). Next v1.1.06.25.06 hosted semantic review.


## v1.1.06.25.03 — Diagnostic artifact correction

Hosted v1.1.06.25.02 build succeeded (two Sphinx warnings); uploaded logs and book-validation archive confirm missing parsed audit retention, 21 inherited source candidates, zero new, and one rendered link candidate. Chapter 1 unresolved MyST targets dimensional-analysis and unit-conversion; Chapter 10 fixed-axis-rotation.html | iframe_figures/figure_2.html. Defer these maintenance findings. Dedicated validation now triggers on pushes to reading-metadata-validation and retains manual dispatch restricted to that branch. Require nonempty parsed audit and a separate required artifact upload (missing file is an error); retain combined diagnostics even on failure. Main pages.yml unchanged. Publication remains disabled pending semantic review. Next: v1.1.06.25.04 hosted parsed audit review.

Local regression: 31 Python tests (30 passed, one Docutils skip), three JS suites including 6653 science assertions; source 14 chapters, 21 inherited candidates, zero new. Version validator passed. No local full build or rendered/browser rerun for workflow-only correction. Hosted execution and artifact delivery remain unverified.

## v1.1.06.25.02 — Revision registry reliability

Hosted run 138960160877 failed in the build-finished hook because Design/chapter-revision-dates.json was absent. The prior cumulative ZIP already contained the registry; the cause of its absence in the hosted checkout is unconfirmed. Preserve the registry and treat only FileNotFoundError as unknown dates. Reject malformed JSON, non-object registries, duplicate keys, unknown chapters and invalid dates with path-specific diagnostics. Audit-only publication remains disabled. Local: 30 Python tests (29 passed, one dependency skip), 14 chapters/21 inherited/0 new source candidates, three JS suites/6653 science assertions, 36 metadata/12 backgrounds/8 spacing browser fixtures passed. Sphinx unavailable; hosted parsed comparison and rendered gates remain pending. Next: non-deploying hosted validation and semantic review (v1.1.06.25.03).

## v1.1.06.25.01 — Non-deploying parsed validation

Manual non-deploying validation workflow on non-main branches, Ubuntu 24.04/Python 3.11 and unchanged requirements. Exact commit provenance, full build, existing rendered gates, strict fourteen-chapter audit completeness and native metadata preservation; retain diagnostics even on failure. Differences require semantic review; publication remains disabled. Local: 28 Python tests (27 passed, one Docutils skip), three JS suites (6653 science assertions), source 14 chapters/21 inherited/0 new, browser fixtures 36 metadata/12 backgrounds/8 spacing passed. Hosted build not run; local Sphinx unavailable.

## v1.1.06.25 — Audit-only build integration

Registered the reading metadata extension. The HTML build-finished hook inventories the fourteen TOC chapters and writes `_build/reading-parsed-audit.json` with independent parsed/source count comparisons and diagnostics. Preamble and movie reviews are excluded. Native metadata remains intact; publication is disabled pending actual approved-dependency MyST/Sphinx validation and semantic review of discrepancies. No notebook, CSS, dependency or deployment workflow changes. v1.1.06.26 remains conditional on validation; no deployment authorized here.


## v1.1.06.24 — Responsive reading metadata

Responsive inert HTML renderer using approved estimates, scoped neutral theme-aware CSS, decorative hidden SVG icons, two-column desktop and stacked narrow layouts, zero-example handling and optional semantic revision date. Existing chapter metadata and build hooks unchanged. 24 Python tests, 36 reading component browser fixtures, 12 example background and 8 equation spacing fixtures passed. Full parsed MyST validation remains a publication gate; no generated-page or hosted acceptance. Next: 1.1.06.25 integration; cumulative deployment 1.1.06.26.

## v1.1.06.23 — Reading estimates and revision dates

Implement configurable 150/120 words per minute estimates, upward five-minute rounding, explicit chapter revision registry and nested exclusion fix. Audit fourteen chapters and inspect 21 legacy diagnostics with CommonMark tokens; full MyST validation remains blocked by unavailable approved dependencies. No rendered metadata or notebook changes.

## v1.1.06.22 — Reading classification prototype

Approve separate reading metadata roadmap; inventory fourteen active chapters with nested source classification and legacy diagnostics. No rendered metadata or build configuration changes. Parsed MyST validation deferred.

## v1.1.06 — Worked-example consolidation

Complete all 13 Chapter 2 worked examples, including dot and cross products, computational verification, publication-oriented figures, compact horizontal panels, restrained filled Plotly heads and shared engineering-pad CSS. Author confirmed all twelve hosted criteria on 2026-12-23 (ten retained from v1.1.06.18; criteria 6–7 confirmed in v1.1.06.21), successful v1.1.06.20 GitHub Actions deployment and explicit consolidation authorization. Deployment success is author-confirmed, not independently matched to a public workflow run. Local WebGL remains unsupported in prior attempts; hosted author inspection resolves visual acceptance. This is worked-example acceptance, not full Chapter 2 milestone acceptance. No instructional or CSS changes during consolidation; cumulative archive relative to v1.1.05.

## v1.1.06.20 — Targeted Plotly deployment candidate

Re-execute and audit three Plotly cells against deployed 1.1.06.17. Preserve notebook and CSS bytes from 1.1.06.19. Package cumulative update before hosted acceptance 1.1.06.21. No consolidation.

## v1.1.06.19 — Plotly readability correction

Record partial hosted acceptance and refine three Plotly cells: smaller filled cones, shared styling, long dashes, white scenes, subtle grids and revised cameras/margins. Preserve numerical results and all other notebook cells. Deployment deferred to 1.1.06.20.

## v1.1.06.17 — Cumulative presentation deployment candidate

Audit all 13 worked examples and package the four corrective subreleases relative to deployed 1.1.06.11. Preserve numerical results, physical endpoints and accepted analytical content. Hosted acceptance remains 1.1.06.18; no consolidation.

## v1.1.06.16 — Classic engineering-pad styling

Apply approved shared CSS palette and extra-bold headers, preserve border geometry and neutral problem surfaces, add theme-aware dark equivalents and update governing standards. Cumulative deployment 1.1.06.17; hosted acceptance 1.1.06.18.

## v1.1.06.15 — Filled Plotly arrowheads

Replace three Plotly open-arrow helpers with filled conical meshes; preserve numerical results and physical tips. Adjust camera, ticks and margins; update Verification prose and governing standards. Cumulative deployment 1.1.06.17; hosted acceptance 1.1.06.18.


## v1.1.06.14 — Horizontal comparison figures

Restore single-row layouts for geometric construction, component addition, tug-of-war and wrench torque; adjust label offsets and tick density, save at 180 DPI and update Verification panel order. Cumulative deployment 1.1.06.17; hosted acceptance 1.1.06.18.

## v1.1.06.11 — Cumulative presentation deployment candidate

Revalidate all 13 worked examples and cumulative presentation corrections. Deliver ZIP relative to deployed 1.1.06.05 before hosted acceptance in 1.1.06.12; no consolidation.

## v1.1.06.10 — Consistent worked-example backgrounds

Scope neutral exercise and solution surfaces to book content, with white light-mode and theme-aware dark-mode fills. Preserve borders, headers and spacing. Add optional Chromium regression for theme precedence and disclosure states. Cumulative deployment remains 1.1.06.11; hosted acceptance 1.1.06.12.

## v1.1.06.09 — Neutral questions and permanent presentation standards

Audit all 13 worked-example problem statements; remove seven bold spans in three examples without changing wording or solutions. Codify title-free computational figures, external captions, minimal physical labels, responsive sizing, readable commented Python and neutral theme-aware worked-example backgrounds with existing borders preserved. CSS deferred to 1.1.06.10; cumulative deployment 1.1.06.11 and hosted acceptance 1.1.06.12.

## v1.1.06.08 — Matplotlib presentation

Revise nine worked-example Matplotlib cells: larger canvases, vertically stacked multi-panel constructions, no titles or explanatory footer, symbolic component and lever-arm labels, and purposeful comments. Preserve numerical streams and arrow endpoints. Clarify panel order in Verification prose. Cumulative deployment remains 1.1.06.11; hosted acceptance 1.1.06.12.

## v1.1.06.07 — Plotly presentation

Author feedback from deployed 1.1.06.05: increase open arrow widths from 5 to 9, responsive height from 500 to 660 px, reserve axis margins, replace computed angle label with φ and clarify code with comments. All three geometries and numerical streams unchanged; regenerate HTML outputs. Defer Matplotlib, problem bolding and background changes to 1.1.06.08–10, cumulative deployment to 1.1.06.11 and hosted acceptance to 1.1.06.12.

## v1.1.06.05 — Cumulative deployment candidate

Correct local class-time output and drone nested directive closures. Audit 13 worked examples and execute all 23 code cells in sequence with a local-only glue substitute. Preserve prior saved worked-example outputs. Establish candidate → author deployment → hosted acceptance → consolidation sequence. Hosted acceptance deferred to 1.1.06.06.

## v1.1.06.04 — Wrench torque: executed verification

Use signed force components and NumPy cross products; compare geometric torque and perpendicular lever arms. Save executed numerical output and two equal-scale Matplotlib panels with open arrows, lines of action and right-angle markers. Force arrows are direction glyphs, not lengths in meters.

## v1.1.06.03 — Wrench torque: analytical revision

Preserve original problem, figure and executed cell. Distinguish radial distance and perpendicular lever arm, derive signed torque from geometric and Cartesian cross products, clarify orientation and units, and correct 45-degree rounding to 3.54 N m. Computational revision deferred to 1.1.06.04.

## v1.1.06.02 — Angle between forces: executed verification

Replace static listing with native executed NumPy and Plotly cell. Preserve analytical solution; show common-origin forces and true planar included-angle arc, with open arrowheads and proportional axes. Saved numerical and HTML outputs; geometry verified. Hosted rendering pending.

## v1.1.06.01 — Angle between forces: analytical revision

Preserve the original problem, figure and Python listing. Clarify the pairwise included angle, geometric and Cartesian dot product, symbolic-first solution, units and obtuse-angle interpretation. Retain exact magnitudes through inverse cosine; final answer remains 116.0 degrees. Native executed verification and visualization deferred to 1.1.06.02. Cumulative deployment planned for 1.1.06.05 relative to 1.1.05.

## v1.1.05 — Consolidated vector algebra and reading presentation

Author confirmed all six final v1.1.05.08 hosted checks and all outstanding v1.1.05 criteria on 2026-12-23. Consolidate eight subreleases and nine Design maintenance documents: five worked examples, native typography, activity CSS isolation, and compact display spacing with ink clearance. Preserve accepted source and outputs byte-for-byte. Next: v1.1.06 dot product and wrench torque. No milestone tag or official release.

## v1.1.05.08 — Compact display spacing

Reduce display-only margins to 0.3em following author screenshot review; retain 0.45em outer clearance, zero nested padding, native typography and blockquote styling. Update spacing regressions. Cumulative acceptance pending.

## v1.1.05.07 — Display equation spacing

Measured the live CollegePhysics and IntroPhysics display-math spacing at matching viewport widths. Remove redundant nested MathJax padding and reduce display margins to 0.6em while retaining one scroll/ink-clearance layer. Preserve native typography, instructional content, saved outputs and strict deployment gates. Add source regression and optional browser fixture; hosted post-fix acceptance pending. Cumulative archive relative to consolidated v1.1.04.

## v1.1.05.06 — Restore book typography and isolate activity CSS

Scope every shared activity stylesheet selector to an explicit activity-document root, restoring native book typography without overriding the theme. Preserve all eight activities and their compact layouts; add source and rendered isolation guards and an optional browser regression. Hosted acceptance pending; cumulative archive includes the v1.1.05 worked examples and Design maintenance.

## v1.1.05.05 — Cumulative acceptance candidate

Audit all five examples in sequential notebook execution; move Tug-of-war resultant label inside axes and close both outer exercise fences in the 3D examples. Preserve other saved outputs and accepted source. Include all nine Design maintenance documents relative to consolidated 1.1.04. Hosted acceptance pending.

## v1.1.05.04 — 3D magnitude and unit vectors

Preserve both problems; clarify exact normalization and dimensionless direction. Replace static code listings with executed native cells, including a dimensionless Plotly direction diagram and original-equation checks. Hosted acceptance deferred to 1.1.05.05.

## v1.1.05.03 — Tug-of-war

Clarify resultant and equilibrant, signed force components and quadrant III direction; correct magnitude to 158.2 N. Execute two equal-scale open-arrow panels and retain numerical and PNG outputs. Hosted acceptance deferred to 1.1.05.05.

## v1.1.05.02 — Component-wise vector addition

Preserve original problem and glued figure; correct premature rounding, remove duplicate headings, connect signed component algebra to tail-to-head construction. Execute three equal-aspect Matplotlib panels and retain numerical and PNG outputs. Hosted acceptance deferred to 1.1.05.05.

## v1.1.05.01 — Military convoy direction

Clarify antiparallel velocity, arbitrary positive speed scale, horizontal reference and standard angles, and descent. Execute equal-aspect Matplotlib horizontal projection with explicit open arrows; retain numerical and PNG outputs. Hosted acceptance deferred to cumulative 1.1.05.05, including the v1.1.04 Design maintenance overlay.

## v1.1.04 — Consolidated mouse pointer, coins and drone

Consolidate 1.1.04.01–07; record final author-confirmed hosted acceptance on 2026-12-22. Preserve accepted notebook, saved outputs, native warning dropdown, equation clearance CSS and Plotly integration byte-for-byte. Next: convoy, component addition, tug-of-war and 3D vector examples in 1.1.05. Minor release only; no milestone tag or GitHub Release.

Documentation maintenance (2026-12-22): consolidate governing principles, synchronize implementation guides and current roadmap/handoff, preserve historical evidence; VERSION remains 1.1.04.

## v1.1.04.07 — Compact warning dropdown

Replace toggle admonition with native Sphinx Design warning dropdown, following Chapter 2 Component Matching Rule. Remove obsolete toggle-specific CSS; retain equation clearance and all accepted figures. Author confirms other v1.1.04.06 corrections; compact disclosure acceptance pending.

## v1.1.04.06 — Hosted visual corrections

Scope Common Mistake warning background and collapsed spacing; move coin component labels outside triangles; replace drone static 3D plot with responsive Plotly HTML using the existing Chapter04 pattern. Preserve numerical results and equation clearance. Hosted acceptance pending.

## v1.1.04.05 — Cumulative acceptance candidate

Audit four worked examples and refine crowded plot labels; execute and save four corrected figures. Verify local CSS scroll-container behavior and package cumulative changes relative to v1.1.03. Hosted acceptance pending.

## v1.1.04.04 — Drone takeoff and display equation clearance

Revise symbolic-first 3D displacement solution and add executed native 3D quiver verification with equal physical axis scales. Add vertical padding to display math scroll containers to address reported clipping; hosted visual confirmation pending.

## v1.1.04.03 — Coins near a well

Correct silver eastward rounding to 18.8 m; clarify polar and rectangular answers, symbolic conversion and physical interpretation. Add executed equal-aspect open-arrow position and component diagram.

## v1.1.04.02 — Mouse pointer computational verification

Replace both mouse pointer plots with open annotate arrows, explicit tail-to-head coordinates, equal aspect and a direction arc. Execute and save both numerical and graphical outputs.

## v1.1.04.01 — Mouse pointer analytical revision

Revise the two mouse pointer examples with symbolic component relations, explicit units, quadrant and axis guidance, and explanatory verification. Preserve problem data, code and saved outputs; plotting changes deferred to 1.1.04.02.

## v1.1.03 — Consolidated Ladybug and geometric construction

Consolidate 1.1.03.01–04 without instructional changes. Record all six author-confirmed hosted acceptance checks; retain executed plotting outputs and approved Chapter 5 styling. Next: mouse pointer, coins and drone examples in 1.1.04. Minor release only; no milestone tag or GitHub Release.

## v1.1.03.04 — Cumulative worked-example audit

Execute Chapter 2 in memory, verify the three revised plots, numerical results, endpoints and Python formatting; preserve instructional sources and saved outputs. Hosted acceptance remains pending.

## v1.1.03.03 — Geometric construction

Correct geometric estimates and direction of A+B; retain ruler-and-protractor problem and add visible executed three-panel annotate verification with explicit cumulative endpoints.

## v1.1.03.02 — Introductory plotting and Ladybug verification

Teach explicit annotate endpoints, open arrows, equal Cartesian scaling and cumulative positions; execute and save both revised figures. Replace duplicate static template with visible executable source.

## v1.1.03.01 — Ladybug analytical revision

Preserve problem data and code; introduce symbolic signed-component sum and final-position relation before substitution, clarify conclusion and verification narrative, and establish four worked-example subreleases.

## v1.1.02.04 — Complete Chapter 2 scientific copy pass

Clarify assignment wording and reference restrictions without changing numerical data or scope. Record author-confirmed restored figure visibility. Adopt Chapter 5 open-arrow styling and single-line Python formatting; defer code revisions to worked-example releases.

## v1.1.02.03.01 — Restore notebook figure outputs

Remove the forced Agg backend from the book build after notebook execution reproduced missing PNG output. Gate deployment on at least twelve visible Chapter 2 computational images. Preserve instructional sources and dependency pins.

## v1.1.02.03 — Vector algebra and products

Clarify component matching, normalization, dot products and projections, cross-product magnitude and orientation, and torque conventions. Correct summation bounds and unit-vector identities. Preserve worked examples, code, outputs, figures and assignments.

## v1.1.02.02 — Coordinate systems and vector components

Clarify signed components, nonnegative magnitude, inverse tangent quadrants and axis cases, polar basis directions and right-handed orientation. Establish computational visualization as verification and annotate-based plotting requirements for subsequent worked-example releases. Preserve existing code, outputs and deployment configuration.

## v1.1.02.01.01 — Restore author-approved build dependencies

Restore the seven explicit package versions from the author’s previous build environment. Retain other requirements, workflow, deployment gates and instructional content. Require author approval for future changes to these pins.

## v1.1.02.01 — Scalars, vectors and displacement

Correct scalar definitions, compatible units, work, vector magnitude and direction, signed scaling, displacement and geometric addition. Record author-confirmed v1.1.00 milestone recovery; preserve examples, figures, assignments and deployment gates.

## v1.1.01.01 — Milestone archive publication hotfix

Replace unsupported Git archive exclusions with verified commit-specific ZIP filtering. Document safe recovery of the accepted historical milestone. Preserve deployment gates and instructional content.

## v1.1.01 — Chapter 2 audit and development map

Record author-approved planning, reconcile figure proposals and handoff, establish bounded releases through v1.2.00 and preserve all instructional content and deployment gates.


## v1.1.00 — Chapter 1 accepted milestone

Consolidate the author-accepted Chapter 1 and Preamble, record acceptance and development lessons, and establish the Chapter 2 handoff. Preserve instructional content and deployment gates.

## v1.0.32.02 — Remove redundant top search strip

Correct the desktop header selector against the actual deployed PyData markup (which lacks the old sidebar checkbox). Suppress the whole redundant search-only top header when the under-logo search is available, preserving mobile/collapsed-sidebar access.

## v1.0.32.01 — Search and section-heading presentation

Keep the primary-sidebar search on desktop without a duplicate header control, preserve search when the sidebar is hidden or on phones, and keep native section headings (including Homework) on the page background. No instructional changes; rendered acceptance remains pending.

## v1.0.32 — Chapter 1 and Preamble acceptance audit

Verify the deployed chapter and existing Preamble pages; repair heading-target styling, restore the missing significant-figures script, strengthen activity and homework navigation gates, and correct confirmed attribution and accessibility issues. Current hosted deployment and author acceptance remain pending before v1.1.00.

## v1.0.31.06 — Preamble homework guide and development narrative

Add an unnumbered Preparing Your Homework notebook with annotated solutions, Colab workflow, primer links, exam and submission guidance. Cross-reference Section 1.6 without publishing the private template. Establish the enduring development narrative and milestone update requirements; reconcile design and acceptance documentation.

## v1.0.31.05 — Streamlined homework workflow

Enlarge and shorten the Python practice margin note, clarify that Colab edits are personal, and direct students to the D2L-only homework template for the first few assignments before reusing their own notebooks. Keep the revised template separate from the published book.

## v1.0.31.04 — Conversion reasoning and metric-prefix controls

Make metric-prefix presets immediate and concise, reinforce fraction-based unit cancellation and dimensional analysis, and add a physical magnitude sanity check in the unit-conversion text and activity. Move Python experimentation guidance to a margin note and refine verification summaries to explain the computation, analytical comparison, and purpose of new functions/packages.

## v1.0.31.03 — Integrated mathematical narrative

Refine Chapter 1 worked examples and Section 1.6 so equations are grammatical parts of meaningful, nonrepetitive explanations. Publish each Chapter 1 example’s verification as a single native Python cell with visible output; reuse existing cells. Establish narrative, punctuation and executable-verification standards for later chapters.

## v1.0.31.02 — Purposeful practice and narrative reasoning

Audit and refine the four Chapter 1 worked examples, expand Section 1.6 into the homework-format guide, establish substantive mathematical explanations and model-first exam practice, and remove the theme’s fragment-target section-heading fill.
## v1.0.31.01 — Worked-example methodology

Establish permanent five-stage solution principles and refine all four Chapter 1 worked examples. Hosted acceptance remains pending.

## v1.0.31 — Chapter 1 acceptance review

Repeat regression checks and document hosted verification blockers and author acceptance checklist; milestone remains pending.

## v1.0.30 — Scientific accuracy and link audit

Correct measurement and significant-figure wording; add reusable numerical checks and record outstanding external verification.

## v1.0.29 — Responsive layout and accessibility audit

Audit Chapter 1 source and isolated browser layouts; guard opaque-origin bridge messages and retain hosted verification requirements.

## v1.0.28.04 — Compact embedded and standalone layouts

Bound activity widths, inset frames, fill Explore diamond and size frames from content.

## v1.0.28.03 — Explicit SVG publication

Publish tabbed SVGs at deterministic static URLs and retain strict source, reference and byte-level asset validation.

## v1.0.28.02 — Compact interactive layouts

Share responsive layout rules across eight activities, simplify conversion notation and feedback, and refine Explore framing.

## v1.0.28.01 — Figure assets and activity navigation

Use explicit source-root image paths, direct new-tab activity anchors and single admonition icons; gate deployment on Chapter 1 media checks.

## v1.0.28 — Significant figures interactive

Pairs Figure 1.4 with selectable written measurements and explicit digit classifications.

## v1.0.27 — Ruler reading interactive

Pairs Figure 1.5 with adjustable paper length, ruler divisions and rounding uncertainty.

## v1.0.26 — Accuracy and precision interactive

Pairs Figure 1.3 with a fixed-scale restaurant map and independent bias and scatter controls.

## v1.0.25 — Dimensional analysis interactive

Adds a standalone Explore comparing dimensions and distinguishing consistency from physical correctness.

## v1.0.24 — Unit conversion interactive

Adds an Explore for choosing conversion factors and checking unit cancellation with five physical examples.

## v1.0.23.01 — Static-first figure and interactive integration

Moves the logarithmic ruler into Figure 1.2 as a fourth tab and requires related figures and activities to share a numbered wrapper.

## v1.0.23 — SI prefixes interactive

Adds an Explore comparing prefix powers and physical scales without replacing the reference table.

## v1.0.22 — Scientific model selection interactive

Adds a falling-object Explore comparing ideal free fall and representative air resistance for a tennis ball and flat paper.

## v1.0.21 — Orders of magnitude interactive

Adds a standalone Explore logarithmic ruler with an exact halfway control and reset; preserves Figure 1.2.

## v1.0.20 — Responsive Explore infrastructure

Adds scoped Explore styling, local iframe resizing and theme bridge, and canonical interactive templates without changing chapter content.

## v1.0.19 — PhET removal and simulation review

Removes the Chapter 1 hydrogen simulation and inventories remaining PhET dependencies; evaluates oPhysics and recommends focused custom activities.

## v1.0.18 — Chapter 1 Watch videos

Migrates the four existing videos to the responsive Watch template with descriptive player titles and direct links.

## v1.0.17 — Watch video presentation

Adds scoped Watch styling, optional descriptive iframe titles and a canonical video template; existing videos remain unchanged.

## v1.0.16 — Static figure audit

Standardizes the galaxy caption and applies existing wide-figure sizing to the ruler; audits all five figures without changing artwork.

## v1.0.15 — Reading a ruler

Adds a compact ruler illustration of half-division rounding uncertainty; avoids redundant rounding and scatter diagrams.

## v1.0.14 — Significant figures

Replaces Figure 1.4 with responsive digit annotations and scientific notation examples, preserving the original examples and native label.

## v1.0.13.01 — Instructional simplicity

Rounds all 36 scale benchmarks to orders of magnitude, consolidates captions and simplifies selected Chapter 1 explanations.

## v1.0.13 — Accuracy and precision maps

Replaces Figure 1.3 with four matched restaurant-location maps showing independent bias and scatter, with responsive desktop and mobile artwork.

## v1.0.12.02 — Mathematical typography and annotation refinement

Uses MathText vector glyphs for scientific notation and reorganizes ruler annotations without changing benchmark values or tab layout.

## v1.0.12.01 — Readable physical scale tabs

Restores all 36 original benchmarks in full-width native tabs with narrow-screen variants and scoped sizing.

## v1.0.12 — Independent physical scale rulers

Replaces Figure 1.2 with original reproducible SVG logarithmic rulers for length, mass and time, preserving its native label and references.

## v1.0.11 — Figure design standards and M51

Establishes reusable figure and animation standards and improves the M51 caption and alternative text while retaining its scientific image and native label.

## v1.0.10 — Chapter 1 formative checkpoints

Converts all seven Chapter 1 margin checkpoints into visible main-text questions with collapsed reasoning answers; clarifies the uncertainty question and preserves other chapter content.

## v1.0.09 — Main-text checkpoint design infrastructure

Adds scoped green checkpoint styling and a canonical native reasoning dropdown template, with responsive and explicit light/dark theme rules. Preserves all existing chapter checkpoints.

## v1.0.08 — Worked examples and verification

Standardizes four Chapter 1 worked solutions, verifies Python calculations and audits explicit references while preserving figures and checkpoints.

## v1.0.07 — SI standards and measurement uncertainty

Updates SI definitions and prefixes, clarifies uncertainty estimates and numerical reporting, and adopts the main-text checkpoint policy with separate implementation releases.

## v1.0.06 — Chapter 1 scale and numerical corrections

Corrects logarithmic rounding, scientific notation, atomic scale, bacterial nucleon estimates and assumed computing throughput. Verifies the scale checkpoint and refreshes the light-year Python output.

## v1.0.05 — Chapter 1 copy corrections

Corrects surface grammar, spelling and punctuation in Chapter 1 while preserving scientific content, examples, figures and notebook structure. Records deferred technical issues.

## v1.0.04 — Disable course narration

Removes standalone narration cells and notices, disables shared player assets, and adds source and rendered narration regression checks. Preserves unrelated content and leaves audio asset deletion to the author.

## v1.0.03 — Build validation and source regression checks

Adds active notebook validation, legacy source-finding baselines, rendered local-link diagnostics and retained CI build logs. Records author-confirmed v1.0.02 deployment without changing chapter content.

## v1.0.02 — Automatic deployment and milestone releases

Builds the book in GitHub Actions and deploys `_build/html` directly to Pages. Adds version validation, milestone-only publication, and migration instructions.

## v1.0.01 — Audit and development baseline

Recorded the published Chapter 1 audit, editorial decisions and release sequence. Source edits and automation were pending.


## 1.1.06.13

Restored field-style ladybug diagram and shared Matplotlib font/arrow controls across nine worked-example cells. Regenerated PNG outputs; numerical streams and all 50 endpoint pairs unchanged. Follow-up roadmap through 1.1.06.18; deployment deferred.


## v1.1.07.03 — Campsite overlays

Figures 2.5–2.6 now use the shared calibrated background, square 1 km grid, compass, labels and exact displacement arrows. Figure 2.5 traces two illustrative curved routes; Figure 2.6 shows A→C, C→D, D→B in three equal-scale panels. Reproduce with `python tools/generate_campsite_figures.py`. Original native labels and instructional prose retained; only image markup and credits changed. Local PNG previews inspected; hosted sizing and numbering pending cumulative acceptance. Next: 1.1.07.04 static vector vocabulary.


## v1.1.07.04 — Static vector vocabulary

v1.1.07.04 — Figure 2.4 static vocabulary: six equal-scale square-grid panels with exact reference A=(2,1), B=A, 1.5A, -1.5A, -A, (-1,2), and 0.5A. Parallel means same direction per chapter; negative is equal-magnitude antiparallel; categories overlap. Open arrowheads, directly labeled vectors and equations. Original IntroPhysics diagram with OpenStax instructional attribution. Preserve vector-relations-fig and all other figure labels; only figure markup/caption in notebook cell 12 changed. Reproduce with python tools/generate_vector_relations.py. Next .07.05 Colab Manim source; .05.01 author-rendered integration; .06 cumulative candidate; .07 hosted acceptance. Local PNG inspected; 42 Python tests (38 passed, four dependency skips), 3 JS suites/6653 science assertions, 14 active chapters/21 inherited candidates/0 new. Hosted rendering, numbering and recalculated estimates pending; no deployment or consolidation.


## v1.1.07.05 — Author-assisted Figure 2.4 animation

Colab authoring notebook `tools/manim/Vectors_manim.ipynb` and standalone `tools/manim/vector_relations_manim.py` match static Figure 2.4: A=(2,1), blue #205b9b, orange #a45b13, equal-scale grid and open heads. Six relationships plus positive, negative and zero scaling; orthogonal rotation maintains magnitude. Zero vector is a point without direction. Installation copied from Hearing_manim.ipynb; isolated preview and final media directories, -pql/-pqh, final MP4 `Chapter02/figures/vector-relations.mp4` exported in `Vectors_manim-assets.zip`. Tools directory already excluded from book builds. No Manim dependency or notebook/figure integration changes. Source syntax, notebook schema, scene synchronization and single-line calls checked; 38/42 Python tests passed (4 dependency skips), three JS suites including 6653 science assertions, 14 active chapters, 21 inherited source candidates, zero new. Manim not rendered locally; visual acceptance pending author render. Next .05.01 review MP4 and integrate native tab-set, then .06 cumulative candidate and .07 hosted acceptance. No deployment or consolidation.


### v1.1.07.05.01 — Manim visual refinement
Author selected preview proportions 3/21/25 degrees/5. Reusable draw_vector uses joined open tips, rounded caps, exact centerline endpoints and proportional short-vector tips. Revised label clearance, separated initial vectors, wider square grid, neutral rotation preparation and live scalar readout. Colab re-render and visual acceptance pending; no video integrated. Static figures and build dependencies unchanged.


### v1.1.07.05.02 — Final comparison poster
Remove preparation headings; reset comparison geometry directly under the next vocabulary heading. End with six simultaneous comparison panels and a zero-vector note, held for six seconds. Export the actual final video frame as a PNG poster using FFmpeg. Author rendering and visual acceptance remain pending. Follow hearing.ipynb HTML video + myst_nb.glue(display=False) convention for subsequent integration, preserving native figure numbering and using published static asset paths. No textbook or build changes in this subrelease. Notebook schema and Python syntax checked; Manim not executed.


## v1.1.12.07.02 — Partial corrective candidate

Both worked-example cells (four dogs and wrench) are exactly identical, including outputs, to author-accepted v1.1.06.20. No archival source regression during integration established; do not replace with unaccepted older versions. Hosted presentation issue remains open; request the exact earlier accepted screenshot or commit and inspect actual rendered CSS/size before figure-specific correction. No notebook edits. Registry protects 49 archival files and 25 Chapter 2 code cells; unresolved archival differences: []. Authorized integration markdown changes relative to consolidated baseline: [12, 27, 34, 66]. Caption/presentation-specific rendered verification remains pending; registry does not yet independently protect shared CSS or individual integrated captions. Vector addition inputs moved to full-width rows below graph and results to a single row; original SVG and grid sizing rules retained. Browser acceptance pending. Public VERSION unchanged. No deployment.


## v1.1.12.07.02.01 — Compact vector addition controls

Author-directed layout correction only. On desktop, place every editable control and the resultant in the right column; place Vector A and Vector B beside one another, with stacked Mag. and Angle inputs. Size magnitude fields to approximately five characters and angle fields to their content (up to seven characters plus padding to show signed two-decimal angles); retain 44 px control height. Place resultant components beneath the groups, with magnitude and direction below; on mobile use a full-width panel after the graph instructions, with a single three-column resultant row. Remove the redundant line-style legend; consolidate the angle guidance into the existing instructions. No changes to SVG geometry, coordinate range, shared CSS, JavaScript, scientific behavior, accepted figure registry, notebook or public VERSION (1.1.10). Desktop grid sizing unchanged; mobile stacking explicitly uses one column, so the graph follows its existing full-width responsive sizing rather than reserving space for a side panel.

Local checks: exact SVG and script references identical; all controls and result IDs unique and located in the controls section; source validator passed (14 active chapters, 18 inherited candidates, zero new), accepted-figure registry passed, 12 source and two registry unit tests passed, all four scientific JS suites passed (207556 numerical/grid assertions plus distance cases). Chromium launch was attempted but its installed wrapper references a missing binary; responsive test runner supplied but not executed. No hosted or physical-mobile verification; require visual author acceptance at 320/375/768/1200 px in both themes, including signed angle visibility, touch targets, results clearance, and unchanged desktop graph size. Prior figure presentation blockers in v1.1.12.07.02 remain outstanding. No deployment or consolidation.


## v1.1.12.07.02.02 — Numeric field clearance

Author screenshot showed clipping at magnitude 6.00 and requested a smaller graph-to-control gap. Shift the desktop control panel 8 CSS px left without changing grid tracks or SVG dimensions. Keep mobile stacking unchanged. Remove all numeric input padding, suppress both native number-spinner pseudo-elements, center the values, and use fixed five-character magnitude and seven-character signed-angle widths plus border allowance. Retain 44 px minimum input height, original precision, and all scientific behavior. Source validator passed (14 chapters, 18 inherited candidates, zero new); accepted figure registry passed; 156972 addition numerical assertions passed. Extended browser fixture checks both computed padding and numerical text width at extremes; attempted run blocked by missing Chromium executable. Hosted/physical mobile visual confirmation pending. No public VERSION change or deployment.


## v1.1.12.07.02.03 — Align vector input rows

Author screenshot showed mismatched magnitude/angle alignment and requested a narrower graph-to-panel gap. Use a two-column grid for each input row, compact theta-in-degrees labels with existing accessible names, right-aligned box edges, zero padding and unchanged 5/7-character widths. Move the panel 18 CSS px left from its original grid position at 601–720 px and 22 px left at wider desktop sizes (previous offset 8 px). This uses only part of the SVG's right-side blank margin; actual axis-label clearance requires visual/browser confirmation. Preserve exact SVG, graph sizing rules, mobile stacking, touch targets, scientific JS and protected content. Source validation passed (14 chapters, 18 inherited candidates, zero new); registry passed; 156972 addition numerical assertions passed. Browser runner extended to check transition widths, axis-label clearance and row alignment; execution blocked by missing Chromium binary. No hosted acceptance, deployment or public VERSION change.


## v1.1.12.07.02.04 — Matching numeric field dimensions

Author requested larger Mag. and theta labels, matching value boxes and right-aligned numbers. Use 14 px labels and identical seven-character-plus-border 44 px high boxes for all four inputs, with zero padding and tabular digits. At control widths of 210 px or less, stack both sets of labels consistently above their boxes rather than clipping enlarged labels; retain side-by-side A/B groups. Preserve desktop panel offset, graph sizing, exact SVG and existing scientific JS, mobile stacking, accessible names and touch targets. Source validation passed (14 chapters, 18 inherited candidates, zero new); registry passed; 156972 addition numerical assertions passed. Browser tests extended to verify matching dimensions, alignment and enlarged labels; attempted execution blocked by missing Chromium executable. No hosted acceptance, deployment or public VERSION change.


## v1.1.12.07.02.05 — Borderless numeric controls and resultant grouping

Author requested removal of visible value-box white space and borders, Reset beside Components, a matching two-column stacked Resultant group, and lower desktop control-column placement. Use transparent zero-border, zero-padding right-aligned editable values with dotted text underline and retained keyboard focus outlines. Keep the A/B group and 44 px input targets. Put Reset in the second cell of the Components row. Display signed R_x and R_y as two separate rows in the left half of a Resultant fieldset and resultant magnitude and direction in the right half. Only the display bindings change in JavaScript; solve, geometry, dragging and numerical precision unchanged. Vertically center the desktop panel against the SVG height using its unchanged grid track width; no vertical offset on mobile. Preserve all other content, exact SVG, and strict gates. Source validator passed (14 chapters, 18 inherited candidates, zero new); registry passed; 156972 addition numerical assertions passed. Browser test extended for borderlessness, reset alignment, resultant values and vertical placement; attempted execution blocked by missing Chromium binary. Hosted/physical mobile confirmation remains pending. No public VERSION change, deployment or consolidation.


## v1.1.12.07.02.06 — Correct resultant layout regression

Author screenshot showed overlapping labels, exposed accessibility-only text and vertically broken numeric values in the Resultant fieldset. Replace inherited description-list/result-row layout with an isolated two-column grid of four flex label/value pairs: R_x and R_y on the left, magnitude and direction on the right. Use programmatic accessible names directly on output elements, without visually hidden label text; keep numeric strings unbroken and wrap each whole value below its label only when necessary. Retain borderless editable inputs, reset placement, desktop vertical alignment, mobile stacking, exact SVG and all scientific JavaScript. Source validator passed (14 chapters, 18 inherited candidates, zero new); registry passed; 156972 addition numerical assertions passed. Extended browser fixture to check two-column placement and label/value bounds; attempted execution blocked by missing Chromium executable. Actual visual acceptance remains pending. No deployment, consolidation or public VERSION change.


## v1.1.12.07.02.07 — Fine alignment and bold vector notation

Author screenshot showed corrected two-column Resultant presentation. Move the desktop control panel 6 CSS px right and up to 12 CSS px up from its prior vertically centered placement, clamping upward shift at the top of the SVG. Bold only dynamically generated vector labels A, B (including −B), R; retain italic mathematical type, unchanged axes, exact SVG, mobile stacking, scientific JS and all other accepted content. Source validator passed (14 chapters, 18 inherited candidates, zero new); registry passed; 156972 addition numerical assertions passed. Browser fixture updated for new offsets and font weights; attempted execution blocked by missing Chromium executable. New visual layout confirmation remains pending. No deployment, consolidation or public VERSION change.


## v1.2.03.02 — Authorial style alignment (internal; public VERSION 1.2.00)

Reviewed all 14 Chapter 3 worked examples individually. Consolidated the racehorse, airplane and dragster derivations, refined transitions in the remaining examples, clarified the acceleration interpretation and motorboat initial conditions. Adopted a self-contained worked-example style guide; continuous symbolic-to-numerical blocks and inline model conditions are permitted. Private instructional reference excluded. All problem statements, figures, native code and saved outputs retained. No new calculus cross-book links. Source-level structural and numerical comparison completed; display precision differences retained where values agree after rounding. Rendered dropdown association and animation playback remain pending.


## v1.2.04 — Checkpoints and multimedia (internal; public VERSION 1.2.00)

Converted all 12 Chapter 3 margin checkpoints to the accepted main-text etamu-checkpoint format with unchanged visible questions and collapsed Check your reasoning answers. Answers cover signed displacement, distance, average velocity, graph slopes, speed, acceleration direction, piecewise constant acceleration, equation selection, pursuit, gravity and signed area. Migrated four legacy embeds to etamu-watch/etamu-video with original creator links and video IDs, contextual descriptions, descriptive iframe titles, 16:9 ratios and direct YouTube fallback links. Descriptions reflect the surrounding instructional context; external video content and availability were not independently checked. Preserved all three supplemental review links. Linked the existing displacement and vector-addition reminders to Chapter 2 using local MyST notebook paths (one section anchor); target source and heading verified, rendered resolution pending. No CalculusGuide connections. Only cells 3, 7, 10, 14, 17, 22, 32, 37, 42 and 48 changed from v1.2.03.02. All 14 examples, 15 native code cells, 27 saved outputs, numbered figure blocks, assignments and other 44 cells preserved. No new infrastructure or CSS.

Local verification: notebook schema, exact prompt preservation, figure-block equality, source validator (14 chapters, 18 inherited candidates, zero new), accepted registry, 60 Python tests passed (6 skipped), seven JS suites passed. Reading classification: conceptual 4644 to 4639; checkpoints 211 to 404; multimedia 0 to 46; examples 3455, assignments 472, reference 78, code lines 690, outputs 27, examples 14 and media blocks 8 unchanged; no Chapter 3 diagnostics. Pinned JupyterBook, Sphinx, MyST and docutils unavailable; rendered dropdown association, checkpoint collapse, Watch responsiveness, external playback, rendered links and animation playback remain pending. Existing computational outputs not reexecuted because unchanged. No baseline refresh, deployment, consolidation or handoff. Next v1.2.05.


## v1.2.04.01 — Explicit milestone publication gate (internal; public VERSION 1.2.00)

Ordinary main pushes and default manual runs build and deploy but skip milestone publication. Only a manual main dispatch with publish_milestone enabled and exact accepted VERSION and full commit SHA may publish after successful build and deploy. Both checkouts explicitly select the run SHA; publication checks the accepted version and SHA against HEAD. Existing tags are never forced or moved; remote tag identity is verified, existing releases are left unchanged, and API failures other than HTTP 404 stop publication. Source archives remain commit-specific. No instructional changes. Local checks: 68 Python tests passed, 6 skipped (including eight new publication tests, with mocked Git/GitHub commands and workflow structure assertions); seven JS suites passed; source validator 14 chapters, 18 inherited candidates, zero new; accepted figure registry passed. Hosted workflow evaluation, actual remote permissions and rendered acceptance remain pending. No deployment, tag changes or release creation performed. Next v1.2.05 after hosted hotfix confirmation.

## v1.2.04.02 — Narrative mathematical reasoning (internal; public VERSION 1.2.00)

Revised the prose in all 14 Chapter 3 Math sections individually (cells 4, 8, 11, 15, 18, 24, 27, 30, 33, 35, 38, 43, 45, 49). Physical motivation, intermediate interpretation and continuity between parts replace short equation-introduction clauses. All existing display equation blocks are identical; all text outside Math sections and the other 40 cells are unchanged, including native code and saved outputs. Added the permanent narrative standard to the worked-example guide, design principles and revision rules. Private homework excluded; calculus links deferred. Local checks: notebook schema, exact display-equation comparison, cell preservation, accepted figure registry, source validation (14 active chapters, 18 inherited candidates, zero new), 68 Python tests passed and 6 skipped, seven JavaScript suites passed. Unchanged code not reexecuted. Rendered acceptance and hosted milestone hotfix confirmation remain pending. No deployment, tag changes, consolidation or handoff. Next planned implementation v1.2.05.

## v1.2.05 — Fundamental kinematics figures (internal; public VERSION 1.2.00)

Five original SVG schematics generated by tools/generate_chapter03_figures.py; native labels retained. Revised and executed cells 5, 9, 19; full-resolution numerical derivative retained, 0.25 s display sampling in cell 19. All eight PNG previews inspected together. College Physics donor URL could not be retrieved from this environment; no donor assets copied. Original schematic curves are illustrative, not experimental data. Author figure-specific acceptance, hosted rendering and milestone hotfix confirmation pending. Source validator: 14 chapters, 18 inherited candidates, zero new. Python: 74 tests, 6 skipped; seven JS suites passed. No deployment or registry changes.

## v1.2.05.01 — Physical artwork and graph typography

Revised five SVG figures and executed three computational plots (cells 5, 9, 19). Figure 3.2 separates labeled motion stages above the graph; 3.3 uses detailed schematic carts and blue velocity/orange acceleration arrows; 3.4 uses four original stylized horse snapshots with increasing opacity, not photorealistic artwork. No intermediate quantitative horse data implied. Applied relative graph fonts and exact outward tick settings. Local PNG inspection performed; hosted width and mobile checks pending. Source validation: 14 chapters, 18 inherited candidates, zero new; accepted registry passed; 74 Python tests run (68 passed, 6 skipped); seven JS suites passed. No registry promotion or deployment. Public VERSION remains 1.2.00. Next: v1.2.05.02 shared tangent framework; v1.2.05.03 native tab-set integration; v1.2.06 after author acceptance.


### v1.2.05.02 — corrective artwork and typography

Removed the answer-revealing strip and caption from Figure 3.2; Figure 3.3 uses two aligned tracks with a repeated turning point and progressive opacity. Applied 20-point base font and existing outward tick requirements to all eight outputs. All eight passed rendered text bounding-box checks; numerical stream outputs unchanged for cells 5, 9, 19. Five notebook cells changed, 49 unchanged. Source check: 14 chapters, zero new candidates; Python 68 passed, 6 skipped; seven JS suites passed; accepted registry check passed. Local PNG inspection only; hosted and mobile rendering pending. Shared tangent interactive development deferred to v1.2.05.03, integration to v1.2.05.04; no new artwork locked. Public VERSION remains 1.2.00.

### v1.2.05.03 — plotting corrections and standalone slope prototype
Cells 5, 9, 19 regenerated with explicit plotting parameters; stdout unchanged. Five static figures regenerated; eight figures pass text bounding-box checks. Shared standalone slope activity supports both position and velocity models, endpoint and tangent sliders, reset and numerical slopes. Native integration deferred. Remaining computational-cell style corrections, donor interactive comparison, visual/browser acceptance and direct manipulation remain outstanding; candidate is not fully accepted. Public VERSION unchanged.

### v1.2.05.03 corrective review
CSS isolation fixed; source and local regressions pass. See VERIFICATION.md for remaining coding-style and browser acceptance gates. Do not advance until accepted.


## v1.2.05.03.01 — Authorial code and shared-slope corrective implementation (internal; public VERSION 1.2.00)

- Audited all 15 native Python cells. Migrated 25, 28, 34, 36, 39, 40, 44, 46 and 50 to explicit authorial plotting settings: 20-point base, relative large/x-large text, explicit fs/ms/lw/s, outward 6/3 major and 3/2 minor ticks, plain procedural code, and unwrapped calls where practical. Replaced cell 50's configuration dictionary with direct panel calls. Adjusted plot dimensions, legend placement, annotations and a few Chapter 3 display bounds for legibility only. Continuous analytical verification curves stay continuous; sampled examples retain measurement emphasis, and cell 19 retains its 0.01 s computational grid and 0.25 s display sampling. Calculation-only cells 12, 16 and 31 unchanged, as are already revised cells 5, 9 and 19.
- Executed all 15 cells in isolated Agg sessions. All stream outputs match the corrected v1.2.05.03 overlay exactly; regenerated nine saved graphical outputs, including all 502 pursuit animation frames. Checked text bounds on all 11 computational plots, the animation catch frame and five static source figures, followed by visual inspection. Adjusted annotation/legend placement where guides or curves crossed text. Saved outputs remain visible (27 total). No numerical algorithm or problem data changed. All 14 worked examples, 12 checkpoints, Watch blocks and notebook metadata preserved. One main-text change in cell 17 removes obsolete panel a/b references to the single Figure 3.5 and explains the acceleration sign change.
- Inspected the user-supplied CalculusGuide-main.zip, specifically _extras/_static/interactives/secant-tangent.html and .js. The donor uses f(x)=x², fixed base (1,1), signed h, separate secant/tangent styles, reset and undefined quotient at h=0. Physics uses independent illustrative position/velocity models with a common adjustable base time, signed h, domain clipping, illustrative discrete points, faint model and live slopes with physical units. Both figures 3.1 and 3.5 now show the same construction as the reset state (base 2 s, second time 3 s); regenerated those two SVGs only. Added pointer manipulation, keyboard-native controls, accessibility readouts and zero-interval handling. The standalone activity remains CSS-isolated. No donor files copied into this repository, no new cross-book links.
- Source validator and accepted registry pass. 74 Python tests run (68 passed, 6 skipped); all eight JS suites pass including 6,561 signed endpoint pairs and both DOM control fixtures. Added standalone browser fixture for two modes, four viewports and both themes; attempted run blocked because the installed Chromium launcher points to a missing executable. Pinned JupyterBook/Sphinx unavailable; hosted responsive rendering, actual animation playback and author figure-specific acceptance remain outstanding. Figures 3.2–3.4 kept byte-identical; their original schematic cart and horse are not photorealistic and remain subject to author review. No asset locked and no accepted registry or reading baseline refreshed.
- Cumulative archive relative to exact v1.2.00 source (SHA-256 44e51c78886d25720735bc01f1449bb85f658ee36ceec7305560ef0cdbe3d9a3). All other chapters and public VERSION unchanged; milestone workflow unchanged from corrected v1.2.05.03. No deployment, consolidation, tag/release creation or handoff. Do not advance to v1.2.05.04 integration until outstanding interactive and artwork acceptance checks are satisfied; successful checks alone do not require new versions. Later Chapter 1–2 typography harmonization remains scheduled for v1.2.11 with exact axis limits and explicit author authorization.

## v1.2.05.03.02 — Caption-led figures, compact limits and standard plotting size (internal; public VERSION 1.2.00)

Author-directed correction before tab integration. Removed plot titles; retained captions, axis labels, legends and necessary schematic row labels. Specified major and minor tick locators in all 12 graphical code cells, including the booster colorbar and pursuit horizontal track. Use the established 20-point base, relative label sizes and outward 6/3 and 3/2 ticks; omit the nonphysical animation ordinate ticks. Set single-panel computation plots to 7 × 5 inches at 120 dpi, with explicit figure creation and subplot assignment; stacked plots use 7 × 9 inches at 120 dpi for legibility. Tightened quantitative limits to data, necessary physical references and minimal marker/annotation clearance; static Figures 3.1, 3.2 and 3.5 regenerated with explicit tick intervals and tighter bounds, retaining their schematic dimensions. Figures 3.3–3.4 and all accepted artwork remain byte-identical. Exercise 3.5 (cell 19) shows three dark solid tangents, linewidth 3, spanning 1.7 s each, with verified exact slopes +10, 0 and −10 m/s²; unchanged 0.01 s computational spacing and 0.25 s plotted sampling. Standalone slope activity adds quarter-unit minor ticks in both modes.

Executed all 15 code cells with isolated Agg; exact previous stdout, no changed numerical data/algorithms or problem wording. Regenerated PNGs and 502 animation frames; inspected all changed static plots and the catch frame; rendered text bounding boxes passed. Adjusted placements where legends, annotations or curves collided during fixed-size conversion. All Markdown cells, notebook metadata, other chapters, existing captions, protected artwork, public VERSION and milestone workflow preserved. Notebook schema, accepted registry and source regression (14 active chapters, 18 inherited candidates, zero new) pass; 74 Python tests run (68 pass, 6 skip); all eight JavaScript suites pass including minor tick DOM assertions. Pinned JupyterBook and actual browser rendering/animation playback remain unverified; standalone Chromium launch failed. Author acceptance remains pending; no asset locked. No new CalculusGuide links, deployment, consolidation, tag/release creation or handoff. Chapter 1–2 typography harmonization remains scheduled, preserving exact axis limits. Do not advance to v1.2.05.04 until outstanding acceptance gates are satisfied.

## v1.2.05.03.03 — Local tangent segments (internal; public VERSION 1.2.00)

Author corrected tangent appearance: a tangent is displayed over the two immediate neighboring illustrative sample times, not extended beyond them. In Exercise 3.5 (cell 19), use a thick (4 pt) dashed orange stroke over 0.50 s (one 0.25 s display interval on either side of each selected time); the analytical/numerical tangent slopes remain +10, 0 and −10 m/s². Tightened the upper velocity limit to 21 m/s because the long tangent no longer needs additional headroom. Figure 3.1 and its paired Figure 3.5 use the tangent at 1 s and secant from 1 to 2 s, with the tangent spanning 0.75–1.25 s and the horizontal Δt guide labeled below. The tangent has slope 2, the secant slope 1, in appropriate physical units; the guides intersect the tangent only at its selected point. Preserve their solid tangent versus dashed secant distinction. The shared standalone activity matches the revised default and uses the bracketing displayed sample times (clamped at domain boundaries) for the tangent extent, including between-sample selections. No new CalculusGuide links.

Regenerated the two SVGs and one notebook saved PNG; visually inspected all three actual outputs. The rendered text bounds checks passed; actual Matplotlib tangent/ secant slope, endpoint and line-style checks passed; cell 19's stdout and numerical sample spacing remain unchanged. All other notebook cells and outputs, native labels, captions, metadata, other figure assets, accepted chapters and milestone workflow are unchanged relative to v1.2.05.03.02. Notebook schema and accepted registry pass; source checks: 14 active chapters, 18 inherited candidates, zero new. All eight JavaScript suites pass (including enhanced default, neighboring-sample and reset DOM assertions); 74 Python tests run, 68 pass and 6 skip. Attempted standalone browser test but Chromium launch fails; hosted/author/rendered acceptance remains pending. No deployment, consolidation, registry promotion or agentic handoff. Do not advance to 1.2.05.04 before acceptance.

## v1.2.05.03.04 — Wider computational figures (internal; public VERSION 1.2.00)

Author selected 10 inches at 120 dpi for native computation plots to make better use of the JupyterBook content area. Changed only the figure width in the 12 Chapter 3 graphical cells (5, 9, 19, 25, 28, 34, 36, 39, 40, 44, 46, 50). Standard single-panel/animation canvas: 10 × 5 inches (1200 × 600 pixels); stacked panels: 10 × 9 inches (1200 × 1080 pixels). Retained original heights, exact axis limits, tick locators and geometry, typography, marker size, line width, local dashed tangent construction, figure captions, numerical sampling, calculations, and problem data. All native figure labels, existing static artwork and standalone activity remain unchanged. Updated permanent design principles, figure guide and Python style guide.

Isolated Agg execution regenerated all 11 computational PNG outputs and all 502 frames of the pursuit animation; stdout matched the preceding release exactly. Actual output previews, including the catch frame, inspected; local rendered text bounding-box overlap/clipping checks passed. Notebook schema and output count (27) preserved; source check: 14 chapters, 18 inherited candidates, zero new; accepted figure registry and all eight JS suites pass; 74 Python tests run, 68 pass and 6 skip. Actual JupyterBook page sizing remains to be checked in hosted rendering; no deployment, consolidation, author acceptance, artwork locking or handoff. Retain public VERSION 1.2.00 and the existing acceptance gates before .05.04 integration. Previously accepted Chapters 1–2 remain protected pending their scheduled typography work.

## v1.2.05.03.05 — Half-interval tangent overhang (internal; public VERSION 1.2.00)

Author requested a half displayed-sample interval beyond each immediately neighboring sample for tangent segments. At 0.25 s displayed sample spacing, this gives 0.125 s beyond each neighbor, a total 0.75 s span centered on an interior selected sample. Exercise 3.5 retains the thick 4 pt dashed brown-orange tangent, 10 × 9 inch figure at 120 dpi, exact axis limits, data, numerical difference method and selected times. Figures 3.1 and 3.5 retain a solid contrasting tangent at 1 s, now spanning 0.625–1.375 s; secant triangle untouched. The shared slope interactive applies the same half-interval overhang to neighboring displayed samples, clipping at domain boundaries; default, between-sample and endpoint fixtures updated. The permanent design standard was reconciled in the design principles, figure guide and Python style guide.

Only cell 19 code/PNG and the two named SVGs regenerated. Actual Matplotlib slopes and endpoints verified; graphical inspection and rendered text overlap bounds passed for all three. Cell 19 stdout identical; 501 computational and 21 displayed samples unchanged; slopes +10, 0, −10 m/s² unchanged. All other notebook cells, 27 saved outputs, original captions, public VERSION, previous accepted artwork and milestone workflow preserved. Notebook schema and accepted registry pass; source validation 14 chapters, 18 inherited candidates, zero new; 74 Python tests run (68 pass, 6 skip), all eight JS suites pass. Hosted/browser rendering and author acceptance remain outstanding; no deployment, consolidation, artwork locking, or handoff. No CalculusGuide links added.

## v1.2.05.03.06 — Unified solid tangent style (internal; public VERSION 1.2.00)

Author requests solid tangent lines in Exercise 3.5 to match Figures 3.1 and 3.5 and the shared slope interactive. Changed cell 19 only from dashed to solid, retaining 4 pt thickness, contrasting color, the 0.75 s local extent, exact axis limits, 10 × 9 inches at 120 dpi, and all calculations and sampling. Regenerated its visible PNG in isolated Agg execution. Actual tangent slopes +10, 0, −10 m/s², 501 computational samples, 21 displayed samples, rendered text bounds and exact stdout verified. The new output was visually inspected. Updated the permanent figure and Python design standards to preserve thick solid tangents and distinguish dashed secants where appropriate. All other notebook cells, 27 outputs, static artwork, shared interactive, accepted registry, milestone workflow and other chapters unchanged. Notebook schema and source validation pass (14 chapters, 18 inherited candidates, zero new); accepted registry passes; 74 Python tests run, 68 pass and 6 skip; eight JS suites pass. Hosted and author acceptance remain pending. No deployment, consolidation, asset locking, or handoff.

## v1.2.05.03.07 — Embedded activity bridge prerequisite (internal; public VERSION 1.2.00)

Pre-integration inspection found the slope activity lacked the shared bridge script and required activity root. Added the existing bridge.js, etamu-activity root ID and explicit light/dark color-scheme overrides. No graph, numerical logic, notebook or accepted artwork changes. Source validation passed (14 chapters, 18 inherited candidates, zero new); eight JS suites and accepted registry passed. Chromium launched but file navigation was blocked by ERR_BLOCKED_BY_ADMINISTRATOR; actual browser and pinned JupyterBook acceptance remain outstanding. Native tab integration remains gated; no deployment or handoff.

## v1.2.05.04 — Native static-first slope integration (internal; public VERSION 1.2.00)

Author explicitly authorized source integration before hosted acceptance, superseding the earlier integration gate only. Converted the two figure-md blocks in Chapter 3 cells 7 and 17 to native etamu-tab-figure wrappers with unchanged labels and exact captions, static-first tab-set, native SVG image directives (original alt text), and Explore interactive tabs using the shared slope activity in position and acceleration modes respectively. Added lazy iframe titles and matching secure standalone links. A scoped CSS class preserves the original 650 px maximum image width inside the existing wide-figure layout. Both SVGs and both activity files are byte-identical to .03.07; all other notebook cells and metadata, 15 computational cells and 27 outputs, cross-references, earlier chapters and protected assets remain unchanged. Added two source-contract unit tests. Source validation: 14 active chapters, 18 inherited candidates, zero new. Notebook schema and exact preservation checks passed; accepted registry passed; 76 Python tests (70 pass, 6 skip), eight JS suites passed. Reading classification: conceptual 4637, examples 4421, checkpoints 404, assignments 472, reference 78, code lines 895, outputs 27, examples 14 unchanged; multimedia 46 to 88 words, media blocks 8 to 10; no diagnostics. Parsed reconciliation remains pending.

Hosted acceptance remains separate: verify native figure numbers 3.1 and 3.5, caption placement, cross-reference destinations, SVG publication, default static tab, keyboard tab switching, iframe resize on activation, theme propagation, reset, signed interval/zero behavior, drag and touch controls, no clipping or overflow at 320/375/768/1200 px in both themes, standalone links, and unchanged Exercise 3.5. Chromium file navigation failed with ERR_BLOCKED_BY_ADMINISTRATOR; pinned JupyterBook/Sphinx unavailable. No hosted acceptance, artwork locking, deployment, consolidation, tag/release or agentic handoff. Next planned development: v1.2.06 application figures, subject to outstanding acceptance gates. Public VERSION stays 1.2.00.

## v1.2.06 — Application figures (internal; public VERSION 1.2.00)

Replaced Figures 3.6–3.10 with reproducible local SVG schematics, preserving figure labels and all 15 code cells and 27 saved outputs. Aircraft final speed removed from problem caption; no stopping claim at 40 s (verification gives +10 m/s and 1600 m). Dragster snapshots schematic, displacement unknown; ramp retains 200 m and unknown time. Generic pursuit uses shared direction and common times; free fall shows only pre-impact samples at 0–3 s with upward positive, avoiding disclosure of impact time or velocity. Original OpenStax section attribution retained. Chose schematic vehicles rather than unverified donor artwork; no duplicate solution graphs in problem statements. Source validation 14 chapters, 18 inherited candidates, zero new; 76 Python tests (70 pass, 6 skip), all eight JS suites, notebook schema and accepted registry pass. Five generated figures pass text bounds checks; preview montage inspected and label placement adjusted. Actual hosted rendering, asset publication, mobile layout and author visual acceptance pending; no deployment, locking, consolidation or handoff. Next v1.2.07 Manim authoring.


## v1.2.06.01 — Realistic Chapter 3 artwork refinement (internal; public VERSION 1.2.00)

Seven unaccepted artwork candidates refined: 3.3 cart in two rows with the exact original equal-time positions and signed arrows; 3.4 standing/galloping horse snapshots with increasing opacity, original known times and velocities; 3.6 aircraft still moving after 40 s; 3.7 accelerating dragster with unknown displacement; 3.8 entry/merge sedan with 200 m and unknown time; 3.9 two differently colored sedans on separate lanes aligned at common position; 3.10 tall building, roof 0, ground −98 m, ball samples at 0–3 s computed from −4.9 m/s and −9.81 m/s². Generated realistic isolated artwork, retained source atlas/tower, reproducible lossless crops and vector composition script. Repeated horse poses and schematic separations are illustrative, not measured; ball marks enlarged for visibility. No external donor art reused. Original attribution and all captions remain unchanged; separate illustration provenance is in Chapter03/figures/illustrations/README.md.

The entire notebook is byte-identical to cumulative v1.2.06 (15 code cells, 27 saved outputs); Figures 3.1, 3.2, 3.5, existing interactives, all other chapters, accepted figure registry, workflow, public VERSION and milestone gates remain unchanged. Seven actual PNG previews inspected; rendered text overlap/clipping checks passed, and manual line/label corrections applied. SVGs embed all required sprites, so no external links are needed. Source validator via system Python: 14 active chapters, 18 inherited candidates, zero new; notebook schema and accepted registry passed; 76 Python tests (70 pass, 6 skip) and all eight JS suites passed. Pinned JupyterBook/Sphinx and hosted responsive/author acceptance remain outstanding. No artwork locked, deployment, consolidation, tag/release creation, or agentic handoff. No new CalculusGuide connections. Next planned development v1.2.07 Manim, after realistic artwork review; no new version for successful routine checks or author acceptance alone.

## v1.2.07 — Chapter 3 Manim author-render candidates (internal)
Self-contained `tools/manim/Chapter03_manim.ipynb`, scene source, embedded candidate cart and shared arrow helper; three scenes: SecantToTangent (x=1+4t−t², base t=1, positive interval approaches zero), MotionGraphs (x=4t−t², v=4−2t, a=−2, reversal at 2 s), PursuitMotion (gazelle 10t, cheetah 2t², equal speeds at 2.5 s, catch at 5 s and 50 m). Pursuit uses schematic markers, not unrelated vehicle artwork. Colab CPU setup, low-quality previews, 1080p60 final MP4s, actual final-frame posters and grouped ZIP. Final-frame poster is not yet the proposed three-state composite. Source validation 14 chapters, 18 inherited candidates, zero new; 77 Python tests (71 passed, 6 skipped), eight JS suites passed, notebook schema and accepted registry checked. Manim render, graphical overlap/framing, Colab install, actual posters, hosted and author acceptance pending. No instructional notebook or artwork changed; public VERSION 1.2.00. Stop for author render and review before integrating media. No deployment, consolidation, locking or handoff.

## v1.2.07.01 — External Manim artwork (internal; public VERSION 1.2.00)
Removed embedded Base64 cart from author notebook; external transparent PNG bundle includes byte-identical cart and new AI-generated cheetah/gazelle crops. Validated extraction and RGBA checks in a clean temporary directory. Pursuit sprites use separate lanes and exact original position functions; fixed poses and illustrative sizes. Native graphs, vectors, timing and rendering settings unchanged. Notebook schema, scene syntax, motion test, source validation (14 chapters, 18 inherited candidates, zero new), accepted registry, 71 Python passes/6 skips and eight JS suites passed. Actual Manim rendering, Colab installation and visual acceptance pending. No deployment, consolidation, locking or handoff. Next: author render and review before media integration.


### v1.2.07.02 - Standalone Manim helper cell
The Colab notebook writes smooth_arrows.py in a dedicated %%writefile cell after asset validation and before scene preparation. Helper and scene source are unchanged. Continue using the v1.2.07.01 asset ZIP. Notebook schema and Python syntax validated; rendering and hosted acceptance remain pending.

## v1.2.07.03 — Code quality and programming literacy (internal; public VERSION 1.2.00)
Audited all 15 Chapter 3 code cells. Removed redundant imports, excess whitespace and repeated shared-axis settings; consolidated common formatting in spaceship, free-fall and motorboat plots and repeated animation callback operations. Retained explicit numerical algorithms and established plotting constants. Added Writing Readable and Maintainable Code Tip after spaceship solution dropdown (cell 35), covering loops, single-screen visibility, debugging and human review of AI-generated code. Code lines 895 to 864; longer animation and specialized numerical/plotting cells intentionally remain explicit. Executed old/new code independently with Agg: stdout identical for all 15 cells, pixel-identical 11 static plots, all pursuit frame callbacks executed and five sampled frames pixel-identical; HTML encoding not rerun, original 27 saved outputs preserved exactly. Notebook schema, accepted registry, source validation (14 chapters, 18 inherited candidates, zero new), 71 Python passes/6 skips and eight JS suites passed. No changes to Manim authoring files or artwork. Hosted rendering, Tip layout and Manim author rendering remain pending. No deployment, consolidation, locking or handoff.

## v1.2.07.04 — Manim performance and simplification (internal; public VERSION 1.2.00)
MotionGraphs replaces eight always_redraw objects with persistent velocity/acceleration arrows, three dots and three translated dashed cursors. Velocity uses shared arrow_geometry, hides shaft/head at zero and restores them after reversal; constant acceleration translates. Pursuit and secant markers persist; variable-length secant dashed lines retain reconstruction for dash spacing. Clock skips unchanged displayed values; initial sprite positions set explicitly. Physics functions, scene play/wait timing, assets and shared helper unchanged. Direct independent preview and final commands follow STR reference style; native last-frame PNG, 1080p30 Cairo MP4, normal caching, no explicit FFmpeg extraction or render wrapper. Grouped six-file export fixture passed; notebook schema, source parity and syntax passed. Source validation 14 chapters, 18 inherited candidates, zero new; accepted registry passed; 71 Python passes/6 skips and eight JS suites passed. Actual Manim rendering, native output paths, visual equivalence and performance benchmark remain author-runtime checks. Chapter notebook unchanged. No deployment, consolidation, locking or handoff. Next: author render and review.

## v1.2.07.05 — Rendered layout and archive corrections
Author reported Manim 0.22.1 render completed in about one minute; pin updated to that version. Reviewed nine representative frames (15%, 50%, 90% of each supplied video) and final posters. Shortened and inset motion track, attached vector identifiers to moving anchors, aligned graph plotting bounds and placed time labels below plots. Increased pursuit sprite sizes, separated lanes and graph clearance, inset secant graph. Physics, play/wait timing, artwork and arrow helper preserved. Explicit output names and recursive discovery accept exact and ManimCE-version-suffixed names, reject missing, empty or duplicate outputs before opening ZIP. Nested/suffixed, missing and duplicate fixtures passed. Notebook schema/source parity and syntax checked; 77 Python tests (71 pass, 6 skip), JS suites and accepted registry passed; source validation 14 chapters, 18 inherited candidates, zero new. Actual corrected rendering, native CLI naming and visual clearance remain pending author verification. Public VERSION unchanged; no integration or deployment.

## v1.2.07.06 — Accepted Manim integration (internal; public VERSION 1.2.00)
Author explicitly approved all five rendered acceptance criteria for v1.2.07.05 on 2026-12-27. Successful six-file author archive; exact MP4 and PNG bytes copied into existing _static/videos and _static/images directories. SecantToTangent added as third tab of Figure 3.1 (static, interactive, animation); MotionGraphs paired with Figure 3.3 (static first); PursuitMotion placed after the existing worked verification and before Free Fall to avoid answer leakage. All use Watch, native controls, playsinline, metadata preload, responsive width, direct link and credit. Original captions, figure labels, all other cells, 15 code cells and 27 outputs preserved; no static artwork changed. Registry adds 12 file hashes and three presentation-cell hashes, retaining all prior entries. Author-approved media are protected; integration presentation is protected against drift but hosted visual acceptance is pending. Reading audit: conceptual 4785, examples 4440, checkpoints 404, assignments 472, reference 78, code 864, outputs 27, examples 14 unchanged; multimedia 88 to 176 words, media blocks 10 to 13, no diagnostics. Source validation 14 chapters, 18 inherited candidates, zero new; registry passed; 79 Python tests (73 pass, 6 skip), eight JS suites passed. Sphinx unavailable; native numbering, static publication, playback, keyboard and responsive presentation require hosted review. No deployment, consolidation or handoff. Next v1.2.08 standalone interactive scope review; do not alter protected cells without explicit authorization.


## v1.2.07.07 — Hide redundant pursuit player (internal; public VERSION 1.2.00)

Author requested hiding the legacy Matplotlib pursuit player after accepted Manim integration. Added `remove-output` to Chapter 3 cell 40 only; retained executable source and saved outputs. Cell 39 retains numerical verification and static plot; accepted Watch cell 41 and registry remain unchanged. Notebook schema and exact metadata-only comparison passed. Hosted output suppression pending.

## v1.2.08.01 — Signed motion standalone (internal; public VERSION 1.2.00)
Author approved three activities: signed motion, signed area, free fall, followed by standalone audit (.08.04) and integration (.09). Added signed-motion HTML/JS using existing cart and iframe bridge, display-first 75/20/5 layout, text-color toggles, three results and responsive stacking. Native range controls and reset; optional velocity graph; no notebook integration. Next .08.02 signed area. Existing accepted assets and presentation cells unchanged.


## v1.2.08.01.01 — Signed-motion arrow proportions
Author preview showed arrowheads dominating short vectors. Increased velocity scale from 7 to 11 and acceleration scale from 22 to 36 SVG units per physical unit. Open heads use user-space sizing capped at 10 SVG units and 35% of vector length; zero vectors remain hidden. All 6,273 sampled states pass endpoint and head proportion checks. Source validation: 14 chapters, 18 inherited candidates, zero new; accepted registry passes. Browser visual acceptance pending. Layout, artwork, notebook and public VERSION unchanged. No integration or deployment.


## v1.2.08.02 — Signed-area kinematics (internal; public VERSION 1.2.00)
Author approved signed-motion v1.2.08.01.01 including corrected arrow proportions; protect its HTML and JS hashes. Added standalone signed-area HTML/JS with existing bridge, fixed axes, exact piecewise trapezoid integration split at zero, signed shading, adjustable ordered bounds, text-color mode buttons, reset and units. Velocity mode uses four full-width results; acceleration mode uses three below controls. Bounds crossing moves the other bound to the same value. Native range controls rather than graph dragging; mobile stacking at 700px. 131,733 numerical cases passed, all existing JS suites passed, 79 Python tests (73 passed, 6 skipped), source validation 14 chapters/18 inherited/zero new. Browser visual and keyboard acceptance not performed; author preview required. Notebook and prior activity files unchanged. Next v1.2.08.03 vertical free fall. No integration, deployment or consolidation.

## v1.2.08.03 — Vertical free fall (internal; public VERSION 1.2.00)
Author accepted signed-area v1.2.08.02; protect HTML and JS hashes. Added standalone free-fall HTML/JS using existing building artwork and bridge, fixed g=9.81, signed launch velocity, exact apex and impact selection, normalized time slider, synchronized height graph, adaptive vector heads and display-first layout. Building illustrative, ball gradient SVG. 33,936 sampled states passed energy, bounds and vector checks. Browser visual and keyboard review pending. No notebook integration or deployment. Next .08.04 standalone audit.


## v1.2.08.04 — Standalone audit and acceptance
Author accepted free fall v1.2.08.03; protect HTML/JS and referenced building/cart artwork. All three activity sources and notebook unchanged. See Design/CHAPTER03_STANDALONE_AUDIT.md for source compliance, 171,942 numerical cases, browser limitations, potential vector visibility defect and v1.2.09 integration plan. No integration or deployment.

## v1.2.08.04.01 — Authorized vector visibility candidate

Author explicitly authorized only vector-group visibility correction. DOM fixtures executing actual scripts reproduce visible child arrows with Vectors off in both original activities; corrected scripts pass toggle, slider redraw, graph toggle, free-fall apex/impact and reset checks. Only the vectors group uses display none/inline; graph visibility and all other code unchanged. Accepted hashes remain unchanged pending author reacceptance; strict registry and check_book intentionally fail on candidate. No bypass or deployment permitted. Browser rendering not verified; DOM fixture models SVG inheritance, not a browser. All 12 JS suites passed; candidate Python 77 tests: 70 pass, 6 skip, 1 expected registry error; baseline registry tests 2 pass and baseline source validation 14 chapters/18 inherited/0 new.

Authorized exception ledger (old accepted hash -> candidate hash):
- `_static/interactives/signed-motion.js`: `59f23422f8cbb63b00fc0f20d54704a9191aa8273e85620b69ed0d0b592bf452` -> `34d1da56096adc2eb8de118b8749e8802d578b4a843a3aa66eaaad412ee4a481`
- `_static/interactives/free-fall.js`: `7417dd74d56432d03053e00c7fc26d38e605a3369d2f579540552e3de740245e` -> `e12ac72d5232ba83a09cd30451b480cba14888293beeca415bf1b6f115799468`

Reaccept both corrected previews before updating only these two protected hashes and rerunning strict checks. Public VERSION unchanged; no notebook integration, deployment, consolidation or handoff.


## v1.2.08.04.01 — Final author reacceptance
Author confirmed all six corrective criteria. Only the two authorized JavaScript hashes were updated; all other registry fields and source assets retained. Exception closed. Cumulative checkpoint relative to v1.2.03.01 reconstructed from v1.2.00 plus its cumulative archive. No integration, deployment, consolidation or handoff. Public VERSION remains 1.2.00.
Strict registry passed (79 protected files); check_book: 14 chapters, 18 inherited candidates, zero new. Python: 73 passed, 6 skipped; all 12 JS suites passed, including 171942 new-activity numerical cases and vector visibility fixtures. Hosted rendering, keyboard, mobile and native build remain unverified.


## v1.2.09 — Standalone Explore integration (internal; public VERSION 1.2.00)
Integrated signed motion, free fall and signed area in existing Chapter 3 markdown cells 22, 42 and 48 respectively. Signed area inserted between signed-area explanation and constant-acceleration derivation; other two appended. Concise prediction prompts, native Explore admonitions, lazy titled iframes and direct new-tab links. No new CSS, figure labels or cell indices. Exact accepted input manifest verified; only these three cells differ, all 15 code cells and 27 saved outputs retained, all 79 protected files and registry unchanged. New source integration tests pass. Python 81 tests: 75 pass/6 skip; all 12 JS suites pass, including 171,942 numerical cases and vector visibility fixtures. check_book: 14 chapters, 18 inherited candidates, zero new. Notebook schema valid. Reading inventory: conceptual 4785, examples 4440, checkpoints 404, assignments 472, reference 78, multimedia 176 to 289 words, media blocks 13 to 16, code 864 lines, 14 examples, 27 outputs; no diagnostics. No historical reading baselines refreshed.
Hosted acceptance pending: exact deployed source, native MyST rendering, Explore placement, static asset publication and direct links, iframe height/theme sync and origin/source safeguards, keyboard focus/reset, toggles during slider changes, arrow clearance at apex/impact, mobile touch and no overflow at 320/375/768/1200px and iframe widths around 700px in both themes. Verify existing static-first slope/Manim tabs, figure numbering/cross-references, and pursuit output suppression. Pinned JupyterBook/Sphinx unavailable; prior Chromium navigation blocked; browser checks not rerun. Source tests do not certify rendered behavior. v1.2.10 only if hosted defects require correction; obtain explicit authorization before changing accepted assets. No deployment, consolidation or handoff.


## v1.2.10.01 — Hosted asset and sizing correction (public VERSION 1.2.00)
Author approved revised Display-First standard: top-aligned 75:20 desktop target, compact labels, controls and readouts, four or more results full-width, responsive stacking when readability requires, no internal iframe scrolling. Preserve touch targets and text-only toggles. Layout implementation deferred to .02 signed motion/free fall, .03 signed area, .04 shared slope, .05 combined audit/reacceptance. Hosted screenshots show missing cart/building and scrollbars in all five presentations. Raw SVG image URLs pointed outside _static to chapter artwork not guaranteed to be published at original paths by Sphinx. Copy exact accepted PNG bytes into _static/interactives/artwork and reference locally; originals unchanged. Child bridge previously measured root bottom without trailing margins; Chapter 3 activity reports include root/body bottom margins and report again on load/font readiness. Actual hosted causes and scrollbar elimination require rendered confirmation. Parent origin/source validation unchanged. Add build-output dependency gate before deployment. Self-contained previews must verify embedded bytes, repository-relative tests must resolve assets, published checks must inspect actual build tree and browser image loads, iframe heights, theme, tabs and resizing. Two HTML hash exceptions authorized, registry unchanged until author reacceptance; strict gate intentionally fails candidate. No notebook, scientific JS, artwork geometry or presentation edits. No deployment or handoff.


## v1.2.10.02 — Compact motion layouts
Signed-motion and free-fall HTML only: top-align display, remove auto result spacing, compact label/value grid and result boxes, three-column text toolbar, retain 44px controls. Stack at 900px rather than 700px to avoid unreadable narrow desktop columns; below 420px stack results. SVG geometry, JS, artwork URLs, bridge, notebooks and registry unchanged. Natural SVG height follows existing graph viewBox behavior; control height remains a lower bound. Actual rendered clearance, touch targets and iframe scrolling require browser acceptance. Authorized HTML exceptions extended; hashes remain pending. Next .03 signed-area layout. No deployment or handoff.


## v1.2.10.03 — Compact signed-area layout
Author approved .02 motion and free-fall previews; combined registry reacceptance remains pending. Signed-area HTML only: top-align graph, compact controls, separate label/value grid, two-row mode toolbar with Reset beside velocity mode, 900px responsive breakpoint, 44px native targets, compact three-result acceleration mode and full-width four-result velocity mode. SVG and scientific JS unchanged. Third authorized HTML exception recorded; registry unchanged. All 12 JS suites pass (131733 signed-area cases); Python 75 pass/6 skip and check_book 14 chapters/18 inherited/0 new with three original accepted HTML files temporarily restored, then candidates reinstated. Strict candidate registry intentionally fails; exactly three protected file hashes differ. Browser and hosted acceptance pending. Next .04 shared slope layout. No deployment, consolidation or handoff.


## v1.2.10.04 — Shared slope layouts
Author approved .03 signed-area preview. Shared slope HTML reorganized into top-aligned 75:20 display/control columns, compact sliders and Reset, right legend and four full-width results; stack below 900px. JS only splits second time and quantity change readouts; graph, mathematics and pointer handling unchanged. Both mode previews supplied. Slope files are not in accepted registry; no new protected hash exception. Existing three exceptions remain pending; notebook and registry unchanged. All 12 JS suites pass including 6561 slope endpoint pairs and both DOM modes. Python 75 pass/6 skip and check_book 14 chapters/18 inherited/0 new with three accepted HTML files temporarily restored, then candidates reinstated. Browser and hosted checks pending. Next .05 combined audit and reacceptance. No deployment or handoff.


## v1.2.10.05 — Combined author reacceptance and strict validation
Author explicitly accepted both slope layouts and all five Chapter 3 presentations. Verified exact .04 input manifest (417 files). Exactly three existing protected HTML hashes differed and matched documented authorized candidate hashes; updated only these three hashes, added shared slope HTML/JS and byte-identical published cart/building PNGs (83 protected files total). Closed publication exceptions. No changes to interactive implementations, notebooks, presentation cells, artwork, workflow or scientific calculations. Strict registry and check_book pass on actual corrected source (14 chapters, 18 inherited, zero new); Python 75 pass/6 skip, all 12 JS suites pass including 6561 slope pairs, 171942 motion/area cases and DOM fixtures. No temporary restoration or bypass. Public VERSION 1.2.00. Hosted acceptance remains pending: actual build-output dependency gate, image loading, iframe resizing without scrollbars, graph toggles and mode changes, responsive layout at 320/375/768/900/1200px including breakpoint edges, keyboard and touch, light/dark, static-first tabs and unchanged numbering/cross-references. Native build and rendered link checks not performed. Next: author deploys and verifies hosted acceptance before v1.2.11 typography planning; corrective release only if necessary. No deployment, consolidation or handoff.


## v1.2.10.06 — Sidebar-aware responsive candidate
Four shared HTML implementations (five presentations) retain side-by-side layout at iframe widths >=480px, with a 156px minimum control column and 20% target, remaining width for display and up to 5% gap. Below 480px stacking permitted. Actual repository custom.css sets Explore iframe width calc(100% - 12px), border-box, and 1px border; nested tabs consume additional width. Pinned Sphinx Book Theme 1.1.4 CSS is unavailable locally; no exact upstream sidebar dimensions or rendered content maximum can be certified. Preview harness uses actual custom.css plus explicitly estimated shell dimensions, selectable browser widths 1024/1280/1440/1920 and 320/375/480, independent sidebar states and nested tabs. Require actual hosted measurements of iframe width, layout, overflow, height, theme and accessibility with both sidebars open and collapsed before final acceptance. Minimize vertical space as functional requirement; full-width standalone preview insufficient. CSS-only authorized exceptions for four HTML files; accepted registry unchanged, deployment intentionally blocked until reacceptance. No scientific JS, SVG markup, artwork or notebook changes.


## v1.2.10.06.01 — Deployment-enabled responsive candidate
Author explicitly authorized hosted deployment testing, not final visual acceptance. The four v1.2.10.06 HTML candidates are unchanged; comparison against v1.2.10.05 confirms CSS-only differences. Accepted registry remains byte-identical. Validator permits only the four exact candidate hashes in the pinned authorization record, verifies their accepted restoration hashes, and rejects all other drift. The milestone job requires final acceptance before publication. No general bypass, temporary restoration or automatic hash regeneration. Public VERSION remains 1.2.00. Source validation: 14 chapters, 18 inherited candidates, zero new; Python 76 passed, 6 skipped; all 12 JavaScript suites passed. Candidate validation passes and final-only validation rejects pending acceptance. Native build and actual hosted sidebar layouts remain unverified; 480px iframe breakpoint may still stack at narrow desktop widths. Author deploys for hosted review, then approves or authorizes exact corrective changes; no milestone consolidation until approval. No deployment or handoff performed.

## v1.2.10.06.02 — Responsive code and graph presentation
Python inputs wrap to the cell width by default. Wrap toggles the preference across pages when local storage is available. Both slope tabs place the legend above the graph and separate labels from measurements. Closed notes suppress residual display math padding. The shared slope HTML candidate alone changed among the four exceptions. Accepted hashes and public VERSION remain unchanged.

Hosted review remains open. Check Wrap beside Copy, copied indentation, both notes closed and expanded, both slope tabs with both sidebars visible, iframe resizing, dark mode and mobile. Require author approval before promoting hashes or consolidating.

## v1.2.10.06.03 — Word wrap icon
An inline SVG beside Copy replaces the Wrap label. Blue indicates wrapping and gray indicates horizontal scrolling. The tooltip reads “Toggle word wrap”. Keyboard activation, accessible name, pressed state and stored preference remain available. Check both controls on the hosted book before approval.

## v1.2.10.06.04 — Python argument wrapping
Wrap measures each cell and prefers the penultimate visible outer comma when it fills at least three quarters of the available line. Otherwise it uses the last fitting separator. Oversized arguments fall back to browser wrapping. The active control has a white icon on solid blue. Check the hosted toolbar and clipboard before approval.

## v1.2.10.07 — Final Chapter 3 author acceptance
Author confirmed all eight final acceptance criteria for v1.2.10.06.04 on 2026-12-28. Promoted exactly four authorized HTML hashes, retained historical restoration hashes, closed responsive exceptions and retired the active authorization fingerprint. Protected accepted code-wrap.js, custom.css and all Chapter 3 notebook cells; no instructional or presentation implementation changed. Future shared CSS changes require explicit scope and acceptance. Final-only validation required. Chapter 1–2 typography inventory: Design/CHAPTER01_02_TYPOGRAPHY_PLAN.md; planning only, no earlier figures changed. Public VERSION remains 1.2.00. No deployment, consolidation or handoff.

## v1.2.11.02 — Typography trials

Eight runtime trials; cells 10, 24, 29, 33 rejected for new text overlap/clipping. Cells 38, 41, 49, 53 candidate: axis labels 28.8 pt, ticks 24 pt, major 6/3, minor 3/2 outward, existing point markers 8; annotation size 24 pt retained. Existing layout before styling, arrow widths and data retained. Accepted hashes unchanged; exact candidate cell hashes authorized for deployment only. Hosted acceptance pending. Chapter 1 and other cells unchanged.

## v1.2.11.03–v1.2.11.04 — Final typography acceptance and registry reconciliation

Author approved all seven criteria, including retaining cells 10, 24, 29, 33 unchanged. Author-provided GitHub Actions screenshot confirms workflow #108 Typography trials, main commit a15e2ea, successful in 3m14s. Individual hosted logs and artifact not supplied; overall workflow success accepted as evidence, not independent job-level verification. Promoted only cell hashes 38, 41, 49, 53; archived restoration hashes in closed typography record. Removed candidate validation path. No notebook or artwork changes. Next: v1.3.00 milestone preparation subject to explicit authorization.

## v1.3.02.02.01 — Author-directed pedagogical restoration

Author rejected the velocity-state rewording and coupled-equation qualifications. Restore Chapter 4 notebook cells 8 and 11 verbatim from v1.3.00, including the original state language and independence of perpendicular motions. Retain v1.3.02.02 surface corrections in cells 3 and 17 only. This supersedes the earlier editorial decisions; no other instructional changes. Public VERSION remains 1.3.00.

## v1.3.02.03 — Projectile motion editorial and scientific pass

Edited explanatory cells 20, 23 and 25 only (zero-based): corrected vertical unit vector, angle symbol consistency, lunar flight-time factor (6 rather than 1/6), missing factor 2 in calculus range derivation, equal-height wording, and minor grammar/notation. Retained the original independence framing and optional calculus derivations; clarified the existing forward launch-angle selection and distinguished stationary points from maxima without new calculus. Existing ideal-model assumptions suffice. Deferred figure 4.7 caption typo (a_x = x rather than 0), figure 4.9 ideal/drag mismatch and range plot domain to figure releases; no caption or code changes. Author review before any expanded discussion of vertical-only/downward launches, quadrant-aware inverse tangent, or drag-model qualifications. All examples, checkpoints, figures, assignments and code/output cells unchanged. Next: v1.3.02.04. Public VERSION 1.3.00.

## v1.3.02.04 — Circular and relative motion editorial and scientific pass

Corrected Figure 4.7 caption only (cell 20, author authorized: a_x = x to a_x = 0). Cell 28: repaired malformed velocity derivative, corrected finite chord magnitudes to 2r sin(Delta theta/2) and 2v sin(Delta theta/2), retaining the original similar-triangle ratio and limit derivation; minor grammar. Cells 32, 35 and 36: surface grammar only. Cell 30 reviewed unchanged. No other captions, figures, examples, assignments, code or outputs changed. Author review pending: whether to remove the dimensionally inconsistent intermediate angular equation using v_parallel in cell 30 or replace it with an explicit analogy; whether to incorporate initial phase in position/velocity/acceleration equations; whether to clarify radial acceleration as the direction-change contribution rather than literally the rate of change of direction, signed tangential component, and aligned nonrotating reference-frame assumptions. These substantive wording/model changes are not implemented. Public VERSION remains 1.3.00. No deployment or handoff.


## v1.3.02.04.01 — Milestone publication verification gate

Require published release metadata and both archive assets, generate cumulative delta from previous milestone tag, recheck remote tag, and document closure evidence. Public VERSION unchanged.


## v1.3.02.05 — Integrated editorial review

Documentation-only reconciliation of Chapter 4 exposition, author decisions, stable references and figure dependencies. No notebook or infrastructure changes. Figure 4.7 correction confirmed; unresolved scientific candidates retained pending approval. Five worked-example subreleases scheduled. Public VERSION 1.3.00.

## v1.3.02.05.01 — Angular kinematics analogy

Explicit author approval: replace the inconsistent intermediate equality in Chapter 4 cell 30 with parallel linear and angular constant-velocity equations and the approved introductory sentence. Preserve remaining exposition, examples, figures and code. Public VERSION 1.3.00.

## v1.3.03.01 — Vector kinematics worked examples

Reviewed five examples in cells 6, 9, 14, 15 and 18. Added canonical solution dropdowns to 6, 9 and 15; retained existing dropdowns in 14 and 18. Revised narrative and symbolic displacement, normalization and skier evaluation to retain guard digits. Simplified native velocity verification (cell 10) to match existing inline calculator and refreshed stdout; retained optional SymPy tip. Preserved all other native cells and graphical outputs, problem statements and figure blocks. Numerical checks: satellite 12509 km approximately, direction -67.5 degrees; velocity (8,3,5) km/s, speed sqrt(98); acceleration (5,4,-24) km/s², norm sqrt(617); particle turnaround 5 s, x=25 m, return x=0 at 10 s; skier position approximately (217,-88.2) m and velocity (24.4,-6.54) m/s. Skier plot uses rounded acceleration coefficients; defer synchronization to figure pass. Existing inline verification and native plots retained; native verification migration for examples 14,15,18 remains pending integrated verification. Source and final-only accepted figure checks passed; milestone tests 11 passed. No pinned build or hosted review. Public VERSION 1.3.00. Next v1.3.03.02 projectile examples.


## v1.3.03.02 — Projectile motion worked examples

Three projectile examples (cells 21, 22, 26): symbolic-first narrative, unrounded apex and catch calculations, explicit descending root, exact range-based golf trajectory coefficients. Existing problem statements, figures, dropdowns, inline verification code and all native cells preserved. Executed all three fenced Python checks using Agg; independent scalar checks agree. Native verification organization remains pending integrated review. Golf rolling explanation retained; actual rolling depends on impact and surface, not modeled here. No hosted build or deployment. Next v1.3.03.03 circular examples.


## v1.3.03.03 — Circular motion worked examples

Revised Math sections in cells 29, 31, 33 only; retained canonical dropdowns, equation-free Models, problem data, conclusions, verification code and plots. Symbolic-first radius, proton phase and perpendicular acceleration components retain guard digits. Next v1.3.03.04 relative motion; native verification migration remains pending integrated review.


## v1.3.03.04 — Relative motion worked examples

Revised Math in cells 39 and 40; added canonical collapsed airplane solution with problem figure remaining visible. Preserved both problem statements, figure blocks, Models, Conclusions, verification code, all other cells and metadata. Symbolic frame subtraction and wind cancellation retain full precision. Executed car inline calculator and airplane native cell with Agg; independent scalar checks agree: car 106.301458 km/h at 41.185925 degrees north of east (existing analytical 110 km/h is coarser rounding than Python 106 km/h); airplane 12.247324 degrees east of north, 229.532694 km/h northward, zero east-west component. Retain existing final rounding; reconcile display precision and native car verification in v1.3.03.05. Source validation: 14 chapters, 18 inherited candidates, zero new; final-only accepted figure check passed; milestone tests 11 passed. No pinned build or hosted checks. Public VERSION unchanged. Next v1.3.03.05 integrated verification of all 13 examples.


## v1.3.03.05 — Integrated verification: 13 examples have ordered sections and collapsed solution directives, 13 immediate native verification cells, ten migrated snippets and one duplicate removed. All 13 executed with Agg; independent scalar spot checks for each passed. Existing native cells and outputs retained. New outputs captured for migrated snippets. Particle example retains both original Matplotlib method and existing Plotly visualization; added numerical turnaround check. Skier plot still uses rounded coefficients; defer to figure phase. Analytical final answers follow significant-figure rules; Python verification may display additional digits. Preserve full intermediate precision and compare underlying values, not identical display rounding. In the car example, 110 km/h and 106 km/h agree under this rule (author clarification). Source validation: 14 chapters, 18 inherited candidates, zero new; final-only registry passed; 11 milestone tests passed. Pinned build and hosted checks pending. VERSION unchanged. Next: v1.3.04.01 checkpoints.


## v1.3.04.01 — Main-text checkpoint standardization

Converted seven margin checkpoints and standardized two existing main-text checkpoints in Chapter 4. All nine questions preserved verbatim at their original locations; added concise reasoning in native collapsed dropdowns using canonical tip etamu-checkpoint and etamu-checkpoint-answer classes. Eight Markdown cells changed (3, 8, 11, 19, 23, 28, 34, 40; zero-based); other cells and metadata unchanged. Source checks: 14 active chapters, 18 inherited candidates, zero new; final-only accepted-figure validation passed; 11 milestone tests passed. Targeted checks confirmed nine canonical dropdowns and exact question preservation. Pinned build, rendered keyboard, responsive and theme checks pending. No shared infrastructure or public VERSION changes. No deployment or handoff. Next: v1.3.04.02 Watch admonitions.


## v1.3.04.02 — Watch admonition standardization

Migrated six legacy YouTube blocks to canonical etamu-watch admonitions with etamu-video, descriptive contextual titles, 16:9 ratio, short instructional introductions and direct YouTube links. Preserved exact creator links, video IDs and placement in cells 5, 8, 13, 23, 34 and 47 (zero-based). All other 48 cells, metadata and surrounding text unchanged. Titles and introductions are contextual descriptions, not verified official video titles. Source validation: 14 active chapters, 18 inherited candidates, zero new; final-only accepted-figure validation exited successfully; 11 milestone tests passed. Targeted source checks confirmed six canonical blocks and no legacy YouTube directives. External availability, captions, playback, rendered responsive layout, theme and links not verified; pinned build not run. No shared infrastructure or public VERSION changes. No deployment or handoff. Next: v1.3.04.03 exercise presentation.


## v1.3.04.03 — Exercise presentation standardization

Audited all 13 exercises against Chapter 3 and the canonical native verification convention. Restored missing four-backtick dropdown closure in car/truck example (cell 48); normalized heading/fence spacing and one blockquote marker in 12 exercise Markdown cells (9, 14, 16, 20, 24, 26, 31, 35, 38, 41, 48, 50). All 42 other cells, all native code and saved outputs, problem wording, figures/captions, analytical text and significant-figure decisions preserved. Source checks confirmed 13 ordered five-stage structures, three section separators each, visible problem before dropdown, no explicit open option, matching align* delimiters, immediate native code with executed non-error outputs. Existing figure placement retained, including solution-only car/truck figure. Copy/Wrap script and configuration unchanged; actual dropdown behavior, math typography, figure layout, code association, saved output display, Copy/Wrap and responsive/theme/keyboard behavior require rendered acceptance. Pinned build not run; no numerical reexecution in this presentation-only pass. Source validator: 14 chapters, 18 inherited candidates, zero new; final-only accepted-figure check passed; 11 milestone tests passed. No deployment or handoff; VERSION 1.3.00 unchanged. Next: v1.3.04.04 reading metadata and presentation audit.


## v1.3.04.04 — Reading metadata and presentation audit

Chapter 4 source revision registered as 2026-12-28 (actual source revision in preceding subreleases, not build date); Chapter 2 and 3 dates unchanged. Existing TOC integration already includes Chapter 4. Source counts relative to v1.3.00: conceptual 3466→3476, examples 4473→4128, checkpoints 199→412, assignments 668→668, multimedia 41→125, reference 0→0, examples 13→13, code lines 624→594, output records 11→25, media blocks 13→13 (not unique media). Legacy implicit code closure diagnostic removed. Rates unchanged at 150/120 wpm, ceiling to five minutes: conceptual 25→25 min, example 40→35 min. Changes reflect accumulated editorial and exercise revisions, checkpoint reasoning, Watch introductions and native code migration; source counts are heuristic, not parsed baselines. Formal captions inherit surrounding conceptual/example/assignment category; code and outputs excluded, checkpoints and Watch excluded, assignments excluded. Source checks: nine checkpoint wrappers, six Watch wrappers, thirteen exercises with ordered headings, collapsed dropdown and immediate native code/output. No notebook or shared classifier changes; all other chapter source estimates identical. Reading tests 28 run, 23 passed, five dependency skips; source 14 chapters, 18 inherited candidates, zero new; final-only accepted figure validation passed; milestone tests 11 passed. No parsed audit artifact or pinned JupyterBook executable available locally; parsed caption classification, exact published metadata, responsive layout, dropdowns, Copy/Wrap, external video playback and rendered links remain pending hosted acceptance. Do not treat provisional estimates as accepted rendered baseline. No deployment, consolidation or handoff. VERSION 1.3.00. Next v1.3.05.01 position vector figure (4.1), bounded vector figure development per FigurePlans/04-motion-in-2d-and-3d.md.


## v1.3.05.01 — Figure 4.1 position vector candidate. Original Matplotlib orthographic schematic, ground reference O, particle P and dashed coordinate projections; azimuth −28°, elevation 15°, projected r/y separation 31.25°. Label above vector midpoint; neutral axes and thicker blue arrow. Only figure block in cell 3 replaced; all other cells and metadata preserved. SVG and PNG preview reproducible from tools/generate_chapter04_position.py. Source validator: 14 chapters, 18 inherited candidates, zero new; final-only accepted figure validation passed; 11 milestone tests passed. Candidate not accepted; author visual approval and pinned build/hosted responsive and theme checks pending. VERSION unchanged; no deployment or handoff.


## v1.3.05.02 — Figure 4.2 displacement vector

Author explicitly approved all five Figure 4.1 criteria; its generator, SVG and PNG now protected by registry file hashes. Hosted verification remains pending. Figure 4.1 directive block unchanged (SHA-256 `321b46876567a77ce3c122e211637a56dfa823f55514471cf95217335a5705f4`); block hash documented here, not automatically enforced by existing registry because cell 3 contains other figures and exposition. Figure 4.2 candidate uses same orthographic camera, ground plane, typography and blue position arrows, with orange displacement from P1 to P2 and dashed vertical projections. Original label retained; only Figure 4.2 block changed. Geometry checks passed; source validator 14 chapters, 18 inherited candidates, zero new; accepted-figure final-only check passed; 11 milestone tests passed. Figure 4.2 author acceptance, pinned build and hosted visual verification pending. VERSION unchanged. No deployment or handoff.


## v1.3.05.03 — Path difference and tangent velocity

Author explicitly accepted Figure 4.2; generator, SVG and PNG protected by registry file hashes, hosted verification pending. Figure 4.2 directive SHA-256 dfbb1804175e2ac0e51dd99488f5b1e3a90c8830d96718025a9f866615e156eb recorded but not automatically enforced. Both earlier figure blocks unchanged. Figure 4.3 candidate uses same orthographic camera, blue position vectors, orange long and short chords, gray trajectory and green analytic tangent. Original label retained; only figure block changed. Projected closure and derivative limit checks passed. Source validator: 14 chapters, 18 inherited candidates, zero new; final-only registry check passed; 11 milestone tests passed. Existing prose unchanged, including potentially ambiguous path versus displacement sentence; flag for author review. Pinned build and hosted checks pending; candidate not accepted. VERSION unchanged. No deployment or handoff.


## v1.3.05.04 — Displacement and satellite verification plots

Author explicitly accepted all five Figure 4.3 criteria; three files protected in registry, hosted verification pending. Figure 4.3 directive SHA-256 bf2169ff47a9c0b25dedfb300a834a0028c0513b2053ca07e2e62ba764846a85 recorded (not automatically enforced). Only code cells 4 and 7 and their saved graphical outputs changed; all 52 other cells unchanged, including accepted figure directives. Original 3D components retained, equal box aspect and accepted camera, fixed xy projection appended. Satellite uses Earth-centered xy orbital plane, true Earth/orbit radii, blue positions and orange displacement; original calculation prefix and stdout exactly preserved. Both cells executed locally with Agg and 16 pt rc context for previews; notebook full execution and hosted typography/layout not verified. Source validation 14 chapters, 18 inherited candidates, zero new; final-only registry check passed; 11 milestone tests passed. Candidate plots await author acceptance. VERSION unchanged. No deployment or handoff. Next v1.3.05.05 particle acceleration and skier visualizations.


## v1.3.05.05 — Particle acceleration and skier visualizations

Author accepted all five v1.3.05.04 criteria; complete cells 4 and 7 (including saved outputs) protected by existing notebook registry hashes, hosted pending. Only cells 17 and 22 changed; optional Plotly cell 18 and skier calculator cell 21 unchanged. Particle static 3D and xy projection show t=5 s, vx=0; original stdout identical. Skier uses unrounded acceleration from 2.1 m/s² and 15 degrees, equal coordinate scaling, position projections and illustrative acceleration arrows (not displacement scale). Both modified cells executed locally with Agg and explicit 20 pt context; three PNG outputs captured. Source validation 14 chapters, 18 inherited candidates, zero new; final-only registry passed; 11 milestone tests passed. Candidate visual acceptance, pinned build, hosted layout/theme/rotation and independent directive hash enforcement pending. VERSION unchanged. No deployment or handoff. Next v1.3.05.06 integrated vector-figure audit.


## v1.3.05.05.01 — Computational visualization corrections

Author rejected the preceding candidate plots. Removed redundant static 3D particle output, retained fixed xy projection and numerical stdout; changed only initial Plotly camera (eye 0.35, -1.65, 1.25; orthographic) and regenerated HTML. Restored milestone skier plot design with unrounded acceleration, equal spatial scaling, plasma, markers every 2 s including 10 s, 20 pt typography, no title or legend. OpenStax figure, calculator and all other 51 cells unchanged. Added distinct instructional roles and refinement principles. Source validation: 14 chapters, 18 inherited candidates, zero new; final-only registry passed; 11 milestone tests passed. Two Matplotlib previews generated and inspected; Plotly HTML generated but browser rendering/rotation not verified. Pinned build and hosted checks pending. Candidates await author acceptance. VERSION 1.3.00; no deployment or handoff. Next v1.3.05.06 after acceptance.


## v1.3.05.05.02 — Skier colormap correction

Author requested modified cool (#0099bb to #cc0088) instead of plasma. Only notebook cell 22 source and PNG output changed; full 0–10 s normalization, equal aspect, trajectory, marker positions and other plotting settings retained. Added colormap contrast principle. Agg execution and endpoint/normalization/aspect assertions passed. Source validation: 14 chapters, 18 inherited candidates, zero new; final-only accepted-figure validation passed; 11 milestone tests passed. All 53 other cells and accepted registry unchanged. Pinned build, hosted checks and author acceptance pending. VERSION 1.3.00; no deployment or handoff.


## v1.3.05.05.03 — Skier plot proportion correction

Author requested taller plotting area and matching colorbar height. Only notebook cell 22 changed: y limits −110 to −20 m, axes-aligned colorbar using make_axes_locatable. Equal aspect and 0–10 s normalization verified; rendered axes heights and lower boundaries agree to floating-point precision. Modified cool, trajectory, markers, typography and physical parameters retained. Actual Agg preview inspected. Strict source validation: 14 chapters, 18 inherited candidates, zero new; final-only accepted-figure validation passed; 11 milestone tests passed. All other cells and registry unchanged. Pinned build, hosted checks and author acceptance pending. VERSION 1.3.00; no deployment or handoff.


## v1.3.05.05.04 — Skier figure layout correction

Corrected skier figure geometry and horizontal colorbar layout; preserved physical model and modified cool. Public VERSION remains 1.3.00.


## v1.3.05.06 — Integrated vector-figure audit

Record author acceptance of corrected vector visualizations; protect three additional executable cells and three Markdown figure directives; add targeted regression tests. No instructional or graphical changes. Public VERSION 1.3.00.


## v1.3.06.01 — Figure 4.4 independent motion

Replace Figure 4.4 display with printable equal-time SVG and reproducible generator; retain original GIF and all other instructional content. VERSION remains 1.3.00.


## v1.3.06.01.01 — Computational visualization hosted layout correction

Corrected Chapter 4 Plotly container sizing and skier graph proportions; authorized candidate hashes, final acceptance gate retained. Public VERSION unchanged.


## v1.3.06.01.02 — Figure 4.4 static and animation integration

Integrate Figure 4.4 static SVG and original GIF in a native numbered tab-set. No artwork changes; VERSION remains 1.3.00.


## v1.3.06.01.03 — Figure 4.4 animation sizing correction

Reduce Figure 4.4 GIF display width from 100% to 75%; retain centered alignment and original assets. Public VERSION remains 1.3.00.


## v1.3.06.02 — Skier physical schematic

Author explicitly confirmed all six hosted visual criteria for v1.3.06.01.03. Protected corrected cells 18 and 22 and Figure 4.4 tab directive, generator, SVG, PNG and original GIF. Independent hosted technical logs and pinned build remain outstanding. Figure 4.5 original qualitative schematic retains lodge origin, 15-degree downhill slope and acceleration projections; course problem and verification unchanged. OpenStax textual image description inspected; original raster retrieval unavailable. Source checks: 14 chapters, 18 inherited findings, zero new; final-only registry passes; 4 accepted-figure and 11 milestone tests pass; tab width tamper and surrounding prose checks pass. Candidate awaits author acceptance. VERSION 1.3.00. No deployment.


## v1.3.06.02.01 — Reproducible Figure 4.4 animation

Authorized Figure 4.4 animation-only replacement. Matplotlib FuncAnimation/PillowWriter, static generator literal parameters read without execution or modification; 6.5 × 5 in at 120 dpi (8 × 5 trial narrowed to reduce whitespace), 41 GIF frames, 6.2 s loop, 1.0 s release and 1.3 s landing holds, six equal-time snapshots, regular ticks and compact margins. Original GIF, static assets, caption, numbering and all other cells preserved. Candidate directive and animation source/GIF hash-protected; final-only gate blocks pending renewed author and hosted acceptance. Manim replacement optional. Source check 14 chapters, 18 inherited, zero new; 4 accepted-figure tests and 11 milestone tests pass. Hosted build not checked. VERSION 1.3.00. Next: realistic layered skier artwork.


## v1.3.06.02.01.01 — Original animation style restoration

Restored original circular markers, explanatory text, dashed paths and constant green horizontal velocity and purple downward acceleration arrows. Release-relative y coordinate matches original; static physical parameters retained. 7 × 6 in, 120 dpi, 41 frames, 6.2 s loop. All frame vector endpoint assertions passed. Source validation 14 chapters, 18 inherited, zero new; accepted-figure validation passed, final-only blocked pending renewed acceptance; 4 accepted-figure and 11 milestone tests passed. Notebook and static assets unchanged. Hosted build pending. VERSION 1.3.00.


## v1.3.06.02.01.02 — Animation Annotation Refinement

Color-matched upper-left horizontal and upper-right vertical motion annotations; neutral lower-left equal-time guide note. Motion annotation font reduced from 16 to 14 pt to avoid overlap. All 41 motion frames passed rendered bounding-box checks against annotations, arrows, paths, guides and markers. GIF 840 × 720, 41 frames, 6200 ms loop, 1000/1300 ms holds unchanged. Source validation 14 chapters, 18 inherited findings, zero new; accepted-figure validation passed; final-only gate correctly blocked; 4 accepted-figure and 11 milestone tests passed. Notebook, static assets and original GIF unchanged. Renewed author and hosted acceptance pending; pinned build not run. VERSION 1.3.00. No deployment.


### v1.3.06.02.02 — Author-supplied skier artwork
Author accepted Figure 4.4 animation v1.3.06.02.01.02; generator, GIF, frames and tab-set protected; hosted verification pending. Author supplied Gemini composite for Figure 4.5, used unchanged (lossless PNG conversion), replacing candidate schematic reference only. Embedded annotations are not editable separately; layered workflow deferred for this figure by author direction. Prior candidate assets retained. VERSION remains 1.3.00.


## v1.3.06.03 — Soccer displacement schematic

Author explicitly accepted Figure 4.5 Gemini artwork and directive; hashes registered, hosted verification pending. Figure 4.6 candidate uses original Matplotlib soccer player and ideal parabolic path with displacement triangle, equal spatial scale and phi, no velocity or acceleration vectors. OpenStax source description inspected; raster unavailable. College donor artwork not retrieved. Realistic assets considered but deferred in favor of editable uncluttered schematic. Label and surrounding exposition preserved. Generator checks geometry and text bounding boxes. VERSION 1.3.00; no deployment.

### v1.3.06.03.01 — Figure 4.6 author acceptance
Author explicitly accepted the realistic ChatGPT-generated soccer artwork. Replaced only the soccer-ball-fig directive; retained previous schematic and generator. Registered exact artwork and directive hashes. Embedded annotations are a specific author-approved artwork exception, not a Matplotlib overlay; caption reconciles r, delta x and delta y with course notation. Hosted build and rendering pending. VERSION remains 1.3.00. Source validation: 14 chapters, 18 inherited findings, zero new; final-only figure validation passed; 4 accepted-figure and 11 milestone tests passed. Other 53 notebook cells unchanged. No deployment or consolidation.

## v1.3.06.03.02 — Python Coding Style Standardization
Audited all Chapter 4 code cells; changed only zero-based cells 4, 7, 17, 22. Explicit figure/axes creation, flat plotting commands, explicit rcParams update and restoration in formerly scoped cells 17/22. Existing inherited typography retained in other cells to avoid appearance changes. Stored outputs and all other cells unchanged. Authorized protected source hashes updated. Sequential execution comparison of all 18 code cells at incoming font sizes 10 and 20: 11 Matplotlib renders per run pixel-identical to predecessor, stdout and font state identical after each cell. myst_nb glue stubbed if unavailable; no hosted build or browser verification. Public VERSION 1.3.00; no deployment.


## v1.3.06.04 — Figure 4.7 candidate: original static Matplotlib velocity schematic informed by OpenStax Figure 4.12 and CollegePhysics Figure 2.17 published descriptions; donor binary not retrieved. Seven equal-time positions, constant horizontal and downward acceleration arrows, changing vertical and tangent resultant velocity, apex zero. Acceleration arrows offset for clarity, separate scale. Caption and alt updated, label retained. Author visual and hosted acceptance pending. Source check 14 chapters, 18 inherited, zero new; final accepted registry check passed; 4 accepted, 11 milestone, 1 style tests passed. VERSION 1.3.00; no deployment.

## v1.3.06.04.01 — Projectile Motion Components Animation
Author accepted static Figure 4.7; generator, SVG, preview and directive protected. New standalone Matplotlib FuncAnimation/PillowWriter GIF candidate uses static g=9.8, vx=14, vy0=14.7, fixed vector scales and colors; faint dashed path, accumulating equal-time markers, apex coincidence shown by dashed resultant over green component and explicit equation. 61 unique motion states passed vector endpoint, component sum, acceleration magnitude, text bounds and arrow/text bounding-box checks. Acceleration offset matches static convention. Release/apex/landing pauses. Static notebook unchanged; tab integration deferred to v1.3.06.04.02, interactive to v1.3.10. Source validation 14 chapters, 18 inherited, zero new; final registry, 4 accepted tests, 11 milestone tests, 1 style test passed. Hosted build pending. VERSION 1.3.00; no deployment.

### v1.3.06.04.02 — Projectile figure scaling and animation integration
Authorized Figure 4.7-only revision: common velocity and acceleration scales increased 25%, larger markers and arrowheads, 19 pt legend, compact margins. Native static-first tab-set, unchanged caption and label; interactive deferred to v1.3.10. Generated 61 motion states with arrow-to-text and endpoint assertions; renewed author and hosted acceptance pending. Public VERSION unchanged.


## v1.3.06.05 — Fireworks apex schematic
Author explicitly confirmed all five Figure 4.7 author and hosted visual criteria for v1.3.06.04.02; existing candidate hashes retained and acceptance flags cleared. Hosted technical logs and pinned build not independently verified. Figure 4.8 candidate replaces only its directive with reproducible Matplotlib artwork showing ground datum, given launch speed and angle, fuse event and nonzero horizontal velocity at apex, symbolic height only. Original source caption and problem inspected; external raster not retrieved. Schematic chosen for clarity over realistic assets. Text bounding-box and apex physics assertions passed; author and hosted acceptance pending. VERSION 1.3.00; no deployment.

## v1.3.06.05.01 — Realistic Layered Fireworks Artwork

Adopted Chapter 4 purpose-driven realistic artwork audit and permanent design rule; Figure 4.8 candidate now uses separately generated evening field and transparent ignition burst with a reproducible Matplotlib overlay. Exact ideal trajectory, consistent velocity scale, 75-degree launch angle, symbolic height, apex event, accessible contrast and native figure identity. Prior candidate and all accepted assets preserved. Figure-specific author and hosted acceptance pending; public VERSION 1.3.00.

## v1.3.06.06 — Projectile Range and Air Resistance

Recorded explicit author acceptance and exact protections for Figure 4.8. Figure 4.9 candidate replaces legacy image with three reproducible equal-scale plots separating speed, angle and illustrative quadratic-drag effects on level ground. Caption reconciled with model; range-angle code and adjacent wording restricted to physical forward-launch angles, with refreshed saved output. Existing figure label, accepted assets and public VERSION 1.3.00 preserved. Author/hosted review required.


## v1.3.06.06.01 — Range-angle graph domain restoration

Restored full range-angle comparison to show one versus two cycles, shaded physical domain and retained π/4 maximum. Public VERSION unchanged.


### v1.3.06.06.02

Figure 4.9 split into three full-width comparison tabs; accepted range-angle output protected.


### v1.3.07.01 — Uniform circular motion
Figure 4.9 renewed author acceptance registered, including original and tab artwork; range-angle protection unchanged. New numbered disk figure uses separate AI-generated overhead asset and exact Matplotlib radial, tangent and inward vectors. Similar triangles deferred. Author visual and hosted technical acceptance pending. VERSION 1.3.00.


### v1.3.07.01.01 — Circular motion vector separation
Radius shown 60 degrees clockwise from tracked particle, same magnitude; velocity and inward acceleration unchanged. Caption distinguishes angular positions. Disk asset unchanged. Rendered preview visually inspected for label clearance and contrast; geometry assertions, source validation (14 chapters, 18 inherited, zero new), accepted-figure final gate, 3 protection tests, 11 milestone tests and Python style test passed. Renewed author and hosted acceptance pending. VERSION 1.3.00.


### v1.3.07.01.02 — Radial guide
Added a dashed radial guide from the origin to the tracked particle beneath the acceleration arrow. Other geometry unchanged. Author and hosted acceptance pending.


### v1.3.07.02 — Circular motion similar triangles
Figure 4.10 author acceptance registered with four file hashes and directive protection; hosted verification pending. New numbered schematic shows exact finite-angle displacement and velocity triangles, tangent vectors and equal angular changes. Candidate requires author and hosted acceptance. Public VERSION 1.3.00.


### v1.3.07.02.01 — Similar-triangle layout refinement
Tightened panel bounds and brought axes closer together on the existing 10 × 5 inch canvas. Vector geometry, colors, typography, caption and notebook unchanged. Geometry assertions, source validation (14 chapters, 18 inherited, zero new), final accepted-figure gate, 3 protection tests and 11 milestone tests passed. Preview visually inspected; renewed author and hosted acceptance pending. VERSION 1.3.00.


### v1.3.07.03 — Nonuniform circular motion
Figure 4.11 author acceptance registered (three files and directive). New nonuniform circular motion figure reuses protected disk asset; exact perpendicular acceleration components and resultant use common scale, with dotted parallelogram guides. Candidate author and hosted acceptance pending. Public VERSION 1.3.00.


### v1.3.07.03.01 — Acceleration annotation refinement
Moved only resultant and tangential acceleration labels closer to their arrow midpoints. Geometry, disk, notebook and protection registry unchanged. Preview visually inspected; source validation 14 chapters, 18 inherited findings, zero new; final protection gate, 3 protection tests, 11 milestone tests and 1 coding-style test passed. Renewed author and hosted acceptance pending. Public VERSION 1.3.00.


### v1.3.07.04 — Integrated circular-motion audit
Author explicitly approved all four renewed Figure 4.12 visual criteria for v1.3.07.03.01. Registered three file hashes and the complete figure-md directive; shared disk and Figures 4.10–4.11 remain protected. Circular-motion source order is 4.10 uniform, 4.11 similar triangles, 4.12 nonuniform; subsequent relative-motion figures are expected to be 4.13 subscripts, 4.14 glued relative-position triangle, 4.15 car/truck, 4.16 plane/wind, 4.17 assignment photo/map. This supersedes legacy figure numbers in the original planning inventory; stable labels remain unchanged. All three generators executed in an isolated temporary directory and geometry assertions passed. Source validation: 14 chapters, 18 inherited findings, zero new; final protection gate passed; 4 protection, 11 milestone, 12 source-validator and 1 Chapter 4 style tests passed; all 12 JavaScript suites passed. Annotation clearance accepted by author; no new quantitative contrast or collision measurements. Pinned build, rendered numbering, hosted responsive layout and cross-reference verification pending. Next: v1.3.08 relative-motion figures, beginning with frame/subscript schematic and inherited glue-reference audit. No artwork, notebook, assignments or public VERSION changes.


### v1.3.08.01 — Reference frames and subscripts
Figure 4.13 replaces the external subscripts image with a compact programmatic P/T/E equation schematic; green linked T subscripts identify the intermediate frame. Realistic vehicle assets evaluated but omitted to focus on notation rather than duplicate physical context. Existing caption retained except attribution; stable label and surrounding exposition preserved. Original external image URL retained in prior archive; image itself not independently retrieved for visual comparison. Inherited fig-vector-2D inventory: two numref uses and one glue:figure declaration with :name: fig-vector-2D, key vector_2D_diagram; source baseline counts two unresolved explicit-label candidates. No changes to glue or references; resolve in v1.3.08.02. Source validation 14 chapters, 18 inherited, zero new; final protection gate, 4 protection tests, 11 milestone tests and 1 Chapter 4 coding-style test passed. Preview visually inspected; author and hosted acceptance pending. VERSION 1.3.00.

### v1.3.08.01.01 — Reference-frame physical context and annotation refinement

Revised only the unaccepted Figure 4.13 candidate: realistic trackside, cutaway carriage and walking-person PNG layers; exact Matplotlib velocity overlay; retained P/T/E equation with right-angle segmented U connector. Updated the existing figure directive's alt text and attribution only. Prior protected assets, executable cells, stored outputs, assignments, caption teaching text, figure label, cross-reference inventory and public VERSION 1.3.00 unchanged. Local validation passed; renewed author visual and hosted technical review pending. No deployment, consolidation or handoff.

### v1.3.08.02 — Figure 4.14 Relative-Position Triangle

Recorded explicit Figure 4.13 author acceptance and locked six files and the complete figure directive. Replaced Figure 4.14's glue presentation with a clean, reproducible, mathematically exact Matplotlib SVG, retaining coordinates, aligned axes, relative-position notation and the stable fig-vector-2D label. Preserved both references, hidden original code and outputs, and all other notebook cells. Retired the two stale Chapter 4 baseline allowances only. Local validation passed; author visual and hosted technical acceptance pending. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.08.03 — Car and truck relative velocity
Figure 4.14 author acceptance registered for generator, SVG, preview and complete directive; hosted verification pending. Figure 4.15 reuses separate masked overhead vehicle assets extracted from existing course artwork, with schematic intersection and programmatic velocity arrows. Both frames retain east-facing car and south-facing truck; common scale, vCE=(80,0), vTE=(0,-70), vCT=(80,70). Existing worked solution and significant figures unchanged; only figure asset, alt text and credit revised. Original artwork retained. Source validation 14 chapters, 18 inherited, zero new; accepted-figure gate, 4 protection, 11 milestone and 1 coding-style tests passed. Visual preview inspected; author and hosted acceptance pending. VERSION 1.3.00.


### v1.3.08.04 — Airplane and wind relative velocity
Author approved all four Figure 4.15 visual criteria; registered five file hashes and complete directive, hosted technical verification pending. Figure 4.16 uses a clean exact-scale mathematical triangle rather than realistic airplane and landscape assets, to prioritize the narrow heading angle and tip-to-tail construction in the visible problem. North up, east right, southwest wind 90 km/h, airspeed 300 km/h, ground track due north; heading and ground speed not numerically labeled. Original problem, solution, verification code and outputs unchanged; only plane-wind-fig directive updated, stable label retained. Geometry and text bounding-box assertions passed; preview visually inspected, quantitative contrast and hosted rendering pending. Source validation 14 chapters, 18 candidates, zero new; final accepted-figure gate, 4 protection tests, 11 milestone tests and 1 coding-style test passed. Author visual acceptance pending. Public VERSION 1.3.00.


### v1.3.08.04.01 — Airplane velocity figure layout and realistic context
Author requested a larger figure, vector-only labels, corrected theta placement, and realistic airplane/background. Supersedes the unaccepted Figure 4.16 candidate. Separate AI-generated assets: north-up transparent airplane and overhead rural landscape, imported by the Matplotlib generator. The aircraft is rotated to the air-relative heading; the velocity triangle remains exact-scale, with the wind tip-to-tail, northward ground track, theta inside the common-origin wedge, and the given 45-degree wind bearing. Only vector symbols, compass letters and angle annotations remain. A muted landscape provides contrast without distracting from the geometry. The displayed width is increased from 680 to 750 px, responsive to the content column. Existing figure label and descriptive caption retained (provenance and alt text updated); no numerical answers added. Only the Figure 4.16 directive in notebook cell 50 changed; all other cells, registry, accepted figures, assignments and public VERSION 1.3.00 preserved. Author visual acceptance and hosted technical verification remain pending; the candidate is not registered or accepted.

Validation: exact vector composition, direction, scale and aircraft rotation; theta glyph inside its sector; all label boxes within axes and nonoverlapping, with vector shaft clearance; conservative background-to-label contrast >= 4.5:1. Visually inspected the rendered PNG. Isolated regeneration produced byte-identical SVG and PNG. Source validation: 14 chapters, 18 inherited candidates, zero new; final accepted-figure gate passed. 4 protection, 11 milestone, 12 source-validator, 1 Chapter 4 style and 1 release-version tests passed; 12 JavaScript suites passed. Pinned hosted rendering, native numbering and responsive presentation remain unverified. Cumulative archive reconstruction is checked against the v1.3.00 source. No deployment, consolidation or handoff. Next following author acceptance: register Figure 4.16 and perform the integrated relative-motion figure audit (v1.3.08.05).


### v1.3.08.05 — Integrated relative-motion figure audit

The author explicitly approved all four renewed visual criteria for Figure 4.16 in v1.3.08.04.01, and confirmed the airplane heading discussion. Five file hashes (airplane and landscape assets, generator, SVG, PNG preview) and the complete `plane-wind-fig` directive are now registered; hosted technical verification remains outstanding. Existing registry entries are identical to the predecessor. Six isolated mutation probes rejected an unauthorized change to each newly protected target, and the restored copy passed.

Current native source order (supersedes the historical pre-insertion numbering in the initial inventory): 4.13 `subscripts-fig` (cell 44), 4.14 `fig-vector-2D` (cell 45), 4.15 `car-truck-relative-velocity-fig` (cell 48), 4.16 `plane-wind-fig` (cell 50), 4.17 `pebble-beach-displacement-fig` (cell 52, assignment artwork preserved). All 17 numbered source figure labels are unique; one subscripts numref and two case-sensitive fig-vector-2D numrefs resolve to their native source directives. The car/truck and airplane figures are placed in their visible problem statements; they have no explicit numref calls. The hidden original glue code and outputs remain unchanged. Actual rendered numbering and cross-reference links require the pinned hosted build (JupyterBook 1.0.4 CLI unavailable locally).

Scientific and graphical review: 4.13 shows east-positive train/person relative velocities (-2 + 10 = +8 m/s), consistently scaled arrows, aligned physical assets and the segmented U connecting the intermediate T subscripts. 4.14 closes the position triangle exactly with (1,2)+(3,1)=(4,3), parallel translated axes and equal scaling. 4.15 retains east-facing car and south-facing truck in both frames; subtracting the truck velocity gives (80,70) km/h, magnitude 106.301458... km/h and angle 41.185925... degrees north of east; approved significant-figure presentation is unchanged. 4.16 uses tip-to-tail wind addition with 300 km/h airspeed, 90 km/h southwest wind, a due-north ground track and airplane nose aligned with the air-relative heading (not the ground track); theta is between those two rays. Independent arithmetic gives 12.247324... degrees east of north and 229.532694... km/h ground speed; no computed answers are added to the problem figure. All four generators executed in an isolated tree: all eight SVG/preview outputs and the two extracted car/truck assets reproduced byte-for-byte. Inspected all four actual stored previews; geometry and built-in clearance/contrast assertions passed for 4.13, 4.14 and 4.16. For 4.15, additional rendered label bounding-box and flattened arrow-path checks found no label collision; no new quantitative contrast measurement was made. All four sources use rcParams font.size 20 and explicit figure/add_subplot, with no subplots, rc_context or with statements.

Source validation: 14 chapters, 18 inherited source candidates, zero new; final accepted-figure gate passed (156 registered files, 16 protected directives, existing notebook-cell protections unchanged). 4 protection, 11 milestone, 12 source-validator, 1 student-facing Chapter 4 style and 1 release-version test passed (29 Python tests); 12 JavaScript suites passed. The entire notebook and every accepted asset, executable cell, saved output and assignment file are byte-identical to v1.3.08.04.01. Only the registry and four development documents changed. Exact cumulative archive reconstruction relative to v1.3.00 verified (104 changed files, 508 reconstructed files, no removals). Public VERSION 1.3.00. No deployment, consolidation or handoff.

Next planned phase: v1.3.09 Manim development, beginning with M01 displacement-to-tangent. Reconcile existing reproducible Figure 4.4 and 4.7 Matplotlib animations before developing any redundant replacements; M02 replacement and M05 remain optional subject to demonstrated instructional value. Preserve all accepted static and animated presentations unless the author explicitly authorizes reopening. Pinned build, rendered numbering, responsive sidebar/mobile behavior, external attribution links and hosted technical verification remain pending.


### v1.3.09.01 — M01 displacement-to-tangent candidate
Added standalone Manim scene and Colab instructions, shared unchanged arrow helper, fixed orthographic projection and exact Figure 4.3 trajectory. Positive interval decreases from 1 to .02; chord shrinks and average velocity converges to tangent on a separate common-scale comparison. 101 interval checks and 101 static trajectory comparisons passed. Matplotlib storyboard previews only; Manim unavailable locally, actual render and dynamic clearance pending author review. No notebook or registry changes. Public VERSION 1.3.00. Retain existing Figure 4.4 and 4.7 animations; optional replacements require justification.


### v1.3.09.01.01 — M01 annotation and layout refinement
Reviewed author-supplied v1.3.09.01 MP4/poster (1920×1080, 30 fps, 11 s). Moved fixed position label into the clear wedge between z axis and r1; added arrow swatches to transient legend; enlarged projected trajectory 12% and velocity comparison 20%, shifted comparison left. Fade transient vectors, interval and obsolete legend entries during existing one-second formula transition; clear live updaters first. Physical trajectory, interval progression, palette, camera and total timing unchanged. Added self-contained Chapter04_manim.ipynb based on author’s Chapter 3 workflow, with exact embedded scene and unchanged helper. Updated geometry-only storyboards (not Manim frames). 101 interval and trajectory samples passed; 30 Python tests, 12 JS suites, strict registry and source validation (14 chapters, 18 inherited, zero new) passed. Notebook schema and embedded helper/source checked. Actual revised render and dynamic label clearance require renewed author acceptance; no integration, deployment, consolidation or handoff. Public VERSION 1.3.00.


### v1.3.09.02 — M01 acceptance and integration
Author explicitly approved all five renewed visual criteria for v1.3.09.01.01. Copied approved MP4 and poster byte-for-byte from the revised Colab render archive; ffprobe confirms H.264, 1920×1080, 30 fps, 330 frames, 11 s. Registered scene, rendering notebook and both media files; preserved shared helper and static assets. Authorized only Figure 4.3 directive replacement with native static-first Diagram/Animation tabs, same image HTML, caption and label; previous directive fingerprint retained. Responsive accessible controls, direct link and credit follow Chapter 3 conventions. Interactive tab deferred to v1.3.10. One Markdown cell changed, no code/output or other instructional changes. Strict registry and source checks passed (14 chapters, 18 inherited, zero new); 31 Python tests and 12 JS suites passed; five deliberate mutation checks passed. Pinned JupyterBook unavailable; rendered numbering, asset delivery, responsive playback and hosted technical acceptance pending. Next: evaluate M02 redundancy against accepted Figure 4.4 animation, then M03 circular motion. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.03 — M03 uniform circular motion candidate
Retain accepted M02 Figure 4.4 and M05 Figure 4.7 Matplotlib animations; no redundant replacement. Separate M03 scene uses native dashed circular path, blue radius, green tangent velocity, purple inward acceleration and fixed legend; one eight-second revolution with initial/final holds (11 seconds total). Geometry checks at 361 samples verify constant magnitudes, perpendicularity, inward acceleration, numerical derivatives, endpoint closure and vector endpoint bounds. Three Matplotlib geometry storyboards, not actual Manim frames. M01 source, helper, media, instructional notebook and static artwork unchanged. Author-authorized append-only extension of rendering notebook preserves every original cell; exact original notebook archived under Chapter04_manim_M01_accepted.ipynb with original SHA256, extended notebook separately fingerprinted for integrity (not M03 visual acceptance). Independent M03 Colab export. Strict source validation 14 chapters, 18 inherited, zero new; final registry check passed; 31 Python tests and 12 JS suites passed. Manim and pinned hosted build unavailable locally; actual rendering, dynamic annotation clearance and hosted verification pending. No integration before author approval. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.04 — M03 acceptance and integration
Author explicitly approved all five visual criteria for v1.3.09.03. Original Colab MP4 and PNG copied byte-for-byte; ffprobe confirms H.264, 1920×1080, 30 fps, 330 frames, 11 s. Registered M03 source and both media files; existing full rendering notebook fingerprint retained and acceptance recorded, including M01 archival protection. Figure 4.10 alone converted to native static-first Diagram/Animation tabs using M01 conventions; exact image HTML, caption and label preserved, previous directive fingerprint retained. Interactive tab deferred to v1.3.10. Figures 4.11–4.12 and all other instructional cells, outputs, artwork and assignments unchanged. Strict registry and source validation passed (14 chapters, 18 inherited, zero new); 30 Python tests across accepted-figure, milestone, source and Chapter 4 suites; 12 JavaScript suites; five deliberate mutation checks passed. Pinned JupyterBook unavailable: rendered numbering, cross-references, responsive playback and hosted technical verification pending. Next: M04 relative reference frames. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.05 — M04 relative reference frames candidate
Separate RelativeReferenceFrames scene: ground and uniformly translating cart, common spatial scale 0.48, u=4 m/s, vertical launch 9.8 m/s, g=9.8 m/s², flight 2 s displayed over 8 s with 1 s initial and 2 s final holds. Final state freezes just before contact; no collision modeled. Native schematic cart, dashed trajectories, green velocity and purple acceleration (offset explicitly labeled to distinguish collinear arrows). 361 synchronized samples passed Galilean transforms, numerical derivatives, equal acceleration, endpoint bounds and landing. Geometry-only Matplotlib storyboards; actual Manim rendering and dynamic clearance pending. Append-only six-cell notebook extension; all 17 original cells preserved, exact M01/M03 notebook archived with original fingerprint; extended notebook integrity fingerprint is not M04 acceptance. M01/M03 source/media and all instructional content unchanged. M02/M05 retained. Strict source validation 14 chapters, 18 inherited, zero new; final accepted-figure gate passed; targeted Python suites and 12 JS suites passed. No integration before author rendered acceptance; hosted build not run. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.05.01 — M04 legend spacing correction
Author requested legend-only correction after review of M04 Colab render. Acceleration symbol x coordinate changed from 0.50 to 0.25; text, all other scene source, scientific geometry and timing unchanged (exact source reversal verified). Updated embedded M04 source cell only; other 22 cells unchanged, schema valid. Candidate notebook integrity hash refreshed; accepted M01/M03 archival fingerprints and media unchanged. 361 Galilean geometry samples, 30 targeted Python tests, all JavaScript suites, strict registry and source checks (14 chapters, 18 inherited, zero new) passed. Renewed Colab render and author acceptance required before integration. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.06 — M04 acceptance and integration
Author explicitly approved both corrective and reaffirmed all six original M04 visual criteria. Corrected Colab MP4/poster copied byte-for-byte; H.264, 1920×1080, 30 fps, 330 frames, 11 s. Registered M04 scene and media, retained rendering notebook hash and recorded acceptance; M01/M03 archives and media unchanged. Added standalone Watch immediately after equal-acceleration derivation in cell 45, preserving Figure 4.14 and all other cells, outputs and assignments. Responsive controls, accessible description, poster, direct link and credit; no autoplay. M02/M05 retained. Strict source (14 chapters, 18 inherited, zero new) and final registry checks, 30 Python tests, 12 JS suites, 361 Galilean samples and four deliberate protected-file mutation checks passed. Pinned JupyterBook unavailable; hosted playback, responsive layout and cross-references pending. Animation source phase complete; next v1.3.10 interactive development. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.10.01 — Animation closure and interactive planning
All five animation objectives closed at source level: M01/M03/M04 accepted Manim, M02/M05 retained GIFs. Six original Colab media files byte-identical, three videos H.264 1080p30 330 frames/11 s; 23-cell rendering notebook retains exact 11/17-cell archived prefixes. Strict registry 168 files/16 directives, no unresolved exceptions; source 14 chapters/18 inherited/zero new; 31 targeted Python tests and 12 JS suites passed. See `Design/CHAPTER04_INTERACTIVE_PLAN.md` for exact fingerprints, models, controls, integration locations, accessibility, acceptance and hosted gates. I01 Figure 4.3, I02 Figure 4.7, I03 Figure 4.9 (remove PhET only at accepted integration), I04 Figure 4.10, I05 standalone after M04; I06 deferred, not authorized. Candidate/acceptance pairs .02–.11, integrated audit .12. Planning only; no instructional, media, registry or JS changes. Pinned hosted build pending. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.10.02 — I01 standalone candidate
Implemented local displacement-tangent HTML/JS with exact Figure 4.3 trajectory and camera, positive interval .02–1 s, optional common-scale projected velocity comparison, four full-3D numerical results and reset. Existing bridge reused unchanged; no integration or acceptance yet. 50 interval samples passed chord closure, projection linearity, error=1.6h and monotonic convergence; invalid intervals rejected. 30 targeted Python tests, 13 JS suites, strict source (14 chapters, 18 inherited, zero new) and registry checks passed. Chromium navigation blocked by administrator for file and loopback HTTP; browser test supplied but responsive, keyboard, theme and embedded height checks remain pending. Author review: check shrinking chord, convergence, labels at endpoints, reset, both themes and narrow layout. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.10.02.01 — I01 presentation refinement
Author requested text toggle, velocity comparison inside the main display, simpler legend and lower interval. Candidate uses an accessible text button, common-scale inset, three legend entries and logarithmic 0.0001–1 s slider (401 settings). At minimum both speeds round to 4.061 m/s; true difference remains 0.00016 m/s. Exact trajectory and camera unchanged. 401 scientific samples and 13 JS suites passed; strict source and registry passed. Browser verification and renewed author acceptance pending. No integration or deployment; VERSION 1.3.00.


### v1.3.10.02.02 — I01 compact toggle and vector legend
Author requested fixed single-line text toggle, blue on/gray off, no underline, and single-line vector notation legend. Implemented Velocity button with aria-pressed styling, unchanged keyboard focus, and compact r1/r2, displacement/average velocity, instantaneous velocity vector symbols. No scientific, interval, inset, shared infrastructure or instructional changes. 401 samples, 32 targeted Python tests, 13 JS suites, strict source and registry passed. Browser navigation blocked by administrator; actual single-line fit and theme/keyboard behavior require renewed review. VERSION 1.3.00; no integration or deployment.


### v1.3.10.02.03 — I01 compact sidebar
Author requested larger single-line vector legend, Velocity Comp. and Reset text actions at top of controls, four unboxed results in one vertical grid, and reduced padding. Implemented 1.1rem legend, 22% sidebar with 170px minimum, stacking below 600px, and compact results. Reset remains momentary; velocity toggle retains aria-pressed. Scientific JS, notebook, accepted assets and shared infrastructure unchanged. 32 targeted Python tests, 13 JS suites (401 interval samples), strict source and registry checks passed; HTML sidebar structure checked. Chromium navigation blocked by administrator; actual layout and accessibility acceptance pending. VERSION 1.3.00; no integration or deployment.


### v1.3.10.02.04 — I01 sidebar typography and compact layout
Author authorized three borderless readouts with vector magnitude notation, orange average speed, green instantaneous speed, neutral velocity difference, larger type and compact units. Removed redundant interval result and internal title; retained slider interval display, text actions, exact model and projection. Legend 1.25rem (1.1rem at <=360px); crop 42 SVG units of unused top space without changing vector coordinates; single inset heading and shortened footer. Preserve these presentation principles for I02–I05: avoid duplicate values, use matching vector colors and mathematical labels, prioritize readable numeric typography over boxes, place text actions atop sidebar, retain responsive stacking and accessible names. Only DOM output formatting changed in JS, not scientific functions or geometry. 401 interval samples, 30 targeted Python tests, 13 JS suites, strict source (14 chapters, 18 inherited, zero new) and registry passed. Browser navigation blocked by administrator; actual layout, clipping, theme and keyboard checks remain pending. VERSION 1.3.00; no integration, deployment or consolidation.


### v1.3.10.03 — I01 acceptance and integration
Author explicitly approved all five corrective criteria for v1.3.10.02.04 and reaffirmed prior I01 criteria. Accepted HTML and JS registered byte-for-byte. Figure 4.3 retains its Diagram and Animation tabs, caption and label; appended Interactive tab using native Explore iframe and direct link. Preserve compact mathematical legend, blue/gray text toggle, text Reset, logarithmic interval, three borderless color-matched readouts, neutral difference and compact units for subsequent activities. Hosted verification remains outstanding: exact-source build, numbering/cross-references, default tab, iframe height/theme synchronization, keyboard/reset, clipping and responsive sidebar/zoom cases specified in the interactive plan. No deployment or consolidation; public VERSION 1.3.00. Next: I02 standalone candidate v1.3.10.04.

Verification: 30 targeted Python tests and 13 JavaScript suites passed (including 401 I01 interval samples); strict registry and source checks passed (14 chapters, 18 inherited findings, zero new). Prior tabs verified byte-for-byte; two deliberate interactive file mutations rejected and restored. Browser/build acceptance pending.


### v1.3.10.04 — I02 standalone candidate
Implemented projectile-components HTML/JS using Figure 4.7 defaults (14, 14.7 m/s; g=9.8), accepted green/blue/orange/purple palette, equal spatial scaling per run, velocity scale .275 and acceleration scale .3125 with offset .85 m. Controls: initial vx 5–25 (0.5 step), initial vy 5–20 (0.1 step), normalized time 0–1000, Play/Pause, Components and Reset. Parameter changes pause and retain normalized flight fraction; playback stops at landing and restarts from launch if replayed. Three color-coded unboxed velocity readouts; time displayed only at slider. Dashed path, seven equal-time markers, no historical vectors; apex zero vertical component and dashed resultant overlay. Author review: arrow clarity through apex, equal spatial scale, controls/reset/playback, legible sidebar and legend, both themes and narrow layouts. 9009 sampled scientific states, 30 targeted Python tests, 14 JS suites, strict source and registry passed. Chromium navigation blocked by administrator; 20-case browser test supplied but not passed. No integration, deployment or consolidation; VERSION 1.3.00.


### v1.3.10.04.01 — I02 fixed scale and compact layout
Incorporated preview-only duplicate marker ID correction and fixed bounds derived from maximum permitted initial velocities. Spatial and velocity scales are invariant across slider changes and playback; equal spatial scaling retained. SVG viewBox 600 × 450 rather than 600 × 390, with ground anchored near bottom. Three single-line borderless color-matched velocity results, compact units and reduced sidebar gaps. Reusable principles: do not auto-rescale magnitude-comparison activities as physical parameters change; choose interactive aspect ratio independently of static artwork; adapt result layout to control density while retaining consistent typography and colors. Scientific state function, playback, reset, accepted assets, notebook and shared infrastructure unchanged. 9009 scientific states, unique IDs and invariant bounds checks, 14 JS suites, 30 targeted Python tests, strict registry and source (14 chapters, 18 inherited, zero new) passed. Chromium file navigation blocked by administrator; 20 viewport/theme cases remain unverified. Author review pending; no integration or deployment; VERSION 1.3.00.


### v1.3.10.04.02 — I02 graphical correction
Fixed viewBox 600 × 320, top-aligned fixed bounds, independent velocity scale 1.0 (previously 0.275), smaller arrowheads and projectile marker, grouped nonbreaking result notation. Candidate only; browser and author acceptance pending.


### v1.3.10.04.03 — I02 typography and footer refinement
Legend 1.5rem, result notation 1.4rem, values 1.6rem, units 1rem, proportional subscripts and responsive narrow-sidebar sizing. Footer directly follows SVG with 6px top margin and concise wording. SVG and JavaScript unchanged; candidate only, author and hosted browser acceptance pending. Public VERSION 1.3.00; no integration or deployment.


### v1.3.10.04.04 — I02 bottom whitespace correction
Fixed SVG viewBox height 320 → 288, width 600 unchanged. Maximum downward endpoint at landing with initial vertical velocity 20 m/s: SVG y=282.134; marker tip extends 1.6 units. Remaining clearance 4.266 units plus existing 6px footer margin. No changes to JavaScript, typography, controls, scientific scales or accepted content. Candidate only; rendered browser acceptance pending. VERSION 1.3.00.


### v1.3.10.05 — I02 acceptance and integration
Author explicitly approved all three corrective criteria for v1.3.10.04.04 and reaffirmed prior scientific and graphical criteria. Registered exact HTML and JS fingerprints; appended Interactive tab to Figure 4.7, preserving existing Static figure and Animation tabs, caption and label. Fixed scales, compact single-line readouts and calculated fixed bottom clearance retained. Hosted exact-source build, cross-references, iframe resizing, theme synchronization, keyboard controls, playback and responsive viewport checks pending. VERSION 1.3.00; no deployment or consolidation.


### v1.3.10.06 — I03 standalone candidate
Implemented fixed equal spatial scale (3.2 SVG units/m), 600 × 340 viewBox, 10–40 m/s and 0–90° sliders, default 30 m/s at 45°, ideal orange solid and optional green dashed quadratic drag (k=.012 m^-1, g=9.81), level ground and still air. RK4 step .01 s with bisection of apex and descending ground events; 0° immediate contact and 90° exact zero horizontal velocity. Three compact single-line results per active model (range, height, flight time). Existing bridge unchanged. 637 parameter pairs tested with half-step convergence, complementary angles, range/height reduction and endpoint bounds; 15 JS suites, 30 targeted Python tests, strict source (14 chapters, 18 inherited, zero new) and registry passed. Chromium navigation blocked by administrator; 20 viewport/theme cases pending. Author review pending; Figure 4.9 and PhET unchanged. VERSION 1.3.00; no integration, deployment or consolidation.


### v1.3.10.06.01 — I03 axis label correction
Centered x (m) at SVG x=308.5, baseline y=347 below tick baseline y=329. Extended fixed viewBox height from 340 to 353 only; width, axes, trajectory coordinates, JavaScript, sidebar and 6px footer margin unchanged. Added rendered label bounding-box separation assertion to all 20 viewport/theme cases. 637 scientific pairs, 15 JS suites, 30 Python tests (27 subtests), strict registry and source (14 chapters, 18 inherited, zero new) passed. Browser navigation blocked by administrator; rendered separation pending. Candidate only; PhET and notebook unchanged; VERSION 1.3.00.


### v1.3.10.07 — I03 acceptance and integration
Author explicitly approved all three corrective criteria for v1.3.10.06.01 and all prior scientific and graphical criteria. Registered exact accepted HTML/JS fingerprints; appended Interactive tab to Figure 4.9, retaining all three static tabs, caption and label. Removed only superseded PhET projectile activity. I01/I02 and shared infrastructure unchanged. Strict registry and source checks passed (14 chapters, 18 inherited findings, zero new); 30 targeted Python tests, 27 subtests and 15 JS suites passed, including 637 I03 parameter combinations. Both deliberate interactive file mutations rejected and restored. Hosted exact-source build, numbering, cross-references, default tab, iframe resizing, theme synchronization, keyboard/reset, axis label separation and responsive viewport checks remain pending. Public VERSION 1.3.00; no deployment or consolidation. Next: I04 standalone candidate v1.3.10.08.


### v1.3.10.08 — I04 standalone candidate
Uniform circular motion candidate follows approved radius 1–4 m, speed 1–6 m/s, phase 0–360°, defaults 2 m, 4 m/s, 45°. Counterclockwise real-time playback, sliders pause preserving phase except explicit phase selection, visibility and reset. Fixed position 36 SVG units/m, velocity 16 units/(m/s), acceleration 4 units/(m/s²); viewBox 600×400. Blue broad translucent radial arrow, green tangent, purple dashed inward arrow to distinguish overlapping radial vectors. Three single-line results omega, ac, period. 115413 scientific states passed including orthogonality, inward direction, magnitudes, period and endpoint bounds; 16 JS suites, 30 Python tests (27 subtests), strict source (14 chapters, 18 inherited, zero new) and registry passed. Chromium loopback navigation blocked by administrator; 20 viewport/theme cases supplied but not verified. Author review required for radial overlap, minimum acceleration visibility, controls, layout and themes. No integration, deployment, consolidation or handoff; VERSION 1.3.00.


### v1.3.10.08.01 — I04 vector geometry and typography refinement
Author requested fixed reference radius at −30°, dashed instantaneous radial guide, prominent solid vectors and corrected legend. Position scale 36 unchanged; velocity 22.4 (+40%), acceleration 7 (+75%). Fixed viewBox 0 −24 600 448 accommodates full parameter range: maximum radial acceleration endpoint distance 216 units; maximum tangent endpoint distance sqrt(144²+134.4²) < 197 units. Arrowheads capped at 10 units; CSS vector notation follows I02; pointer focus outline suppressed only when not focus-visible. Scientific model and controls unchanged. 115413 scientific states, 16 JS suites, 30 Python tests (27 subtests), strict source (14 chapters, 18 inherited, zero new) and accepted registry passed. Chromium navigation blocked by administrator; rendered acceptance pending. Candidate only; no integration, deployment, consolidation or handoff. VERSION 1.3.00.


### v1.3.10.08.02 — I04 footer and alignment refinement
Shortened footer as authorized; origin O now bold 15 SVG units at (291,213). Desktop grid aligns controls safely to the SVG row center, excluding legend and footer; narrow layouts stack in original order. Reusable principle: center short control panels beside the drawing area, top-align when taller than the drawing area, and preserve mobile stacking. Exact JavaScript, vector geometry, viewBox, legend and controls preserved. Strict source (14 chapters, 18 inherited, zero new), registry, 30 Python tests (27 subtests), 16 JS suites and 115413 I04 scientific states passed. Added browser alignment assertions; Chromium navigation blocked by administrator, rendered acceptance pending. Candidate only; VERSION 1.3.00; no integration, deployment or consolidation.


### v1.3.10.08.03 — I04 compact sidebar consolidation
Legend above controls and concise note below results, eliminating separate display rows. Adaptive principle: consolidate legend and explanatory notes into the sidebar when space permits; retain readable wrapping and mobile stacking. Safe vertical centering; exact SVG and JavaScript preserved. Candidate only, author and hosted visual acceptance pending. Public VERSION 1.3.00; no integration or deployment.


### v1.3.10.09 — I04 acceptance and integration
Author explicitly approved all five corrective visual criteria for v1.3.10.08.03 and reaffirmed prior scientific and graphical criteria. Registered exact accepted HTML/JS fingerprints and appended Interactive tab to Figure 4.10, preserving Diagram, Animation, caption, label, and all other notebook cells. Adaptive sidebar alignment and consolidated legend/footer placement remain reusable principles for I05. Strict source validation: 14 chapters, 18 inherited findings, zero new; strict registry: 176 files, 16 directives; 30 targeted Python tests and all 16 JS suites passed, including 115413 I04 states. Both deliberate file mutations rejected and restored. Hosted exact-source build, numbering, cross-references, default tab, video playback, iframe resizing, theme synchronization, keyboard controls, sidebar alignment, mobile stacking and extreme vector bounds remain pending. Public VERSION 1.3.00; no deployment, consolidation or handoff. Next: I05 standalone candidate v1.3.10.10.


### v1.3.10.10 — I05 standalone candidate
Synchronized ground/cart panels, signed u=-4..4 m/s (0.1 step), t=0..2 s (0.01 step), g=vy0=9.8, shared playback, vector visibility and reset. Fixed spatial scale 12 SVG units/m, velocity and acceleration scales 4 each, 300 × 190 panel bounds, offset acceleration, stationary cart in its own frame. Adaptive sidebar with consolidated legend/footer; paired panels stack at 420px. 16,281 scientific states, 17 JS suites, 30 targeted Python tests, strict source (14 chapters, 18 inherited, zero new) and registry passed. Browser navigation blocked by administrator; 20-case test supplied, visual and hosted acceptance pending. Author review: signed velocity, simultaneous landing, equal scales, vector visibility, compactness, reset and responsive layout. No integration or deployment; VERSION 1.3.00.


### v1.3.10.10.01 — I05 graphical magnification
Author requested approximately doubled magnification. Spatial scale 24, velocity and acceleration scales 8; identical 500 × 240 fixed viewBoxes with ground at local y=150. Stack frame panels at all widths to avoid reducing magnification to fit signed motion side by side; ground lines share local coordinates, not a common screen row. Cart 48 × 15, particle radius 4.2, muted dashed paths, concise authorized footer. Acceleration offset 12 units. All 16,281 states passed endpoint and cart clearance tests; 17 JS suites, 30 targeted Python tests, strict source (14 chapters, 18 inherited, zero new) and final registry passed. Chromium navigation blocked by administrator; updated responsive checks pending. Candidate only, VERSION 1.3.00; no integration, deployment or consolidation.


### v1.3.10.10.02 — I05 asymmetric side-by-side layout and typography
Author requested nonnegative cart velocity (0–4 m/s), unequal panel widths with equal physical scaling, aligned ground lines, and selective enlargement of vector labels only. Fixed viewBoxes 296 × 240 and 76 × 240; both origins x=38, ground y=150; scales 24, 8, 8 unchanged. Desktop and narrow displays retain side-by-side frames; sidebar stacks below 700px. Legend 2.25rem, reference labels 1.6rem, existing numerical sizes retained, compact left-aligned nonbreaking pairs without spaces after commas. Reusable principles: independently calculate horizontal bounds for comparative panels with common physical scales; enlarge mathematical labels independently of numerical values; avoid distributed alignment for vector tuples. 8,241 permitted states passed, 17 JS suites and 30 targeted Python tests passed; strict source 14 chapters, 18 inherited, zero new; final registry passed. Chromium navigation blocked by administrator, so responsive visual acceptance remains pending. Candidate only; VERSION 1.3.00; no integration or deployment.


### v1.3.10.11 — I05 acceptance and integration
Author explicitly approved all six corrective visual criteria for v1.3.10.10.02 and reaffirmed prior I05 scientific acceptance. Registered exact accepted HTML/JS fingerprints and appended standalone Explore immediately after M04 Watch in Chapter 4 cell 45; Figure 4.14 directive, animation, other cells, I01–I04 and shared infrastructure unchanged. All five primary interactives integrated; I06 remains deferred. Retain asymmetric equal-scale graphical boundaries, selective mathematical typography, compact left-aligned nonbreaking vector readouts and adaptive sidebar placement. Strict source: 14 chapters, 18 inherited findings, zero new; final registry: 178 files, 16 directives; 30 targeted Python tests (27 subtests), 17 JS suites including 8241 I05 states passed; both deliberate file mutations rejected and restored. Hosted exact-source build, numbering, cross-references, Watch/Explore placement, video playback, iframe resizing, theme synchronization, keyboard accessibility, responsive layout, synchronized playback and extreme bounds remain pending. Public VERSION 1.3.00; no deployment, consolidation or handoff. Next: v1.3.10.12 integrated interactive audit.


### v1.3.10.12 — Integrated interactive audit
All five accepted HTML/JS pairs match original candidate archives exactly; integration, static accessibility markup, bridge source contracts, PhET removal and strict registry verified. 30 Python tests (27 subtests), 17 JS suites, 14 chapters/18 inherited/zero new source findings. See [integrated audit and hosted checklist](CHAPTER04_INTERACTIVE_AUDIT.md) for fingerprints, reconciled author-approved deviations and open playback visibility/reduced-motion contracts. Hosted rendering remains pending; no accepted implementation changes. VERSION 1.3.00; no deployment, consolidation or handoff. Next v1.3.11 after author disposition of open contracts.


### v1.3.10.12.01 — Hosted presentation refinement
Chapter 4 hosted presentation: neutral white / #161d25 scientific canvas independent of Explore tint; matching I01 inset; hide duplicate instructions only when embedded; adaptive 24% / 22% sidebar with existing minimum widths and mobile breakpoints. Scoped height bridge observes hidden-state changes, fonts, load and resize; retains same-origin validation. Scientific JS, notebook, earlier chapters and shared bridge unchanged. Renewed author acceptance required. Actual Chromium set_content previews at 705px in both themes; file navigation blocked by administrator, so true iframe synchronization and hosted responsive checks remain pending. Strict source 14 chapters, 18 inherited, zero new; registry passed; 30 Python tests, 27 subtests, 17 JS suites passed.


### v1.3.10.12.02 — I02 visibility
Author approved all six v1.3.10.12.01 visual criteria; hosted technical verification remains pending. I02 only: vector strokes 3.2, arrowheads 10, trajectory stroke 2.5 and opacity .8, equal-time marker radius 3.4, axis text 19 with semibold weight. Fixed geometry, scientific JavaScript, controls, canvas and other activities unchanged. Candidate requires renewed visual acceptance. Playback accessibility findings remain open.


### v1.3.10.12.03 — I03 typography
Author approved all five I02 corrective criteria. I03 SVG text 13 to 16 (+23.1%), trajectory strokes 3 to 3.6, bottom clearance increased 10 SVG units and centered x label lowered 8 units to preserve separation. Scientific JS, coordinate mapping, controls and other activities unchanged. Renewed I03 visual acceptance and hosted technical verification pending. Public VERSION 1.3.00.


### v1.3.10.12.04 — I04 graphical prominence
Author approved all five I03 visual criteria; hosted iframe height verification pending. I04 orbit stroke 1.6 to 2.4, radial guide 1.4 to 2, vector stroke 3.2 to 4, maximum arrowhead 10 to 12, particle radius 3.5 to 5. Fixed position/velocity/acceleration scales 36/22.4/7 and viewBox unchanged; reference orientation, scientific state, controls and typography preserved. Renewed visual acceptance required. VERSION 1.3.00; no deployment or consolidation.


### v1.3.10.12.05 — I01/I05 final presentation refinements
Author explicitly approved all six I04 corrective visual criteria; hosted technical verification pending. I01 axis stroke 1.5 to 2.1; I05 heading clamp .7rem/2vw/1.25rem with narrow-screen cap, trajectory stroke 1.8 to 2.2 and opacity .65 to .85. No separators added. All scientific JS, scales, controls, notebook and other activities unchanged. Four actual Chromium screenshots at 705px; I05 headings checked at eight widths (320–1920px) in both themes, no heading overflow. Strict source 14 chapters, 18 inherited, zero new; registry passed; 30 Python tests and 27 subtests; all 17 JS suites passed. Renewed I01/I05 visual acceptance pending. Hosted iframe synchronization, full accessibility and playback findings remain open. VERSION 1.3.00; no deployment or consolidation.


### v1.3.10.12.06 — Playback accessibility and corrective closure
Author explicitly approved all six I01/I05 criteria; all five Chapter 4 interactive presentations now author accepted, subject to hosted technical verification. I02/I04/I05 remain manual opt-in even when reduced motion is already preferred; a change to reduced motion pauses active playback. Hidden documents and pagehide pause without automatic restart; hidden documents cannot start playback. No changes to scientific functions, geometry, HTML, controls, reset or shared bridge. CSS-hidden iframe tabs do not necessarily change document visibility; hosted tab-switch behavior remains an open check. VERSION 1.3.00. No deployment or consolidation.


### v1.3.12 - Final Chapter 4 acceptance
Author confirms all 15 hosted criteria; workflow 52829865205 and exact Chapter 4 tree verified. Diagnostic artifact inspected; zero new source findings. See Design/CHAPTER04_ACCEPTANCE.md for acceptance reconciliation, earlier-chapter warnings and full-repository differences requiring milestone reconciliation. Historical pending visual/hosted checklist entries are superseded by author confirmation; independent browser matrix not repeated. No instructional or registry changes. VERSION 1.3.00; no deployment or consolidation.


## v1.4.04.02.02 — Temporary development review markers

Narrative run 52888456207 and publisher 52888652996 passed; exact preview SHA b06f14c and 27 production root fingerprints verified. Active inventory contains eight regions. Standard-library parser locates unique existing section IDs, direct solution stage boundaries and native code cells; inserts preview-only outlines and dropdown indicators without source reserialization. Fresh builds required for removal; duplicate, overlapping, missing and unsafe targets fail. Empty inventory and marker absence required in existing promotion and production build checks. No new workflows or dependencies. Hosted tests and author visual acceptance pending. Homework reference informs future student-level exposition and reproducible verification; private solutions not committed. VERSION 1.4.00.


## v1.4.04.02.04 — Accepted review marker removal

Author explicitly approved all ten final acceptance criteria for v1.4.04.02.03, including mathematical narrative, three worked-example diagrams and numerical verifications, all eight review regions, dropdown indicators, theme compatibility, responsive layout and student expectations. Accepted source 7889bed340cc67c1f82cf895e1b467aad3afc82c; focused run 52889983760 (22 successful steps, six preview tests, ten draw_fbd tests, eight regions, 147-second cold-cache build and saved cache); publisher 52890415987; retained gh-pages 6235bcc2da5c43cc70ef6da12705d024785e2390; exact preview provenance and 27/27 production root fingerprints verified. Published numerical outputs verified. Prior HTML comparison was not byte-identical due to build-generated script ordering and equation IDs; author visual acceptance now explicit. Removed all eight accepted entries from ACTIVE_REVIEW.json, retaining reusable marker engine and production guards. Normal CI-triggering commit; clean-preview hosted verification required before v1.4.04.03. No instructional, executable, artwork, assignment, registry, workflow or cache changes. VERSION 1.4.00. No promotion or official release.


## v1.4.04.03 — Newton's second law and vector calculations

Clean-preview acceptance: 52891425418 and 52891598121 passed; six preview and ten FBD tests, 31-second cache hit, zero markers, identical numerical streams, exact SHA 8d1f94e and 27 production fingerprints. Migrated only original cells 14/15, 17/18, 19 (new native code immediately following), 20/21. Concise physical Math and Verification prose; canonical FBD reuse for sled and several forces; separate thrust addition and soccer resultant projections; signed scalar mass verification; actual force proportions and 20-point plotting. Twelve active review regions. Changed code outputs cleared for hosted execution. All other cells preserved including accepted examples and assignments. Student expectations follow previously reviewed private homework reference; no private solutions committed. No workflow or engine changes. Hosted execution and author acceptance pending. VERSION 1.4.00.


## v1.4.04.06.02 — Pulley mathematical narrative and typesetting

Author approved the v1.4.04.06.01 audit: retain M01, M03, M05, M06, M08, M13, M15; refine M02, M04, M07, M09, M10, M11, M12, M14 in the subsequent pass; correct M16 now. M16 Math only: coherent narrative, native align* acceleration block, labeled braced component groups, complete horizontal balance for m2, tab indentation. Preserve nested tip, conclusion, verification, code and figures. Hosted acceptance pending. Public VERSION remains 1.4.00.


### v1.4.04.06.04
Recorded author Math acceptance and hosted editorial performance. Explicit comprehensive development validation pending.


### v1.4.05.01
Refined ten of fourteen Checkpoints and reconciled the roadmap. Hosted acceptance pending.


### v1.4.05.02
Standardized eight existing video placements as Watch admonitions; recorded v1.4.05.01 acceptance.


### v1.4.05.03
Registered Chapter 5 revision date and added bounded assignment guidance; recorded v1.4.05.02 acceptance.


### v1.4.05.03.01
Withdraw Chapter 5 assignment guidance at author direction; retain reading revision registration.


### v1.4.05.04
Consolidate author-approved C01–C04: cache and Pillow reconciliation, 13 pixel-identical PNG pairs, reading metadata and Chapter 1-only assignment guidance, permanent batched preview-first policy. C05 comprehensive hosted acceptance pending.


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


## v1.4.07.03 — Bundled force, inertia and third-law figure implementation

Author approved F07-A–F visual concepts and revised Wagon-style two-row, three-column F07-D/E (realistic scene, isolated system, FBD; vectors overlaid on objects). Created six local PNGs with programmatic Matplotlib overlays, retaining four unannotated artwork sheets as canonical JPEG inputs, renderer, exact SHA-256 manifest and verifier under Design/media/v1.4.07.03/. F07-A full-student equilibrium and reduced torso model, F07-B air-on/off static comparison (animation remains deferred), F07-C parked versus steady motion, F07-D same mass/different net force, F07-E same horizontal net force/different mass, F07-F equal opposite horizontal contact components. Original conceptual OpenStax links retained; old remote image pixels not inspected through connector. Only Markdown cells 3, 7, 11 and 34 changed: six anchors unchanged, direct local responsive image links, captions, alt text and D panel reference reconciliation. All other cells, executable code, stored outputs, worked examples, existing assets, assignments and shared workflows unchanged. Six PNGs independently rerendered twice with byte-identical output and local visual inspection; all ten artwork/publication blob hashes verified. Author preview approval does not constitute final rendered acceptance. Development preview requires conservative full mode with existing push sampling; comprehensive 19-case milestone gate remains mandatory. Hosted provenance, responsive testing, regression and production isolation acceptance pending. No promotion or official release.


## v1.4.07.03.01 — Author figure corrections

Author approved the five bounded local previews: 5.3b effective torso support uses C_eff with explicit distinction from whole-student chair force C; 5.4 puck and friction arrow raised to improve visibility, unchanged motion intervals; 5.5 scene-only parked/constant-velocity comparison (velocity vector retained), with preceding exposition, caption and alt text no longer giving force balance away before the worked example; 5.6a parallel push arrows offset for clarity in all three panels, same lengths/directions; 5.13 both third-law arrows thickened with high-contrast white edging, unchanged endpoints and equal/opposite geometry. Only three Markdown cells (3, 7, 11) and five figure PNGs changed. Figure 5.7 byte-identical, worked examples and all code/output cells unchanged, all figure anchors preserved. Original unannotated artwork retained in v1.4.07.03; corrected executable renderer, SHA-256 manifest and verifier in Design/media/v1.4.07.03.01/. All six local final renders matched the approved preview bytes, five changed Git blobs matched local SHA-1, sixth unchanged. The prior manifest describes the historical v1.4.07.03 publication, not the current five corrected PNGs. Hosted technical and author visual acceptance remain pending; existing comprehensive milestone checks and production isolation unchanged. No promotion or official release.


## v1.4.08.01 — Common forces, coupled systems and visual problem-solving audit

Author requested progression after approval of the five correction previews. v1.4.07.03.01 exact hosted source 424134347bdaa7577741ee5463653033bb33728c: development run 53341865336 and publisher 53342539346 succeeded (retained 7c804a7f4e19cfd4e645365bf241f1fbcd2c7fc8); exact preview-source.json and 6/6 media Git blobs, 15/15 unchanged rendered numerical output blocks against retained v1.4.06.01, 19 code cells and 16 worked-example Markdown cells unchanged against a13de2b713f1ddbead82936815ce77d1b2d210d0. Logs report 115413 scientific states, 131733 signed-area cases, ten FBD tests and 5/19 sampled browser cases. Publisher matched preview artifact 18482634211 digest and exact trigger source; retained production tree has 27/27 unchanged fingerprints against ac446ae890c4ff89a3288d631ba0a6dc6188eb9a. Progression records author approval of correction designs, not independently repeated hosted visual inspection. Comprehensive 19-case regression and direct Colab acceptance remain mandatory before milestone promotion.

Source inventory from current 61-cell Chapter 5 notebook; figure numbers verified in retained HTML. Apply permanent hybrid style, preserve all anchors and math notation, and use separate reproducible overlays. These are proposals, not rendered replacements; actual external donor artwork pixels have not been inspected through the GitHub connector.

| ID | Fig.; zero-based cell / anchor | Audit disposition |
|---|---|---|
| F08-A | 5.16; 43 / normal-force-fig | Retain accepted CollegePhysics art and its three panels. Correct nearby vector equation `N = m g` (vector form currently points the wrong way): propose vector N = -m g under explicitly horizontal, zero vertical acceleration/no other vertical-force assumptions; magnitude N = mg remains. Do not claim table sag is visible. |
| F08-B | 5.17; 43 / incline-force-fig | Inspect local Inclined_Plane.png before deciding redesign; propose a realistic block/ramp plus precise programmatic incline axes and weight decomposition. Preserve theta and beta, x parallel and y normal to plane; N perpendicular and outward, w vertical down; N = mg cos(theta) only without other normal components/normal acceleration. Explicit frictionless assumption for accelerating-downslope illustration; distinguish stationary rough incline. Preserve 5.18 glued computational graphic. |
| F08-C | 5.20; 47 / tension-mass-fig | Original realistic hand/taut rope/5.0 kg mass, isolated hanging mass and clean FBD; equal vertical tension and weight at rest (49 N, preserve givens). Rope pulls down on hand and up on mass; equality follows ideal massless rope force balance, not that the two different rope interactions form a third-law pair. Propose bounded caption clarification. |
| F08-D | 5.21; 47 / tension-tightrope-fig | Realistic stationary walker centered on symmetric taut wire; preserve 5.0 degree sag relative to horizontal, use calibrated geometry and precise angle overlay; tension vectors along wire segments and weight down only if needed for the preceding derivation. Do not reveal the following worked example beyond its existing setup. |
| F08-E | 5.23; 50 / spring-forcefig | Three matching relaxed/compressed/stretched configurations, common scale, same spring and block; programmatic restoring-force arrows opposite displacement, no force arrow at relaxed reference, signed x-x0 and common axis; no new quantitative inputs. |
| F08-F | 5.24; 52 / sled-FBD-fig | Realistic sled pulled at existing 30 degrees, abstract FBD, component diagram in three panels; distinguish real external forces from resolved components, preserve existing P and force notation, neutral FBD panels, no resultant/acceleration inside FBD. Correct inaccurate skier/tension alt text. Preserve caption references (a–c). |
| F08-G | 5.15; 37 / cart-reaction-fig | Protected worked example; inspect and propose separate system-boundary visualization only if author specifically authorizes; preserve givens, force scale and system 1/system 2 definitions. |
| F08-H | 5.25; 53 / 2blocks-FBD-fig | Protected stacked-block worked example; inspect separate A/B FBDs and friction third-law pair, preserve relative sliding assumptions, equations and outputs. |
| F08-I | 5.26; 55 / 2blocks-contact-FBD-fig | Protected contact-block worked example; inspect separate body boundaries and equal/opposite contact forces. No new problem answers in visible artwork. |
| F08-J | 5.27; 57 / 2blocks-pulley-FBD-fig | Protected coupled pulley worked example; inspect rope tension directions, axes/acceleration signs and system separation. Animation deferred. |

Also preserve 5.14 package/scale, 5.19 skier (accepted upslope +x), 5.22 tightrope FBD, 5.28–5.29 assigned-problem figures, all accepted computed FBDs, problem text and numerical outcomes. No quantitative friction laws or Chapter 6 content. The normal-force vector sign correction and tension caption clarification require author approval with the revised visual proposals, rather than an unreviewed scientific edit. Next v1.4.08.02: present F08-B–F visual proposals and F08-A scientific wording for approval; request explicit authorization for any protected example-specific redraw. No source instructional change or validation-gate changes in this audit; documentation-only commit, skip CI, published preview remains the tested parent. No production promotion.

## v1.4.08.02–v1.4.08.03 — Approved common-force figures and scientific corrections

Author visual acceptance: F08-B–E Version 2 and F08-F Version 4 (30-degree labels moved lower and left without changing geometry). F08-A horizontal normal-force sign and F08-C ideal-rope third-law clarification explicitly approved separately. Implemented five local publication PNGs for Figures 5.17, 5.20, 5.21, 5.23 and 5.24 with realistic unannotated original artwork and programmatic Matplotlib overlays. The incline shows perpendicular rotated axes, accurate weight components and complementary angles, with frictionless acceleration distinguished from equilibrium on a rough surface. The tension figure shows equal tension and weight for the 5.0 kg stationary mass; 49 N unchanged. The tightrope preserves symmetric 5.0-degree sag and does not add the worked-example answer. The spring uses common rest position, same coil count and restoring-force directions. The sled preserves exact 30-degree force projection and vertical balance with clear labels, components and no additional force. Figure captions and alt text are updated with concept attribution and responsive sizing. The normal force equation is corrected to vector N = -m g only for horizontal, zero vertical acceleration and no other vertical forces; magnitude N = mg unchanged. The spring rest-position subscript is consistent with the illustration.

Only notebook Markdown cells 43, 47, 50 and 52 changed. All 19 code cells and 16 worked-example Markdown cells, stored outputs, 27 figure-md anchors, original Inclined_Plane.png, accepted figures, assignments and other chapter content remain unchanged. The retained original artwork, Matplotlib renderer, verifier and 11-entry SHA-256 manifest are in Design/media/v1.4.08.03/. Local exact rerender verified 5/5 publication images and manifest checked 11/11 entries. Author visual acceptance applies to the local proposals; exact hosted source, responsive presentation, regression results, publication provenance and 27 production fingerprints remain to be verified. Full validation plan; no gate changes. Comprehensive 19-case regression and direct Colab acceptance remain mandatory before milestone promotion. Protected examples F08-G–J remain unchanged and require separate explicit author authorization for redraw. No production promotion or official release.
