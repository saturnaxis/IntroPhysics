"""Original schematic kinematics figures; run from repository root."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Ellipse, Polygon
OUT = Path('Chapter03/figures')
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':20,'svg.fonttype':'path','figure.facecolor':'white','axes.facecolor':'white'})
blue='#2166a5'; orange='#b34d12'
fs = 'x-large'
ms = 8
lw = 2
s = 50
from check_graph_layout import check_graph_layout
def save(fig,name):
    check_graph_layout(fig)
    fig.savefig(OUT/f'{name}.svg',bbox_inches='tight',pad_inches=.15)
    fig.savefig('/mnt/data/'+name+'.png',dpi=140,bbox_inches='tight',pad_inches=.15) if Path('/mnt/data').exists() else None
    plt.close(fig)
def graph(ax,t,y,ts,ys,label):
    ax.plot(t,y,color=blue,alpha=.42,lw=lw)
    ax.scatter(ts,ys,color=blue,s=s,zorder=4,label='Illustrative samples')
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
    fig, ax = plt.subplots(figsize=(12,7),layout='constrained')
    t = np.linspace(0,4,401)
    sample_step = .25
    t_sample = np.arange(0,4.01,sample_step)
    offset = 0 if velocity else 1
    f = lambda t: 4*t-t*t+offset
    graph(ax,t,f(t),t_sample,f(t_sample),r'Velocity, $v$ (m/s)' if velocity else r'Position, $x$ (m)')
    q, h = 1., 1.
    b = q+h
    u = np.array([q-1.5*sample_step,q+1.5*sample_step])
    ax.plot(u,f(q)+(4-2*q)*(u-q),color=orange,lw=2*lw,label='Tangent')
    ax.plot([q,b],[f(q),f(b)],'--',color='#444444',lw=lw,label='Secant')
    ax.plot([q,b,b],[f(q),f(q),f(b)],color='#777777',lw=1,ls=':')
    ax.scatter([q,b],[f(q),f(b)],s=70,facecolors='white',edgecolors=[orange,'#444444'],linewidths=2,zorder=5)
    ax.text(q+.5,f(q)-.30,r'$\Delta t$',ha='center',fontsize='large')
    ax.text(b+.12,(f(q)+f(b))/2,r'$\Delta v$' if velocity else r'$\Delta x$',va='center',fontsize='large')
    ax.set_xlim(-.035,4.035)
    ax.set_ylim(f(0)-.08,f(2)+.09)
    ax.xaxis.set_major_locator(MultipleLocator(1))
    ax.xaxis.set_minor_locator(MultipleLocator(0.25))
    ax.yaxis.set_major_locator(MultipleLocator(1))
    ax.yaxis.set_minor_locator(MultipleLocator(0.25))
    ax.legend(loc='upper center',bbox_to_anchor=(.5,1.18),ncol=3,fontsize='large')
    save(fig,name)

slope('velocity-slope')
fig,ax=plt.subplots(figsize=(11,6),layout='constrained')
t=np.array([0,.5,1,2]); x=np.array([0,.5,.5,0]); samples=np.arange(0,2.01,.125)
graph(ax,t,x,samples,np.interp(samples,t,x),r'Position, $x$ (m)'); ax.set_xlim(-.02,2.02); ax.set_ylim(-.015,.515)
ax.xaxis.set_major_locator(MultipleLocator(0.5))
ax.xaxis.set_minor_locator(MultipleLocator(0.125))
ax.yaxis.set_major_locator(MultipleLocator(0.1))
ax.yaxis.set_minor_locator(MultipleLocator(0.05))
save(fig,'position-graph')
fig,ax=plt.subplots(figsize=(14,6.8),layout='constrained')
for times,y,title in [(range(3),3,'Forward trip'),(range(2,5),0,'Return trip')]:
    ax.plot([-.9,4.9],[y,y],color='#999999',lw=1.5)
    ax.text(-.9,y+1.65,title,fontsize='x-large',weight='bold')
    for t in times:
        x=4*t-t*t; v=4-2*t
        before=len(ax.patches); cart(ax,x,y,1.35)
        for patch in ax.patches[before:]: patch.set_alpha(.25+.75*t/4)
        ax.text(x,y-.28,fr'$t={t}$ s',ha='center',va='top',fontsize='large')
        if v: arrow(ax,x,y+1.05,v*.18,r'$v$',blue)
        else: ax.text(x,y+1.17,r'$v=0$',ha='center',fontsize='large',color=blue)
        arrow(ax,x,y+.52,-.55,r'$a$',orange)
ax.set(xlim=(-1.15,5.15),ylim=(-.85,5.15)); ax.axis('off'); ax.text(4.9,-.68,'East (+)',ha='right',fontsize='large'); save(fig,'acceleration-direction')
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
fig,ax=plt.subplots(figsize=(13,5),layout='constrained'); ax.annotate('',(8.5,0),(.1,0),arrowprops={'arrowstyle':'->','color':'#555555'}); ax.text(8.5,-.25,'East (+)',ha='right',fontsize='large')
for x,opacity,phase in [(7.2,.22,0),(5.5,.42,.65),(3.8,.68,-.7),(2.1,1,1)]: horse(ax,x,0,opacity,phase)
ax.text(7.2,1.65,'Gate: $t=0$ s\n$v_i=0$',ha='center',fontsize='large'); ax.text(2.1,1.65,'$t=1.80$ s\n$v_f=-15.0$ m/s',ha='center',fontsize='large')
arrow(ax,2.1,1.4,-.9,'',blue); ax.text(4.5,-.55,'Snapshots schematic; distance not specified',ha='center',fontsize='large'); ax.set(xlim=(0,8.8),ylim=(-.75,2.2)); ax.set_aspect('equal'); ax.axis('off'); save(fig,'acceleration-example')
slope('acceleration-slope',True)
