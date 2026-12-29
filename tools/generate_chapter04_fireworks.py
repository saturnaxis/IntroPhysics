"""Figure 4.8: ideal shell trajectory up to the fuse event."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import Rectangle, Arc

rcParams.update({'font.size': 20})
rcParams.update({'svg.hashsalt': 'chapter04-fireworks'})
g, v0, theta = 9.81, 70, np.radians(75)
vx, vy = v0*np.cos(theta), v0*np.sin(theta)
t = np.linspace(0, vy/g, 201)
x, y = vx*t, vy*t-g*t**2/2
X, Y = x[-1], y[-1]
assert np.isclose(vy-g*t[-1], 0) and vx > 0
fig = plt.figure(figsize=(10,5),dpi=120)
ax = fig.add_subplot(111)
ax.set_aspect('equal')
ax.set_xlim(-90, X+210)
ax.set_ylim(-22,Y+55)
ax.axis('off')
ax.add_patch(Rectangle((-90,-22),X+300,22,color='#dce5d5'))
ax.plot([-90,X+210],[0,0],color='#52634c',lw=2)
ax.annotate('',(0,Y+40),(0,0),arrowprops=dict(arrowstyle='->',lw=1.6,color='#333333'))
ax.annotate('',(X+180,0),(0,0),arrowprops=dict(arrowstyle='->',lw=1.6,color='#333333'))
ax.text(-10,Y+40,'$y$',ha='right',va='center')
ax.text(X+183,0,'$x$',va='center')
ax.text(-10,-8,'$O$',ha='right',va='top')
ax.plot(x,y,'--',color='#687783',lw=2)
ax.scatter([0,X],[0,Y],s=65,color='#263747',zorder=5)
ax.annotate('',(55*np.cos(theta),55*np.sin(theta)),(0,0),arrowprops=dict(arrowstyle='-|>',color='#205b9b',lw=2.5,mutation_scale=17))
ax.add_patch(Arc((0,0),70,70,theta1=0,theta2=75,color='#205b9b',lw=1.5))
ax.text(39,19,r'$75^\circ$',color='#205b9b',fontsize=16)
ax.text(-12,67,r'$v_0=70\ \mathrm{m/s}$',ha='right',color='#205b9b',fontsize=16)
ax.annotate('',(X+65,Y),(X,Y),arrowprops=dict(arrowstyle='-|>',color='#23763b',lw=2.5,mutation_scale=17))
ax.text(X+32,Y+8,r'$v_x\ne 0$',ha='center',color='#23763b',fontsize=16)
ax.text(X,Y+31,'Fuse ignites at apex',ha='center',fontsize=17)
ax.text(X+80,Y-22,r'$v_y=0$',color='#205b9b',fontsize=16)
ax.plot([X,X+145],[Y,Y],':',color='#777777',lw=1)
ax.annotate('',(X+145,Y),(X+145,0),arrowprops=dict(arrowstyle='<->',color='#555555',lw=1.5))
ax.text(X+155,Y/2,'$h$',va='center')
ax.text(X+75,-12,'Ground level',ha='center',va='center',fontsize=15,color='#384634')
fig.subplots_adjust(left=.025,right=.975,bottom=.04,top=.96)
fig.canvas.draw()
renderer=fig.canvas.get_renderer()
boxes=[a.get_window_extent(renderer) for a in ax.texts if a.get_text()]
assert all(fig.bbox.contains(*b.p0) and fig.bbox.contains(*b.p1) for b in boxes)
assert not any(a.overlaps(b) for i,a in enumerate(boxes) for b in boxes[i+1:])
out=Path(__file__).resolve().parents[1]/'Chapter04/figures'
fig.savefig(out/'fireworks-apex.svg',metadata={'Date':None})
fig.savefig(out/'fireworks-apex-preview.png')
