# Chapter 4 integrated interactive audit — v1.3.10.12

Public VERSION 1.3.00. Documentation-only audit of v1.3.10.11. All accepted implementations and registry bytes unchanged. Author acceptance of I01–I05 retained; hosted technical acceptance not yet granted.

## Source evidence

I01 cell 8 Figure 4.3 Diagram/Animation/Interactive; I02 cell 23 Figure 4.7 Static figure/Animation/Interactive; I03 cell 30 Figure 4.9 Initial speed/Launch angle/Air resistance/Interactive; I04 cell 34 Figure 4.10 Diagram/Animation/Interactive; I05 cell 45 standalone Explore immediately after M04 Watch. Each has a titled local iframe and direct link. No PhET text remains in Chapter 4. All ten accepted HTML/JS files independently match their original accepted candidate archives. All five HTML documents have unique IDs, labeled range inputs, described SVGs, native buttons and the activity root and bridge script. Parent and child bridge source checks confirm same-origin messaging and source validation. Actual accessibility, theme propagation and iframe height behavior are not certified by static inspection.

| File | SHA-256 |
|---|---|
| `_static/interactives/displacement-tangent.html` | `a2d7fe5a68105b74e50c824759b85f8949900cd7cd7aed71a6f81fda8bfac40f` |
| `_static/interactives/displacement-tangent.js` | `3fa934aa416a7fabf45eecb6a7ff666966803aeb9fe63cc6628ae6dc369675e7` |
| `_static/interactives/projectile-components.html` | `ec224b22b395dbe3c8465c5fed971edd4e48736988003fb19d335472bf3f0625` |
| `_static/interactives/projectile-components.js` | `a286639ff030f863fffff68d0b9caddaea66f72b5c5f94e6c16b7e76f20ca53a` |
| `_static/interactives/projectile-range.html` | `11513b4ab382918bfe946c0bfe10f12c44cf4aed1ae525790b85b386bfeff910` |
| `_static/interactives/projectile-range.js` | `17a5517d760198276138eac27b861fd22d98754c68207cb9b68cd4f8f6ac2adc` |
| `_static/interactives/uniform-circular.html` | `4217c7d23524abc416f867434a0cf30c9d7213f44e81f4776d1fd6d599fac880` |
| `_static/interactives/uniform-circular.js` | `5d4ea46de4851de095d5288e2d9af523593e96877db422df3244ba34105dc771` |
| `_static/interactives/relative-frames.html` | `d670791a81f76471e2b93f6befbb6efc477037e9eb349715dca4b27a116104d1` |
| `_static/interactives/relative-frames.js` | `ed0c305ea51d9f0e7b0a3d4095fa92d9e180a715599f5a1d90bcd1ea678d6176` |

## Regression evidence

`python tools/check_book.py`: 14 chapters, 18 inherited candidates, zero new; rendered links not checked. `python tools/check_accepted_figures.py --require-final`: pass, 178 files, 16 directives, zero unresolved. All 17 `tools/test*.js` suites passed, including I01 401, I02 9009, I03 637, I04 115413, I05 8241 cases. `python -m pytest -q tools/test_accepted*py tools/test_milestone*py tools/test_check_book.py tools/test_chapter04*py`: 30 passed, 27 subtests passed. Base plus prior cumulative ZIP exactly matches working source for all 556 tracked files.

## Reconciliation and open findings

The original planning descriptions are historical where later explicit author acceptance supersedes them: I01 three results plus slider interval; I02 fixed scales across parameter changes and three velocity results; I03 two groups of three results in accepted sidebar; I04 fixed reference radius at -30 degrees, dashed instantaneous radial guide, consolidated legend/footer; I05 nonnegative 0–4 m/s, asymmetric side-by-side equal-scale panels, compact left-aligned tuples. Responsive breakpoints are activity-specific, not a universal 480px rule. I06 deferred. No retroactive changes to accepted activities.

The playback JS for I02, I04 and I05 contains no explicit visibilitychange/document.hidden or prefers-reduced-motion handling. The original plan calls for pause on hidden tab and reduced-motion preference. Manual opt-in playback is retained; do not claim those additional contracts pass. Request author decision on targeted corrections or explicit disposition before final acceptance. Do not modify protected files without authorization. Verify actual 44px touch targets, focus visibility, contrast and accessible result semantics in hosted review. Local JupyterBook import fails (missing dependency); attempted I05 Chromium loopback navigation fails ERR_BLOCKED_BY_ADMINISTRATOR. No rendered responsive cases certified in this audit.

## Hosted verification checklist (v1.3.11)

- [ ] Validate exact candidate commit and strict build/deployment gate; no deployment without separate authorization. Verify published local HTML/JS dependencies and all five direct links.
- [ ] Confirm native numbering, captions, cross-references, static-first tabs and I05 placement after M04; no duplicate PhET; verify reading metadata using parsed build.
- [ ] At browser widths 1024/1280/1440/1920 with book sidebar open/closed, 320/375/390/768 mobile/tablet, 100/120% zoom and both themes, record actual iframe widths; verify tab activation, height, no nested scrollbars, theme propagation, no clipping, readable labels and controls.
- [ ] Run all five existing activity browser suites (20 standalone viewport/theme cases each); test embedded versions separately. Check keyboard traversal, visible focus, native slider labels, toggle states, reset, touch targets and contrast; verify reduced-motion and hidden-tab behavior and resolve source findings above.
- [ ] I01 extremes h=.0001 and 1, comparison toggle; I02 launch/apex/landing, component visibility and fixed bounds; I03 0/45/90 degrees, drag toggle, label separation; I04 extreme radius/speed, reference radius, tangent/inward arrows; I05 u=0/4, aligned ground lines, equal scales, simultaneous landing, nonwrapping tuples and sidebar stacking.
- [ ] Verify accepted MP4/GIF playback and posters, exact accepted asset fingerprints, no layout shifts during playback; record hosted evidence and author acceptance before milestone.


### v1.3.10.12.01 — Hosted presentation refinement
Chapter 4 hosted presentation: neutral white / #161d25 scientific canvas independent of Explore tint; matching I01 inset; hide duplicate instructions only when embedded; adaptive 24% / 22% sidebar with existing minimum widths and mobile breakpoints. Scoped height bridge observes hidden-state changes, fonts, load and resize; retains same-origin validation. Scientific JS, notebook, earlier chapters and shared bridge unchanged. Renewed author acceptance required. Actual Chromium set_content previews at 705px in both themes; file navigation blocked by administrator, so true iframe synchronization and hosted responsive checks remain pending. Strict source 14 chapters, 18 inherited, zero new; registry passed; 30 Python tests, 27 subtests, 17 JS suites passed.


### v1.3.10.12.02 — I02 visibility
Author approved all six v1.3.10.12.01 visual criteria; hosted technical verification remains pending. I02 only: vector strokes 3.2, arrowheads 10, trajectory stroke 2.5 and opacity .8, equal-time marker radius 3.4, axis text 19 with semibold weight. Fixed geometry, scientific JavaScript, controls, canvas and other activities unchanged. Candidate requires renewed visual acceptance. Playback accessibility findings remain open.


### v1.3.10.12.03 — I03 typography
Author approved all five I02 corrective criteria. I03 SVG text 13 to 16 (+23.1%), trajectory strokes 3 to 3.6, bottom clearance increased 10 SVG units and centered x label lowered 8 units to preserve separation. Scientific JS, coordinate mapping, controls and other activities unchanged. Renewed I03 visual acceptance and hosted technical verification pending. Public VERSION 1.3.00.

Strict source 14 chapters, 18 inherited, zero new; registry passed; 30 Python tests and 27 subtests; 17 JS suites; 22 standalone viewport/theme cases with drag toggle, reset, height and label clearance checks passed. Four Chromium screenshots at 705px. Same-origin iframe navigation blocked by administrator even with intercepted requests; actual parent height synchronization remains unverified. Existing bridge unchanged.


### v1.3.10.12.04 — I04 graphical prominence
Author approved all five I03 visual criteria; hosted iframe height verification pending. I04 orbit stroke 1.6 to 2.4, radial guide 1.4 to 2, vector stroke 3.2 to 4, maximum arrowhead 10 to 12, particle radius 3.5 to 5. Fixed position/velocity/acceleration scales 36/22.4/7 and viewBox unchanged; reference orientation, scientific state, controls and typography preserved. Renewed visual acceptance required. VERSION 1.3.00; no deployment or consolidation.


### v1.3.10.12.05 — I01/I05 final presentation refinements
Author explicitly approved all six I04 corrective visual criteria; hosted technical verification pending. I01 axis stroke 1.5 to 2.1; I05 heading clamp .7rem/2vw/1.25rem with narrow-screen cap, trajectory stroke 1.8 to 2.2 and opacity .65 to .85. No separators added. All scientific JS, scales, controls, notebook and other activities unchanged. Four actual Chromium screenshots at 705px; I05 headings checked at eight widths (320–1920px) in both themes, no heading overflow. Strict source 14 chapters, 18 inherited, zero new; registry passed; 30 Python tests and 27 subtests; all 17 JS suites passed. Renewed I01/I05 visual acceptance pending. Hosted iframe synchronization, full accessibility and playback findings remain open. VERSION 1.3.00; no deployment or consolidation.


### v1.3.10.12.06 — Playback accessibility and corrective closure
Author explicitly approved all six I01/I05 criteria; all five Chapter 4 interactive presentations now author accepted, subject to hosted technical verification. I02/I04/I05 remain manual opt-in even when reduced motion is already preferred; a change to reduced motion pauses active playback. Hidden documents and pagehide pause without automatic restart; hidden documents cannot start playback. No changes to scientific functions, geometry, HTML, controls, reset or shared bridge. CSS-hidden iframe tabs do not necessarily change document visibility; hosted tab-switch behavior remains an open check. VERSION 1.3.00. No deployment or consolidation.

Exact authorized fingerprints:
- `_static/interactives/projectile-components.js`: `a286639ff030f863fffff68d0b9caddaea66f72b5c5f94e6c16b7e76f20ca53a` → `8ec280b4737ed2971b03d1374a7f687ce4e152a5ea843d8a1834b018e7a3be15`
- `_static/interactives/uniform-circular.js`: `b14d446c379def472a500c38b8589658184966e8d0a33cbd11cb7ebc8768e389` → `86c455bf4cfb73d709a47297e634ec6d8291f2682dc23126dfe77f4547d7c382`
- `_static/interactives/relative-frames.js`: `ed0c305ea51d9f0e7b0a3d4095fa92d9e180a715599f5a1d90bcd1ea678d6176` → `08ae676305763791a642c42161e6bbb00e353c0791caedf1a361ed6e129d01e2`

Hosted verification checklist (v1.3.11): verify exact candidate source and strict build; all five activities in both themes, navigation expanded/collapsed, desktop 1024/1280/1440/1920, mobile 320/375/390/768, 100/120% zoom; keyboard focus, touch targets, contrast, no clipping or internal scrollbars; I03 drag toggle and resize parent height; tab activation/theme synchronization; I02/I04/I05 manual play, reduced-motion preference change, document hide and return without restart, pagehide, reset and slider pause; explicitly test CSS-hidden tab switching separately. Confirm accepted figures/media and earlier chapters unchanged. Record failures before milestone.


### v1.3.12 - Final Chapter 4 acceptance
Author confirms all 15 hosted criteria; workflow 52829865205 and exact Chapter 4 tree verified. Diagnostic artifact inspected; zero new source findings. See Design/CHAPTER04_ACCEPTANCE.md for acceptance reconciliation, earlier-chapter warnings and full-repository differences requiring milestone reconciliation. Historical pending visual/hosted checklist entries are superseded by author confirmation; independent browser matrix not repeated. No instructional or registry changes. VERSION 1.3.00; no deployment or consolidation.


## v1.4.00 — Chapter 4: Motion in Two and Three Dimensions milestone

Consolidates v1.3.12 acceptance on exact hosted commit `7d132328eb73e81b1e65f0adec02d5b6c59d44c2` (544 blobs; verified Git tree `482476e8eafb8b0db55215160e5fb3a04b68a702`). Four sections, 13 worked examples, nine checkpoints, six Watch videos, seven in-class and six homework exercises, accepted figures and computational plots, three Manim and two GIF animations, five primary interactives. All 15 hosted criteria author-confirmed; workflow 52829865205 successful. Optional wind interactive deferred. All instructional bytes, registry and workflows preserved from hosted source. Historical archive discrepancies resolved by retaining hosted files, including both Chapter 2 animation assets and hosted FAQ/root files; 19 absent legacy scripts not restored. Removed one tracked Python cache and ignored future caches. README retained. Historical pending entries superseded by final acceptance. Four earlier-chapter warnings and one inherited rendered link candidate remain maintenance backlog. No deployment or official release performed; milestone commit requires normal strict hosted validation before tagging. Next: Chapter 5 read-only inventory.
