"""Figure 4.8: realistic assets with independently calculated scientific overlay."""
from pathlib import Path
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import Arc

rcParams.update({'font.size': 20})
rcParams.update({'svg.hashsalt': 'chapter04-fireworks-layered'})
out = Path(__file__).resolve().parents[1]/'Chapter04/figures'
landscape = Image.open(out/'fireworks-landscape.png').convert('RGB')
burst = Image.open(out/'fireworks-burst.png')
assert landscape.size == (1774, 887) and burst.size == (1536, 1024)
assert burst.mode == 'RGBA' and burst.getchannel('A').getextrema()[0] == 0

# Physical geometry is derived only from the worked-example givens.
g, v0, theta = 9.81, 70, np.radians(75)
vx, vy = v0*np.cos(theta), v0*np.sin(theta)
t = np.linspace(0, vy/g, 301)
x, y = vx*t, vy*t-g*t**2/2
X, Y = x[-1], y[-1]
assert np.isclose(vy-g*t[-1], 0) and vx > 0
assert np.all(np.diff(y) > 0)
assert np.isclose(np.degrees(np.arctan2(vy, vx)), 75)

# Calibrate the flat ground datum to the visible tree/field boundary, row 816.
# Preserve one world-to-pixel scale in both directions; the artwork is illustrative.
horizon = 816
top = Y+58
metres_per_pixel = top/horizon
left = -158
right = left+landscape.width*metres_per_pixel
bottom = -(landscape.height-horizon)*metres_per_pixel
fig = plt.figure(figsize=(10,5),dpi=120)
ax = fig.add_subplot(111)
fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
ax.set_aspect('equal')
ax.set_xlim(left,right)
ax.set_ylim(bottom,top)
ax.axis('off')
ax.imshow(landscape,extent=(left,right,bottom,top),zorder=0)

# The bright ignition point in the transparent asset is at pixel (768, 507).
# Its illustrative size does not represent the physical shell or blast radius.
bx, by = 768, 507
burst_scale = .115
extent = (X-bx*burst_scale,X+(burst.width-bx)*burst_scale,Y-(burst.height-by)*burst_scale,Y+by*burst_scale)
ax.imshow(burst,extent=extent,zorder=2)

white, cyan, green, neutral = '#ffffff', '#a9e5ff', '#adffb2', '#e6edf6'
ax.plot(x,y,'--',color='#d1dce9',lw=1.8,alpha=.8,zorder=3)
axis_props = dict(arrowstyle='->',lw=1.6,color=white,shrinkA=0,shrinkB=0)
ax.annotate('',(0,top-18),(0,0),arrowprops=axis_props,zorder=4)
ax.annotate('',(right-30,0),(0,0),arrowprops=axis_props,zorder=4)
ax.scatter([0],[0],s=36,color=white,zorder=5)
ax.text(-9,top-18,'$y$',ha='right',va='center',color=white)
ax.text(right-24,0,'$x$',va='center',color=white)
ax.text(-9,-5,'$O$',ha='right',va='top',color=white)

# Both velocities use the same arrow scale (1.45 s); no numerical answer is displayed.
velocity_scale = 1.45
V0 = velocity_scale*np.array([vx,vy])
Va = velocity_scale*np.array([vx,0])
assert np.isclose(np.linalg.norm(Va)/np.linalg.norm(V0),vx/v0)
assert np.isclose(np.degrees(np.arctan2(V0[1],V0[0])),75)
ax.annotate('',V0,(0,0),arrowprops=dict(arrowstyle='-|>',color=cyan,lw=2.6,mutation_scale=18,shrinkA=0,shrinkB=0),zorder=5)
ax.add_patch(Arc((0,0),70,70,theta1=0,theta2=75,color=cyan,lw=1.7,zorder=5))
ax.text(40,17,r'$75^\circ$',color=cyan,fontsize=18)
ax.text(-12,76,r'$v_0=70\ \mathrm{m/s}$',ha='right',color=cyan,fontsize=18)
ax.annotate('',(X+Va[0],Y),(X,Y),arrowprops=dict(arrowstyle='-|>',color=green,lw=2.6,mutation_scale=18,shrinkA=0,shrinkB=0),zorder=6)
ax.text(X+Va[0]+12,Y+8,r'$v_x\ne 0$',color=green,fontsize=18)
ax.text(X,Y+30,'Fuse ignites at apex',ha='center',color=white,fontsize=19)
ax.text(X+Va[0]+12,Y-24,r'$v_y=0$',color=cyan,fontsize=18)

# Symbolic height, not the calculated answer.
height_x = X+155
ax.plot([X+Va[0]+4,height_x],[Y,Y],':',color=neutral,lw=1.3,zorder=3)
ax.annotate('',(height_x,Y),(height_x,0),arrowprops=dict(arrowstyle='<->',color=neutral,lw=1.6,shrinkA=0,shrinkB=0),zorder=4)
ax.text(height_x+12,Y/2,'$h$',va='center',color=white)
ax.text(height_x+8,-12,'Ground level',ha='center',va='center',fontsize=16,color=white)

fig.canvas.draw()
renderer = fig.canvas.get_renderer()
boxes = [a.get_window_extent(renderer) for a in ax.texts if a.get_text()]
assert all(fig.bbox.contains(*b.p0) and fig.bbox.contains(*b.p1) for b in boxes)
assert not any(a.overlaps(b) for i,a in enumerate(boxes) for b in boxes[i+1:])
assert np.isclose(np.diff(ax.get_xlim())[0]/np.diff(ax.get_ylim())[0],2)
assert np.allclose(ax.transData.transform((1,1))-ax.transData.transform((0,0)),[1200/(right-left)]*2)
# Conservative label/background contrast check over each complete text bounding box.
def luminance(rgb):
    rgb = np.asarray(rgb)/255
    linear = np.where(rgb <= .04045,rgb/12.92,((rgb+.055)/1.055)**2.4)
    return linear @ np.array([.2126,.7152,.0722])

from matplotlib.colors import to_rgb
background_luminance = luminance(np.asarray(landscape))
label_contrasts = []
for artist, box in zip([a for a in ax.texts if a.get_text()],boxes):
    xx0, yy0 = ax.transData.inverted().transform(box.p0)
    xx1, yy1 = ax.transData.inverted().transform(box.p1)
    i0, i1 = int((xx0-left)/metres_per_pixel), int(np.ceil((xx1-left)/metres_per_pixel))
    j0, j1 = int((top-yy1)/metres_per_pixel), int(np.ceil((top-yy0)/metres_per_pixel))
    fg = luminance(np.array(to_rgb(artist.get_color()))*255)
    bg = background_luminance[j0:j1,i0:i1]
    label_contrasts.append(float(np.min((np.maximum(fg,bg)+.05)/(np.minimum(fg,bg)+.05))))
assert min(label_contrasts) >= 4.5
print(f'Minimum label/background contrast: {min(label_contrasts):.2f}:1')
fig.savefig(out/'fireworks-layered.svg',metadata={'Date':None})
fig.savefig(out/'fireworks-layered-preview.png')
print('Physical geometry, common velocity scale, equal spatial scaling, and text clearance passed.')
