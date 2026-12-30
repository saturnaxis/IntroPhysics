# M01 author render — v1.3.09.01.01
Upload chapter04_manim.py and the unchanged smooth_arrows.py into the same Colab working directory. Reuse the Chapter03_manim.ipynb installation cell (Manim 0.22.1, Cairo, LaTeX). Run direct commands in separate cells:

```bash
!manim -ql --renderer=cairo chapter04_manim.py DisplacementToTangent
!manim -qh --fps 30 --renderer=cairo -o displacement-to-tangent chapter04_manim.py DisplacementToTangent
!manim -qh --renderer=cairo -s -o displacement-to-tangent-poster chapter04_manim.py DisplacementToTangent
```
Use a clean runtime; inspect actual MP4 and native final-frame PNG before returning them. No explicit FFmpeg extraction. The three storyboard PNGs are Matplotlib geometry previews, not rendered Manim frames. Check the shrinking chord, fixed tangent, converging common-scale velocities, label clearance and final formula. No integration before author approval of actual render. No new realistic assets required. M02 and M05 replacement remain optional; retain existing Figure 4.4 and 4.7 GIFs.

Use the self-contained Chapter04_manim.ipynb for renewed rendering. Verify transient legend fade, fixed label clearance, larger geometry and unchanged 11-second timing.
