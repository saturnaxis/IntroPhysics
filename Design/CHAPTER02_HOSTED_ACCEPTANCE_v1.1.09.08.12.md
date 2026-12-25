# Hosted acceptance — v1.1.09.08.12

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


Read-only review after author-controlled deployment; do not consolidate until explicit acceptance.

- [ ] Exact candidate commit/version and successful strict source, build, rendered, reading-metadata and Pages gates.
- [ ] Figure 2.4: six relationships, scalar/zero transitions, poster and video playback, equation clearance with controls.
- [ ] Figure 2.10: three Cartesian static stages and smooth GIF; Figure 2.11: full-width quadrant angles, visible endpoint markers, nearby coordinates and no overlap; Figure 2.12: polar stages and GIF, nearby transverse label.
- [ ] Figure 2.13: enlarged labels, negative y reference, origin framing and z title clearance; Figure 2.14: accepted Manim poster and video, dotted xy projection, final orbit/zoom, no z-axis clipping, equations clear of controls.
- [ ] Both native 3D targets resolve; all downstream figure numbering and cross-references correct. Separate-figure fallback is intentional.
- [ ] White Matplotlib/GIF backgrounds and dark Manim posters; captions link directly to relevant OpenStax sections.
- [ ] Desktop/mobile, light/dark, keyboard tab navigation, video controls and responsive sizing.
- [ ] All 13 Chapter 2 examples and prior computational outputs visible; no duplicate metadata; 14 parsed comparisons and 180 book examples; no new source/rendered regressions.
- [ ] Chapter 1 and Preamble unchanged; explicit author acceptance recorded.

## Native alias investigation
`_ext/etamu_tab_figure.py` creates one native figure, appends one normalized name and calls note_explicit_target. Adding a second name alone does not prove Sphinx standard-domain numref registration or HTML fragment generation. Sphinx/docutils build stack unavailable locally. Future isolated fixture must use pinned build dependencies, two legacy labels on one numbered figure, both numref references and fragment targets, a following numbered figure, and strict warning/reference checks. Confirm expected downstream numbering policy before merging. Do not alter directive or publication gates in this candidate.

## Local evidence
51/56 Python tests passed (5 dependency skips), 3 JS suites, 6653 science assertions, 14 chapters, 18 inherited source candidates, zero new. Both author MP4/posters and scene sources byte-identical; vector export helper exact; Cartesian export omitted helper, its original 3D implementation is preserved as prefix of extended shared helper. Both Colab embedded sources synchronized. No fresh Manim rendering or full Sphinx build performed.

- [ ] Figure 2.7 collapsed Show code matches construction and does not duplicate output.
- [ ] All three Plotly graphs: 16 px ticks, 18 px axis titles, no clipping on desktop/mobile, rotate/zoom/reset and unchanged numerical results.

Refreshed cumulative candidate relative to v1.1.08; includes .09 static corrections and .10 Plotly typography. Final quadrant and basis PNGs inspected: endpoint labels clear, basis origin shifted inward, z title near right edge. Figure 2.7 dropdown exactly matches executable source; glue PNG unchanged (text representation normalized). All three Plotly stored traces, config, stdout and layout except tick/title fonts equal v1.1.08; 20 other existing code cells unchanged, one new video glue cell. All 26 extracted directive target/name tokens preserved in order (including glue and table names). Both author MP4/posters and STR donor byte-identical. Python 51 passed/5 skipped, three JS suites/6653 science assertions, 14 chapters/18 inherited candidates/0 new. Full hosted build, playback clearance and native alias compatibility pending. Next v1.1.09.09 read-only hosted acceptance; no deployment or consolidation.


## Convoy corrective acceptance

- [ ] All three axes visible with distinct ticks and titles at initial view and during normal rotation.
- [ ] Centered v-hat accent near exact resultant tip, no collision; check rotation and zoom.
- [ ] Drone and forces labels clear; no malformed symbols.
- [ ] Exact candidate deployment and final continuity acceptance confirmed.
