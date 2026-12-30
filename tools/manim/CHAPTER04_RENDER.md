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
