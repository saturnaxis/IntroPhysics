# Hosted acceptance — v1.1.09.08.08

Read-only review after author-controlled deployment; do not consolidate until explicit acceptance.

- [ ] Exact candidate commit/version and successful strict source, build, rendered, reading-metadata and Pages gates.
- [ ] Figure 2.4: six relationships, scalar/zero transitions, poster and video playback, equation clearance with controls.
- [ ] Figure 2.10: three Cartesian static stages and smooth GIF; Figure 2.11: quadrant angles; Figure 2.12: polar stages and GIF, nearby transverse label.
- [ ] Figure 2.13: readable right-handed unit basis; Figure 2.14: static components and video, dotted xy projection, final orbit/zoom, no z-axis clipping, equations clear of controls.
- [ ] Both native 3D targets resolve; all downstream figure numbering and cross-references correct. Separate-figure fallback is intentional.
- [ ] White Matplotlib/GIF backgrounds and dark Manim posters; captions link directly to relevant OpenStax sections.
- [ ] Desktop/mobile, light/dark, keyboard tab navigation, video controls and responsive sizing.
- [ ] All 13 Chapter 2 examples and prior computational outputs visible; no duplicate metadata; 14 parsed comparisons and 180 book examples; no new source/rendered regressions.
- [ ] Chapter 1 and Preamble unchanged; explicit author acceptance recorded.

## Native alias investigation
`_ext/etamu_tab_figure.py` creates one native figure, appends one normalized name and calls note_explicit_target. Adding a second name alone does not prove Sphinx standard-domain numref registration or HTML fragment generation. Sphinx/docutils build stack unavailable locally. Future isolated fixture must use pinned build dependencies, two legacy labels on one numbered figure, both numref references and fragment targets, a following numbered figure, and strict warning/reference checks. Confirm expected downstream numbering policy before merging. Do not alter directive or publication gates in this candidate.

## Local evidence
51/56 Python tests passed (5 dependency skips), 3 JS suites, 6653 science assertions, 14 chapters, 18 inherited source candidates, zero new. Both author MP4/posters and scene sources byte-identical; vector export helper exact; Cartesian export omitted helper, its original 3D implementation is preserved as prefix of extended shared helper. Both Colab embedded sources synchronized. No fresh Manim rendering or full Sphinx build performed.
