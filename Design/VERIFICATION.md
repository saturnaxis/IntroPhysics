# Verification

## v1.0.04 — Disable course narration

Removed 62 standalone narration cells across 11 notebooks; all 14 active notebooks inspected. Chapters 11–13 already had no narration. All retained cells and notebook metadata preserved as JSON objects. Removed 62 narration-only diagnostic entries; 18 distinct legacy entries remain. Shared player files are inert stubs and explicit configuration entries removed. Narration assets are not deleted. Source and rendered narration guards added. Hosted build and browser network checks remain pending; v1.0.03 hosted deployment not independently confirmed.

- Chapter01/units-and-measurement.ipynb: 6 narration cells removed
- Chapter02/vectors.ipynb: 4 narration cells removed
- Chapter03/motion-along-1D.ipynb: 6 narration cells removed
- Chapter04/motion-in-2D-3D.ipynb: 4 narration cells removed
- Chapter05/newtons-laws.ipynb: 7 narration cells removed
- Chapter06/application-of-newtons-laws.ipynb: 4 narration cells removed
- Chapter07/work-kinetic-energy.ipynb: 4 narration cells removed
- Chapter08/potential-energy-conservation.ipynb: 5 narration cells removed
- Chapter09/momentum-collisions.ipynb: 7 narration cells removed
- Chapter10/fixed-axis-rotation.ipynb: 8 narration cells removed
- Chapter11/angular-momentum.ipynb: 0 narration cells removed
- Chapter12/static-equilibrium-elasticity.ipynb: 0 narration cells removed
- Chapter13/gravitation.ipynb: 0 narration cells removed
- Chapter14/fluids.ipynb: 7 narration cells removed

## v1.0.03 — Build validation and source regression checks

Author confirmed successful v1.0.02 build and Pages deployment on 2026-12-21. No hosted log was supplied; this is author confirmation, not an independent browser or log audit.

The source baseline is the supplied archive overlaid with v1.0.02. All 14 active chapter notebooks are validated via the TOC; archived notebooks are excluded. Explicit label and relative HTML media checks are heuristic; the baseline records 83 occurrences across 80 distinct candidates, including omitted narration assets. New or increased source candidates block deployment pending review. Do not regenerate the baseline merely to silence a regression; review and remove resolved entries as chapters are revised. Rendered relative file-link candidates are advisory; external URLs, fragment anchors and root-relative URLs are not tested. Full MyST parsing is performed by the existing hosted build, not the source checker. Existing allow_errors behavior remains unchanged. Build logs and JSON diagnostics are retained by Actions; historical warning comparison awaits hosted logs. No notebook changes are included.

Local checks: run `python tools/check_book.py`, `python tools/release_version.py`, and `python -m unittest discover -s tools -p 'test_check_book.py'`. Hosted build and rendered link results remain pending for this release.

Local v1.0.04 checks: all 14 active notebooks validated; retained cells and metadata compared against original archive; five unit tests passed; version and YAML checks passed; zero new source findings.

## v1.0.05 — Chapter 1 copy corrections

Compared against supplied archive overlaid with v1.0.02–04. Only Chapter 1 markdown source edited; other notebooks, code cells, outputs and metadata preserved. All 14 active chapters validated, 21 existing source candidates and zero new candidates; five unit tests passed. Hosted build and rendered checks pending. See CHAPTER01_COPY_PASS.md for exact edits and deferred issues.

## v1.0.06 — Chapter 1 scale and numerical corrections

Only Chapter 1 cells 5, 8 and 9 changed (zero-based indices). All other cells and notebook metadata preserved. Nearest logarithmic power uses upward ties; 250, 450 and 12345 give exponents 2, 3 and 4. One year gives exponent 7. Hydrogen atom diameter is approximately 10^-10 m, yielding 10^31 atoms across the assumed galactic diameter. Bacterial mass ratio estimates nucleons, not protons; computing estimate assumes sustained aggregate 10^17 FLOP/s. Executed light-year Python cell: 63115.2 AU/yr before rounding, 6.3e+04 AU/yr at two significant figures. Existing scale checkpoint answer remains 450; light-year checkpoint remains dimensionally valid. All 14 active chapters validated, 21 existing candidates, zero new; five unit tests passed. Hosted build and rendered checks pending. Figures unchanged; SI and uncertainty deferred.

## v1.0.07 — SI standards and measurement uncertainty

Reconstructed v1.0.06 from supplied archive and incremental releases. Only Chapter 1 cells 13, 23, 25 and 26 changed (zero-based); all other cells and notebook metadata preserved. Corrected SI base quantities, joule, cesium-133 and krypton-86 definitions, kilogram history and Kibble balance, and added 2022 SI prefixes. Distinguished half-range spread from standard uncertainty of the mean, used magnitude for percent uncertainty, clarified worst-case propagation and aligned reported decimal places. Verified paper mean 11.07 in, half-range 0.15 in, floor uncertainty 0.4 m² and executed apple code (6% using stated rounded uncertainty). Existing checkpoints and figures unchanged. Adopted main-text checkpoint policy; infrastructure and conversion deferred to 09 and 10. Chapter revision rules copied from project canonical file with checkpoint phase and final checklist updated. All 14 active chapters validated; 21 existing source candidates, zero new; five tests passed; version validation passed. Hosted build and rendered verification not performed. No agentic handoff.

## v1.0.08 — Worked examples and verification

Reconstructed v1.0.07 from original archive and incremental ZIPs. Four exercise cells (14, 18, 21, 24) now use five/four/three-backtick nesting and visible problems. Executed all four embedded Python snippets and refreshed standalone code cells 15, 25, 30; retained executable cells as well as embedded copies for dropdown readers. Results: 19.3 Pg, 7860 kg/m³ (three significant figures), length exponents 2 and 1, 6% spread, 50 m/s. Problem wording preserved; apple values formatted in math mode. Explicit Chapter 1 references match existing figure and table labels; three table-label diagnostic keys (four occurrences) are false-positive candidates because the checker does not recognize :name:. No equation reference targets needed changing. Baseline retained to avoid changing global checker scope. All 14 active chapters validated, 21 existing candidates, zero new; five tests passed. Other cells and notebook metadata preserved. Embedded code fences are static in rendered HTML; standalone executable cells retained where already present. Hosted build and rendering not checked. No agentic handoff.

## v1.0.09 — Checkpoint infrastructure

Reconstructed v1.0.08 from source and incremental packages. Added scoped CSS and canonical MyST template; no notebook changes. Calculated contrast for text on both surfaces and focus on heading surfaces in both themes (all exceed 4.5:1). Native dropdown behavior, actual rendered selectors, mobile layout and hosted build require verification in v1.0.10; no local JupyterBook installation. Existing margin styles retained. No agentic handoff.

Source validation: 14 active chapters, 21 existing candidates, zero new; five regression tests and release metadata validation passed.

## v1.0.10 — Chapter 1 formative checkpoints

Reconstructed v1.0.09 from original archive and incremental ZIPs. All seven checkpoints retained in their original conceptual locations: light-year (cell 6, distance versus time); order of magnitude (8, logarithmic rounding); metric prefixes (13, readability versus precision); unit conversion (17, cancellation); dimensional analysis (20, incompatible terms); percent uncertainty (23, relative versus absolute); significant figures (26, trailing zeros). The order-of-magnitude question repeats a worked illustration but is retained as immediate retrieval practice; other prompts address distinct misconceptions. The significant-figures question reinforces the preceding explanation. Clarified nonzero magnitudes and positive uncertainty in cell 23 and hyphenated light-year in cell 6. No unrelated prose, figures, metadata or other cells changed. Four-backtick outer and three-backtick inner fences checked, question outside dropdown, no :open: option. Numerical checks confirmed rounding, prefix equivalence and conversion. Existing v1.0.09 responsive CSS, focus rules and theme overrides retained. Native keyboard behavior, rendered MyST nesting, mobile layout and actual theme contrast remain unverified because JupyterBook is unavailable locally. Source validation: 14 chapters, 21 existing candidates, zero new; five unit tests passed. No agentic handoff.

## v1.0.11 — Figure design standards and M51

Reconstructed v1.0.10 from the supplied source and incremental archives. Only Chapter 1 cell 4 (zero-based) changed; all other cells and notebook-level metadata compare equal. Figure 1.1 retains its existing image URL, responsive sizing, credit and `whirlpool-galaxy-fig` label; improved alt text and caption with direct image link. No scale bar added because observation metadata was not verified. Figures 1.2–1.4 unchanged. Figure guide based on existing media conventions and supplied figure development plan; external donor pages and actual image rendering not independently checked. All 14 active chapters validated, 21 existing candidates and zero new; five unit tests passed; version validation passed. Hosted build, image availability, visual layout and accessibility checks pending.

## v1.0.12 — Independent physical scale rulers

Reconstructed v1.0.11 from original archive and incremental overlays. Replaced only the figure block in Chapter 1 cell 9; all other cells and metadata preserved. Native label `mks-scales-fig` retained. CollegePhysics Figure 12.4 caption and alt text reviewed on the live page: horizontal logarithmic scale and representative benchmarks adopted, no donor artwork copied. Original OpenStax conceptual source acknowledged. Three independent axes use log10 positions, with three-decade tick intervals for length/time and six for mass. Approximate benchmarks checked for physical plausibility; values for organisms, galaxy and human lifetime are representative rather than universal. Full textual alternative included. SVG rasterized locally at native 720 × 850 and visually inspected; explicit light background preserves contrast in either theme. Small phone text may require zoom; actual hosted responsive layout and theme behavior not tested. Generator uses standard library only and produces identical SHA-256 on rerun. Source validation: 14 active chapters, 21 existing candidates, zero new; five tests passed; version validation passed. No hosted build or agentic handoff.

## v1.0.12.01 — Readable physical scale tabs

Reconstructed v1.0.12 from supplied original and incremental packages. Restored all 36 examples from the author-supplied OpenStax image (12 per quantity); no additional examples retained to avoid crowding. Replaced combined display with three desktop SVGs and three narrow-container vertical variants. Existing combined asset remains unused, avoiding a required deletion. Native Sphinx figure node wrapper (`etamu-tab-figure`) contains native tab-set and one caption, with existing label; actual numbering and keyboard behavior require hosted verification. Scoped CSS removes 60vh and automatic-width constraints for opt-in figures only; container query switches layout at 740px. SVG backgrounds and text colors explicit in both themes. The universe matter estimate uses 4πR³ρ/3 ≈ 9.6e53 kg, not a strict upper bound; Neptune orbital diameter ≈ 9e12 m; reciprocal aggregate 1e17 FLOP/s ≈ 1e-17 s/FLOP, not latency. Representative approximate estimates, not externally re-sourced in this pass. All six SVGs rasterized; time desktop and length mobile visually sampled. Leader labels drawn last with background halo. Local Jupyter Book/Sphinx unavailable; no hosted build, actual tab keyboard operation, browser theme or responsive layout verification. Version validator accepts four-component corrective versions; existing milestone workflow regex unchanged. All 14 active chapters validated, 21 existing source candidates, zero new; five regression tests passed. No agentic handoff.

## v1.0.12.02 — Mathematical typography and annotation refinement

Reconstructed baseline from original and incremental archives. Six SVGs regenerated using Matplotlib TextPath (MathText); generator now requires Matplotlib. All benchmark values, tick intervals and axis positions retained; throughput label expressed equivalently as 100 PFLOP/s. Desktop annotations alternate sides in ordered columns; tick labels have opaque backing to protect glyphs from stems. Mobile row layout retained. All six rasterized and visually inspected during refinement; final tick backing added afterward. Full geometric collision testing not implemented; residual stem interruptions possible. Notebook, CSS and tab wrapper unchanged. Repeated generation produced identical hashes. Source check: 14 chapters, 21 existing candidates, zero new; five unit tests passed. Hosted rendering and keyboard behavior not verified. No agentic handoff.

## v1.0.13 — Accuracy and precision maps

Reconstructed v1.0.12.02 from original archive and incremental overlays. Only Chapter 1 cell 23 changed; all other cells and notebook metadata compare equal. Replaced the two original restaurant examples with four matched maps, retaining the restaurant context and OpenStax link. Six deterministic estimates per panel, identical map scale and reference position; group bias 0 or 1.65 map units, RMS scatter independently controlled by factors 0.22 or 0.95. The caption distinguishes group bias from individual accuracy. Two SVGs rasterized and visually inspected; identical regeneration hashes. Uses existing wide figure wrapper and responsive image classes without CSS changes. The wrapper name is historical; no tab-set is needed for this simultaneous comparison. Source validation: 14 chapters, 21 existing candidates, zero new; five regression tests passed; version validation passed. Actual hosted figure numbering, responsive switching and theme behavior remain unverified; no local JupyterBook executable. No agentic handoff.

## v1.0.13.01 — Instructional simplicity

All 36 benchmarks use floor(log10(value)+0.5), including marker coordinates and accessible descriptions. Six SVGs regenerated, rasterized and inspected in a contact sheet; deterministic regeneration verified. The underlying estimates remain in the generator. Supercomputer example assumes aggregate throughput; solar system uses Neptune orbit; universe mass is approximate matter including dark matter. Caption links now parsed as inline markup in the figure wrapper. Targeted prose and caption edits in cells 9, 13 and 23; other cells and artwork unchanged. Source checker: 14 chapters, 21 existing candidates, zero new; five unit tests passed. No hosted build or browser check performed; caption link rendering remains to be verified.

## v1.0.14 — Significant figures

Reconstructed v1.0.13.01 from the original archive and incremental overlays. Inspected original sig_figs_example.png: 1267 m (four significant figures), 0.052 g (two), first nonzero digit and leading-zero rule. Both examples retained; added 10.053, 2.500 and 1300 with three scientific notation alternatives. Solid underlines identify significant digits; dashed underlines identify ambiguous zeros without relying on color alone. MathText vector paths provide raised exponents. Both SVG variants rasterized and visually inspected; deterministic regeneration hashes match. Only the Figure 1.4 block in cell 26 changed; all other cells compare equal. Reused existing wide figure wrapper and responsive classes; no CSS changes. Original PNG retained to avoid deletion. Source checker: 14 chapters, 21 existing candidates, zero new; five tests passed; version validation passed. JupyterBook executable unavailable; hosted numbering, caption link and responsive switching not verified. No agentic handoff.

## v1.0.15 — Reading a ruler

Used the reconstructed v1.0.14 source. Added one compact original ruler diagram after the existing significant-figures figure to preserve Figures 1.1–1.4 numbering. The existing paper-length uncertainty example and rounding calculations are already explicit; separate scatter and arithmetic rounding diagrams would duplicate existing content. The new illustration uses the existing 36.70 ± 0.05 cm example, 0.1 cm divisions, and a shaded half-division interval. This is rounding uncertainty only, not a complete instrument uncertainty budget. SVG rasterized at 960 px and visually inspected; generation SHA-256 identical on rerun. Only notebook cell 26 changed, metadata unchanged, checkpoints untouched. Source checker: 14 active chapters, 21 existing candidates, zero new; five unit tests passed; version validation passed. Hosted rendering, native figure numbering, mobile and theme checks pending. No CSS changes or agentic handoff.

## v1.0.16 — Static figure audit

Audited the reconstructed v1.0.15 notebook and styles. Figure 1.1: retained remote M51 image and alt text, shortened caption and standardized Figure Credit wording; remote image availability and credit completeness not independently verified. Figure 1.2: reviewed all six SVG variants, rounded orders of magnitude, mathematical glyphs, benchmark alternatives, caption and stable label. Figure 1.3: reviewed both matched-map variants, reference marker, bias/scatter distinctions and caption. Figure 1.4: reviewed both digit-annotation variants, significant-figure counts and scientific notation. Figure 1.5: reviewed ruler divisions and half-division interval; existing global 60vh/auto-width rule conflicts with intended sizing, so reused the existing wide figure wrapper, preserving label and caption. Original artwork unchanged; all four generators reproduced identical SVG hashes. Eleven active SVGs rasterized at 800 px and visually inspected in a contact sheet; explicit light backgrounds and dark labels support both themes at asset level. Source labels and reference targets reviewed; no actual rendered numbering, browser layout, tab interaction, theme switching, external links or remote photo verification performed. Sphinx/JupyterBook unavailable locally. Only cells 4 and 26 changed; metadata and other cells unchanged. Source checker: 14 chapters, 21 existing candidates, zero new; five regression tests passed. No agentic handoff.

## v1.0.17 — Watch video presentation

Reconstructed v1.0.16 from the supplied original archive and incremental overlays. Audited `_static/custom.css`, `_ext/responsive_video.py` and `_config.yml`: existing YouTube selectors impose `height:auto !important`, conflicting with the absolute-positioned responsive player. Added a Watch-only override and reused the existing `etamu-video` directive with an optional escaped iframe title. Legacy directives, PhET, configuration and all notebooks remain unchanged. Purple play identity distinguishes Watch from green checkpoints; calculated minimum text contrast 10.21:1, link contrast 7.08:1 and accent/focus contrast 5.78:1 across the specified light/dark surfaces. New CSS parsed successfully; extension syntax compiled. Canonical template and policy follow the existing CalculusGuide/SPOCK media conventions recorded in the roadmap; external donor stylesheets were not independently re-audited. Source checker: 14 chapters, 21 existing candidates, zero new; five unit tests passed; version validation passed. No local Sphinx/Docutils/JupyterBook or installed Playwright Chromium executable; actual MyST rendering, theme cascade, focus, responsive layout, video playback and caption availability remain pending. No agentic handoff.

## v1.0.18 — Chapter 1 Watch videos

Used v1.0.17 source. Migrated only the four existing video blocks in notebook cells 7, 11, 13 and 27; verified all other cell content and metadata unchanged. Preserved video IDs and three existing creator URLs; linked the previously unlinked Feynman attribution to the Caltech Feynman Lectures site. Added concise context-based descriptions and descriptive iframe titles (not asserted to be official upload titles). All four direct YouTube links match their embed IDs, all four use 16:9 and canonical Watch fences. Notebook schema validation passed. Existing scoped CSS and extension reviewed at source level; no infrastructure changes required. Source checker: 14 chapters, 21 existing candidates, zero new; five unit tests and version validation passed. Online search did not confirm exact video metadata; creator destinations, playback, captions and embedding availability remain unverified. No local Sphinx/Docutils/JupyterBook; actual browser rendering, responsive sizing, keyboard and theme behavior remain pending. No agentic handoff.

## v1.0.19 — PhET removal and simulation review

Reconstructed v1.0.18 from the original archive and incremental overlays. Removed only the hydrogen simulation admonition in Chapter 1 cell 10; surrounding prose, other cells and metadata preserved. Notebook schema validated. Inventory covers active chapters, inactive gravitation notebook and shared directive; two HTML string matches were encoded Plotly data, not PhET dependencies. Eleven active blocks remain across eight chapters. Reviewed the public oPhysics catalog and three candidate pages; none is a suitable direct Chapter 1 replacement. See CHAPTER01_SIMULATION_AUDIT.md for links, fit and proposed custom activities. No new embed or infrastructure changes. Source checker: 14 active chapters, 21 existing candidates, zero new; five unit tests passed; version validation passed. No browser rendering, external applet playback, iframe permission or accessibility testing performed. No agentic handoff.

## v1.0.20 — Responsive Explore infrastructure

Reviewed existing video/PhET extension, YouTube-specific sizing, wide-figure tab wrapper and configuration. Added scoped amber Explore styling and same-origin parent/child bridge with source-window validation, bounded heights, tab visibility checks and theme synchronization. Existing extensions and notebooks unchanged. CalculusGuide/SPOCK conventions taken from existing roadmap, not independently re-audited. No individual activity or browser fixture added. Actual MyST rendering, tab activation, focus, reset and responsive/theme behavior require hosted activity testing.
Source checker: 14 chapters, 21 existing candidates, zero new; five unit tests passed. JavaScript syntax, YAML and CSS parsing checked. No agentic handoff.

## v1.0.21 — Orders of magnitude interactive

Standalone Explore after the existing order-of-magnitude checkpoint, before the known ranges subsection. This avoids adding a fourth tab to Figure 1.2 or nesting navigation. Figure 1.2 and all its assets and caption are unchanged. The first factor ranges from 1 to 9.99; the exponent ranges from -12 to 12. The exact halfway button uses sqrt(10), not a rounded slider value. The marker is positioned by log10 of the factor. Halfway rounds upward, consistent with the notebook.

Validation: 125 Node rounding assertions across 25 exponents (including values immediately below and above the exact boundary), JS syntax, 14 active notebooks with 21 existing source candidates and zero new candidates, five regression tests, and release version validation passed. Chromium isolated DOM tests at 320 and 800 px in light and dark system themes passed for reset, exact halfway, keyboard slider, exponent selection and horizontal overflow; screenshots captured. Local file and HTTP navigation were blocked by browser policy, so tests used injected HTML and activity JS, not a served page. Mobile dark screenshot visually inspected. Actual iframe bridge, direct URL, hosted book rendering and native numbering remain pending. JupyterBook unavailable locally. No agentic handoff.

## v1.0.22 — Scientific model selection interactive

Standalone Explore appended to Building Models (cell 10 only). Uses analytical quadratic-drag fall from rest with representative terminal speeds 20 m/s (tennis ball) and 1.5 m/s (flat paper), constant gravity 9.81 m/s² and still air. Paper orientation is fixed; values are illustrative, not measured. Both models share elapsed time, capped at the drag-model landing time; positions stop at ground. Similar landing times use an illustrative 5% relative difference criterion, not a universal model-validity threshold. No equations added to student prose. Native controls and theme bridge reused.

Node: 2060 physics assertions across both objects and ten heights, including landing distances, later drag-model impact and relative positions. JS syntax, notebook schema, 14 active chapters (21 existing candidates, zero new), five regression tests passed. No browser execution in this release; responsive layout, focus, theme synchronization, direct link and hosted rendering remain pending. No agentic handoff.

## v1.0.23 — SI prefixes interactive

Standalone Explore follows the prefix table and no-stacking discussion, before the existing checkpoint. Compares two unit sizes, not conversion of arbitrary quantities. Includes all 24 SI prefixes and an unprefixed unit, illustrative physical scales, native selects, reset and the existing theme/resize bridge. Gram is used for mass prefixes, not kilogram. Source checks: Node syntax, 625 ordered exponent-pair assertions, all 24 symbols/exponents matched to the chapter table, notebook schema and single changed cell, 14 active chapters, five regression tests, zero new source candidates, release version validation. Browser execution and hosted iframe/theme/keyboard verification were not performed; physical examples are approximate illustrations.


## v1.0.23.01 — Static-first integration

Moved the existing Explore block unchanged from cell 8 into the fourth tab in cell 9. All six SVG references, alt text, caption, label and static tab order preserved. Model selection and prefix comparison remain standalone because no closely related figure exists (the prefix table remains a reference). Future pairings recorded in roadmap. No JS, CSS or artwork changes. Source checks only; rendered native numbering, iframe resizing, theme and keyboard behavior remain pending.

## v1.0.24 — Unit conversion interactive

Standalone Explore in cell 17 before the existing checkpoint; no closely related figure exists. Five fixed physical examples use exact conversion factors. Inversion retains a factor equal to one but leaves source-unit squared per target unit, explicitly not the requested conversion. Strikethrough and text identify cancellation; values are shown before significant-figure rounding. Native select, checkbox, reset and existing bridge reused. Node syntax and 20 numerical/orientation assertions passed; notebook schema, 14 active chapters (21 existing candidates, zero new), five regression tests and version validation passed. Browser execution not performed; responsive layout, keyboard behavior, theme synchronization and hosted iframe integration pending. No agentic handoff.

## v1.0.25 — Dimensional analysis interactive

Standalone Explore before the existing dimensional-analysis checkpoint; no closely related static figure. Three physical contexts, nine expressions; 27 Node assertions verify dimension vectors, consistency and expected correctness. Numerical factors are dimensionless. One notebook cell changed; existing content retained. Browser execution and hosted integration not tested. No agentic handoff.

## v1.0.26 — Accuracy and precision

Figure 1.3 retains its original label, caption, attribution, image directives and alt text; the static images occupy the first native tab. The second tab embeds a local Explore with a direct link. Six centered offsets match the static figure generator; changing bias translates the entire sample and changing scatter scales its centered offsets. Average distance from the reference is reported separately from average location offset. The fixed map uses illustrative blocks, not measured GPS data. Node syntax and 36 assertions across nine bias/scatter combinations passed (centroid, bounds and separation scaling). Notebook schema, 14 active chapters, five regression tests and release version checks passed; zero new source candidates. Browser rendering, keyboard behavior, native numbering and iframe/theme integration were not tested.

## v1.0.27 — Ruler reading

Figure 1.5 retains the original label, caption and SVG. The second native tab contains a local Explore and direct link. Integer hundredths of a centimetre implement nearest-mark rounding with ties upward; half-division intervals are rounding estimates only. Three ruler resolutions and 181 model lengths tested (1,630 assertions including the original example). Browser execution and hosted numbering, resizing, theme and keyboard verification pending. No agentic handoff.

## v1.0.28 — Significant figures

Figure 1.4 retains both responsive SVGs, alt text, label, caption and attribution in a static-first tab-set. Eight selectable written measurements reproduce the existing examples; solid/dashed/no underlines and textual digit classifications distinguish significant, ambiguous and placeholder digits. String-based classification preserves trailing zeros; 22 Node assertions cover counts, digit classification and equivalent values of 1300. Node syntax, notebook schema, single-cell change, book source checks and release checks performed. Browser execution, hosted numbering, resizing, theme and keyboard verification remain pending. No agentic handoff.

## v1.0.28.01 — Rendering and navigation patch

Author screenshots show a broken Figure 1.3 image, a download-style activity link and duplicate Explore icons. Source audit found eleven relative SVG directives in nested figure wrappers, eight MyST local-file links and custom title glyphs that did not suppress the theme's second pseudo-element. Changed all eleven directives to source-root paths and all eight links to literal new-tab anchors matching their iframe URLs. Suppressed the secondary theme glyph for Watch/Explore; retained the checkpoint theme glyph. All eleven SVG files parse as XML and all eight activity HTML files exist. Figure 1.1 remains an external ESA/Webb image; its availability was not tested. No artwork or activity code changed. The rendered media gate checks all eleven SVG references and eight published activity links and rejects download attributes or missing targets. Six regression tests pass, including a synthetic rendered-media fixture and negative cases; fourteen notebooks validate, with 21 baseline source candidates and zero new. Sphinx/JupyterBook is not installed locally, so the exact deployed failure mechanism, actual generated HTML, browser navigation and icon appearance remain unverified. Hosted build must pass the new gate before deployment. No agentic handoff.

## v1.0.28.02 — Interactive organization

Audited all eight activity HTML files and shared their layout overrides: zero-minimum grid tracks, compact buttons, bounded selects, consistent padding, and single-column layout at 600 px or below. Added subtle Explore iframe framing; retained existing theme palettes and mathematical notation except for removing the initial quantity's denominator of one and redundant cancellation sentence. No notebook or artwork changes. Isolated Chromium tests with inline local assets passed 48 combinations (eight activities, 320/600/800 px, light/dark): no document horizontal overflow or page errors, compact Reset width, mouse and keyboard activation of Reset. This does not establish hosted iframe resizing, tab behavior, actual asset delivery, full keyboard traversal or contrast compliance. CalculusGuide conventions were used from the established roadmap, not a fresh external audit.

## v1.0.28.03 — SVG publication hotfix

All eleven source SVGs exist. The previous gate conflated missing references and missing files; the hosted log alone cannot establish which occurred. Nested MyST image parsing and Sphinx collection were replaced for these SVGs with a dedicated image directive, explicit HTML URL generation and build-finished copying from a fixed manifest. Native figure wrappers, captions and alt text remain unchanged. The deployment gate checks source existence, rendered references and byte-identical published assets. Actual Sphinx build unavailable locally; synthetic tests do not establish hosted rendering. No agentic handoff.

## v1.0.28.04

Shared CSS and bridge changes only; no instructional or SVG edits. Chromium inline standalone and srcdoc parent fixtures passed 128 layout combinations (8 activities, 4 widths: 320/600/800/1920, 2 themes, 2 contexts), checking document horizontal overflow and main width. HTTP navigation was blocked by browser policy; srcdoc does not verify same-origin messaging or real iframe height, tab activation, focus traversal or hosted theme synchronization. Hosted JupyterBook acceptance remains required.

## v1.0.29

See CHAPTER01_LAYOUT_AUDIT.md for measured fixture results, source review and outstanding hosted checks. Six regression tests passed; 14 chapters, zero new source candidates.

## v1.0.30

See CHAPTER01_SCIENCE_AUDIT.md. Node science assertions: 6653 passed; six Python regression tests passed; 14 active chapters, zero new source candidates. External DNS unavailable; hosted rendering and link acceptance pending.

## v1.0.31

See CHAPTER01_ACCEPTANCE.md. Six Python tests, 6653 numerical assertions and 128 isolated browser combinations passed; 14 chapters, zero new source candidates. Hosted snapshot appears older; direct DNS failed. Rendered acceptance and milestone remain pending.

## v1.0.31.01 — Worked-example methodology

Four Chapter 1 examples revised; all four Python snippets executed and outputs checked (19.3 Pg, 7860 kg/m^3, dimension exponents 2 and 1, 6%). Notebook schema, 14 active chapters, zero new source candidates, six Python tests, 6653 existing JS assertions and VERSION passed. No hosted rendering or browser tests in this pass. Existing acceptance remains pending and includes revised examples. Later chapters deferred to their revision passes.

## v1.0.31.02 — Worked-example narrative and purposeful practice audit

Based on the v1.0.31.01 changed-files archive. The four exercises have been audited against the instructor's five-stage solution method, with special attention to explaining why expressions apply, carrying the Model into the Math, deriving general expressions before substituting problem givens, and interpreting results. A complete sentence alone does not establish adequate reasoning; explanations should identify meaningful physical relationships without increasing length for its own sake.

| Worked example | Audit findings and changes | Verified result |
| --- | --- | --- |
| Metric Prefixes | Explain why grams are the intermediate unit, how the prefix factor determines the numerical value, and why a larger unit requires fewer units. Retain the prefix-table and scale-figure references. | 19.3 Pg |
| Converting iron's density | Explain the effect of mass and all three length conversions on the density ratio; justify the orientation of conversion factors and interpret the numerical increase without implying a physical density change. | 7860 kg/m³ (three significant figures) |
| Checking Formulas | Connect length squared to surface area and length to circumference; justify omitting dimensionless numerical factors in a dimensional comparison. Preserve the limitation that dimensional analysis cannot establish the coefficient. | Length exponents 2 and 1 |
| Uncertainty in a bag of apples | Distinguish the measured average from the advertised weight, explain the dimensionless relative uncertainty and precision of the result, and independently calculate the average and half-range from all four measurements in Python. | 5.1 ± 0.3 lb; approximately 6% |

Section 1.6 (Solving Problems in Physics) is now the explicit student-facing homework-format guide. It explains purposeful homework practice (athletic-drill analogy), focused symbolic-first exam preparation, Markdown blockquotes and bold labels, conceptual-question exceptions, and a two- or three-sentence numerical verification summary followed by a run Python cell with visible output. Its existing 180 km/h illustration now has a visible problem blockquote, an example-specific Model, and the general expression before numerical evaluation. The group-notebook guidance requires meaningful Math explanations rather than only complete introductory sentences. No new exercise or instructional media was added.

Validation in the available checkout: JSON and notebook structural checks passed; all 33 cells, cell metadata and top-level notebook metadata were retained (26 cells byte-equivalent at the parsed-cell level, seven targeted cells revised). All four exercise headings and problem/blockquote contents are identical to v1.0.31.01; five-section order, 5/4/3 fence nesting, equation delimiters and source references checked. All four fenced verification snippets and all four native Python cells executed successfully. Numerical assertions confirmed the table results, the existing speed-of-light calculation and the 50 m/s speed-conversion result; native outputs and duplicate example code were checked for consistency where revised. All figure/iframe/caption, Watch, Checkpoint, tab and reference inventories are unchanged. Release version checked.

Only the v1.0.31.01 patch, not the fully reconstructed repository, was used for this targeted pass. The full 14-chapter, Node interactive, formal nbformat and Sphinx/JupyterBook build checks were not rerun here; nbformat and JupyterBook are not installed in the available environment. The revised chapter was not built or deployed. The existing deployment gates are unchanged; current rendered acceptance remains pending before v1.1.00. No agentic handoff.


### Section-heading presentation diagnosis

Actual hosted browser inspection of the existing Chapter 1 page at the Section 1.6 fragment reproduced the gold heading background (computed RGB 243, 207, 149); the adjacent Section 1.5 heading was transparent. The matching rule is the PyData Sphinx theme selector `.bd-main .bd-content .bd-article-container .bd-article :target > :is(h1, .h1, h2, .h2, h3, .h3, h4, .h4, h5, .h5)` with `background-color: var(--pst-color-target)`. A scoped selector in custom.css adds the section element to increase specificity and removes the fill only for native section headings reached through a fragment (both themes). This avoids the same unwanted background on other headings; non-target headings, TOC/link behavior, focus outlines, exercise titles and other admonition backgrounds are not restyled. The latest custom.css from v1.0.28.04 is used; no later patch through v1.0.31.01 changed that file. Source selector checked against the actual hosted DOM and matching theme rule; local Chromium fixture could not launch because its executable is unavailable. The new rule still needs confirmation after deployment in light and dark modes.


## v1.0.31.03 — Integrated narrative and executable verification

Reviewed the four Chapter 1 worked examples against the updated author requirements. Displayed equations now complete or continue grammatical sentences with appropriate commas/periods, rather than being introduced by boilerplate that merely announces the next calculation. Removed redundant definitions and repeated explanation while retaining physical reasoning: prefix exponent selection, cubed volume conversion and unit cancellation, dimensional consistency versus correctness, and dimensionless relative uncertainty. Section 1.6 explicitly explains the narrative expectations, illustrates them in the speed-conversion example, and distinguishes the published code and precomputed output from an executable Jupyter/Colab notebook.

The Verification narrative remains in each collapsed worked solution, and a single visible native Python notebook cell follows each exercise. Existing Metric Prefixes and Uncertainty code cells and outputs were reused unchanged; the existing density and dimensional-analysis snippets were moved to two new native cells, executed, and their stdout saved. All four duplicate fenced snippets were removed. The exercise Markdown now uses 4/3 backtick nesting. No physics or verification algorithms changed. Students are encouraged to predict the effect of changing an input, run the cell, compare with their general expression, and restore the original inputs. No new computations or plots were invented. The standard applies to later chapters during their individual revision passes.

Targeted validation against v1.0.31.02: notebook JSON and metadata consistency passed; 35 cells including the original 33 and two new code cells, 28 original cells unchanged; four original problem blockquotes, native exercise headings, section order, all figure/media/caption and reference inventories preserved; each of the four exercises has exactly one immediately following native code cell with visible code and stdout. All six native Python cells were executed and their output matched the stored output. Numerical results verified: 19.3 Pg, 7860 kg/m³ (three significant figures), length exponents 2 and 1, mean 5.1 lb, half-range 0.3 lb, percent uncertainty 6%, and the example speed 50 m/s. All ten displayed equation blocks in the four Math sections and Section 1.6 illustration have sentence punctuation; delimiters and 4/3 directive fences checked. Previously revised CSS is unchanged. No agentic handoff.

Validation scope: targeted structural, numerical and content-preservation checks against the changed-files baseline, not a complete 14-chapter reconstruction. The available environment lacks nbformat and Sphinx/JupyterBook, so formal notebook-schema validation, full repository regression checks, generated HTML and hosted browser verification were not performed. Confirm visible code/output and MyST rendering after deployment. Strict deployment gates and pending v1.1.00 acceptance remain unchanged.
