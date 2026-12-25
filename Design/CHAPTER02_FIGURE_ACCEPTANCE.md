# Chapter 2 figures — v1.1.07.06.03 hosted acceptance

## v1.1.09 — Accepted coordinate figure consolidation

Accepted source: v1.1.09.08.12; read-only acceptance v1.1.09.09. Author confirmed all seven corrective checks and successful GitHub Actions deployment; previous visual checklist confirmed nine visual items and workflow for .11. The corrective confirmation resolves the Plotly and continuity items. The prior acceptance determination records 12/12 original and 7/7 corrective criteria as author-confirmed. No independent latest workflow log or interactive browser inspection was supplied. Historical pending statements are superseded by this record, not erased.

Preserve accepted notebook bytes, all figures, MP4s/posters, GIFs, donor notebook, executable helpers, README and publication workflows. Figures 2.13 and 2.14 remain separately numbered; alias compatibility is deferred until an isolated pinned-Sphinx fixture verifies both numrefs, fragment targets and downstream numbering. Five dependency skips, 18 inherited source candidates, inherited Chapter 1 warnings and Chapter 10 rendered-link candidate remain backlog. No fresh full build or Manim render. No deployment, tag or official release. Next: v1.1.10.01 read-only inventory of Figures 2.15–2.21.

### Original acceptance (12/12)
- [x] Exact release and successful deployment
- [x] Figure 2.4 Manim relationships
- [x] Figure 2.7 code dropdown
- [x] Figure 2.10 Cartesian stages/GIF
- [x] Figure 2.11 endpoint markers and labels
- [x] Figure 2.12 polar stages/GIF
- [x] Figure 2.13 origin framing and typography
- [x] Figure 2.14 poster and animation
- [x] All three Plotly graphs
- [x] Native numbering, attribution and cross-references
- [x] Responsive layouts, themes and controls
- [x] Outputs, metadata and chapter preservation

### Corrective acceptance (7/7)
- [x] All three convoy axes have readable, separated tick labels
- [x] Upward component retains correct physical scale
- [x] v-hat accent centered above italic v
- [x] Unit-vector label clear during rotation and zoom
- [x] Drone and forces visualizations have no label collisions
- [x] Computational outputs and reading metadata intact
- [x] GitHub Actions successfully deploys v1.1.09.08.12


## v1.1.08 — Accepted combined figure cycle

Author acceptance on December 23, 2026 covers Figures 2.4–2.9, native numbering, mobile readability, all eleven converted checkpoints, computational outputs and reading metadata. Figure 2.6 final centered 80% image width explicitly accepted. Figures 2.1–2.3 retained. v1.1.08.06 was a read-only acceptance audit; no files or separate deployed version. The author confirmed successful deployment of v1.1.08.05. Hosted main run 51491122324, checkout 4b557a1a82c52a7c1841fc2d83e01fb4ba649698, build completed 2026-12-24 02:27:41 UTC (December 23 local). HTML version check returned 1.1.08.05; 14 active chapters, 18 inherited source candidates, zero new, one inherited rendered candidate; 14 complete parsed comparisons and exact published fragments, excluded pages unchanged. Both validation and Pages artifacts uploaded successfully. Deployment completion is author-confirmed, not independently observed in the supplied build-job log. Live screenshot confirms 35 min conceptual reading, 45 min worked-example study, 13 examples and December 23 revision date. The parsed audit gate passed; individual parsed node evidence for this run was not supplied for independent reinspection. Two inherited Chapter 1 MyST warnings (dimensional-analysis, unit-conversion) and Node action deprecations remain maintenance backlog.

This intermediate consolidation changes only VERSION and Design records relative to the accepted candidate. Preserve notebook cells, assets, reading extension, dependency pins, README and strict publication gates. Historical pending statements below describe earlier stages and are superseded by this acceptance record. No push, deployment, tag or official GitHub release performed. Next v1.1.09.01: read-only inventory of baseline Figures 2.10–2.14 and CollegePhysics donor construction tabs, then bounded coordinate-system figure revisions. Preserve both reference targets when planning the 3D merge; audit resulting numbering. Chapter 2 milestone remains v1.2.00.


Use the exact candidate commit on the validation branch first. Do not consolidate until successful main deployment and author visual acceptance are recorded.

1. Build and rendered-link/publication gates succeed; record exact commit, version and workflow logs.
2. Figures 2.1–2.3 and all 21 native labels remain unchanged; references to Figures 2.4–2.6 resolve correctly.
3. Figure 2.4 has exactly one native number and shared caption; static tab opens first, animation second, no duplicate glue output.
4. Poster and MP4 load from published paths; video plays, seeks, pauses, ends on final comparison, does not autoplay, and has accessible controls and label.
5. Desktop/mobile tab navigation, keyboard focus, light/dark presentation and image readability are acceptable; no clipping or horizontal overflow.
6. Figure 2.5 shows two illustrative routes and the same 6 km displacement, with compass, labels and square 1 km grid; stronger vectors and 95% width.
7. Figure 2.6 shows A→C 4.5 km, C→D 1.2 km, D→B 2.7 km, consistent backgrounds and scale; three full-size tabs, one number and caption, labels readable.
8. Captions, alt text, original instructional attribution and generated-artwork credits appear correctly.
9. Parsed reading audit retains all 180 examples (13 in Chapter 2), counts shared instructional caption once, excludes video markup/output, and reconciles node totals; one responsive metadata region per chapter, no native duplicate.
10. All accepted computational outputs, Chapter 1, Preamble and other chapters remain intact. All 11 Chapter 2 checkpoints use the Chapter 1 main-text pattern with collapsed reasoning answers, no margin placement; verify on mobile and desktop.

Evidence requested: build/validation artifacts including parsed reading report, exact commit and version, desktop and mobile screenshots of both tabs and campsite figures, and author playback/visual confirmation.


v1.1.07.06.04: Author confirms all other visual corrections, including checkpoints; Figure 2.6 alone requires approximately 20% smaller maps. Use native unnumbered image directives with 80% width and centered alignment in all three tabs; preserve assets, alt text, shared caption and label. Final viewport fit and hosted workflow evidence remain pending.

## v1.1.08.05 — Geometric figure cumulative candidate

Serial subreleases: v1.1.08.02 adds reproducible static tail-to-head construction; v1.1.08.03 adds Matplotlib GIF and native static-first tab-set; v1.1.08.04 replaces the assigned problem illustration with exact equal-scale vectors (10 cm at 35°, 7 cm at −110°, 8 cm at 30°), without resultants. v1.1.08.05 audits cumulative changes. Figure 2.8 components are illustrative because no numerical values are specified; original external image could not be retrieved for exact visual matching. Preserve D→A→C→B order, original labels, all code cells and outputs. GIF has a held final frame and static alternative; hosted image collection, playback, numbering, caption classification and mobile readability remain pending. Reproduce with `python tools/generate_geometric_figures.py`. Previous v1.1.07 final acceptance remains pending. Next v1.1.08.06 hosted acceptance; no deployment or consolidation.

Local verification: version and notes passed; 49 Python tests, 44 passed and 5 skipped; 3 JS suites passed (6653 science assertions); 14 chapters, 18 inherited source candidates, zero new. Notebook schema valid; only cells 27 and 28 changed relative to .08.01; all code cells identical. Source counts conceptual 4698, examples 5133 (14 additional caption words), checkpoints 298, assignments 765, reference 312, 13 examples. Hosted: verify 2.7 glue, 2.8 static/GIF tabs and final vector closure, 2.9 exact scales and no solution disclosure, 21 labels, caption classification, all prior pending checks.

### v1.1.09.08 — Coordinate-system deployment candidate (merge deferred)

Reconstructed consolidated v1.1.08 and applied .09.01, .09.01.01, .09.06 and .09.07 in order. Sphinx/docutils integration cannot be exercised locally (Sphinx unavailable). The existing etamu-tab-figure directive registers a single label; no unverified alias or raw HTML anchor is introduced. Keep Figure 2.13 (3D-Cartesian-example) separate from Figure 2.14 (3D-components-example, static and animated tabs). Both native labels and all 24 explicit labels in the Chapter 2 inventory retain their original order; no downstream renumbering. Source scan of chapter notebook Markdown found no explicit ref/numref to either 3D label or hard-coded Figure 2.10–2.21 references. External bookmarks still matter. The three-tab merge is deferred, not accepted or completed. A real Sphinx fixture must establish both fragment IDs and both numref results on one numbered figure before any merge; then audit subsequent numbering and parsed metadata. No extension or validation gate changes in this candidate.

All 24 pre-existing code cells (including prior glue) match consolidated v1.1.08 exactly; one new hidden video glue cell. Corrected geometric problem paragraph remains continuous. Uploaded corrected MP4, poster and Manim source match repository assets byte-for-byte. Notebook schema valid. README, dependency pins and workflows unchanged. Local regression: 51 Python tests, 46 passed and five skipped; three JavaScript suites passed (6,653 science assertions plus control checks); 14 active chapters, 18 inherited source candidates, zero new. Chapter 2 source classification: conceptual 4591, examples 5133, checkpoints 298, assignments 765, reference 312, 13 examples. Parsed hosted classification remains authoritative. No local full HTML build or native glue/alias verification.

Next v1.1.09.09 read-only hosted acceptance: verify exact source version, successful build/deployment, Figures 2.10–2.12 static/GIF tabs, Figure 2.13 basis, Figure 2.14 static/video tabs, both native targets and unchanged downstream numbering, video playback/poster, mobile/keyboard/light-dark readability, all 13 Chapter 2 examples and prior outputs, all 14 parsed metadata comparisons and 180 book examples. Record separate-figure fallback explicitly; do not mark merge accepted. No deployment, consolidation or handoff performed.

### v1.1.09.08.01–03 corrective cycle
Author requested linked OpenStax attribution, continuous GIF drawing, closer transverse label, and readable 3D static geometry. Seven missing section links added (Figures 2.8–2.14); Figures 2.4–2.6 already linked, Figure 2.7 original author artwork. Cartesian/polar GIFs use 20 fps progressive component growth, white backgrounds and open heads. Basis grid spans 1.25 units rather than 5; component figure spans 4.8 units with filled conical heads, larger labels and white panes. Both native 3D labels remain separate pending Sphinx alias verification. Existing Manim video/poster unchanged; dark Manim-only style and smooth head growth are next .08.04–05, followed by author rendering. Hosted acceptance remains pending.


### 1.1.09.08.05 — Manim authoring handoff

v1.1.09.08.04–05: reusable Manim-only charcoal palette and progressive shaft/conical-head geometry; revised CartesianComponents Colab authoring scene with tighter axes, larger labels and equation at screen y=-2.65. Palette approximates author-supplied Modern Physics Galilean screenshot. Existing white Matplotlib assets and all book media/notebook cells unchanged. Previous rendered scene source archived separately for provenance. New scene and helper are authoring candidates, not rendered or accepted; preview must verify clipping, label collisions, equation/control clearance, head visibility and timing. Next .08.06 author render review and integration; .08.07 Figure 2.4 migration; native 3D alias gate remains open. No deployment or handoff.


### 1.1.09.08.05.01 — Source-derived Manim style

Author-supplied STR_manim.ipynb preserved verbatim under Design/References/Manim. ReferenceFrames establishes #101820, GREY_B, BLUE_B, ORANGE, YELLOW; LightConeDisplacement supplies GREEN_C and Arrow3D proportions thickness .025, height .18, radius .064. Use native constants lazily and scale these proportions by 1.25 (basis), 1.75 (components), 2 (resultant) for readability. Retain smooth shaft/cone growth rather than donor FadeIn. Fixed-frame pre-typeset equation reveals color-matched terms as components complete, then magnitude after resultant; 44 pt, y=-2.65. White Matplotlib figures/GIFs and all published media and instructional cells unchanged. This supersedes approximate palette guidance for vector Manim scenes only; donor also contains other scene-specific backgrounds. Author preview must verify framing, cone visibility, equation clearance and labels; no local Manim render. Next .08.06 author-render review. Native figure alias gate remains open.


### v1.1.09.08.05.02 — Authoring refinement

Add a neutral gray short-dash dotted horizontal projection from (0,0,0) to (4,3,0) after resultant completion. Orbit camera azimuth from -48 to -20 degrees over 3 seconds, preserving elevation 68 degrees, zoom 1 and fixed-frame equation; hold final view 5 seconds. Proposed angle requires author preview for separation, clipping and labels. No Manim render available locally. Existing published media and Matplotlib assets untouched.


### v1.1.09.08.05.03 — Orbit zoom clearance

During the final three-second orbit, interpolate camera zoom from 1.00 to 0.85 while retaining elevation 68 degrees, azimuth -48 to -20 degrees, fixed-frame equation and five-second hold. Author reported z-axis clipping. Preview entire orbit; clearance not verified locally. Python syntax, notebook schema and embedded scene consistency checked. Full regression suite not rerun; no instructional or published media changes.


### v1.1.09.08.06 — Author-rendered Cartesian animation integration

Replace existing Figure 2.14 MP4 and poster with byte-identical author assets from Cartesian3D_manim-assets(2).zip. Scene source matches v1.1.09.08.05.03 exactly; shared helper not supplied in export, retained from repository. H.264 1920×1080, 60 fps, 25.95 s. Two-second sampled frames and poster reviewed: dotted xy projection, final orbit separation and axis clearance satisfactory; initial resultant briefly overlaps y-axis as expected. Browser playback controls, continuous frame clearance and hosted build remain unverified. Existing figure labels, static tab, instructional cells and white Matplotlib assets unchanged. Next .07 Figure 2.4 Manim migration. No deployment or consolidation.


## v1.1.09.08.08 — Cumulative deployment candidate

Supersedes the earlier v1.1.09.08 candidate; apply the cumulative archive to consolidated v1.1.08. Both author-rendered Manim assets are integrated (Figures 2.4 and 2.14); Figures 2.10–2.12 retain white static/GIF artwork, 2.13 and 2.14 retain separate native labels. Exact donor #101820 and native palette supersede screenshot approximations; smooth filled planar/conical tips, readable labels, fixed-frame equations and final orbit/projection are the accepted authoring approach. The original STR reference is byte-identical. Synchronize the Cartesian Colab embedded helper with the shared helper (planar additions only; 3D implementation unchanged). All 24 existing Chapter 2 code cells and outputs match v1.1.08; one hidden video glue cell added. No instructional changes in this candidate. Source review: linked OpenStax credits, white corners on all 11 coordinate static/GIF assets, GIF frame counts 40/70, author exports match published MP4/posters and scene sources. Python 56 tests, 51 passed, 5 skipped; three JS suites passed, 6653 science assertions; 14 chapters, 18 inherited source candidates, zero new. Sphinx unavailable: alias compatibility, rendered numbering, playback clearance and hosted gates remain pending. See Design/CHAPTER02_HOSTED_ACCEPTANCE_v1.1.09.08.08.md. Next v1.1.09.09 read-only hosted acceptance, then v1.1.09 consolidation only after approval. No deployment or consolidation.


### v1.1.09.08.09 — Static figure corrections

Expose educational figure construction in collapsed code; endpoint coordinates adjacent to visible markers, leader lines only when needed; frame physical origin; use accepted Manim poster for matching static tab.


### v1.1.09.08.10 — Plotly typography

Plotly tick labels minimum 16 px, axis titles minimum 18 px; preserve geometry and numerical results. Next .11 refreshed candidate, then .09 hosted acceptance. Browser and full build pending.


### v1.1.09.08.11 — Refreshed candidate

Refreshed cumulative candidate relative to v1.1.08; includes .09 static corrections and .10 Plotly typography. Final quadrant and basis PNGs inspected: endpoint labels clear, basis origin shifted inward, z title near right edge. Figure 2.7 dropdown exactly matches executable source; glue PNG unchanged (text representation normalized). All three Plotly stored traces, config, stdout and layout except tick/title fonts equal v1.1.08; 20 other existing code cells unchanged, one new video glue cell. All 26 extracted directive target/name tokens preserved in order (including glue and table names). Both author MP4/posters and STR donor byte-identical. Python 51 passed/5 skipped, three JS suites/6653 science assertions, 14 chapters/18 inherited candidates/0 new. Full hosted build, playback clearance and native alias compatibility pending. Next v1.1.09.09 read-only hosted acceptance; no deployment or consolidation.


### v1.1.09.08.12 — Convoy Plotly framing and mathematical typography

Convoy Plotly: existing common ranges [-0.1, 1.1] retained; explicit cube aspect, linear ticks 0.5, camera (1.55,-1.85,1.35), orthographic. Replace combining v-hat with two centered screen-aligned scene annotations at exact endpoint, xshift 12, yshift 22/33. Executed source stdout identical; stored HTML scene synchronized from executed figure; original trace geometry, CDN and config retained. Drone and forces source executed for audit; drone has shorter z range (0.6 vs 2.5 north span), forces z span 16 vs 33 x span; no combining accents in their labels. No other graph changed without rendered evidence. Browser label clearance and rotation remain pending for all three. Python 51 passed/5 skipped, three JS suites/6653 science assertions, 14 chapters/18 inherited candidates/0 new. Author confirmed prior workflow and nine visual items; Plotly and final continuity item pending. New candidate requires hosted acceptance before consolidation.
