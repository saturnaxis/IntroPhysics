"""Generate the printable projectile velocity diagram from ideal kinematics."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import FancyArrowPatch

rcParams.update({'font.size': 20, 'svg.hashsalt': 'introphysics-4.7'})
g = 9.8
vx = 14.0
vy0 = 14.7
t = np.linspace(0, 2*vy0/g, 7)
x = vx*t
y = vy0*t - g*t**2/2
vy = vy0-g*t
scale = .275
acc_scale = .3125
assert np.allclose(np.diff(t), .5)
assert np.allclose(np.diff(x), 7)
assert np.allclose(np.diff(vy), -g*.5)
assert np.isclose(vy[3], 0) and np.isclose(y[-1], 0)
assert np.allclose(y, y[::-1])

fig = plt.figure(figsize=(10,5),dpi=120,facecolor='white')
ax = fig.add_subplot(111)
fig.subplots_adjust(left=.035,right=.985,bottom=.06,top=.86)
ax.set_aspect('equal')
ax.set_xlim(-3,48)
ax.set_ylim(-5,16)
ax.axis('off')
colors = {'vx':'#23763b','vy':'#205b9b','v':'#b54b10','a':'#81258e'}

def arrow(start, delta, color, style='-', lw=2.5):
    end = np.asarray(start)+np.asarray(delta)
    assert -3 <= end[0] <= 48 and -5 <= end[1] <= 16
    patch = FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=17,
                            shrinkA=0,shrinkB=0,color=color,lw=lw,linestyle=style,zorder=4)
    ax.add_patch(patch)
    return patch

u = np.linspace(0,t[-1],301)
ax.plot(vx*u,vy0*u-g*u*u/2,'--',color='#aaaaaa',lw=1.5,zorder=1)
ax.plot([0,45],[0,0],color='#555555',lw=1)
arrow((0,0),(0,13),'#333333',lw=1.3)
arrow((45,0),(1.5,0),'#333333',lw=1.3)
ax.text(-.6,13.4,'$y$',ha='right',fontsize='large')
ax.text(46.2,.5,'$x$',fontsize='large')
ax.text(-1.5,-.1,'$O$',ha='right',fontsize='large')
for X,Y,V in zip(x,y,vy):
    p = np.array([X,Y])
    arrow(p,(scale*vx,0),colors['vx'])
    if abs(V)>1e-10:
        arrow(p,(0,scale*V),colors['vy'])
        arrow(p,(scale*vx,scale*V),colors['v'])
        ax.plot([X+scale*vx,X+scale*vx],[Y,Y+scale*V],':',color='#999999',lw=1)
        ax.plot([X,X+scale*vx],[Y+scale*V,Y+scale*V],':',color='#999999',lw=1)
    arrow(p+np.array([-.85,0]),(0,-acc_scale*g),colors['a'],style='--',lw=2.2)
ax.scatter(x,y,s=80,color='#222222',zorder=5)
ax.text(x[3],y[3]+1.05,r'$v_y=0$',ha='center',color=colors['vy'],fontsize='large')
ax.text(21,-4.1,'Equal time intervals',ha='center',fontsize='large',color='#444444')
from matplotlib.lines import Line2D
handles = [Line2D([0],[0],color=colors[k],lw=2,linestyle='--' if k=='a' else '-',label=label) for k,label in [('vx',r'$v_x$ constant'),('vy',r'$v_y$'),('v',r'$\vec{v}$'),('a',r'$\vec{a}$ downward')]]
fig.legend(handles=handles,loc='upper center',bbox_to_anchor=(.5,.98),ncol=4,frameon=False,fontsize=19,columnspacing=1.1,handlelength=1.3)
fig.canvas.draw()
renderer=fig.canvas.get_renderer()
boxes=[a.get_window_extent(renderer) for a in ax.texts]
assert all(fig.bbox.contains(b.x0,b.y0) and fig.bbox.contains(b.x1,b.y1) for b in boxes)
assert not any(a.overlaps(b) for i,a in enumerate(boxes) for b in boxes[i+1:])
out=Path(__file__).resolve().parents[1]/'Chapter04'/'figures'
fig.savefig(out/'projectile-velocity-components.svg',metadata={'Date':None})
fig.savefig(out/'projectile-velocity-components-preview.png',dpi=120)
print('Physics, vector endpoints and annotation bounds passed.')
