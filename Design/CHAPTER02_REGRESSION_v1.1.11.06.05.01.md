# v1.1.11.06.05.01 — remaining regression (partial)

All eight .06.04 author criteria remain accepted as recorded in .06.05. VERSION 1.1.10. No implementation assets changed.

## Fresh results
- Four scientific suites passed (25 offsets plus edge cases; 156972 addition; 35049 components; 13367 products and 2168 grid assertions).
- Corrected repository-source responsive runner: 32/32 passed. Important test defect: the previous inliner missed `<script defer="" src="...">` on three activities; corrected and reran all 32. These are inline fixtures, not hosted iframe tests.
- Products gesture matrix: eight width/theme batches passed, including overlap/zero selection, B rotation, A mouse drag, reversal and grid transitions.
- Addition touch rotation: 24 distinct cases passed at 768 px, both themes, both vectors, all three constructions and both operations; checked magnitude and angle at 30-degree intervals. Light completed in combined run; dark completed independently after combined timeout.
- Components: 30 Cartesian/polar cycles per theme retained exact horizontal endpoint attribute.
- Palette WCAG relative luminance ratios: light ink 14.57, A 6.84, B 6.18, resultant 6.01, line 4.63, products projection 4.99; dark ink 13.90, A 9.60, B 9.63, resultant 9.86, line 7.82, projection 6.13. Opaque palette pairs only; alpha blending, gridlines, focus and actual rendered text not exhaustively audited.
- 11 protected notebook/media members in consolidated v1.1.10 archive match byte-for-byte. Not full hosted continuity.

## Still open
Addition overlap/zero gestures, independent full-circle mouse rotation of both vectors, sustained frame delivery and dropped frames, exhaustive repeated editing and dragging precision, automated outside-graph scrolling, keyboard audit, rendered typography and extreme annotation clearance, complete rendered contrast, iframe and full repository continuity. No implementation defect established. Final standalone acceptance remains gated. Do not deploy or integrate.

## Reproduce
Run `python tools/test_chapter02_regression05.py ACTIVITY` for each activity. Run `python tools/test_chapter02_products_batch051.py WIDTH THEME` separately for each width/theme. Run `python tools/test_chapter02_extra051.py vector-addition light` and separately dark; run with vector-components, vector-products or distance-displacement for palette checks and components switching. Requires Playwright and Chromium at /usr/bin/chromium.
