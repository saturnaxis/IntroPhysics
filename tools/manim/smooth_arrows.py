"""Manim-only palette and progressive 3D arrow geometry (no book dependency)."""
import numpy as np

BACKGROUND = '#101820'


def manim_palette():
    """Native donor constants, imported lazily for dependency-free geometry tests."""
    from manim import GREY_B, WHITE, ORANGE, GREEN_C, BLUE_B, YELLOW
    return GREY_B, WHITE, (ORANGE, GREEN_C, BLUE_B), YELLOW


def arrow_geometry(start, end, progress, head_length=.23, head_radius=.09):
    """Return tip, shaft endpoint, head length and radius at drawing progress."""
    start, end = np.asarray(start, dtype=float), np.asarray(end, dtype=float)
    delta = end-start
    length = np.linalg.norm(delta)
    if length <= 0 or head_length <= 0 or head_radius <= 0:
        raise ValueError('Arrow dimensions must be positive')
    direction = delta/length
    distance = length*np.clip(progress, 0, 1)
    target = min(head_length, .35*length)
    head = np.clip(distance-(length-target), 0, target)
    tip = start+distance*direction
    base = tip-head*direction
    return tip, base, float(head), float(head_radius*head/head_length)


def draw_arrow(scene, start, end, color, duration=1.5, thickness=.035, head_length=.23, head_radius=.09):
    """Grow a cylindrical shaft, then smoothly unveil a filled conical tip."""
    from manim import VGroup, Line3D, Polygon, ValueTracker, always_redraw, smooth
    start, end = np.asarray(start, dtype=float), np.asarray(end, dtype=float)
    direction = (end-start)/np.linalg.norm(end-start)
    tracker = ValueTracker(0)
    def shape():
        tip, base, height, radius = arrow_geometry(start, end, tracker.get_value(), head_length, head_radius)
        parts = VGroup()
        if np.linalg.norm(base-start)>1e-6:
            parts.add(Line3D(start=start, end=base, thickness=thickness, color=color))
        if height>1e-6:
            # Explicit triangular faces avoid renderer-specific cone anchoring.
            ref = np.eye(3)[np.argmin(np.abs(direction))]
            u = np.cross(direction, ref); u /= np.linalg.norm(u)
            v = np.cross(direction, u)
            ring = [base+radius*(np.cos(t)*u+np.sin(t)*v) for t in np.linspace(0, 2*np.pi, 16, endpoint=False)]
            for i in range(len(ring)):
                parts.add(Polygon(tip, ring[i], ring[(i+1)%len(ring)], fill_color=color, fill_opacity=1, stroke_width=0))
            parts.add(Polygon(*ring[::-1], fill_color=color, fill_opacity=1, stroke_width=0))
        return parts
    live = always_redraw(shape)
    scene.add(live)
    scene.play(tracker.animate.set_value(1), run_time=duration, rate_func=smooth)
    live.clear_updaters()
    return live


def planar_arrow(start, end, color, progress=1., stroke_width=4., head_length=.24, head_radius=.10):
    """Filled planar counterpart using the shared progressive endpoint geometry."""
    from manim import VGroup, Line, Polygon, Dot
    start, end = np.asarray(start, dtype=float), np.asarray(end, dtype=float)
    length = np.linalg.norm(end-start)
    dot = Dot(start, radius=.055, color=color)
    if length < 1e-6:
        return VGroup(dot)
    tip, base, height, radius = arrow_geometry(start, end, progress, head_length, head_radius)
    direction = (end-start)/length
    normal = np.array([-direction[1], direction[0], 0.])
    parts = VGroup(dot)
    if np.linalg.norm(base-start)>1e-6:
        parts.add(Line(start, base, color=color, stroke_width=stroke_width))
    if height>1e-6:
        parts.add(Polygon(tip, base+radius*normal, base-radius*normal, fill_color=color, fill_opacity=1, stroke_width=0))
    return parts


def draw_planar_arrow(scene, start, end, color, duration=1.5):
    from manim import ValueTracker, always_redraw, smooth
    tracker = ValueTracker(0)
    live = always_redraw(lambda: planar_arrow(start, end, color, tracker.get_value()))
    scene.add(live)
    scene.play(tracker.animate.set_value(1), run_time=duration, rate_func=smooth)
    live.clear_updaters()
    return live
