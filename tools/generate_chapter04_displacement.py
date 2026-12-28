"""Figure 4.2: orthographic projection matching accepted Figure 4.1."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
OUT=Path(__file__).resolve().parents[1]/'Chapter04/figures'
def generate():
    az,el=np.deg2rad([-28,15])
    right=np.array([-np.sin(az),np.cos(az),0]); up=np.array([-np.sin(el)*np.cos(az),-np.sin(el)*np.sin(az),np.cos(el)])
    def project(p): return np.array([right@p,up@p])
    O=np.zeros(3); P1=np.array([1.5,.8,2.6]); P2=np.array([3.2,2.4,3.5])
    X=np.array([4.3,0,0]); Y=np.array([0,4.5,0]); Z=np.array([0,0,4.1])
    blue='#205b9b'; neutral='#444444'; orange='#a34b16'
    with plt.rc_context({'font.size':20,'svg.fonttype':'path','svg.hashsalt':'chapter04-displacement','lines.linewidth':2}):
        fig,ax=plt.subplots(figsize=(10,5),dpi=120)
        ax.add_patch(Polygon([project(p) for p in [O,X,X+Y,Y]],facecolor='#edf1f3',edgecolor='#c4cbd0',lw=1))
        def arrow(a,b,color,lw):
            ax.annotate('',project(b),project(a),arrowprops=dict(arrowstyle='-|>',color=color,lw=lw,mutation_scale=19,shrinkA=0,shrinkB=0))
        def label(p,s,offset,color=neutral,**kw): ax.annotate(s,project(p),xytext=offset,textcoords='offset points',color=color,**kw)
        for end,s,offset in [(X,'$x$',(9,-8)),(Y,'$y$',(8,4)),(Z,'$z$',(-5,9))]:
            arrow(O,end,neutral,1.8); label(end,s,offset,fontsize=22)
        for p in [P1,P2]:
            q=p.copy(); q[2]=0
            ax.plot(*np.array([project(p),project(q)]).T,'--',color='#737b83',lw=1.5)
            ax.scatter(*project(q),s=30,color=neutral,zorder=5)
            arrow(O,p,blue,3.2); ax.scatter(*project(p),s=50,color=blue,zorder=5)
        arrow(P1,P2,orange,3.2)
        ax.scatter(*project(O),s=50,color=neutral,zorder=5)
        label(O,'$O$',(-14,-19),ha='right')
        label(P1,r'$P_1$',(-10,9),ha='right'); label(P2,r'$P_2$',(10,7))
        label(P1*.72,r'$\vec{r}(t_1)$',(-5,8),blue,ha='right',fontsize=22)
        label(P2*.57,r'$\vec{r}(t_2)$',(12,-15),blue,fontsize=22)
        label((P1+P2)/2,r'$\Delta\vec{r}$',(0,14),orange,ha='center',fontsize=22)
        ax.set_aspect('equal'); ax.set_xlim(-.65,6.8); ax.set_ylim(-1.5,4.65); ax.axis('off'); fig.subplots_adjust(left=.02,right=.98,bottom=.03,top=.97)
        fig.savefig(OUT/'displacement-vector.svg',metadata={'Date':None}); fig.savefig(OUT/'displacement-vector-preview.png',dpi=120); plt.close(fig)
    assert np.allclose(project(P2-P1),project(P2)-project(P1))
    assert np.allclose(P1+(P2-P1),P2)
if __name__=='__main__': generate()
