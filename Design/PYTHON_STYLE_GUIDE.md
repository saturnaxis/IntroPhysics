# Python style guide

Use Chapter 5 `draw_fbd()` as the authoritative individual 2D vector style: `ax.annotate("", xy=(xf, yf), xytext=(x0, y0), arrowprops=dict(arrowstyle="->", lw=2))`. Use equal axis scaling. Explain optional `mutation_scale` when useful; do not impose filled heads or linewidth 3. Teach endpoints and addition before helpers. Keep relevant executed plots and numerical outputs visible.

Keep generated function calls and dictionary definitions on single physical lines regardless of length. Do not apply automatic 80-column wrapping. Prefer horizontal scrolling in rendered code; verify on mobile during rendered acceptance. Existing code is revised only within scheduled scope.

## Three-dimensional verification

Prefer Plotly when spatial inspection helps learning. Reuse the Chapter04 `HTML(fig.to_html(...))` approach and the accepted Chapter02 drone implementation. Use `go.Scatter3d` shafts and filled `go.Mesh3d` conical arrowheads with explicit tails and tips, physical units, `aspectmode="data"`, responsive width and an orthographic default camera where appropriate. Omit figure titles and subtitles; retain legends only when needed to identify physical quantities. Verify rotation, zoom, hover, reset and mobile fit in a WebGL-capable rendered browser; configuration checks alone do not establish visual acceptance. For 2D arrows reserve `quiver()` for suitable applications such as vector fields. Inspect actual plot labels at published content width and retain visible numerical output.

## Readable, publication-oriented verification

Use descriptive variables, logical computational and plotting sections, whitespace and purposeful comments explaining physical quantities, units and construction steps. Preserve single-line function calls and dictionary definitions; do not wrap for an arbitrary column limit. Omit figure titles, subtitles, answer annotations and redundant explanatory footers; use necessary physical labels and put interpretation in the instructional prose. Formal textbook figures use external native captions. Use larger responsive displays, sufficient margins, open Matplotlib arrowheads and filled Plotly arrowheads and explicit endpoints, with proportional spatial scaling. Inspect actual saved figures and numerical agreement; check hosted sizing and mobile fit.

For 3D Plotly vectors, use filled triangular mesh or conical heads with exact physical tips and proportional dimensions; retain open Matplotlib arrows for 2D. A shaft may end at the mesh base. Verify both geometry and rendered readability; do not infer WebGL acceptance from saved HTML.

Textbook engineering-pad container styling is shared CSS, not a student submission requirement. Keep computational figures on white backgrounds; assess accurate geometry, units, readability and interpretation rather than reproduction of textbook decoration.

### Plotly readability refinement (v1.1.06.19)

Use filled cones with restrained proportions (initial defaults: length 10% and base radius 3% of vector length), shared numeric fs and lw, long dashed components, white scene surfaces and subtle gray grids. Preserve exact endpoints and proportional physical axes; use camera and scene margins rather than distorting axes. Prefer uniform ambient lighting. Verify actual WebGL readability on the hosted page; HTML output alone is not visual acceptance. Matplotlib open arrows and engineering-pad styling remain unchanged.

## Illustrated backgrounds and author-assisted animation (v1.1.07.02)

Generate unannotated artwork separately from quantitative overlays. Record asset provenance, pixel anchors, physical coordinates and a uniform scale; never infer numerical geometry from generated artwork. Use Matplotlib for exact vectors, labels, compass and square grid (`ax.set_aspect("equal")`), with accessible captions and redundant visual encodings. A shared background and coordinate transform must be reused across related panels. Verify physical geometry independently of artwork; do not imply curved trail lengths are measured unless explicitly calculated. Keep authoring dependencies separate from book build dependencies. Provide Colab-ready Manim scene code using the author's Hearing_manim.ipynb workflow (standalone scripts, preview `-pql`, final `-pqh`, single-line calls); author renders MP4, then review and integrate with static fallback. Matplotlib GIFs remain the method for Cartesian and polar construction. Preserve accepted notebook outputs and reading metadata architecture.


### v1.1.07.05.01 — Manim visual refinement
Author selected preview proportions 3/21/25 degrees/5. Reusable draw_vector uses joined open tips, rounded caps, exact centerline endpoints and proportional short-vector tips. Revised label clearance, separated initial vectors, wider square grid, neutral rotation preparation and live scalar readout. Colab re-render and visual acceptance pending; no video integrated. Static figures and build dependencies unchanged.


### v1.1.07.05.02 — Final comparison poster
Remove preparation headings; reset comparison geometry directly under the next vocabulary heading. End with six simultaneous comparison panels and a zero-vector note, held for six seconds. Export the actual final video frame as a PNG poster using FFmpeg. Author rendering and visual acceptance remain pending. Follow hearing.ipynb HTML video + myst_nb.glue(display=False) convention for subsequent integration, preserving native figure numbering and using published static asset paths. No textbook or build changes in this subrelease. Notebook schema and Python syntax checked; Manim not executed.
