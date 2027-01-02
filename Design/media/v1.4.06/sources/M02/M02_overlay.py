"""Reconstructed annotation source; the approved v2 PNG remains authoritative."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib import rcParams, patheffects
from matplotlib.patches import FancyArrow, Rectangle
from PIL import Image
import numpy as np

rcParams.update({'font.size': 20, 'mathtext.fontset': 'stix'})
base = Path(__file__).parent
img = np.asarray(Image.open(base/'image(20270102-161327).webp').convert('RGB'))
h, w = img.shape[:2]
fig = plt.figure(figsize=(w/120, h/120), dpi=120)
ax = fig.add_axes([0, 0, 1, 1])
ax.imshow(img, extent=(0, 1649, 928, 0))
ax.set_xlim(0, 1649); ax.set_ylim(928, 0); ax.axis('off')
red, black, blue = '#bf181d', '#080808', '#12617b'

def arrow(x, y, X, Y, color=red, outline=False):
    ax.add_patch(FancyArrow(x, y, X-x, Y-y, width=8, head_width=24,
                           head_length=23, length_includes_head=True, facecolor=color,
                           edgecolor='white' if outline else color,
                           linewidth=1.5 if outline else 0, zorder=3))

def label(x, y, s, color=black, outline=False):
    t = ax.text(x, y, s, fontsize=22, color=color, ha='center', va='center', zorder=5)
    if outline:
        t.set_path_effects([patheffects.withStroke(linewidth=2, foreground=black)])

# (a) Choose the wagon and child as the system.
arrow(344,215,492,215,blue); label(418,183,r'$\vec{a}$')
arrow(129,354,307,354,outline=True); label(184,322,r'$\vec{F}_1$','white',True)
arrow(145,407,307,407,outline=True); label(275,450,r'$\vec{F}_2$','white',True)
arrow(309,518,166,518,black,True); label(231,490,r'$\vec{f}$','white',True)
arrow(395,630,395,503,outline=True); label(370,607,r'$\vec{N}$','white')
arrow(428,503,428,630,outline=True); label(458,611,r'$\vec{w}$','white')

# (b) Isolate the system.
ax.add_patch(Rectangle((738,247),245,275,fill=False,edgecolor=red,
                       linewidth=1.3,linestyle=(0,(5,4)),zorder=2))
arrow(786,215,934,215,blue); label(860,183,r'$\vec{a}$')
arrow(905,384,1079,384); label(1030,342,r'$\vec{F}_1$')
arrow(905,446,1063,446); label(1020,485,r'$\vec{F}_2$')
arrow(743,421,608,421,black); label(681,386,r'$\vec{f}$')
arrow(847,648,847,522); label(822,628,r'$\vec{N}$')
arrow(881,522,881,648); label(912,627,r'$\vec{w}$')

# (c) Preserve the approved head-to-tail applied-force convention.
arrow(1285,407,1285,268); label(1312,262,r'$\vec{N}$')
arrow(1285,407,1285,546); label(1321,540,r'$\vec{w}$')
arrow(1285,407,1136,407,black); label(1192,382,r'$\vec{f}$')
arrow(1285,407,1469,407); label(1380,380,r'$\vec{F}_1$')
arrow(1469,407,1626,407); label(1568,380,r'$\vec{F}_2$')
ax.scatter([1285],[407],s=220,c=black,zorder=6)
fig.savefig(base/'M02_reconstructed_preview.png',dpi=120)
plt.close(fig)
