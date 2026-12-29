"""Soccer displacement schematic; illustrative geometry, not a worked problem."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Polygon
OUT=Path(__file__).resolve().parents[1]/'Chapter04/figures'

def generate():
    with plt.rc_context({'font.size':20,'svg.fonttype':'path','svg.hashsalt':'ch04-soccer'}):
        fig,ax=plt.subplots(figsize=(10,5),dpi=120)
        ax.set(xlim=(-2.4,10.5),ylim=(-.65,4.2),aspect='equal'); ax.axis('off')
        ax.axhspan(-.65,0,color='#e0ecd9'); ax.axhline(0,color='#687c59',lw=1.5)
        # Stylized player, with kicking foot at launch origin.
        def limb(points,color,width):
            a=np.array(points); ax.plot(a[:,0],a[:,1],color=color,lw=width,solid_capstyle='round',zorder=3)
        ax.add_patch(Circle((-1.22,2.05),.20,fc='#d4a17c',ec='#54423a',zorder=4))
        ax.add_patch(Polygon([(-1.5,1.8),(-1.0,1.8),(-.94,1.15),(-1.52,1.15)],fc='#205b9b',ec='none',zorder=3))
        limb([(-1.45,1.7),(-1.85,1.35),(-2.02,1.55)],'#d4a17c',8)
        limb([(-1.04,1.7),(-.67,1.43),(-.42,1.65)],'#d4a17c',8)
        limb([(-1.39,1.15),(-1.65,.62),(-1.75,.12)],'#263747',11)
        limb([(-1.05,1.15),(-.55,.62),(-.12,.10)],'#263747',11)
        limb([(-1.83,.07),(-1.55,.07)],'#17212b',7); limb([(-.19,.07),(0,.07)],'#17212b',7)
        # Ideal parabola with a selected point on the descending branch.
        x=np.linspace(0,9.6,300); y=.9*x*(1-x/9.6); X=6.4; Y=.9*X*(1-X/9.6)
        assert np.isclose(Y,1.92) and np.isclose(y[-1],0)
        ax.plot(x,y,'--',color='#68727c',lw=2,zorder=2)
        for q in np.linspace(0,9.6,7):
            h=.9*q*(1-q/9.6); ax.add_patch(Circle((q,h),.095,fc='white',ec='#424b55',lw=1.2,zorder=5))
        def arrow(a,b,c,lw=2):
            ax.annotate('',b,a,arrowprops=dict(arrowstyle='-|>',color=c,lw=lw,mutation_scale=17,shrinkA=0,shrinkB=0),zorder=6)
        arrow((0,0),(10.15,0),'#333333',1.5); arrow((0,0),(0,3.65),'#333333',1.5)
        blue='#205b9b'; orange='#b45b17'
        arrow((0,0),(X,0),blue,3); arrow((X,0),(X,Y),blue,3); arrow((0,0),(X,Y),orange,3)
        ax.add_patch(Circle((X,Y),.13,fc='white',ec=orange,lw=2,zorder=8))
        phi=np.degrees(np.arctan2(Y,X)); ax.add_patch(Arc((0,0),3.5,3.5,theta1=0,theta2=phi,color=orange,lw=2,zorder=7))
        ax.text(2.12,.30,r'$\phi$',color=orange,va='center'); ax.text(3.3,1.12,r'$\vec{s}$',color=orange,ha='center',va='bottom')
        ax.text(X/2,-.19,r'$\vec{x}$',color=blue,ha='center',va='top'); ax.text(X+.30,Y/2,r'$\vec{y}$',color=blue,va='center')
        ax.text(10.15,.18,r'$x$',ha='center'); ax.text(.15,3.65,r'$y$',va='center'); ax.text(-.15,-.2,r'$O$',ha='right',va='top')
        ax.text(4.0,3.05,'Trajectory',color='#4d5963',ha='center',fontsize=17)
        fig.subplots_adjust(left=.02,right=.98,bottom=.04,top=.96)
        fig.canvas.draw(); renderer=fig.canvas.get_renderer(); boxes=[t.get_window_extent(renderer) for t in ax.texts if t.get_text()]
        assert all(fig.bbox.contains(*b.min) and fig.bbox.contains(*b.max) for b in boxes)
        assert not any(a.overlaps(b) for i,a in enumerate(boxes) for b in boxes[i+1:])
        fig.savefig(OUT/'soccer-displacement.svg',metadata={'Date':None}); fig.savefig(OUT/'soccer-displacement-preview.png'); plt.close(fig)
if __name__=='__main__': generate()
