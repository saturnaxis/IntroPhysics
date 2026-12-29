"""Figure 4.14: exact relative-position triangle, with aligned reference axes."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import FancyArrowPatch
from matplotlib.transforms import Bbox

rcParams.update({'font.size':20,'svg.hashsalt':'relative-position-triangle'})
root = Path(__file__).resolve().parents[1]/'Chapter04/figures'

# Retain the original notebook's schematic positions and coordinate directions.
S = np.array([0.,0.])
Sp = np.array([1.,2.])
P = np.array([4.,3.])
r_SpS = Sp-S
r_PSp = P-Sp
r_PS = P-S
assert np.array_equal(r_SpS+r_PSp,r_PS)
assert np.array_equal(S+r_SpS,Sp) and np.array_equal(Sp+r_PSp,P)
assert np.array_equal(S+r_PS,P)

fig = plt.figure(figsize=(7.5,5.6),dpi=120)
ax = fig.add_subplot(111)
ax.set_position([.025,.025,.95,.95])
ax.set(xlim=(-.65,4.55),ylim=(-.40,3.62))
ax.set_aspect('equal')
ax.axis('off')

neutral,blue,green,purple = '#444444','#174d91','#17632d','#762080'
segments = []
labels = []

def arrow(start,end,color,lw=2.8,head=16,zorder=3):
    start,end = np.asarray(start),np.asarray(end)
    patch = FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=head,lw=lw,color=color,shrinkA=0,shrinkB=0,zorder=zorder)
    ax.add_patch(patch)
    segments.append((start,end,lw))
    return patch

def label(x,y,s,color=neutral,ha='center',va='center'):
    t = ax.text(x,y,s,color=color,ha=ha,va=va,zorder=5)
    labels.append(t)
    return t

# The two sets of axes are translated, not rotated.
axis_len = 1.2
for origin,xname,yname in [(S,r'$x$',r'$y$'),(Sp,r"$x^{\prime}$",r"$y^{\prime}$")]:
    arrow(origin,origin+[axis_len,0],neutral,1.5,12,1)
    arrow(origin,origin+[0,axis_len],neutral,1.5,12,1)
    label(*(origin+[axis_len+.13,.09]),xname,ha='left')
    label(*(origin+[-.10,axis_len+.13]),yname,ha='right')

# The two component vectors connect tip-to-tail. The resultant shares S and P.
arrow(S,Sp,purple)
arrow(Sp,P,green)
arrow(S,P,blue)
ax.scatter(*S,s=38,c=neutral,zorder=4)
ax.scatter(*Sp,s=38,c=neutral,zorder=4)
ax.scatter(*P,s=38,c='#b4232a',zorder=4)
label(-.14,-.15,r'$S$',ha='right',va='top')
label(.87,2.12,r'$S^{\prime}$',ha='right',va='bottom')
label(4.13,3.10,r'$P$',ha='left')
label(.98,1.18,r'$\vec{r}_{S^{\prime}S}$',purple)
label(2.63,2.83,r'$\vec{r}_{PS^{\prime}}$',green)
label(2.55,1.53,r'$\vec{r}_{PS}$',blue)

# Rendered typography checks: text stays inside the canvas, clear of other
# labels and of all coordinate/vector center lines (with a stroke allowance).
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
boxes = [t.get_window_extent(renderer) for t in labels]
for i,box in enumerate(boxes):
    assert fig.bbox.contains(box.x0,box.y0) and fig.bbox.contains(box.x1,box.y1), labels[i].get_text()
    for j,other in enumerate(boxes[i+1:],i+1):
        assert not box.overlaps(other), (labels[i].get_text(),labels[j].get_text())
    for start,end,lw in segments:
        xy = ax.transData.transform(np.linspace(start,end,500))
        margin = lw*fig.dpi/72/2+2
        expanded = Bbox.from_extents(box.x0-margin,box.y0-margin,box.x1+margin,box.y1+margin)
        assert not any(expanded.contains(*point) for point in xy), (labels[i].get_text(),start,end)

# Confirm equal display scale and orthogonality of the two coordinate axes.
basis = ax.transData.transform([[0,0],[1,0],[0,1]])
dx,dy = basis[1]-basis[0],basis[2]-basis[0]
assert np.isclose(np.linalg.norm(dx),np.linalg.norm(dy)) and np.isclose(dx@dy,0)

def luminance(rgb):
    rgb = np.asarray(rgb)/255
    rgb = np.where(rgb <= .04045,rgb/12.92,((rgb+.055)/1.055)**2.4)
    return rgb@np.array([.2126,.7152,.0722])
for color in (neutral,blue,green,purple):
    rgb = [int(color[i:i+2],16) for i in (1,3,5)]
    assert 1.05/(luminance(rgb)+.05) >= 4.5

fig.savefig(root/'relative-position-triangle.svg',metadata={'Date':None})
fig.savefig(root/'relative-position-triangle-preview.png',dpi=120)
print('Exact vector closure, parallel axes, equal spatial scale, label clearance and contrast passed.')
