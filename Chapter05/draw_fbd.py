"""Reusable two-dimensional particle free-body diagram helper."""
import numpy as np
from matplotlib.colors import is_color_like


def draw_fbd(ax, forces, labels, note='', *,
             colors=None, offsets=None, label_offsets=None,
             limits=None, show_axes=False, scale=1.0):
    """Draw supplied external forces; never infer or sum them.

    Forces are Cartesian pairs in a common unit (normally N).
    scale multiplies all vectors equally. offsets are arrow-tail positions
    in plot coordinates; label_offsets are display-point pairs.
    limits is ((xmin, xmax), (ymin, ymax)); use common limits and scale
    for comparisons. Zero forces are omitted. Returns the supplied axes.
    """
    vectors = np.asarray(forces, dtype=float)
    if vectors.shape == (0,):
        vectors = vectors.reshape(0, 2)
    if vectors.ndim != 2 or vectors.shape[1] != 2 or not np.isfinite(vectors).all():
        raise ValueError("forces must contain finite (Fx, Fy) pairs")
    n = len(vectors)
    labels = list(labels)
    if len(labels) != n or not all(isinstance(label, str) for label in labels):
        raise ValueError("provide one string label per force")
    if not np.isscalar(scale) or not np.isfinite(scale) or scale <= 0:
        raise ValueError("scale must be finite and positive")
    colors = ['black'] * n if colors is None else list(colors)
    if len(colors) != n or not all(is_color_like(c) for c in colors):
        raise ValueError("provide one valid color per force")

    def pairs(values, name):
        if values is None:
            return np.zeros((n, 2))
        result = np.asarray(values, dtype=float)
        if n == 0 and result.shape == (0,):
            result = result.reshape(0, 2)
        if result.shape != (n, 2) or not np.isfinite(result).all():
            raise ValueError(name + " must contain one finite pair per force")
        return result

    tails = pairs(offsets, "offsets")
    label_shifts = pairs(label_offsets, "label_offsets")
    tips = tails + scale * vectors
    if not np.isfinite(tips).all():
        raise ValueError("scaled arrow endpoints must be finite")
    if limits is None:
        points = np.vstack((np.zeros((1, 2)), tails, tips))
        radius = np.max(np.abs(points))
        radius = 1.0 if radius == 0 else 1.5 * radius
        bounds = np.array([[-radius, radius], [-radius, radius]])
    else:
        bounds = np.asarray(limits, dtype=float)
        if bounds.shape != (2, 2) or not np.isfinite(bounds).all() or np.any(bounds[:, 1] <= bounds[:, 0]):
            raise ValueError("limits must be two increasing finite pairs")

    ax.plot(0, 0, 'o', color='tab:blue', ms=8)
    for i, (vector, label, color, tail, tip) in enumerate(
            zip(vectors, labels, colors, tails, tips)):
        if not np.any(vector):
            continue
        ax.annotate('', xy=tip, xytext=tail,
                    arrowprops=dict(arrowstyle='->', color=color, lw=2,
                                    shrinkA=0, shrinkB=0))
        if label_offsets is None:
            direction = vector / np.max(np.abs(vector))
            shift = 10 * direction
        else:
            shift = label_shifts[i]
        ha = 'left' if shift[0] > 2 else 'right' if shift[0] < -2 else 'center'
        va = 'bottom' if shift[1] > 2 else 'top' if shift[1] < -2 else 'center'
        ax.annotate(label, xy=tip, xytext=shift, textcoords='offset points',
                    color=color, ha=ha, va=va)
    ax.set_xlim(*bounds[0])
    ax.set_ylim(*bounds[1])
    ax.set_aspect('equal', adjustable='box')
    if not show_axes:
        ax.set_xticks([])
        ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(show_axes)
    if note:
        ax.text(0.02, 0.98, note, transform=ax.transAxes, va='top')
    return ax
