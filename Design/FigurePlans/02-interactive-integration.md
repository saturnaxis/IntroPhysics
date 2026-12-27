# Chapter 2 notebook integration contract — v1.1.12.01

## Milestone status v1.2.00

Author confirmed all five final corrective hosted criteria. Source consolidation complete; historic acceptance evidence retained. See ../CHAPTER02_MILESTONE_v1.2.00.md for technical evidence limits and publication boundary. Do not reopen accepted figures or activities without specific authorization.

Planning only. Baseline: reconstructed consolidated 1.1.10 plus accepted 1.1.11.06.06 and CSS hotfix .06.06.01. Public VERSION remains 1.1.10. No deployment, consolidation or notebook edits. Existing standalone acceptance and limitations are retained; see CHAPTER02_STANDALONE_ACCEPTANCE_v1.1.11.06.06.md.

## Source inventory and exact placement

Cell indices are zero-based in Chapter02/vectors.ipynb; labels are authoritative if indices shift. All activity URLs are relative to the chapter page: `../_static/interactives/<basename>.html`. All four HTML/JS pairs exist locally.

| Release | Location | Organization | Asset basename |
|---|---|---|---|
| .02 | Cell 12, Figure 2.5, displacement-path-fig | Convert figure-md to etamu-tab-figure; Static figure then Interactive | distance-displacement |
| .03 | Cell 27, Figure 2.8, geometric-construction-example | Append Interactive after Geometric construction and Animated construction | vector-addition |
| .04 | Cell 34, Figure 2.10, direction-angle-example | Append Interactive after Vector and angle, Horizontal component, Completed triangle, Animated construction | vector-components |
| .05 | Cell 66, immediately before paragraph beginning “One physical application of the cross product is torque” | Standalone Explore: Dot and cross products, after component equations; no numbered figure | vector-products |

Retain original captions verbatim where possible; clarify four-vector static versus two-vector activity in the Explore prompt, not by changing static caption meaning. Preserve all credits, alt text, original image paths and widths, existing tabs and animations. Figure 2.6, 2.7 (glue and code dropdown), 2.11, 2.12 and 2.17–2.19 remain unchanged. Do not use Chapter01-only etamu-figure-image for Chapter02 PNGs. Existing _ext/etamu_tab_figure.py creates one native nodes.figure, registers explicit label and adds caption outside nested content. Use existing Chapter01/units-and-measurement.ipynb nested Explore pattern; longer outer fences than inner fences. No second native label or figure number. Static first, no autoplay or eager interactive loading. Instruction remains complete without JavaScript.

## Shared integration contract

Use iframe class etamu-interactive, loading=lazy, descriptive unique title; matching direct link class etamu-activity-link, target=_blank, rel=noopener noreferrer and visible Open interactive in a new tab text. Use existing etamu-explore admonition class. Include short activity-specific prompt and original IntroPhysics activity attribution if needed inside media wrapper; retain original figure credits. No external dependencies or duplicated activity instances. Verify relative URLs from actual rendered Chapter02 page and direct standalone navigation. Preserve keyboard focus, 44 CSS px effective touch targets, normal outside-graph scrolling, compact controls and full precision. No implementation asset changes unless a demonstrated integration defect is isolated and author review is requested.

Parent _static/etamu-explore.js sends etamu:layout with theme to visible nonzero-width marked frames; accepts etamu:height only from same origin and matching contentWindow, finite positive height, clamps to 10000 plus existing border handling. Child _static/interactives/bridge.js accepts only same-origin parent messages, sets data-theme and reports root height via ResizeObserver and resize. Test real HTTP same-origin, initially hidden lazy frame, first activation, repeated switching, resize, explicit light/dark and OS fallback, standalone OS preference, malformed/foreign messages and multiple independent frames. Verify no clipped controls, height oscillation, nested scrolling or lost state when switching tabs. Inline/file fixtures cannot certify messaging. Test 320/375/768/1200 CSS px both themes, keyboard and mouse/emulated touch, then physical mobile author acceptance. Preserve CSS isolation prefix :where(html.etamu-activity-document) and Chapter2 opt-in; never relax validator.

## Serial implementation and acceptance contracts

- .02: convert only Figure 2.5 wrapper; retain fixed 6 km NE and 1 km grid, waypoint/slider/reset; prove native figure number and fragment unchanged, direct link and bridge work on actual built page. Confirm 2.6 untouched. If native image collection fails, isolate and test fix before proceeding.
- .03: append only Figure 2.8 Interactive; preserve static and GIF bytes and existing tabs; verify A/B magnitude 6, resultant 12, all three methods, subtraction, translated origins, overlap/zero gestures and state on tab switching. Preserve Figure 2.7 glue and dropdown.
- .04: append only Figure 2.10 Interactive; preserve four existing tabs and GIF; verify Cartesian/polar exact state, two-decimal inputs, magnitude 8, quadrant/zero handling, full rotation and grid. Preserve 2.11/2.12.
- .05: insert one Explore at cell 66 anchor above; no figure wrapper or duplicated instance. Verify magnitude 8, adaptive ±14/16, dot projection including negative/extended, cross area and direction, reversal, 70% crimson opacity, unchanged-input precision and y-label clearance. Preserve cross-product and torque instruction.
- .06: run all scientific JS suites, source validation, Python regression, pinned JupyterBook build and rendered gates; actual same-origin browser matrix and security/resize/theme checks, native figure numbers 2.1–2.21, original labels/numrefs/fragments, media and glue outputs, no new warnings or link candidates. Compare complete source tree with consolidated baseline plus approved changes, replay deletion manifests or obtain exact Git tree; verify Chapter1/Preamble/other chapters, README, workflows, code cells and outputs byte-for-byte. Compare parsed reading metadata and source classification; only new media blocks/prompt words expected, preserve conceptual/example counts and 13 examples/11 checkpoints; report any caption classification differences and revision-date policy explicitly. Do not silently adjust baselines. Resolve blocking defects in targeted subreleases.
- .07: package cumulative candidate relative to consolidated 1.1.10 and document exact deployment base; author controls upload. Require successful hosted strict gates and actual rendered acceptance including all four activities, desktop/mobile themes, direct links, static/animated tabs, numbering, reading metadata and protected pages. No consolidation until author confirms. Public VERSION stays 1.1.10 during local integration; any deployment-candidate version change requires explicit release authorization.

## Mandatory prepackaging gate

Run `python tools/check_book.py --report source-check.json` for every future interactive subrelease, plus relevant tests. Do not package as verified if unavailable or failed; report blockers. Keep strict hosted workflows unchanged. Standalone limitations accepted: exhaustive arbitrary editing, all annotation intersections, screen-reader certification and physical-device frame benchmarking. Actual iframe messaging, pinned build, rendered gates and complete source continuity remain mandatory. Deferred Chapter 1 interactive compliance audit remains in roadmap; do not modify Chapter 1 now.


## v1.1.12.02 — Figure 2.5 integration

Converted only the displacement-path-fig wrapper in cell 12 to etamu-tab-figure, static first, with original PNG, 95% width, alt text and verbatim caption/credit. Added nested Explore with lazy titled iframe and matching new-tab link. No activity, bridge, workflow or media changes. Compared notebook against consolidated 1.1.10 archive: only cell 12 differs, all other cells and notebook metadata identical. Public VERSION 1.1.10.

Full source check passed: 14 active chapters, 18 inherited candidates, zero new. check_book unit tests 12/12 passed. Distance JS suite passed 25 offsets plus straight/extreme and invalid inputs. Standalone Chromium fixtures light 375 and dark 1200: 8.49 km maximum route, 6.00 km northeast displacement, no clipped SVG text. Dark 768 performance fixture exercised waypoint pointer movement (mouse activation, synthetic moves), 120 callbacks, 16.7 ms median frame interval, zero estimated missed frames, outside-graph scroll 474 px. Prior author acceptance of slider/reset retained; fresh reset and touch not certified. Attempted same-origin routed HTTP fixture blocked by ERR_BLOCKED_BY_ADMINISTRATOR before navigation. JupyterBook/Sphinx unavailable; rendered native numbering, image collection, actual tab activation/state, iframe resizing/theme propagation and parsed reading metadata remain mandatory gates. Hosted CSS hotfix success not supplied. No deployment or consolidation. Source integration complete, rendered acceptance pending.


## v1.1.12.03 — Figure 2.8 integration

Source integration complete; rendered acceptance pending. Appended Interactive as the third tab of geometric-construction-example in cell 27 only. Existing static and animated tabs, caption, credit, alt text and image paths retained verbatim. Nested Explore distinguishes four-vector illustration from adjustable two-vector activity; lazy titled iframe and matching accessible new-tab link reuse existing bridge. Compared notebook with v1.1.12.02 archive: only cell 27 differs, all other cells and notebook metadata identical. No interactive assets, figures, workflows or other notebooks edited. VERSION 1.1.10.

Full source validation passed (14 chapters, 18 inherited candidates, zero new); check_book unit tests 12/12 passed. Addition JS suite passed 156972 numerical assertions, including maximum magnitude 12 for parallel addition and antiparallel subtraction. Fresh repository-based standalone Chromium gesture tests at 768 CSS px passed all six method/operation combinations in light mouse and dark emulated touch batches (12/12), including overlap/zero alternating selection, both tips, translated origins and unchanged rounded input precision. These fixtures inline repository scripts and do not certify rendered iframe behavior. Actual built-page numbering, tab activation, state preservation, same-origin messaging, resize, theme propagation, parsed reading metadata and complete repository continuity remain mandatory .06 gates. Prior hosted CSS hotfix confirmation remains outstanding. No deployment or consolidation.


## v1.1.12.04 — Figure 2.10 integration

Source integration complete; rendered acceptance pending. Appended Interactive as fifth tab of direction-angle-example in cell 34 only. Existing four tabs, caption, credit, alt text and media paths retained verbatim. Nested Explore uses lazy titled vector-components iframe and matching new-tab link. Compared against v1.1.12.03: all other notebook cells and metadata identical, including Figures 2.5, 2.8, 2.11 and 2.12. No activity assets, media or workflows edited; VERSION 1.1.10.

Full source check passed: 14 chapters, 18 inherited candidates, zero new; check_book unit tests 12/12; components JS suite 35049 numerical and pointer-mapping assertions. Fresh Chromium standalone fixtures using actual inlined repository assets passed light desktop 1200 px mouse and dark mobile 375 px emulated touch: two-decimal editing, five Cartesian/polar round trips preserving exact SVG endpoint, continuous full-circle maximum-magnitude rotation in 30-degree steps, passage through origin, continued dragging, undefined zero direction, reset, no horizontal overflow or page errors. No fresh physical device testing. JupyterBook unavailable locally; actual rendered tab activation/state, same-origin iframe communication, resizing, theme propagation, native numbering, parsed reading metadata and complete repository continuity remain mandatory .06 gates. Hosted CSS hotfix confirmation outstanding. No deployment or consolidation.


## v1.1.12.05 — Dot and cross products integration

Source integration complete; rendered acceptance pending. Inserted one standalone Explore admonition in cell 66 after the cross-product component equations and before the torque paragraph. Lazy titled vector-products iframe and matching new-tab link reuse existing bridge. No figure wrapper or new native label. Comparison against v1.1.12.04 confirms only cell 66 changed, all other cells and notebook metadata identical; removing the inserted block restores original cell text exactly. Figures 2.17–2.19 and all three previous integrations preserved. No activity assets, media or workflows edited. VERSION 1.1.10.

Full source check passed: 14 chapters, 18 inherited candidates, zero new; check_book unit tests 12/12. Products JS suite passed 13367 scientific and 2168 grid assertions. Fresh Chromium standalone products batch passed dark 375 px and light 1200 px: dot/cross switching, reversal, magnitude 8, maximum dot 64, adaptive grid, overlap/zero selection, full-circle touch rotation of B at maximum magnitude, mouse dragging A, reset, two-decimal display, persistent first SVG child, no horizontal overflow or runtime errors. Projection test passed positive/extended and negative projection, omitted zero projection, opacity .70, opaque vector above projection, background contrast 3.429 light and 3.691 dark. Fresh tests did not independently establish unchanged-input full precision; prior accepted evidence retained. Browser fixtures inline scripts and shared CSS; not rendered JupyterBook or physical-device tests. JupyterBook import unavailable. Actual rendered tab activation/state, same-origin messaging, resize, theme propagation, native numbering, parsed reading metadata, complete repository continuity and hosted CSS hotfix confirmation remain outstanding. No deployment or consolidation.


## v1.1.12.06.01 — Source integration regression

Source validation and four scientific suites passed; only authorized notebook cells 12, 27, 34, 66 differ from consolidated v1.1.10. Source metadata discrepancy (caption −76, standalone Explore +33 conceptual words) requires targeted .06.02 correction before rendered acceptance. See Design/CHAPTER02_INTEGRATION_REGRESSION_v1.1.12.06.01.md for executed checks and proposed .06.02–05 gates. All 67 author confirmations and deferred Chapter 1 audit retained; public VERSION 1.1.10; no implementation or deployment changes.

### v1.1.12.06.02

Source metadata correction and all-chapter comparison complete; see `Design/CHAPTER02_INTEGRATION_REGRESSION_v1.1.12.06.02.md` and accompanying JSON. Chapter 1 source count changes by -9 conceptual words, Chapter 2 corrected integrated and consolidated conceptual counts agree (4893). Parsed verification and Chapter 1 published metadata review remain mandatory in .06.03; all iframe and hosted gates retained. No accepted baseline changes.


## v1.1.12.06.03 — Hosted build validation pathway

Local build blocked by missing pinned dependencies; 35 Python tests passed, 5 skipped. Full source validation and four-cell continuity audit passed. Use isolated `chapter02-integration-validation` branch and review exact-SHA artifacts before advancing. See `Design/CHAPTER02_INTEGRATION_REGRESSION_v1.1.12.06.03.md`. All rendered gates and Chapter 1/2 parsed metadata approval remain pending. Deferred Chapter 1 interactive audit retained. VERSION unchanged.


## v1.1.12.06.04 — Embedded regression

Author directed that the isolated validation branch be skipped. Pinned hosted build and parsed/native rendering acceptance move to v1.1.12.07.01. Remove `.github/workflows/chapter02-integration-validation.yml` from the final candidate (explicit deletion instruction if previously applied); retain `tools/audit_chapter02_rendered.py`. Do not weaken main deployment gates.

All 32 synthetic same-origin browser fixtures attempted in four independent activity batches (320, 375, 768, 1200 CSS px, light/dark). Every navigation failed with ERR_BLOCKED_BY_ADMINISTRATOR before page execution. No embedded behavioral passes claimed. Runner uses iframe/link markup extracted from actual notebook and actual repository assets via Playwright route fulfillment, not native rendered tabs. Its state marker tests frame persistence, not full scientific state; scrolling is programmatic, not physical touch. Run again in unrestricted browser and supplement with actual rendered book, real input state, keyboard traversal, touch scrolling, resize and child-message security checks. Runner checks explicit theme precedence, parent height rejection for wrong origin/source and negative/nonfinite height, and link attributes; these assertions were not reached.

Static bridge review: parent checks origin, message type, marked frame source, finite positive height and visible width, clamps height to 10000; child checks origin, parent source and message type, accepts only light/dark theme. Runtime security and sizing remain pending. No implementation defect established. No notebook, asset, VERSION or workflow edits. Source validation: 14 active chapters, 18 inherited candidates, 0 new; rendered links not checked. Previous 67 author confirmations retained. Full pinned build, parsed metadata, native numbering, actual iframe communication, responsive sizing, theme propagation, tab state, keyboard and physical scrolling remain mandatory hosted gates.

Next: v1.1.12.06.05 repository continuity and final integration review; then v1.1.12.07 candidate and v1.1.12.07.01 hosted acceptance. No deployment or consolidation.


## 1.1.12.06.05 — Final integration review

# v1.1.12.06.05 — Final integration review

Reconstructed /tmp/regbase (1.1.10) versus /tmp/reg (.06.04): 268 identical, 10 modified, 60 added, zero missing, excluding caches and .git. Modified baseline paths: Chapter02/vectors.ipynb, _ext/etamu_reading_metadata.py, tools/test_reading_metadata.py, Design/{DEVELOPMENT_MAP,CHAPTER02_HANDOFF,FIGURE_GUIDE,DESIGN_PRINCIPLES,CHAPTER02_DEVELOPMENT_MAP,VERIFICATION}.md and Design/FigurePlans/02-interactives.md. All other baseline files including figures, animations, shared bridge, README, VERSION and pages.yml identical. Nine added interactive assets match cumulative .06.06 standalone archive overlaid with .06.06.01 hotfix byte-for-byte. This is reconstructed archive continuity, not exact Git tree/deletion-manifest verification.

Fresh source integration audit passed cells 12,27,34,66; corrected conceptual 4893 both, examples 5188, checkpoints 298, assignments 770, reference 312, outputs 38, examples 13, media blocks 2→6. Full source validation 14 chapters, 18 inherited candidates, zero new; rendered links not checked. Node suites: distance 25 offsets plus edge cases; addition 156972; components 35049; products 13367 + grid 2168. Python reading discovery 28 tests (23 pass, 5 skip), source validation 12 pass. No fresh browser tests: .06.04 all 32 blocked before navigation. Parsed fixtures remain unavailable locally. No baseline replacement.

Author acceptance ledger: .02 5, .03 6, .04.03 7, .05.08 7, .06.02.03 6, .06.03 7, .06.04 8, .06.05.03 6, final .06.06 15 = 67 confirmations. Individual final criteria recorded in CHAPTER02_STANDALONE_ACCEPTANCE_v1.1.11.06.06.md; historical records retained. Not equivalent to embedded acceptance. Permanent design principles and figure guide retained; deferred Chapter 1 audit retained.

Author skipped isolated branch. At .07 omit .github/workflows/chapter02-integration-validation.yml; if already uploaded delete that exact path manually (ZIP cannot delete). Retain tools/audit_chapter02_rendered.py. Main workflow unchanged; its normal build gates do not themselves execute every new embedded test or rendered audit. Collect standard artifacts and run remaining audits separately against matching build. No deployment or consolidation here. Ready for packaging .07, not final acceptance; use CHAPTER02_HOSTED_ACCEPTANCE_v1.1.12.07.01.md. Public VERSION 1.1.10.



## v1.1.12.07 — Deployment candidate

# v1.1.12.07 — Cumulative deployment candidate

Apply the root-relative ZIP over the last uploaded v1.1.10.07.03 candidate. Public VERSION remains 1.1.10. No official release or consolidation. The author skipped isolated validation; do not upload its workflow. If already present, manually delete `.github/workflows/chapter02-integration-validation.yml` only. Retain pages.yml, reading-validation.yml, rendered audit and embedded regression scripts.

Fresh tests: 14 chapters, 18 inherited source candidates, zero new; four scientific suites (207556 assertions plus distance cases); Python 35 passed, 5 skipped; four-cell integration audit passed, conceptual 4893 and examples 5188 unchanged under corrected classifier. All 67 historical standalone confirmations retained. Pinned build, parsed metadata and actual embedded browser checks remain pending; previous 32 embedded attempts blocked. No accepted baseline replacement. See CHAPTER02_HOSTED_ACCEPTANCE_v1.1.12.07.01.md. Review standard Actions run and exact commit; run retained audits against matching rendered build separately. No deployment initiated.

Archive comparison uses reconstructed consolidated tree overlaid with exact last-upload candidate archive, not a live Git checkout. Deletion manifests from earlier releases are not replayed; inspect actual Git diff before committing.
