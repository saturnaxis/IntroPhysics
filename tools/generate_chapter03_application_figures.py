"""Original application schematics; run from repository root. No solution values in problem art."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle
from check_graph_layout import check_graph_layout
plt.rcParams.update({'font.size':20,'svg.fonttype':'path','svg.hashsalt':'introphysics-ch3-applications','figure.facecolor':'white'})
OUT=Path('Chapter03/figures'); blue='#2166a5'; orange='#b34d12'; lw=2

def scene(height=4):
    fig=plt.figure(figsize=(10,height),dpi=120); ax=fig.add_subplot(111)
    fig.subplots_adjust(left=.04,right=.96,bottom=.08,top=.95)
    ax.set(xlim=(0,10),ylim=(0,height)); ax.axis('off'); return fig,ax

def save(fig,name):
    check_graph_layout(fig); fig.savefig(OUT/f'{name}.svg',metadata={'Date':None}); fig.savefig(f'/mnt/data/{name}-v1.2.06.png') if Path('/mnt/data').exists() else None; plt.close(fig)

def arrow(ax,x,y,dx,dy,color,label='',offset=.18):
    ax.annotate('',(x+dx,y+dy),(x,y),arrowprops={'arrowstyle':'->','color':color,'lw':lw,'shrinkA':0,'shrinkB':0})
    if label: ax.text(x+dx/2,y+dy/2+offset,label,ha='center',va='bottom',color=color)

def vehicle(ax,x,y,kind='car',alpha=1,color=blue):
    if kind=='plane':
        pts=[(-.95,.23),(-.95,.55),(-.7,.38),(.65,.38),(.95,.28),(.65,.16),(-.7,.16)]
        ax.add_patch(Polygon([(x+a,y+b) for a,b in pts],color=color,alpha=alpha)); ax.add_patch(Polygon([(x-.25,y+.35),(x+.1,y+.35),(x-.5,y+.02),(x-.8,y+.02)],color='#8499a8',alpha=alpha))
        wheels=[-.55,.5]
    else:
        pts=[(-.8,.1),(-.8,.32),(-.42,.36),(-.18,.62),(.27,.62),(.58,.34),(.8,.26),(.8,.1)] if kind=='car' else [(-.85,.12),(-.85,.38),(-.4,.38),(-.25,.25),(.85,.18),(.85,.1)]
        ax.add_patch(Polygon([(x+a,y+b) for a,b in pts],color=color,alpha=alpha)); wheels=[-.52,.52]
    for w in wheels: ax.add_patch(Circle((x+w,y+.1),.1,color='#30343a',alpha=alpha))

def road(ax,y=1):
    ax.plot([.4,9.6],[y,y],color='#555555',lw=2); arrow(ax,8.5,.08,1,0,'#555555',r'$+x$',offset=.04)

fig,ax=scene(); road(ax)
for x,t,a in [(2,'$t=0$',.45),(8,'$t=40.0$ s',1)]:
    vehicle(ax,x,1,'plane',a); ax.text(x,.78,t,ha='center',va='top')
arrow(ax,2,2.1,1.5,0,blue,r'$v_i=70.0$ m/s'); ax.text(8,2.25,r'$v_f=?$',ha='center',color=blue)
arrow(ax,6.1,3,-2.2,0,orange,r'$a=-1.50$ m/s$^2$'); save(fig,'constant-accel')
fig,ax=scene(); road(ax)
for x,a in [(1.5,.4),(3.3,.65),(8.2,1)]: vehicle(ax,x,1,'dragster',a)
ax.text(1.5,.78,'$t=0$',ha='center',va='top'); ax.text(8.2,.78,'$t=5.56$ s',ha='center',va='top'); ax.text(1.5,2.45,r'$v_i=0$',ha='center',color=blue)
arrow(ax,4,2.9,2,0,orange,r'$a=26.0$ m/s$^2$'); ax.annotate('',(8.2,1.9),(1.5,1.9),arrowprops={'arrowstyle':'<->','color':'#555555','lw':lw}); ax.text(4.85,2.05,r'$\Delta x=?$',ha='center'); save(fig,'displace-accel')
fig,ax=scene(); road(ax)
for x,a in [(1.5,.45),(8.3,1)]: vehicle(ax,x,1,alpha=a)
ax.text(1.5,.78,'Entry',ha='center',va='top'); ax.text(8.3,.78,'Merge',ha='center',va='top'); arrow(ax,1.5,2.1,1.5,0,blue,r'$v_i=10.0$ m/s'); arrow(ax,5,3,2,0,orange,r'$a=2.00$ m/s$^2$'); ax.annotate('',(8.3,1.85),(1.5,1.85),arrowprops={'arrowstyle':'<->','lw':lw}); ax.text(4.9,1.98,'200 m',ha='center'); ax.text(8.3,2.3,r'$t=?$',ha='center'); save(fig,'time-accel')
fig,ax=scene(5)
for y,t,x1,x2 in [(3.3,'$t=0$',1.5,4.5),(1.1,'Same later time',8,8)]:
    ax.plot([.4,9.6],[y,y],color='#555555',lw=2); ax.text(.45,y-.15,t,va='top');
    vehicle(ax,x1,y,'car',color=blue); vehicle(ax,x2,y+.65,'car',color=orange)
    ax.text(x1,y+.35,'1',ha='center',color='white',fontsize=14); ax.text(x2,y+1,'2',ha='center',color='white',fontsize=14)
ax.plot([8,8],[1.05,2.45],ls=':',color='#555555'); ax.text(7.5,.65,r'$x_1=x_2$',ha='center'); ax.text(7.2,4.65,'Car 2: constant velocity',ha='center',color=orange); ax.text(3.4,2.48,'Car 1: constant acceleration',ha='center',color=blue); arrow(ax,8.5,.12,1,0,'#555555',r'$+x$',offset=.04); save(fig,'two-body-pursuit')
fig,ax=scene(6); ax.set(xlim=(0,10),ylim=(-108,12)); ax.add_patch(Rectangle((1,-98),3,98,facecolor='#d9e1e6',edgecolor='#526675'))
for y in np.arange(-90,0,15):
    for x in [1.4,2.6]: ax.add_patch(Rectangle((x,y),.65,6,facecolor='#9db3c3',edgecolor='none'))
ax.plot([.5,9.5],[-98,-98],color='#555555',lw=2); ax.text(5,-103,'Ground',ha='center'); ax.annotate('',(8.8,8),(8.8,-98),arrowprops={'arrowstyle':'->','lw':lw}); ax.text(8.8,7,r'$+y$',ha='center'); ax.text(8.5,0,'0',ha='right',va='center'); ax.text(8.5,-98,'−98 m',ha='right',va='bottom')
for t in range(4):
    y=-4.9*t-.5*9.81*t*t; ax.scatter([5.4],[y],s=110,color=blue,alpha=.4+.2*t); ax.text(5.8,y,f'{t} s',va='center')
ax.annotate('',(4.7,-10),(4.7,0),arrowprops={'arrowstyle':'->','color':blue,'lw':lw}); ax.text(4.5,6,r'$v_i=-4.9$ m/s',ha='center',color=blue); ax.annotate('',(7.3,-58),(7.3,-35),arrowprops={'arrowstyle':'->','color':orange,'lw':lw}); ax.text(7.3,-62,r'$g$',ha='center',color=orange); save(fig,'free-fall-ball')
