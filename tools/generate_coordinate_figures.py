"""Reproducible illustrative coordinate geometry; no book runtime dependency."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Arc
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
OUT = Path(__file__).resolve().parents[1]/'Chapter02/figures'
P = np.array([4.,3.]); TH = np.degrees(np.arctan2(3,4))
BLUE='#205b9b'; GOLD='#a45b13'; GREEN='#39835a'
def arrow(ax,a,b,c=BLUE):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',color=c,lw=2.8,mutation_scale=18,shrinkA=0,shrinkB=0))
def plane(ax,lim=(-.8,5.7,-.8,4.8)):
    ax.clear(); ax.set(xlim=lim[:2],ylim=lim[2:],aspect='equal',xlabel='$x$',ylabel='$y$'); ax.grid(alpha=.22); ax.axhline(0,color='.5',lw=1); ax.axvline(0,color='.5',lw=1)
def draw(ax,kind,stage,px=None,py=None,pu=None):
    px = float(stage>=1) if px is None else px
    py = float(stage>=2 or (kind=='polar' and stage>=1)) if py is None else py
    pu = float(stage>=2) if pu is None else pu
    plane(ax); arrow(ax,(0,0),P); ax.text(1.65,1.7,r'$\vec A$' if kind=='cartesian' else '$r$',color=BLUE,fontsize=15); ax.plot(*P,'o',color=BLUE,ms=4); ax.text(4.08,2.9,'$(4,3)$',fontsize=12); ax.add_patch(Arc((0,0),1.7,1.7,theta1=0,theta2=TH)); ax.text(.94,.25,r'$\theta_A$' if kind=='cartesian' else r'$\varphi$',fontsize=13)
    if px>0:
        arrow(ax,(0,0),(4*px,0),GOLD)
        if px>=1: ax.text(2,-.48,r'$A_x=4$' if kind=='cartesian' else r'$r\cos\varphi$',ha='center',color=GOLD,fontsize=13)
    if py>0:
        arrow(ax,(4,0),np.array([4,3*py]),GOLD)
        if py>=1: ax.text(4.13,1.4,r'$A_y=3$' if kind=='cartesian' else r'$r\sin\varphi$',color=GOLD,fontsize=12)
    if kind=='polar' and pu>0:
        arrow(ax,P,P+pu*P/5,GREEN); arrow(ax,P,P+pu*np.array([-3,4])/5,GREEN)
        if pu>=1: ax.text(4.85,3.65,r'$\hat r$',color=GREEN,fontsize=15); ax.text(3.31,3.86,r'$\hat t$',ha='right',va='bottom',color=GREEN,fontsize=15)
def progress(frame):
    return tuple(float(np.clip((frame-start)/18,0,1)) for start in (8,30,52))
def cone_arrow(ax,start,v,color):
    start=np.asarray(start,dtype=float); v=np.asarray(v,dtype=float); length=np.linalg.norm(v); u=v/length; tip=start+v; h=min(.16*length,.25); radius=h*.38; base=tip-h*u
    ref=np.eye(3)[np.argmin(abs(u))]; a=np.cross(u,ref); a/=np.linalg.norm(a); b=np.cross(u,a)
    ring=[base+radius*(np.cos(t)*a+np.sin(t)*b) for t in np.linspace(0,2*np.pi,17)[:-1]]
    ax.plot(*np.array([start,base]).T,color=color,lw=3.5,solid_capstyle='round'); ax.add_collection3d(Poly3DCollection([[tip,ring[i],ring[(i+1)%16]] for i in range(16)]+[ring],facecolor=color,edgecolor='none'))
def generate():
    OUT.mkdir(exist_ok=True)
    for kind in ('cartesian','polar'):
        fig,ax=plt.subplots(figsize=(6.2,5.2),layout='constrained')
        for i in range(3):
            draw(ax,kind,i); fig.savefig(OUT/f'{kind}-stage-{i+1}.png',dpi=170)
        anim=FuncAnimation(fig,lambda f:draw(ax,kind,0,*progress(f)),frames=90,interval=50,repeat=False); anim.save(OUT/f'{kind}-construction.gif',writer=PillowWriter(fps=20),dpi=100); plt.close(fig)
    generate_quadrants()
    generate_3d()

def generate_quadrants():
    fig,ax=plt.subplots(figsize=(7.6,6.5),layout='constrained'); plane(ax,(-5.8,5.8,-4.8,4.8))
    ax.tick_params(labelsize=14); ax.xaxis.label.set_size(16); ax.yaxis.label.set_size(16)
    for x,y in [(4,3),(-4,3),(-4,-3),(4,-3)]:
        ax.plot(x,y,'o',color=BLUE,ms=14,zorder=2,markerfacecolor='white',markeredgewidth=2); arrow(ax,(0,0),(x,y)); angle=np.degrees(np.arctan2(y,x))%360
        ax.annotate(f'({x:+d}, {y:+d})',(x,y),xytext=(0,15 if y>0 else -15),textcoords='offset points',ha='center',va='bottom' if y>0 else 'top',fontsize=15)
        ax.annotate(f'{angle:.1f}°',(x*.65,y*.65),xytext=(-12 if x>0 else 12,24 if y>0 else -24),textcoords='offset points',ha='center',va='bottom' if y>0 else 'top',fontsize=15)
    fig.savefig(OUT/'quadrant-angles.png',dpi=180); plt.close(fig)

def generate_3d(bases=(True,False)):
    for basis in bases:
        fig=plt.figure(figsize=(6.5,5.7),layout='constrained'); ax=fig.add_subplot(projection='3d'); limit=1.25 if basis else 4.8
        zlimit=limit if basis else 2.8; ax.set(xlim=(0,limit),ylim=(-limit if basis else 0,limit),zlim=(0,zlimit),xlabel='x',ylabel='y',zlabel='z'); ax.set_box_aspect((limit,2*limit if basis else limit,zlimit)); ax.set_proj_type('ortho'); ax.view_init(elev=24,azim=-58)
        ax.set_xticks([0,1] if basis else range(5)); ax.set_yticks([-1,0,1] if basis else range(5)); ax.set_zticks([0,1] if basis else range(3)); ax.tick_params(labelsize=16 if basis else 12)
        if basis:
            for axis in (ax.xaxis,ax.yaxis,ax.zaxis): axis.label.set_size(20); axis.labelpad=18
            ax.plot([0,0],[-limit,0],[0,0],color=".45",lw=1.8); ax.scatter([0],[0],[0],color=".25",s=25)
        for axis in (ax.xaxis,ax.yaxis,ax.zaxis): axis.set_pane_color((1,1,1,1)); axis._axinfo['grid']['color']=(.82,.82,.82,.65)
        steps=np.eye(3) if basis else np.diag([4,3,2]); tail=np.zeros(3)
        for i,(v,c) in enumerate(zip(steps,[GOLD,GREEN,BLUE])):
            start=np.zeros(3) if basis else tail.copy(); cone_arrow(ax,start,v,c); end=start+v; mid=start+.58*v
            offset=np.array([-.03,-.08,.10])*(1 if basis else 3); offset=np.array([-.16,-.14,.02]) if basis and i==2 else (np.array([.28,0,0]) if not basis and i==2 else offset); ax.text(*(mid+offset),[r'$\hat i$',r'$\hat j$',r'$\hat k$'][i] if basis else [r'$4\hat i$',r'$3\hat j$',r'$2\hat k$'][i],color=c,fontsize=25 if basis else 19); tail=end
        if not basis:
            cone_arrow(ax,np.zeros(3),np.array([4,3,2]),'#80569b'); ax.text(1.65,1.65,1.45,r'$\vec A$',color='#80569b',fontsize=19); ax.text(4,3,2.25,'(4, 3, 2)',fontsize=13)
        fig.savefig(OUT/('cartesian-3d-basis.png' if basis else 'cartesian-3d-components.png'),dpi=180); plt.close(fig)
if __name__=='__main__': generate()
