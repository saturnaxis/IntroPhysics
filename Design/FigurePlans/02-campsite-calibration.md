# Shared campsite artwork and calibration

Asset: `Chapter02/figures/campsite-background.png`, 1254 × 1254 pixels. Original AI-generated illustration commissioned for IntroPhysics, 2026-12-23; no donor artwork copied. Suggested credit: Illustration generated with OpenAI image generation; quantitative overlay by IntroPhysics. Existing OpenStax instructional source attribution remains appropriate for adapted conceptual content, not for the new artwork.

The source notebook cells 13–19 specify 6 km total displacement, 45° illustrative direction, 3/4 rest fraction, 1.2 km backtracking. Define A=(0,0), B=6u, C=4.5u, D=3.3u, u=(1,1)/sqrt(2). The final leg is 2.7u km. The 45° orientation is illustrative, not an assigned angle. Figure 2.5 shows alternate routes with common endpoints; no numeric curved-route lengths are specified. Figure 2.6 uses collinear displacement steps A→C, C→D, D→B. The straight trail is illustrative, not a surveyed path.

Pixel anchors (upper-left origin, pixel-edge coordinates) A=(200,920), B=(960,350) are visually selected at trail junctions near tent and pond. Their difference in y-up coordinates is (760,570), length 950 px. Use uniform scale 6/950 km/px and rotate by 45°−atan2(570,760) ≈ 8.13° counterclockwise. The rotation avoids anisotropic distortion. `tools/campsite_geometry.py` implements this similarity transform. In Matplotlib use an affine image transform (including y inversion), common world extent covering all transformed corners, 1 km grid intervals on both axes, `ax.set_aspect("equal")`; compass north is positive world y. Use identical extent, grid, background and orientation in all panels. Add labels, compass and grid-size legend in .07.03. C and D lie on the mathematical straight line, not necessarily the exact painted trail centerline. Verify visual alignment and crop in next subrelease; adjust artwork or anchors only with a documented recalibration preserving the distances and isotropy.

No overlays or final figure replacements are included in .07.02. Existing figure labels displacement-path-fig and displacement-example-fig remain untouched.


## v1.1.07.03 — Campsite overlays

Figures 2.5–2.6 now use the shared calibrated background, square 1 km grid, compass, labels and exact displacement arrows. Figure 2.5 traces two illustrative curved routes; Figure 2.6 shows A→C, C→D, D→B in three equal-scale panels. Reproduce with `python tools/generate_campsite_figures.py`. Original native labels and instructional prose retained; only image markup and credits changed. Local PNG previews inspected; hosted sizing and numbering pending cumulative acceptance. Next: 1.1.07.04 static vector vocabulary.
