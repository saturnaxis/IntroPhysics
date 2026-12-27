"""Original schematic kinematics figures; run from repository root."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Ellipse, Polygon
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
    ax.set_xlabel(r'Time, $t$ (s)', fontsize='x-large'); ax.set_ylabel(label, fontsize='x-large'); ax.grid(alpha=.18)
    ax.tick_params(axis='both', which='major', labelsize='large', length=6, width=3, direction='out')
    ax.tick_params(axis='both', which='minor', length=3, width=2, direction='out')
def cart(ax,x,y,scale=1):
    # Side-view dynamics cart, with chassis, bumper, wheels and hubs.
    ax.add_patch(FancyBboxPatch((x-.25*scale,y+.09*scale),.5*scale,.16*scale,boxstyle=f'round,pad=0,rounding_size={.035*scale}',facecolor='#7d99b0',edgecolor='#263746',linewidth=1))
    ax.add_patch(Rectangle((x-.17*scale,y+.25*scale),.34*scale,.035*scale,facecolor='#c5d2dc',edgecolor='#526675'))
    for d in [-.16,.16]:
        ax.add_patch(Circle((x+d*scale,y+.07*scale),.07*scale,color='#30343a'))
        ax.add_patch(Circle((x+d*scale,y+.07*scale),.028*scale,color='#c5d2dc'))
def arrow(ax,x,y,dx,label,color=orange):
    ax.annotate('',(x+dx,y),(x,y),arrowprops=dict(arrowstyle='->',color=color,lw=2,shrinkA=0,shrinkB=0)); ax.text(x+dx/2,y+.12,label,ha='center',color=color,fontsize='large')
def slope(name,velocity=False):
    fig,ax=plt.subplots(figsize=(8,4.5),layout='constrained'); t=np.linspace(0,4,401); s=np.arange(0,4.01,.25); f=lambda t: 4*t-t*t if velocity else 4*t-t*t+1
    graph(ax,t,f(t),s,f(s),r'Velocity, $v$ (m/s)' if velocity else r'Position, $x$ (m)')
    q=3.; u=np.array([2.4,3.6]); ax.plot(u,f(q)+(4-2*q)*(u-q),'--',color=orange,lw=2,label='Tangent'); ax.scatter([q],[f(q)],s=70,facecolors='white',edgecolors=orange,zorder=5)
    ax.plot([2,4],f(np.array([2,4])),':',color='#444444',lw=2,label='Secant'); ax.plot([2,4,4],[f(2),f(2),f(4)],color='#777777',lw=1,ls=':'); ax.text(3,f(2)+.2,r'$\Delta t$',ha='center'); ax.text(4.03,(f(2)+f(4))/2,r'$\Delta v$' if velocity else r'$\Delta x$',va='center'); ax.set_xlim(-.1,4.5); ax.legend(loc='lower left',fontsize='large'); save(fig,name)
slope('velocity-slope')
fig,(track,ax)=plt.subplots(2,1,figsize=(8,5.8),gridspec_kw={'height_ratios':[1.4,3]},layout='constrained')
t=np.array([0,.5,1,2]); x=np.array([0,.5,.5,0]); samples=np.arange(0,2.01,.125)
graph(ax,t,x,samples,np.interp(samples,t,x),r'Position, $x$ (m)'); ax.set_xticks(np.arange(0,2.01,.5)); ax.set_ylim(-.06,.62)
for center,label,dx in [(1,'0–0.5 s: east',.65),(3,'0.5–1 s: rest',0),(5,'1–2 s: west',-.65)]:
    track.plot([center-.8,center+.8],[0,0],color='#777777'); cart(track,center,0,1.3)
    if dx: arrow(track,center,.48,dx,r'$v$',blue)
    else: track.text(center,.55,r'$v=0$',ha='center',fontsize='large')
    track.text(center,-.22,label,ha='center',fontsize='large')
track.set(xlim=(0,6),ylim=(-.4,.85)); track.set_aspect('equal'); track.axis('off'); save(fig,'position-graph')
fig,ax=plt.subplots(figsize=(7,8),layout='constrained'); ts=np.arange(5); xs=4*ts-ts**2; ys=2*(4-ts)
for t,x,y in zip(ts,xs,ys):
    ax.plot([-.5,4.6],[y,y],color='#bbbbbb'); cart(ax,x,y,1.2); ax.text(-.8,y+.15,fr'$t={t}$ s',ha='right',fontsize='large'); v=4-2*t
    if v: arrow(ax,x,y+.55,v*.24,r'$v$',blue)
    else: ax.text(x,y+.65,r'$v=0$',ha='center',fontsize='large',color=blue)
    arrow(ax,x,y-.45,-.65,r'$a$',orange)
ax.set(xlim=(-2,5.3),ylim=(-1,9)); ax.set_aspect('auto'); ax.axis('off'); ax.text(4.5,-.8,'East (+)',ha='right',fontsize='large'); save(fig,'acceleration-direction')
def horse(ax,x,y,opacity,phase):
    # Original stylized side-view horse, facing west. No external artwork.
    c='#815033'; dark='#493023'
    def poly(points,color=c): ax.add_patch(Polygon([(x+u,y+w) for u,w in points],closed=True,facecolor=color,edgecolor='none',alpha=opacity))
    ax.add_patch(Ellipse((x,y+.65),1.05,.48,facecolor=c,edgecolor='none',alpha=opacity))
    poly([(-.43,.57),(-.68,1.04),(-.57,1.22),(-.34,1.04),(-.15,.72)])
    poly([(-.65,1.19),(-.92,1.08),(-.97,.96),(-.78,.93),(-.56,1.06)])
    poly([(-.64,1.16),(-.72,1.37),(-.55,1.22)],dark)
    poly([(-.49,1.17),(-.32,.98),(-.23,.79),(-.36,.84)],dark)
    poly([(.43,.76),(.69,.64),(.84,.34),(.67,.45),(.48,.59)],dark)
    for u,d in [(-.35,-1),(-.19,1),(.28,1),(.43,-1)]:
        k=.22*d*phase
        poly([(u-.09,.55),(u+.08,.55),(u+k+.04,.28),(u+2*k+.06,.04),(u+2*k-.08,.04),(u+k-.06,.28)],dark if d==1 else c)
fig,ax=plt.subplots(figsize=(9,3.4),layout='constrained'); ax.annotate('',(8.5,0),(.1,0),arrowprops={'arrowstyle':'->','color':'#555555'}); ax.text(8.5,-.25,'East (+)',ha='right',fontsize='large')
for x,opacity,phase in [(7.2,.22,0),(5.5,.42,.65),(3.8,.68,-.7),(2.1,1,1)]: horse(ax,x,0,opacity,phase)
ax.text(7.2,1.65,'Gate: $t=0$ s\n$v_i=0$',ha='center',fontsize='large'); ax.text(2.1,1.65,'$t=1.80$ s\n$v_f=-15.0$ m/s',ha='center',fontsize='large')
arrow(ax,2.1,1.4,-.9,'',blue); ax.text(4.5,-.55,'Snapshots schematic; distance not specified',ha='center',fontsize='large'); ax.set(xlim=(0,8.8),ylim=(-.75,2.2)); ax.set_aspect('equal'); ax.axis('off'); save(fig,'acceleration-example')
slope('acceleration-slope',True)
