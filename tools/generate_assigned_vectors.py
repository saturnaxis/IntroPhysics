"""Reproduce Figure 2.21 from the author's verified OpenStax screenshot."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

OUT = Path(__file__).resolve().parents[1]/'Chapter02/figures/vector-problems.png'
# All vectors share one physical scale, but have independent origins.
DATA = [('A',10,30,0,(3,20)), ('B',5,53,0,(20,20)), ('C',12,-60,0,(32,27)), ('D',20,143,180,(21,2)), ('F',20,210,180,(44,13))]

def generate():
    fig, ax = plt.subplots(figsize=(8,5.6),facecolor='white')
    ax.set(xlim=(-1,47),ylim=(-1,31),aspect='equal')
    ax.axis('off')
    blue='#245b94'
    for name, mag, angle, ref, origin in DATA:
        p=np.array(origin); t=np.deg2rad(angle); u=np.array([np.cos(t),np.sin(t)]); q=p+mag*u
        np.testing.assert_allclose(np.linalg.norm(q-p),mag)
        np.testing.assert_allclose(np.rad2deg(np.arctan2(*(q-p)[::-1]))%360,angle%360)
        r=3 if name!='B' else 2.3
        ax.plot([p[0],p[0]+(max(5,mag*abs(u[0])+1))*(1 if ref==0 else -1)],[p[1],p[1]],'--',color='#777777',lw=1)
        ax.annotate('',xy=q,xytext=p,arrowprops=dict(arrowstyle='->',color=blue,lw=2.4,mutation_scale=17,shrinkA=0,shrinkB=0))
        ax.plot(*p,'o',color=blue,ms=4)
        ax.add_patch(Arc(p,2*r,2*r,theta1=min(angle,ref),theta2=max(angle,ref),lw=1.3,color='#444444'))
        mid=np.deg2rad((angle+ref)/2); a=p+(r+1.5)*np.array([np.cos(mid),np.sin(mid)])
        if name == 'A':
            a[1] -= .45
        ax.text(*a,rf'${abs(angle-ref)}^\circ$',fontsize=13,ha='center',va='center')
        normal=np.array([-u[1],u[0]])
        side=1 if name in ('A','B','F') else -1
        m=p+.53*mag*u+side*1.6*normal
        rot=(angle+90)%180-90
        ax.text(*m,rf'$\vec{{{name}}}$ = {mag:g}',rotation=rot,rotation_mode='anchor',fontsize=15,color=blue,ha='center',va='center')
    for end in [(7,29),(3,33)]:
        ax.annotate('',xy=end,xytext=(3,29),arrowprops=dict(arrowstyle='->',lw=1.2,color='#333333',shrinkA=0,shrinkB=0),annotation_clip=False)
    ax.text(7.5,29,r'$x$',fontsize=13,va='center'); ax.text(3,33.3,r'$y$',fontsize=13,ha='center')
    ax.set_ylim(-1,35)
    fig.savefig(OUT,dpi=240,bbox_inches='tight',pad_inches=.12,facecolor='white')
    plt.close(fig)

if __name__=='__main__':
    generate()
