"""Generate problem figures from retained generated context art and exact force data."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'Chapter02/figures'
ART = OUT / 'dog-scenes-original.png'
NAMES = ['Astro', 'Balto', 'Clifford']
MAG = np.array([160., 200., 140.])
ANGLES = np.array([-55., 30., 145.])
FORCES = MAG[:, None]*np.column_stack((np.cos(np.deg2rad(ANGLES)), np.sin(np.deg2rad(ANGLES))))
F3 = np.array([[10., -20.4, 2.], [-15., 0., -6.2], [5., 12.5, 0.]])
COLORS = ['#245b94', '#a45b13', '#28734e']

def cone(ax, v, color):
    u = v/np.linalg.norm(v); base = v-2.5*u
    a = np.cross(u, np.eye(3)[np.argmin(abs(u))]); a /= np.linalg.norm(a); b = np.cross(u,a)
    ring = [base+1.05*(np.cos(t)*a+np.sin(t)*b) for t in np.linspace(0,2*np.pi,17)[:-1]]
    ax.plot(*np.array([np.zeros(3),base]).T,color=color,lw=3)
    ax.add_collection3d(Poly3DCollection([[v,ring[i],ring[(i+1)%16]] for i in range(16)]+[ring],facecolor=color,edgecolor='none'))

def generate():
    im = Image.open(ART).convert('RGB'); w,h = im.size
    for idx in range(2):
        fig = plt.figure(figsize=(8,7.7),facecolor='white')
        gs = fig.add_gridspec(2,1,height_ratios=[1,2.05],left=.10,right=.94,bottom=.08,top=.985,hspace=.015)
        photo = fig.add_subplot(gs[0]); photo.imshow(im.crop((0,idx*h//2,w,(idx+1)*h//2))); photo.axis('off')
        labels = [('Dug',.19,.36),('Clifford',.77,.14),('Balto',.31,.10),('Astro',.87,.76)] if idx == 0 else [('$F_1$',.15,.39),('$F_2$',.86,.40),('$F_3$',.46,.14)]
        for name,x,y in labels: photo.text(x,1-y,name,transform=photo.transAxes,ha='center',va='center',fontsize=12,color='white',bbox=dict(facecolor='#222222',alpha=.85,edgecolor='none',pad=3))
        if idx == 0:
            ax = fig.add_subplot(gs[1]); ax.set_aspect('equal'); ax.set(xlim=(-220,240),ylim=(-200,200),xlabel='East, x (N)',ylabel='North, y (N)'); ax.set_xticks(np.arange(-200,201,100)); ax.set_yticks(np.arange(-200,201,100)); ax.grid(alpha=.22); ax.axhline(0,color='.6',lw=1); ax.axvline(0,color='.6',lw=1)
            for name,v,m,ang,col in zip(NAMES,FORCES,MAG,ANGLES,COLORS):
                ax.annotate('',xy=v,xytext=(0,0),arrowprops=dict(arrowstyle='->',mutation_scale=18,lw=3,color=col,shrinkA=0,shrinkB=0)); ax.annotate(f'{name}\n{m:.0f} N',v,xytext=(9 if v[0]>0 else -9,9 if v[1]>0 else -9),textcoords='offset points',ha='left' if v[0]>0 else 'right',va='bottom' if v[1]>0 else 'top',color=col,fontsize=12)
            ax.plot(0,0,'ko',ms=5); ax.text(.02,.02,'Dug: unknown force',transform=ax.transAxes,fontsize=12); ax.tick_params(labelsize=12); ax.xaxis.label.set_size(14); ax.yaxis.label.set_size(14)
        else:
            ax = fig.add_subplot(gs[1],projection='3d'); ax.set_proj_type('ortho'); ax.view_init(elev=22,azim=-155); ax.set(xlim=(-25,25),ylim=(-25,25),zlim=(-25,25),xlabel='x (N)',ylabel='y (N)',zlabel='z (N)'); ax.set_box_aspect((1,1,1),zoom=1.02);
            for axis in (ax.xaxis,ax.yaxis,ax.zaxis): axis.set_pane_color((1,1,1,1))
            ax.set_xticks([-20,0,20]); ax.set_yticks([-20,0,20]); ax.set_zticks([-20,0,20]); ax.tick_params(labelsize=12); ax.xaxis.label.set_size(14); ax.yaxis.label.set_size(14)
            for i,(v,col) in enumerate(zip(F3,COLORS),1):
                cone(ax,v,col); ax.text(*(v+np.array([0,4 if i == 2 else 0,3.5])),f'$F_{i}$',color=col,fontsize=16,ha='center',va='bottom')
            ax.zaxis.label.set_size(14); ax.xaxis.labelpad=10; ax.yaxis.labelpad=10; ax.zaxis.labelpad=10; ax.scatter(0,0,0,color='black',s=18)
        fig.savefig(OUT / ['dog-pull.png','dogs-stick.png'][idx],dpi=170); plt.close(fig)
if __name__ == '__main__': generate()
