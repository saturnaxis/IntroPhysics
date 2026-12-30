# M01 author render — v1.3.09.01.01
Upload chapter04_manim.py and the unchanged smooth_arrows.py into the same Colab working directory. Reuse the Chapter03_manim.ipynb installation cell (Manim 0.22.1, Cairo, LaTeX). Run direct commands in separate cells:

```bash
!manim -ql --renderer=cairo chapter04_manim.py DisplacementToTangent
!manim -qh --fps 30 --renderer=cairo -o displacement-to-tangent chapter04_manim.py DisplacementToTangent
!manim -qh --renderer=cairo -s -o displacement-to-tangent-poster chapter04_manim.py DisplacementToTangent
```
Use a clean runtime; inspect actual MP4 and native final-frame PNG before returning them. No explicit FFmpeg extraction. The three storyboard PNGs are Matplotlib geometry previews, not rendered Manim frames. Check the shrinking chord, fixed tangent, converging common-scale velocities, label clearance and final formula. No integration before author approval of actual render. No new realistic assets required. M02 and M05 replacement remain optional; retain existing Figure 4.4 and 4.7 GIFs.

Use the self-contained Chapter04_manim.ipynb for renewed rendering. Verify transient legend fade, fixed label clearance, larger geometry and unchanged 11-second timing.

## M03 — v1.3.09.03 candidate
Use the appended M03 section in Chapter04_manim.ipynb. Run setup and shared helper first; skip M01 rendering if desired. Independent preview, native poster, 1080p30 Cairo video and M03-only ZIP export are provided. The original M01 notebook is archived byte-for-byte as Chapter04_manim_M01_accepted.ipynb. The M03 scene is separate from M01. One eight-second revolution with one-second initial and two-second final holds. Vector lengths use a common illustrative display factor for velocity and acceleration, not a common physical unit. Check inward arrow overlay, fixed legend, frame clearance and constant magnitudes in the actual render. Geometry storyboards are not Manim frames.

## M04 — v1.3.09.05 candidate
Run setup and shared helper, then appended M04 cells. Return IntroPhysics-Chapter04-M04-renders.zip. Check synchronized launch/apex/landing, equal scale, zero cart-frame velocity at apex, offset acceleration arrows and annotation clearance. Final frame freezes pre-contact. No integration before author acceptance.


### v1.3.09.05.01 — M04 legend spacing correction
Author requested legend-only correction after review of M04 Colab render. Acceleration symbol x coordinate changed from 0.50 to 0.25; text, all other scene source, scientific geometry and timing unchanged (exact source reversal verified). Updated embedded M04 source cell only; other 22 cells unchanged, schema valid. Candidate notebook integrity hash refreshed; accepted M01/M03 archival fingerprints and media unchanged. 361 Galilean geometry samples, 30 targeted Python tests, all JavaScript suites, strict registry and source checks (14 chapters, 18 inherited, zero new) passed. Renewed Colab render and author acceptance required before integration. Public VERSION 1.3.00; no deployment, consolidation or handoff.


### v1.3.09.06 — M04 acceptance and integration
Author explicitly approved both corrective and reaffirmed all six original M04 visual criteria. Corrected Colab MP4/poster copied byte-for-byte; H.264, 1920×1080, 30 fps, 330 frames, 11 s. Registered M04 scene and media, retained rendering notebook hash and recorded acceptance; M01/M03 archives and media unchanged. Added standalone Watch immediately after equal-acceleration derivation in cell 45, preserving Figure 4.14 and all other cells, outputs and assignments. Responsive controls, accessible description, poster, direct link and credit; no autoplay. M02/M05 retained. Strict source (14 chapters, 18 inherited, zero new) and final registry checks, 30 Python tests, 12 JS suites, 361 Galilean samples and four deliberate protected-file mutation checks passed. Pinned JupyterBook unavailable; hosted playback, responsive layout and cross-references pending. Animation source phase complete; next v1.3.10 interactive development. Public VERSION 1.3.00; no deployment, consolidation or handoff.
