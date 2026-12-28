"""Figure 4.3: orthographic curved trajectory and limiting tangent."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
OUT=Path(__file__).resolve().parents[1]/'Chapter04/figures'
def generate():
    az,el=np.deg2rad([-28,15]); right=np.array([-np.sin(az),np.cos(az),0]); up=np.array([-np.sin(el)*np.cos(az),-np.sin(el)*np.sin(az),np.cos(el)])
    def proj(p): return np.array([right@p,up@p])
    def r(t): return np.array([1.5+1.7*t,.8+2.8*t,2.6+2.4*t-1.6*t*t])
    O=np.zeros(3); p=r(0); q=r(1); near=r(.32); tangent=np.array([1.7,2.8,2.4]); blue='#205b9b'; orange='#a34b16'; gray='#444444'; green='#26734e'
    with plt.rc_context({'font.size':20,'svg.fonttype':'path','svg.hashsalt':'chapter04-path'}):
        fig,ax=plt.subplots(figsize=(10,5),dpi=120)
        def arrow(a,b,c,w=2.5): ax.annotate('',proj(b),proj(a),arrowprops=dict(arrowstyle='-|>',color=c,lw=w,mutation_scale=18,shrinkA=0,shrinkB=0))
        def label(p,s,offset,c=gray,**kw): ax.annotate(s,proj(p),xytext=offset,textcoords='offset points',color=c,**kw)
        X=np.array([4.3,0,0]); Y=np.array([0,4.5,0]); Z=np.array([0,0,4.1]); ax.add_patch(Polygon([proj(a) for a in [O,X,X+Y,Y]],facecolor='#edf1f3',edgecolor='#c4cbd0',lw=1))
        for a,s,off in [(X,'$x$',(9,-8)),(Y,'$y$',(8,4)),(Z,'$z$',(-5,9))]: arrow(O,a,gray,1.8); label(a,s,off,fontsize=22)
        ax.plot(*np.array([proj(r(t)) for t in np.linspace(-.12,1.2,160)]).T,color='#777777',lw=3)
        for a in [p,q]: arrow(O,a,blue,2.7)
        arrow(p,q,orange,3); arrow(p,near,orange,2); arrow(p,p+.57*tangent,green,3)
        for a in [O,p,q,near]: ax.scatter(*proj(a),s=50,color=gray,zorder=5)
        label(O,'$O$',(-14,-19)); label(p,'$P_1$',(-12,8),ha='right'); label(q,'$P_2$',(10,5)); label(near,'$P_2^{\\prime}$',(0,28),ha='center')
        label(p*.65,r'$\vec{r}(t_1)$',(15,-3),blue); label(q*.65,r'$\vec{r}(t_2)$',(9,-15),blue)
        label((p+q)/2,r'$\Delta\vec{r}$',(0,-20),orange); label(p+.57*tangent,r'$\vec{\rm v}(t_1)$',(5,10),green); label(r(1.2),'Path',(12,-10),gray)
        ax.set_aspect('equal'); ax.set_xlim(-.75,6.8); ax.set_ylim(-1.5,4.8); ax.axis('off'); fig.subplots_adjust(left=.02,right=.98,bottom=.03,top=.97)
        fig.savefig(OUT/'path-tangent.svg',metadata={'Date':None}); fig.savefig(OUT/'path-tangent-preview.png',dpi=120); plt.close(fig)
    assert np.allclose(proj(q-p),proj(q)-proj(p)); assert np.allclose((r(1e-6)-p)/1e-6,tangent,atol=2e-6)
if __name__=='__main__': generate()
