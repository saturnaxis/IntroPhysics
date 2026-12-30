"""Figure 4.16: layered aerial illustration and exact velocity triangle."""
from pathlib import Path
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyArrowPatch, Arc
from matplotlib.transforms import Affine2D, Bbox

rcParams.update({'font.size': 20})
rcParams.update({'svg.hashsalt': 'plane-wind-layered'})
out = Path(__file__).resolve().parents[1] / 'Chapter04/figures'
landscape = Image.open(out / 'plane-wind-landscape.png').convert('RGB')
aircraft = Image.open(out / 'plane-wind-airplane.png')
assert aircraft.mode == 'RGBA' and aircraft.getchannel('A').getextrema() [0] == 0 and aircraft.getchannel('A').getextrema()[1] >= 250

# East is +x, north is +y. Use full precision for all drawn geometry.
wind = -90 * np.ones(2) / np.sqrt(2)
plane = np.array([-wind[0], np.sqrt(300**2 - wind[0]**2)])
ground = plane + wind
heading = np.degrees(np.arctan2(plane[0], plane[1]))
assert np.isclose(np.linalg.norm(plane), 300)
assert np.isclose(np.linalg.norm(wind), 90)
assert np.all(wind < 0) and np.isclose(ground[0], 0) and ground[1] > 0
assert np.allclose(ground - plane, wind)
assert 0 < heading < 45

fig = plt.figure(figsize=(7.5, 8.7), dpi=120)
ax = fig.add_subplot(111)
fig.subplots_adjust(left=.02, right=.98, bottom=.02, top=.98)
ax.set_aspect('equal')
xmin, xmax, ymin, ymax = -145, 185, -72, 325
ax.set(xlim=(xmin, xmax), ylim=(ymin, ymax))
ax.axis('off')

# Preserve the original landscape aspect ratio; the axes crop the photograph.
cx, cy = (xmin+xmax)/2, (ymin+ymax)/2
height = max(ymax-ymin, (xmax-xmin)*landscape.height/landscape.width)
width = height * landscape.width/landscape.height
ax.imshow(landscape, extent=(cx-width/2,cx+width/2,cy-height/2,cy+height/2), zorder=0)
# A light neutral veil preserves landscape context while increasing contrast.
ax.add_patch(plt.Rectangle((xmin,ymin),xmax-xmin,ymax-ymin,facecolor='white',alpha=.80,edgecolor='none',zorder=1))

# Place the aircraft nose at the common vector origin. Rotate its north-up
# longitudinal axis clockwise by the actual heading, never the ground track.
left, top, right, bottom = aircraft.getchannel('A').point(lambda a: 255 if a >= 128 else 0).getbbox()
size = 55/(bottom-top)
mid = (left+right)/2
extent = (-mid*size,(aircraft.width-mid)*size,-(aircraft.height-top)*size,top*size)
rotation = Affine2D().rotate_deg(-heading)
ax.imshow(aircraft, extent=extent, transform=rotation+ax.transData,zorder=3)
nose = rotation.transform((0,0))
fwd = rotation.transform((0,1))-nose
assert np.allclose(fwd, plane/np.linalg.norm(plane))

blue,green,purple,ink = '#174d91','#17632d','#762080','#222222'
arrows, labels = [], []

def arrow(start,end,color,lw=3.0,head=19):
    patch = FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=head,linewidth=lw,color=color,shrinkA=0,shrinkB=0,zorder=5)
    ax.add_patch(patch)
    arrows.append((np.array(start),np.array(end),patch,lw))

def label(x,y,value,color=ink,ha='center',va='center',fontsize=22):
    t = ax.text(x,y,value,color=color,ha=ha,va=va,fontsize=fontsize,zorder=6)
    labels.append(t)
    return t

# A single spatial scale for all three velocity vectors, in km/h.
arrow((0,0),plane,blue)
arrow(plane,ground,green)
arrow((0,0),ground,purple)
label(80,155,r'$\vec{\rm v}_{PA}$',blue)
label(2,311,r'$\vec{\rm v}_{AG}$',green,ha='right')
label(-16,153,r'$\vec{\rm v}_{PG}$',purple,ha='right')

# Draw the heading angle at the common origin, inside the actual wedge.
radius = 93
ax.add_patch(Arc((0,0),2*radius,2*radius,theta1=90-heading,theta2=90,color=ink,lw=1.6,zorder=5))
theta_mid = np.radians(90-heading/2)
theta_position = 121*np.array([np.cos(theta_mid), np.sin(theta_mid)])
label(*theta_position,r'$\theta$',fontsize=20)

# Given wind bearing: 45 degrees south of west, measured at the wind tail.
ax.plot([plane[0]-95,plane[0]],[plane[1],plane[1]],color=ink,lw=1.4,ls='--',alpha=.8,zorder=4)
wind_radius = 44
ax.add_patch(Arc(plane,2*wind_radius,2*wind_radius,theta1=180,theta2=225,color=ink,lw=1.6,zorder=5))
label(*(plane+68*np.array([np.cos(np.radians(202.5)),np.sin(np.radians(202.5))])),r'$45^\circ$',fontsize=20)

# Compass is independent of the velocity scale.
c = np.array([-95.,235.])
for direction,letter in [(np.array([0,1]),'N'),(np.array([1,0]),'E'),(np.array([0,-1]),'S'),(np.array([-1,0]),'W')]:
    arrow(c,c+22*direction,ink,1.5,12)
    label(*(c+31*direction),letter,fontsize=15)

# Check glyph bounding boxes, vector clearance, angle placement, and contrast.
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
boxes = [t.get_window_extent(renderer) for t in labels]
for i,box in enumerate(boxes):
    assert ax.bbox.contains(box.x0,box.y0) and ax.bbox.contains(box.x1,box.y1)
    assert not any(box.overlaps(other) for other in boxes[i+1:])
    for start,end,patch,lw in arrows:
        line = ax.transData.transform(np.linspace(start,end,800))
        m = lw*fig.dpi/72/2+2
        expanded = Bbox.from_extents(box.x0-m,box.y0-m,box.x1+m,box.y1+m)
        assert not any(expanded.contains(*xy) for xy in line), (labels[i].get_text(),start,end)
# The full theta glyph lies inside the angular sector; beyond the arc.
theta_corners = ax.transData.inverted().transform(boxes[3].corners())
theta_angles = np.degrees(np.arctan2(theta_corners[:,1],theta_corners[:,0]))
assert np.all((theta_angles > 90-heading) & (theta_angles < 90))
assert np.all(np.linalg.norm(theta_corners,axis=1)>radius)
basis = ax.transData.transform([[0,0],[1,0],[0,1]])
assert np.isclose(np.linalg.norm(basis[1]-basis[0]),np.linalg.norm(basis[2]-basis[0]))

def luminance(rgb):
    a = np.asarray(rgb)
    return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4) @ np.array([.2126,.7152,.0722])
# The veil guarantees a minimum background brightness of 0.80 even for black.
for color in (blue,green,purple,ink):
    assert (luminance([.8,.8,.8])+.05)/(luminance(to_rgb(color))+.05) >= 4.5
fig.savefig(out/'plane-wind-relative-velocity.svg',metadata={'Date':None})
fig.savefig(out/'plane-wind-relative-velocity-preview.png',dpi=120)
print('Velocity geometry, aircraft heading, angle sector, label clearance and contrast passed.')
