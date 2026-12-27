"""Regenerate only the seven unaccepted Chapter 3 realistic figure candidates.

Run from repository root: python tools/generate_chapter03_realistic_figures.py --previews PATH
The raster sprites contain no scientific information; coordinates and labels are vector layers.
"""
import argparse
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from check_graph_layout import check_graph_layout

OUT = Path('Chapter03/figures')
ASSETS = OUT/'illustrations'
plt.rcParams.update({'font.size': 20, 'svg.fonttype': 'path', 'svg.hashsalt': 'introphysics-ch3-realistic', 'figure.facecolor': 'white'})
blue = '#2166a5'
orange = '#b34d12'
gray = '#555555'
fs = 'large'
lw = 2
parser = argparse.ArgumentParser()
parser.add_argument('--previews', type=Path)
args = parser.parse_args()
if args.previews:
    args.previews.mkdir(parents=True, exist_ok=True)

def picture(ax, name, x, y, width, alpha=1, flip=False):
    """Anchor center of illustration at x and its lower edge at y, preserving pixel aspect."""
    img = plt.imread(ASSETS/f'{name}.png').copy()
    if flip:
        img = img[:, ::-1]
    img[:, :, 3] *= alpha
    p0 = ax.transData.transform((x, y))
    p1 = ax.transData.transform((x+width, y))
    pixel_width = abs(p1[0]-p0[0])
    pixel_height = pixel_width*img.shape[0]/img.shape[1]
    y1 = ax.transData.inverted().transform((p0[0], p0[1]+pixel_height))[1]
    ax.imshow(img, extent=(x-width/2, x+width/2, y, y1), aspect='auto', interpolation='antialiased', zorder=3)
    return y1

def scene(height=4, xlim=(0,10), ylim=None):
    fig = plt.figure(figsize=(10,height), dpi=120)
    ax = fig.add_subplot(111)
    fig.subplots_adjust(left=.04, right=.96, bottom=.08, top=.95)
    ax.set(xlim=xlim, ylim=ylim or (0,height))
    ax.axis('off')
    return fig, ax

def arrow(ax, x, y, dx, dy, color, label='', offset=.18):
    ax.annotate('', (x+dx,y+dy), (x,y), arrowprops=dict(arrowstyle='->', color=color, lw=lw, shrinkA=0, shrinkB=0), zorder=5)
    if label:
        ax.text(x+dx/2, y+dy/2+offset, label, ha='center', va='bottom', color=color, fontsize=fs)

def distance(ax, a, b, y, label):
    ax.annotate('', (b,y), (a,y), arrowprops=dict(arrowstyle='<->', color=gray, lw=lw, shrinkA=0, shrinkB=0))
    ax.text((a+b)/2,y+.13,label,ha='center',va='bottom',fontsize=fs)

def road(ax,y=1):
    ax.plot([.4,9.6],[y,y],color=gray,lw=lw)
    arrow(ax,4.5,.08,1,0,gray,r'$+x$',offset=.04)

def save(fig,name):
    check_graph_layout(fig)
    fig.savefig(OUT/f'{name}.svg',metadata={'Date':None})
    if args.previews:
        fig.savefig(args.previews/f'{name}-v1.2.06.01.png',dpi=150)
    plt.close(fig)

# Figure 3.3: one coordinate system and the original t, x, v and a convention.
fig, ax = scene(5.8, (-1.15,5.15),(-.85,5.15))
for times,y,label in [(range(3),3,'Forward trip'),(range(2,5),0,'Return trip')]:
    ax.plot([-.9,4.9],[y,y],color='#999999',lw=1.5)
    ax.text(-.9,y+1.65,label,fontsize=fs,weight='bold')
    for t in times:
        x=4*t-t*t
        v=4-2*t
        picture(ax,'cart',x,y,.82,.25+.75*t/4)
        ax.text(x,y-.28,fr'$t={t}$ s',ha='center',va='top',fontsize=fs)
        if v:
            arrow(ax,x,y+1.05,v*.18,0,blue,r'$v$',offset=.06)
        else:
            ax.text(x,y+1.17,r'$v=0$',ha='center',fontsize=fs,color=blue)
        arrow(ax,x,y+.52,-.55,0,orange,r'$a$',offset=.04)
ax.text(4.9,1.95,'East (+)',ha='right',fontsize=fs)
save(fig,'acceleration-direction')

# Figure 3.4: four schematic frames, not equal-distance/known intermediate times.
fig,ax=scene(3.6,(0,8.8),(-1.0,2.2))
arrow(ax,.1,0,8.4,0,gray)
ax.text(8.5,-.08,'East (+)',ha='right',va='top',fontsize=fs)
for x,opacity,name in [(7.2,.22,'horse-standing'),(5.5,.42,'horse-gathered'),(3.8,.68,'horse-extended'),(2.1,1,'horse-gathered')]:
    picture(ax,name,x,0,1.35 if name=='horse-standing' else 1.68,opacity)
ax.text(7.2,1.65,'Gate: $t=0$ s\n$v_i=0$',ha='center',fontsize=fs)
ax.text(2.1,1.65,'$t=1.80$ s\n$v_f=-15.0$ m/s',ha='center',fontsize=fs)
arrow(ax,2.1,1.4,-.9,0,blue)
ax.text(4.5,-.52,'Snapshots schematic; distance not specified',ha='center',va='top',fontsize=fs)
save(fig,'acceleration-example')

# Figure 3.6: braking aircraft still traveling forward.
fig,ax=scene()
road(ax)
for x,t,alpha in [(2,'$t=0$',.45),(8,'$t=40.0$ s',1)]:
    picture(ax,'plane',x,1,2.65,alpha)
    ax.text(x,.78,t,ha='center',va='top',fontsize=fs)
arrow(ax,2,2.23,1.5,0,blue,r'$v_i=70.0$ m/s')
ax.text(8,2.41,r'$v_f=?$',ha='center',color=blue,fontsize=fs)
arrow(ax,6.1,3.15,-2.2,0,orange,r'$a=-1.50$ m/s$^2$')
save(fig,'constant-accel')

# Figure 3.7: schematic accelerating dragster without displacement answer.
fig,ax=scene()
road(ax)
for x,alpha in [(1.5,.4),(3.3,.65),(8.2,1)]:
    picture(ax,'dragster',x,1,1.64,alpha)
ax.text(1.5,.78,'$t=0$',ha='center',va='top',fontsize=fs)
ax.text(8.2,.78,'$t=5.56$ s',ha='center',va='top',fontsize=fs)
ax.text(1.5,2.45,r'$v_i=0$',ha='center',color=blue,fontsize=fs)
arrow(ax,4,2.9,2,0,orange,r'$a=26.0$ m/s$^2$')
distance(ax,1.5,8.2,1.9,r'$\Delta x=?$')
save(fig,'displace-accel')

# Figure 3.8: entry and merge measured along the chosen +x direction.
fig,ax=scene()
road(ax)
for x,alpha in [(1.5,.45),(8.3,1)]:
    picture(ax,'car-blue',x,1,2.0,alpha)
ax.text(1.5,.78,'Entry',ha='center',va='top',fontsize=fs)
ax.text(8.3,.78,'Merge',ha='center',va='top',fontsize=fs)
arrow(ax,1.5,2.45,1.5,0,blue,r'$v_i=10.0$ m/s')
arrow(ax,5,3.15,2,0,orange,r'$a=2.00$ m/s$^2$')
distance(ax,1.5,8.3,2.05,'200 m')
ax.text(8.3,2.45,r'$t=?$',ha='center',fontsize=fs)
save(fig,'time-accel')

# Figure 3.9: common clock, distinct lanes, aligned centers at the later event.
fig,ax=scene(5.3)
for y,t,x1,x2 in [(3.25,'$t=0$',1.5,4.5),(1.0,'Same later time',8,8)]:
    ax.plot([.4,9.6],[y,y],color=gray,lw=lw)
    ax.plot([.4,9.6],[y+.64,y+.64],color='#aaaaaa',lw=1,ls='--')
    picture(ax,'car-blue',x1,y,1.48)
    picture(ax,'car-red',x2,y+.65,1.48)
    ax.text(.45,y-.12,t,va='top',fontsize=fs)
ax.plot([8,8],[.96,2.35],ls=':',color=gray,lw=lw,zorder=4)
ax.text(7.5,.55,r'$x_1=x_2$',ha='center',fontsize=fs)
ax.text(7.0,4.9,'Car 2: constant velocity',ha='center',color='#a62222',fontsize=fs)
ax.text(5.2,2.6,'Car 1: constant acceleration',ha='center',color=blue,fontsize=fs)
arrow(ax,8.5,.12,1,0,gray,r'$+x$',offset=.04)
save(fig,'two-body-pursuit')

# Figure 3.10: preserve exact roof/ground positions and pre-impact ball positions.
fig,ax=scene(6,(2.5,9.6),(-112,12))
building=plt.imread(ASSETS/'building.png')
height_px = abs(ax.transData.transform((0,0))[1]-ax.transData.transform((0,-98))[1])
width_data = height_px*building.shape[1]/building.shape[0]/(ax.transData.transform((1,0))[0]-ax.transData.transform((0,0))[0])
ax.imshow(building,extent=(3.7-width_data/2,3.7+width_data/2,-98,0),aspect='auto',interpolation='antialiased',zorder=2)
ax.plot([3.7+width_data/2,5.4],[0,0],color=gray,lw=1,ls=':')
ax.plot([.5,9.5],[-98,-98],color=gray,lw=lw)
ax.text(5,-100,'Ground',ha='center',va='top',fontsize=fs)
arrow(ax,8.8,-98,0,106,gray)
ax.text(9.0,7,r'$+y$',ha='left',va='center',fontsize=fs)
ax.text(8.5,0,'0',ha='right',va='center',fontsize=fs)
ax.text(8.5,-98,'−98 m',ha='right',va='bottom',fontsize=fs)
for t in range(4):
    y=-4.9*t-.5*9.81*t*t
    # Shaded sphere, constant apparent size; its measured center is at y.
    alpha=.4+.2*t
    ax.scatter([5.4],[y],s=155,color='#164675',alpha=alpha,zorder=4)
    ax.scatter([5.38],[y+0.45],s=48,color='#83b7de',alpha=alpha,zorder=5)
    ax.text(5.8,y,f'{t} s',va='center',fontsize=fs)
arrow(ax,4.7,0,0,-10,blue)
ax.text(4.5,6,r'$v_i=-4.9$ m/s',ha='center',color=blue,fontsize=fs)
arrow(ax,7.3,-35,0,-23,orange)
ax.text(7.5,-58,r'$g$',ha='left',va='center',color=orange,fontsize=fs)
save(fig,'free-fall-ball')
