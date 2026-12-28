# Manim vector style reference — Modern Physics

## v1.1.09 — Accepted coordinate figure consolidation

Accepted source: v1.1.09.08.12; read-only acceptance v1.1.09.09. Author confirmed all seven corrective checks and successful GitHub Actions deployment; previous visual checklist confirmed nine visual items and workflow for .11. The corrective confirmation resolves the Plotly and continuity items. The prior acceptance determination records 12/12 original and 7/7 corrective criteria as author-confirmed. No independent latest workflow log or interactive browser inspection was supplied. Historical pending statements are superseded by this record, not erased.

Preserve accepted notebook bytes, all figures, MP4s/posters, GIFs, donor notebook, executable helpers, README and publication workflows. Figures 2.13 and 2.14 remain separately numbered; alias compatibility is deferred until an isolated pinned-Sphinx fixture verifies both numrefs, fragment targets and downstream numbering. Five dependency skips, 18 inherited source candidates, inherited Chapter 1 warnings and Chapter 10 rendered-link candidate remain backlog. No fresh full build or Manim render. No deployment, tag or official release. Next: v1.1.10.01 read-only inventory of Figures 2.15–2.21.

Current Manim policy: exact donor background and native constants, shared smooth filled tips, fixed-frame equations, final Cartesian projection/orbit/zoom. Preserve original STR notebook verbatim. Both author renders accepted; white intermediate equations in Figure 2.4 retained.


Author-supplied STR_manim.ipynb is retained verbatim in this directory as the primary source reference. Published context: https://saturnaxis.github.io/ModernPhysics/Chapter_2/special-theory-of-relativity.html.

## Source-derived conventions

ReferenceFrames uses #101820, GREY_B, BLUE_B, YELLOW and ORANGE; native filled Arrow tips, buff=0, stroke widths 3–5, tip lengths 0.14–0.18, MathTex labels 29–36, final equation 44. LightConeDisplacement uses Arrow3D thickness 0.025, height 0.18, base_radius 0.064 (or 0.06), fixed-orientation labels and fixed-in-frame equations. These are reference proportions, not mandatory sizes for every scene.

## IntroPhysics application

Use exact donor background and native palette constants for Manim only. GREEN_C is a suitable additional component color from LightConeDisplacement. Keep white Matplotlib figures and GIFs unchanged. Retain the progressive shaft/cone helper: donor 3D arrows use FadeIn, not progressive tip growth. Preserve exact endpoints, larger readable labels where necessary, and equation clearance above controls. Color-code component terms in equations consistently. Preview framing, head growth and label collisions before final rendering. Do not copy donor equation placement at the bottom edge.

Author-supplied STR_manim.ipynb preserved verbatim under Design/References/Manim. ReferenceFrames establishes #101820, GREY_B, BLUE_B, ORANGE, YELLOW; LightConeDisplacement supplies GREEN_C and Arrow3D proportions thickness .025, height .18, radius .064. Use native constants lazily and scale these proportions by 1.25 (basis), 1.75 (components), 2 (resultant) for readability. Retain smooth shaft/cone growth rather than donor FadeIn. Fixed-frame pre-typeset equation reveals color-matched terms as components complete, then magnitude after resultant; 44 pt, y=-2.65. White Matplotlib figures/GIFs and all published media and instructional cells unchanged. This supersedes approximate palette guidance for vector Manim scenes only; donor also contains other scene-specific backgrounds. Author preview must verify framing, cone visibility, equation clearance and labels; no local Manim render. Next .08.06 author-render review. Native figure alias gate remains open.


### Current Manim standard (v1.1.09.08.08)
The source-derived donor palette (#101820, native Manim constants) supersedes earlier approximate colors and open-tip Manim guidance. Use shared smooth planar filled tips and 3D cones, exact endpoints, readable fixed-orientation labels and fixed-frame equations above controls. Match component colors in equations where pedagogically useful; the accepted Figure 2.4 render retains white intermediate equations. Keep Matplotlib static figures and GIFs white. The accepted Cartesian scene includes dotted xy projection and a final orbit with zoom 1.00 to 0.85. Both author renders are integrated; hosted acceptance is pending. Retain separate 3D figures until native alias compatibility is proven.

## External realistic Manim assets (v1.2.07.01)
Use separately supplied transparent PNG illustrations for realistic physical objects, animals and apparatus when native geometry cannot represent them adequately. Reuse existing candidate/accepted assets without modifying them. Keep graphs, trajectories, vectors, labels, axes and simple geometry native to Manim or Python. Do not embed Base64 artwork in authoring notebooks. Provide an external asset bundle and explicit missing/invalid-file validation before rendering; no silent schematic fallback. Document provenance, illustrative scale and pose limitations. Realistic artwork refinement precedes animation development; author rendering and acceptance precede integration.


### v1.2.07.02 - Standalone Manim helper cell
The Colab notebook writes smooth_arrows.py in a dedicated %%writefile cell after asset validation and before scene preparation. Helper and scene source are unchanged. Continue using the v1.2.07.01 asset ZIP. Notebook schema and Python syntax validated; rendering and hosted acceptance remain pending.

Current Chapter 3 workflow (v1.2.07.04): direct native Manim poster/video commands, 1080p30, caching enabled; see tools/manim/CHAPTER03_RENDER.md.
