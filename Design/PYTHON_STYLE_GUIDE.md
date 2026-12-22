# Python style guide

Use Chapter 5 `draw_fbd()` as the authoritative individual 2D vector style: `ax.annotate("", xy=(xf, yf), xytext=(x0, y0), arrowprops=dict(arrowstyle="->", lw=2))`. Use equal axis scaling. Explain optional `mutation_scale` when useful; do not impose filled heads or linewidth 3. Teach endpoints and addition before helpers. Keep relevant executed plots and numerical outputs visible.

Keep generated function calls and dictionary definitions on single physical lines regardless of length. Do not apply automatic 80-column wrapping. Prefer horizontal scrolling in rendered code; verify on mobile during rendered acceptance. Existing code is revised only within scheduled scope.
