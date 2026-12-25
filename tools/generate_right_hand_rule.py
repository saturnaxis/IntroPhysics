"""Reproduce the Figure 2.18 common-tail right-hand-rule overlay.

The hand is illustrative, not a calibrated 3D reconstruction. The reference
directions use a right-handed camera frame: +x right, +y up, +z toward viewer.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'Chapter02/figures/right-hand-rule-original.png'
OUT = ROOT / 'Chapter02/figures/right-hand-rule.png'

# Match the projected directions to the index, middle finger and thumb.
# Solve for an orthonormal frame whose image-plane rays align with these
# illustrative landmarks; the +z direction is toward the viewer.
ORIGIN = np.array([940., 600.])
LANDMARKS = np.array([[350., 125.], [445., 635.], [1280., 120.]])
rays = (LANDMARKS - ORIGIN) * [1, -1]
rays /= np.linalg.norm(rays, axis=1)[:, None]
weights = np.linalg.solve(np.array([rays[:, 0]**2, rays[:, 1]**2, rays[:, 0]*rays[:, 1]]), [1., 1., 0.])
assert np.all((weights > 0) & (weights < 1))
plane = (rays * np.sqrt(weights)[:, None]).T
frame = np.vstack([plane, np.cross(plane[0], plane[1])])
A, B, C = frame.T

def project(v):
    return ORIGIN + np.asarray(v)[..., :2] * [1, -1]

def generate():
    assert np.allclose(frame.T @ frame, np.eye(3)) and np.allclose(np.cross(A, B), C) and B[2] > 0
    im = Image.open(SOURCE).convert('RGB')
    assert im.size == (1536, 1024)
    fig = plt.figure(figsize=(8.2, 5.5), facecolor='white')
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(im, extent=(0, 1536, 1024, 0))
    ax.set(xlim=(-115, 1655), ylim=(1024, -163))
    ax.set_aspect('equal'); ax.set_axis_off()
    # Open arrows share a common tail. Different displayed lengths illustrate
    # directions only, not magnitudes. Use a white halo over the photograph.
    annotations = [(A, 835/np.sqrt(weights[0]), (245, 12), r'$\vec{A}$', '#205b9b'), (B, 590/np.sqrt(weights[1]), (240, 644), r'$\vec{B}$', '#a45b13'), (C, 650/np.sqrt(weights[2]), (1450, -20), r'$\vec{A}\times\vec{B}$', '#39835a')]
    for direction, length, label_pos, label, color in annotations:
        arrow = ax.annotate('', xy=project(length*direction), xytext=ORIGIN, arrowprops=dict(arrowstyle='->', lw=2.5, mutation_scale=21, shrinkA=0, shrinkB=0, color=color), zorder=5)
        arrow.arrow_patch.set_path_effects([pe.Stroke(linewidth=4.5, foreground='white'), pe.Normal()])
        ax.text(*label_pos, label, color=color, fontsize=23, ha='center', va='center', zorder=6)
    # The projected square corners represent 90-degree angles in 3D, not
    # literal 90-degree angles on the page.
    for other, size, fill, layer in [(B, 245, '#f6d19b', 2.8), (A, 115, '#acd3f2', 3.5)]:
        square = project(size*np.array([np.zeros(3), other, other+C, C]))
        ax.fill(square[:, 0], square[:, 1], facecolor=fill, alpha=.75, edgecolor='none', zorder=layer)
        corner = square[1:]
        ax.plot(corner[:, 0], corner[:, 1], color='#303030', lw=1.3, path_effects=[pe.Stroke(linewidth=2.8, foreground='white'), pe.Normal()], zorder=layer+.1)
    ax.scatter(*ORIGIN, s=19, facecolor='#222222', edgecolor='white', linewidth=.8, zorder=7)
    fig.savefig(OUT, dpi=200, facecolor='white')
    plt.close(fig)

if __name__ == '__main__':
    generate()
