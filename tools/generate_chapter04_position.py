"""Generate Figure 4.1 using an orthographic right-handed Cartesian projection."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

OUT = Path(__file__).resolve().parents[1] / 'Chapter04/figures'

def generate():
    # Camera azimuth and elevation; screen right and up form an orthonormal basis.
    az, el = np.deg2rad([-28, 15])
    right = np.array([-np.sin(az), np.cos(az), 0])
    up = np.array([-np.sin(el)*np.cos(az), -np.sin(el)*np.sin(az), np.cos(el)])
    def project(p):
        return np.array([right @ p, up @ p])
    O = np.zeros(3); P = np.array([3.2, 2.4, 3.5]); Q = P.copy(); Q[2] = 0
    X = np.array([4.3,0,0]); Y = np.array([0,4.5,0]); Z = np.array([0,0,4.1])
    blue = '#205b9b'; neutral = '#444444'
    with plt.rc_context({'font.size':20, 'svg.fonttype':'path', 'svg.hashsalt':'chapter04-position', 'lines.linewidth':2}):
        fig, ax = plt.subplots(figsize=(10,5), dpi=120)
        fig.patch.set_facecolor('white'); ax.set_facecolor('white')
        ax.add_patch(Polygon([project(p) for p in [O,X,X+Y,Y]], facecolor='#edf1f3', edgecolor='#c4cbd0', lw=1))
        def arrow(a,b,color,lw):
            ax.annotate('',project(b),project(a),arrowprops=dict(arrowstyle='-|>',color=color,lw=lw,mutation_scale=19,shrinkA=0,shrinkB=0))
        for end,label,offset in [(X,'$x$',(9,-8)),(Y,'$y$',(8,4)),(Z,'$z$',(-5,9))]:
            arrow(O,end,neutral,1.8); ax.annotate(label,project(end),xytext=offset,textcoords='offset points',fontsize=22,color=neutral)
        for a,b in [(P,Q),(Q,[P[0],0,0]),(Q,[0,P[1],0])]:
            ax.plot(*np.array([project(a),project(b)]).T,'--',color='#737b83',lw=1.5)
        arrow(O,P,blue,3.2)
        ax.scatter(*project(O),s=50,color=neutral,zorder=5)
        ax.scatter(*project(P),s=50,color=blue,zorder=5)
        ax.scatter(*project(Q),s=30,color=neutral,zorder=5)
        ax.annotate('$O$',project(O),xytext=(-14,-19),textcoords='offset points',ha='right')
        ax.annotate(r'$\vec{r}(t)$',project(P*.52),xytext=(-12,16),textcoords='offset points',color=blue,fontsize=22,ha='right')
        ax.annotate(r'$P(x,y,z)$',project(P),xytext=(10,7),textcoords='offset points')
        ax.annotate('$(x,y,0)$',project(Q),xytext=(10,-18),textcoords='offset points',fontsize=18)
        ax.set_aspect('equal'); ax.set_xlim(-.65,6.8); ax.set_ylim(-1.5,4.65); ax.axis('off'); fig.subplots_adjust(left=.02,right=.98,bottom=.03,top=.97)
        OUT.mkdir(exist_ok=True)
        fig.savefig(OUT/'position-vector.svg',metadata={'Date':None}); fig.savefig(OUT/'position-vector-preview.png',dpi=120); plt.close(fig)
    angle=lambda a,b: np.degrees(np.arccos(np.clip(np.dot(a,b)/np.linalg.norm(a)/np.linalg.norm(b),-1,1)))
    assert np.linalg.det(np.stack([right,up,np.cross(right,up)])) > 0
    assert Q[2]==0 and np.allclose(P[:2],Q[:2])
    assert angle(project(P),project(Y)) > 25
    print('Projected r/y separation:',angle(project(P),project(Y)))
if __name__=='__main__': generate()
