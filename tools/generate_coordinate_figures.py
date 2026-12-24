"""Reproducible illustrative coordinate geometry; no book runtime dependency."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Arc
OUT = Path(__file__).resolve().parents[1]/'Chapter02/figures'
P = np.array([4.,3.]); TH = np.degrees(np.arctan2(3,4))
BLUE='#205b9b'; GOLD='#a45b13'; GREEN='#39835a'
def arrow(ax,a,b,c=BLUE):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',color=c,lw=2.8,mutation_scale=18,shrinkA=0,shrinkB=0))
def plane(ax,lim=(-.8,5.7,-.8,4.8)):
    ax.clear(); ax.set(xlim=lim[:2],ylim=lim[2:],aspect='equal',xlabel='$x$',ylabel='$y$'); ax.grid(alpha=.22); ax.axhline(0,color='.5',lw=1); ax.axvline(0,color='.5',lw=1)
def draw(ax,kind,stage):
    plane(ax); arrow(ax,(0,0),P); ax.text(1.65,1.7,r'$\vec A$' if kind=='cartesian' else '$r$',color=BLUE,fontsize=15); ax.plot(*P,'o',color=BLUE,ms=4); ax.text(4.08,2.9,'$(4,3)$',fontsize=12); ax.add_patch(Arc((0,0),1.7,1.7,theta1=0,theta2=TH)); ax.text(.94,.25,r'$\theta_A$' if kind=='cartesian' else r'$\varphi$',fontsize=13)
    if stage>=1:
        arrow(ax,(0,0),(4,0),GOLD); ax.text(2,-.48,r'$A_x=4$' if kind=='cartesian' else r'$r\cos\varphi$',ha='center',color=GOLD,fontsize=13)
    if stage>=2 or (kind=='polar' and stage>=1):
        arrow(ax,(4,0),P,GOLD); ax.text(4.13,1.4,r'$A_y=3$' if kind=='cartesian' else r'$r\sin\varphi$',color=GOLD,fontsize=12)
    if kind=='polar' and stage>=2:
        arrow(ax,P,P+P/5,GREEN); arrow(ax,P,P+np.array([-3,4])/5,GREEN); ax.text(4.85,3.65,r'$\hat r$',color=GREEN,fontsize=15); ax.text(3.05,3.95,r'$\hat t$',color=GREEN,fontsize=15)
def generate():
    OUT.mkdir(exist_ok=True)
    for kind in ('cartesian','polar'):
        fig,ax=plt.subplots(figsize=(6.2,5.2),layout='constrained')
        for i in range(3):
            draw(ax,kind,i); fig.savefig(OUT/f'{kind}-stage-{i+1}.png',dpi=170)
        anim=FuncAnimation(fig,lambda f:draw(ax,kind,min(f//12,2)),frames=48,interval=125,repeat=False); anim.save(OUT/f'{kind}-construction.gif',writer=PillowWriter(fps=8),dpi=100); plt.close(fig)
    fig,ax=plt.subplots(figsize=(6,5.6),layout='constrained'); plane(ax,(-5.6,5.6,-4.7,4.7))
    for x,y in [(4,3),(-4,3),(-4,-3),(4,-3)]:
        arrow(ax,(0,0),(x,y)); angle=np.degrees(np.arctan2(y,x))%360; ax.text(x,y+(.35 if y>0 else -.55),f'{angle:.1f}°',ha='center',fontsize=13); ax.text(x*.55,y*.55-.45,f'({x:+d}, {y:+d})',ha='center',fontsize=11)
    fig.savefig(OUT/'quadrant-angles.png',dpi=180); plt.close(fig)
    for basis in (True,False):
        fig=plt.figure(figsize=(6.5,5.7),layout='constrained'); ax=fig.add_subplot(projection='3d'); ax.set(xlim=(0,5),ylim=(0,5),zlim=(0,5),xlabel='x',ylabel='y',zlabel='z'); ax.set_box_aspect((1,1,1)); ax.set_proj_type('ortho'); ax.view_init(elev=24,azim=-58)
        steps=np.eye(3) if basis else np.diag([4,3,2]); tail=np.zeros(3)
        for i,(v,c) in enumerate(zip(steps,[GOLD,GREEN,BLUE])):
            start=np.zeros(3) if basis else tail.copy(); ax.quiver(*start,*v,color=c,linewidth=2.5,arrow_length_ratio=.18); end=start+v; ax.text(*end,['$\\hat i$','$\\hat j$','$\\hat k$'][i] if basis else ['$(4,0,0)$','$(4,3,0)$','$(4,3,2)$'][i],color=c,fontsize=12); tail=end
        if not basis: ax.quiver(0,0,0,4,3,2,color='#80569b',linewidth=3,arrow_length_ratio=.12); ax.text(2,1.5,1.2,r'$\vec A$',color='#80569b',fontsize=15)
        fig.savefig(OUT/('cartesian-3d-basis.png' if basis else 'cartesian-3d-components.png'),dpi=180); plt.close(fig)
if __name__=='__main__': generate()
