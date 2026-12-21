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
