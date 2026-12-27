"""Original schematic kinematics figures; run from repository root."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
OUT = Path('Chapter03/figures')
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':12,'svg.fonttype':'path','figure.facecolor':'white','axes.facecolor':'white'})
blue='#2166a5'; orange='#b34d12'
def save(fig,name):
    fig.savefig(OUT/f'{name}.svg',bbox_inches='tight',pad_inches=.15)
    fig.savefig('/mnt/data/'+name+'.png',dpi=140,bbox_inches='tight',pad_inches=.15) if Path('/mnt/data').exists() else None
    plt.close(fig)
def graph(ax,t,y,ts,ys,label):
    ax.plot(t,y,color=blue,alpha=.42,lw=1.5)
    ax.scatter(ts,ys,color=blue,s=28,zorder=4,label='Illustrative samples')
    ax.set(xlabel=r'Time, $t$ (s)',ylabel=label); ax.grid(alpha=.18)
def cart(ax,x,y):
    ax.add_patch(Rectangle((x-.12,y+.05),.24,.12,facecolor=blue))
    for d in [-.075,.075]: ax.add_patch(Circle((x+d,y+.04),.035,color='#333333'))
def arrow(ax,x,y,dx,label):
    ax.annotate('',(x+dx,y),(x,y),arrowprops=dict(arrowstyle='->',color=orange,lw=2,shrinkA=0,shrinkB=0)); ax.text(x+dx/2,y+.12,label,ha='center',color=orange)
def slope(name,velocity=False):
    fig,ax=plt.subplots(figsize=(6.5,3.7),layout='constrained'); t=np.linspace(0,4,401); s=np.arange(0,4.01,.25); f=lambda t: 4*t-t*t if velocity else 4*t-t*t+1
    graph(ax,t,f(t),s,f(s),r'Velocity, $v$ (m/s)' if velocity else r'Position, $x$ (m)')
    q=3.; u=np.array([2.4,3.6]); ax.plot(u,f(q)+(4-2*q)*(u-q),'--',color=orange,lw=2,label='Tangent'); ax.scatter([q],[f(q)],s=70,facecolors='white',edgecolors=orange,zorder=5)
    ax.plot([2,4],f(np.array([2,4])),':',color='#444444',lw=2,label='Secant'); ax.plot([2,4,4],[f(2),f(2),f(4)],color='#777777',lw=1,ls=':'); ax.text(3,f(2)+.2,r'$\Delta t$',ha='center'); ax.text(4.03,(f(2)+f(4))/2,r'$\Delta v$' if velocity else r'$\Delta x$',va='center'); ax.set_xlim(-.1,4.5); ax.legend(loc='lower left',fontsize=9); save(fig,name)
slope('velocity-slope')
fig,(ax,track)=plt.subplots(2,1,figsize=(6.5,4.6),gridspec_kw={'height_ratios':[3,1.4]},layout='constrained'); t=np.array([0,.5,1,2]); x=np.array([0,.5,.5,0]); s=np.arange(0,2.01,.125); graph(ax,t,x,s,np.interp(s,t,x),r'Position, $x$ (m)'); ax.set_xticks(np.arange(0,2.01,.5)); ax.set_ylim(-.06,.62)
for y,p,lab in [(2,.25,'Moving east'),(1,.5,'At rest'),(0,.25,'Moving west')]:
    track.plot([0,.65],[y,y],color='#777777'); cart(track,p,y); track.text(.75,y+.1,lab,va='center');
track.set(xlim=(-.15,1.4),ylim=(-.2,2.45)); track.axis('off'); save(fig,'position-graph')
fig,ax=plt.subplots(figsize=(7,3.5),layout='constrained'); ts=np.arange(5); xs=4*ts-ts**2; ys=4-ts
for t,x,y in zip(ts,xs,ys):
    ax.plot([-.4,4.5],[y,y],color='#bbbbbb'); cart(ax,x,y); ax.text(-.65,y+.08,fr'$t={t}$ s',ha='right'); v=4-2*t
    if v: arrow(ax,x,y+.35,v*.24,r'$v$')
    else: ax.text(x,y+.4,r'$v=0$',ha='center')
    arrow(ax,x,y-.27,-.48,r'$a$')
ax.set(xlim=(-1.5,5.3),ylim=(-.65,4.9)); ax.axis('off'); ax.text(4.5,-.48,'East (+)',ha='right'); save(fig,'acceleration-direction')
fig,ax=plt.subplots(figsize=(6.5,2.3),layout='constrained'); ax.plot([0,6],[0,0],color='#555555'); ax.annotate('',(6,0),(5.5,0),arrowprops={'arrowstyle':'->'}); ax.text(6,.12,'East (+)',ha='right');
for x,lab in [(4.7,'Gate: $t=0$ s\n$v_i=0$'),(1.4,'$t=1.80$ s\n$v_f=-15.0$ m/s')]:
    ax.scatter([x],[0],s=65,color=blue); ax.text(x,.55,lab,ha='center')
arrow(ax,1.4,.25,-.9,'West'); ax.text(3,-.35,'Positions schematic; distance not specified',ha='center',fontsize=10); ax.set(xlim=(-.1,6.3),ylim=(-.55,1.05)); ax.axis('off'); save(fig,'acceleration-example')
slope('acceleration-slope',True)
