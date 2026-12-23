"""Reproduce the two campsite figures; authoring only, no book build dependency."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.transforms import Affine2D
from matplotlib.lines import Line2D
from campsite_geometry import BACKGROUND, PIXEL_A, A, B, C, D, GRID_KM, pixel_to_km

FS = 11
LW = 2.8
MS = 18
INK = '#172b40'
HALO = [pe.withStroke(linewidth=3, foreground='white')]


def label(ax, p, text, offset=(0, 0), **kwargs):
    return ax.annotate(text, p, xytext=offset, textcoords='offset points', fontsize=FS, color=INK, path_effects=HALO, **kwargs)


def arrow(ax, start, end, color=INK):
    return ax.annotate('', xy=end, xytext=start, arrowprops=dict(arrowstyle='->', lw=LW, mutation_scale=MS, color=color, shrinkA=0, shrinkB=0, path_effects=[pe.withStroke(linewidth=LW+2, foreground='white')]))


def base(ax, image):
    h, w = image.shape[:2]
    origin = pixel_to_km([0, 0])
    ex, ey = pixel_to_km([[1, 0], [0, 1]]) - origin
    transform = Affine2D.from_values(*ex, *ey, *origin)
    ax.imshow(image, extent=(0, w, h, 0), origin='upper', transform=transform + ax.transData, interpolation='bilinear')
    ax.set(xlim=(-1, 6), ylim=(-1, 6), xticks=np.arange(-1, 7, GRID_KM), yticks=np.arange(-1, 7, GRID_KM))
    ax.set_aspect('equal')
    ax.grid(color='white', alpha=.65, linewidth=.75)
    ax.tick_params(length=0, labelbottom=False, labelleft=False)
    ax.set_axisbelow(False)
    for spine in ax.spines.values(): spine.set_color('#647568')
    for p, text, offset in [(A, 'A: Camp', (5, -17)), (B, 'B: Pond', (5, 8))]:
        ax.plot(*p, 'o', color=INK, markeredgecolor='white', markersize=5, zorder=8)
        label(ax, p, text, offset, zorder=9)
    # Compass and scale legend are in world coordinates, not image coordinates.
    q = np.array([5.25, -.15])
    for delta, text in [(np.array([0,.38]),'N'), (np.array([.38,0]),'E'), (np.array([0,-.38]),'S'), (np.array([-.38,0]),'W')]:
        ax.plot(*np.array([q,q+delta]).T, color=INK, lw=1.3, path_effects=HALO, zorder=8)
        label(ax, q+1.35*delta, text, ha='center', va='center', zorder=9)
    ax.legend(handles=[Line2D([], [], color='#647568', marker='s', markerfacecolor='none', linestyle='none', label='Grid: 1 km × 1 km')], loc='upper left', fontsize=9, framealpha=.95)


def main():
    image = plt.imread(BACKGROUND)
    fig, ax = plt.subplots(figsize=(6, 6), layout='constrained')
    base(ax, image)
    # Hand-traced illustrative trail centerlines, not measured route lengths.
    routes = [[(200,920),(155,805),(156,681),(210,610),(340,580),(410,520),(390,450),(440,393),(550,400),(630,365),(680,285),(755,253),(820,275),(875,325),(960,350)], [(200,920),(310,895),(410,930),(500,958),(600,900),(660,851),(745,865),(810,835),(830,760),(880,718),(945,690),(960,620),(1020,570),(1040,515),(1000,455),(960,350)]]
    for route in routes:
        points = pixel_to_km(route)
        ax.plot(*points.T, color='#713b23', lw=2, linestyle='--', path_effects=[pe.withStroke(linewidth=3.5, foreground='white')], zorder=5)
    arrow(ax, A, B)
    label(ax, (A+B)/2, r'$\vec{D}_{AB}$', (8, -14), zorder=10)
    fig.savefig(BACKGROUND.parent/'displacement-path.png', dpi=200)
    plt.close(fig)
    fig, axes = plt.subplots(1, 3, figsize=(15, 5.2), layout='constrained')
    for ax, start, end, name, panel in zip(axes, [A,C,D], [C,D,B], ['AC','CD','DB'], ['(a)','(b)','(c)']):
        base(ax, image)
        for p, text, offset in [(C,'C',(8,5)),(D,'D',(-14,5))]:
            ax.plot(*p, 'o', color=INK, markeredgecolor='white', markersize=5, zorder=8)
            label(ax, p, text, offset, zorder=9)
        arrow(ax, start, end)
        label(ax, (start+end)/2, rf'$\vec{{D}}_{{{name}}}$', (9,-15), zorder=10)
        ax.set_xlabel(panel, fontsize=13)
    fig.savefig(BACKGROUND.parent/'displacement-example.png', dpi=200)
    plt.close(fig)


if __name__ == '__main__':
    main()
