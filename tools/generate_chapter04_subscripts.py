"""Figure 4.13: separate realistic assets and exact relative-velocity overlay."""
from pathlib import Path
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import FancyArrowPatch, Rectangle

rcParams.update({'font.size': 20})
rcParams.update({'svg.hashsalt': 'reference-subscript-chain'})
root = Path(__file__).resolve().parents[1]/'Chapter04/figures'
background = Image.open(root/'reference-frame-trackside.png').convert('RGB')
train = Image.open(root/'reference-frame-train.png')
person = Image.open(root/'reference-frame-person.png')
assert train.mode == person.mode == 'RGBA'
assert train.getchannel('A').getextrema() == person.getchannel('A').getextrema() == (0,255)

# East is positive; arrow lengths share a single display scale.
v_PT, v_TE = -2, 10
v_PE = v_PT+v_TE
scale = .36
blue, green, ink = '#174d91', '#17632d', '#222222'
fig = plt.figure(figsize=(10,7.1),dpi=120)
ax = fig.add_subplot(211)
ax.set_position([.015,.35,.97,.64])
ax.set(xlim=(0,10),ylim=(-.77,4))
ax.set_aspect('equal')
ax.axis('off')
ax.imshow(background,extent=(0,10,0,4),zorder=0)

# Calibrate the train wheel bottoms to the visible rail and the person's feet
# to the carriage floor. Preserve each asset's aspect ratio.
train_width = 9.2
train_scale = train_width/train.width
train_bottom = .54-(train.height-644)*train_scale
train_top = train_bottom+train.height*train_scale
floor = train_bottom+(train.height-490)*train_scale
ax.imshow(train,extent=(.4,9.6,train_bottom,train_top),zorder=1)
person_height = 1.05
person_width = person_height*person.width/person.height
px = 5.45
ax.imshow(person,extent=(px-person_width/2,px+person_width/2,floor,floor+person_height),zorder=2)

arrows = []
labels = []
def velocity_arrow(x,y,v,color):
    end = x+scale*v
    arrow = FancyArrowPatch((x,y),(end,y),arrowstyle='-|>',mutation_scale=18,linewidth=2.7,color=color,shrinkA=0,shrinkB=0,zorder=5)
    ax.add_patch(arrow)
    arrows.append((x,end,y,v,arrow))
    return end

def label(x,y,s,color=ink,fontsize=18,**kwargs):
    obj = ax.text(x,y,s,ha='center',va='center',color=color,fontsize=fontsize,zorder=6,**kwargs)
    labels.append(obj)
    return obj

# Train velocity on sky; person velocity on an unobtrusive light inset
# next to the walker; Earth-frame velocity on the stationary ground band.
velocity_arrow(3.2,3.14,v_TE,blue)
label(5,3.55,r'Train relative to Earth: $\vec{\mathrm{v}}_{TE}=10\ \mathrm{m/s}\,\hat{i}$',blue)
ax.add_patch(Rectangle((2.18,1.43),2.85,.99,facecolor='#ffffff',alpha=.94,edgecolor='none',zorder=4))
velocity_arrow(4.91,1.63,v_PT,blue)
label(3.61,2.28,'Person relative to train',blue,15)
label(3.61,1.94,r'$\vec{\mathrm{v}}_{PT}=-2\ \mathrm{m/s}\,\hat{i}$',blue,17)
label(.94,-.37,'Earth (ground)',fontsize=15)
velocity_arrow(4.1,-.56,v_PE,blue)
label(5.54,-.24,r'Person relative to Earth: $\vec{\mathrm{v}}_{PE}=8\ \mathrm{m/s}\,\hat{i}$',blue,17)
label(9.23,-.38,'East (+)',fontsize=16)

# Retain the original notation and color coding; the shared T subscripts
# are linked by a right-angle segmented U, not an arc.
eq = fig.add_subplot(212)
eq.set_position([.015,.015,.97,.33])
eq.set(xlim=(0,10),ylim=(0,2.4))
eq.axis('off')
eq_labels = []
for x,first,last in [(1.8,'P','E'),(5.0,'P','T'),(8.1,'T','E')]:
    eq_labels.append(eq.text(x,1.43,r'$\vec{\mathrm{v}}$',fontsize=42,ha='center',va='center',color=ink))
    eq_labels.append(eq.text(x+.29,1.00,first,fontsize=25,ha='left',va='center',color=green if first=='T' else blue))
    eq_labels.append(eq.text(x+.62,1.00,last,fontsize=25,ha='left',va='center',color=green if last=='T' else blue))
eq_labels.append(eq.text(3.65,1.43,'=',fontsize=32,ha='center',va='center',color=ink))
eq_labels.append(eq.text(6.75,1.43,'+',fontsize=32,ha='center',va='center',color=ink))
# Use the rendered glyph centers to align the vertical legs exactly.
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
T1,T2 = eq_labels[5],eq_labels[7]
def glyph_anchor(text):
    box = text.get_window_extent(renderer)
    return eq.transData.inverted().transform(((box.x0+box.x1)/2,box.y0))
x1,y1 = glyph_anchor(T1)
x2,y2 = glyph_anchor(T2)
u_y = .42
eq.plot([x1,x1,x2,x2],[y1-.06,u_y,u_y,y2-.06],color=green,lw=2,solid_capstyle='butt')
eq_labels.append(eq.text((x1+x2)/2,.12,'Intermediate frame (train)',fontsize=17,ha='center',va='center',color=green))
eq_labels.append(eq.text(5,2.14,'P: person     T: train     E: Earth',ha='center',va='center',color=ink))

# Geometry, contrast and rendered text clearance checks.
assert v_PE == 8 and v_PT < 0 < v_TE
assert np.allclose([end-x for x,end,y,v,a in arrows],scale*np.array([v_TE,v_PT,v_PE]))
assert x1 < x2 and u_y < min(y1,y2)
assert floor+person_height < train_top and train_bottom < floor
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
for axis,texts in [(ax,labels),(eq,eq_labels)]:
    boxes = [t.get_window_extent(renderer) for t in texts]
    for i,box in enumerate(boxes):
        assert fig.bbox.contains(box.x0,box.y0) and fig.bbox.contains(box.x1,box.y1), (i,box)
        for other in boxes[i+1:]:
            assert not box.overlaps(other), (i,box,other)
for x,end,y,v,a in arrows:
    assert 0 < min(x,end) < max(x,end) < 10 and -.77 < y < 4
    arrow_box = a.get_window_extent(renderer)
    assert not any(arrow_box.overlaps(t.get_window_extent(renderer)) for t in labels)
# WCAG-style contrast checks against the darkest sky sample in the
# annotation zone and the darkest possible 94%-opaque white inset.
def luminance(rgb):
    rgb = np.asarray(rgb)/255
    rgb = np.where(rgb <= .04045,rgb/12.92,((rgb+.055)/1.055)**2.4)
    return rgb @ np.array([.2126,.7152,.0722])
sky = np.asarray(background)[0:200,350:1650,:]
blue_l = luminance([23,77,145])
green_l = luminance([23,99,45])
assert (luminance(sky).min()+.05)/(blue_l+.05) >= 4.5
assert (luminance([239,239,239])+.05)/(blue_l+.05) >= 4.5
assert 1.05/(green_l+.05) >= 4.5
fig.savefig(root/'reference-frame-subscripts.svg',metadata={'Date':None})
fig.savefig(root/'reference-frame-subscripts-preview.png',dpi=120)
print('Relative velocity, common arrow scale, asset alignment, U-link and text bounds passed.')
