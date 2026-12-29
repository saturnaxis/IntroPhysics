"""Animate Figure 4.7; velocity and acceleration use distinct fixed scales."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import FancyArrowPatch
from matplotlib.lines import Line2D

rcParams.update({'font.size': 20})
g, vx, vy0 = 9.8, 14., 14.7
scale, acc_scale = .275, .3125
colors = {'vx':'#23763b','vy':'#205b9b','v':'#b54b10','a':'#81258e'}
T = 2*vy0/g
samples = np.linspace(0,T,7)
u = np.linspace(0,T,301)
fig = plt.figure(figsize=(10,5),dpi=120,facecolor='white')
ax = fig.add_subplot(111)
fig.subplots_adjust(left=.035,right=.985,bottom=.06,top=.86)
ax.set_aspect('equal')
ax.set(xlim=(-3,48),ylim=(-5,16))
ax.axis('off')
ax.plot(vx*u,vy0*u-g*u*u/2,'--',color='#b0b0b0',lw=1.3,zorder=1)
ax.annotate('',(46.5,0),(0,0),arrowprops={'arrowstyle':'->','color':'#444444'})
ax.annotate('',(0,13),(0,0),arrowprops={'arrowstyle':'->','color':'#444444'})
ax.text(-.6,13.4,'$y$',ha='right')
ax.text(46.2,.5,'$x$')
ax.text(-1.5,-.1,'$O$',ha='right')
ax.text(21,-4.1,'Equal time intervals',ha='center',fontsize='large',color='#444444')
handles = [Line2D([0],[0],color=colors[k],lw=2,linestyle='--' if k=='a' else '-',label=label) for k,label in [('vx',r'$v_x$ constant'),('vy',r'$v_y$'),('v',r'$\vec{v}$'),('a',r'$\vec{a}$ downward')]]
fig.legend(handles=handles,loc='upper center',bbox_to_anchor=(.5,.98),ncol=4,frameon=False,fontsize=19,columnspacing=1.1,handlelength=1.3)
trail = ax.scatter([],[],s=35,color='#999999',zorder=2)
ball = ax.scatter([],[],s=80,color='#222222',zorder=6)
arrows = {}
for k in colors:
    patch = FancyArrowPatch((0,0),(1,0),arrowstyle='-|>',mutation_scale=17,shrinkA=0,shrinkB=0,color=colors[k],lw=3 if k=='vx' else 2.5,linestyle='--' if k=='a' else '-',zorder=4 if k=='vx' else 5)
    ax.add_patch(patch)
    arrows[k] = patch
apex = ax.text(21,13.5,r'$v_y=0,\quad \vec{v}=v_x\hat{i}$',ha='center',fontsize='large',color=colors['vy'])

def update(t):
    p = np.array([vx*t,vy0*t-g*t*t/2])
    v = vy0-g*t
    at_apex = abs(v)<1e-9
    deltas = {'vx':np.array([scale*vx,0]),'vy':np.array([0,scale*v]),'v':np.array([scale*vx,scale*v]),'a':np.array([0,-acc_scale*g])}
    assert np.allclose(deltas['v'],deltas['vx']+deltas['vy'])
    assert np.isclose(np.linalg.norm(deltas['a']),acc_scale*g)
    for k,patch in arrows.items():
        start = p+np.array([-.85,0]) if k=='a' else p
        end = start+deltas[k]
        assert -3<end[0]<48 and -5<end[1]<16
        patch.set_positions(start,end)
        patch.set_visible(k!='vy' or not at_apex)
        patch.set_linestyle('--' if k=='a' or (k=='v' and at_apex) else '-')
    apex.set_visible(at_apex)
    ball.set_offsets([p])
    s = samples[samples<=t+1e-9]
    trail.set_offsets(np.column_stack((vx*s,vy0*s-g*s*s/2)))
    return list(arrows.values())+[ball,trail,apex]

out = Path(__file__).resolve().parents[1]/'Chapter04'/'figures'
frames = np.r_[np.zeros(10),np.linspace(0,T/2,31),np.full(8,T/2),np.linspace(T/2,T,31)[1:],np.full(12,T)]
for t in np.unique(frames):
    update(t)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    boxes = [a.get_window_extent(renderer) for a in ax.texts if a.get_visible() and a.get_text()]
    assert all(fig.bbox.contains(b.x0,b.y0) and fig.bbox.contains(b.x1,b.y1) for b in boxes)
    assert not any(a.overlaps(b) for i,a in enumerate(boxes) for b in boxes[i+1:])
    for patch in arrows.values():
        if patch.get_visible():
            b = patch.get_window_extent(renderer)
            assert not any(b.overlaps(a) for a in boxes)
for name,t in [('release',0),('apex',T/2),('landing',T)]:
    update(t)
    fig.savefig(out/f'projectile-animation-{name}.png',dpi=120)
anim = FuncAnimation(fig,update,frames=frames,interval=100,blit=False,repeat=True)
anim.save(out/'projectile-velocity-animation.gif',writer=PillowWriter(fps=10),dpi=120)
print(f'Validated {len(np.unique(frames))} motion states; {len(frames)} playback frames.')
