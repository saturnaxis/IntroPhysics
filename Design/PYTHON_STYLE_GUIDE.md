# Python style guide

Use Chapter 5 `draw_fbd()` as the authoritative individual 2D vector style: `ax.annotate("", xy=(xf, yf), xytext=(x0, y0), arrowprops=dict(arrowstyle="->", lw=2))`. Use equal axis scaling. Explain optional `mutation_scale` when useful; do not impose filled heads or linewidth 3. Teach endpoints and addition before helpers. Keep relevant executed plots and numerical outputs visible.

Keep generated function calls and dictionary definitions on single physical lines regardless of length. Do not apply automatic 80-column wrapping. Prefer horizontal scrolling in rendered code; verify on mobile during rendered acceptance. Existing code is revised only within scheduled scope.

## Three-dimensional verification

Prefer Plotly when spatial inspection helps learning. Reuse the Chapter04 `HTML(fig.to_html(...))` approach and the accepted Chapter02 drone implementation. Use `go.Scatter3d` line segments for open arrowheads, explicit tails and heads, physical units, `aspectmode="data"`, responsive width and an orthographic default camera where appropriate. Omit figure titles and subtitles; retain legends only when needed to identify physical quantities. Verify rotation, zoom, hover, reset and mobile fit in a WebGL-capable rendered browser; configuration checks alone do not establish visual acceptance. For 2D arrows reserve `quiver()` for suitable applications such as vector fields. Inspect actual plot labels at published content width and retain visible numerical output.

## Readable, publication-oriented verification

Use descriptive variables, logical computational and plotting sections, whitespace and purposeful comments explaining physical quantities, units and construction steps. Preserve single-line function calls and dictionary definitions; do not wrap for an arbitrary column limit. Omit figure titles, subtitles, answer annotations and redundant explanatory footers; use necessary physical labels and put interpretation in the instructional prose. Formal textbook figures use external native captions. Use larger responsive displays, sufficient margins, open arrowheads and explicit endpoints, with proportional spatial scaling. Inspect actual saved figures and numerical agreement; check hosted sizing and mobile fit.
