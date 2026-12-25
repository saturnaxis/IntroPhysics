"""Reproduce Figure 2.17 using illustrative right-handed geometry."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from generate_coordinate_figures import cone_arrow

A = np.array([2., 0., 0.])
B = np.array([1., 1., 0.])
C = np.cross(A, B)
OUT = Path(__file__).resolve().parents[1]/'Chapter02/figures/cross-product.png'

def generate():
    assert np.allclose(C, [0, 0, 2]) and np.allclose(np.cross(B, A), -C)
    assert np.isclose(A @ C, 0) and np.isclose(B @ C, 0)
    theta = np.arccos(A @ B/(np.linalg.norm(A)*np.linalg.norm(B)))
    assert np.isclose(theta, np.pi/4)
    fig = plt.figure(figsize=(6.4, 5.2), facecolor='white')
    ax = fig.add_axes([.02,.02,.96,.96], projection='3d', computed_zorder=False)
    ax.set(xlim=(-.8,2.8), ylim=(-1.3,2.3), zlim=(-2.4,2.4))
    ax.set_box_aspect((3.6,3.6,4.8)); ax.set_proj_type('ortho'); ax.view_init(elev=25, azim=-55); ax.set_axis_off()
    # Scale the plane about its center; keep all vector coordinates unchanged.
    plane = np.array([[-.5,-.5,0],[2.5,-.5,0],[2.5,1.8,0],[-.5,1.8,0]])
    plane = plane.mean(axis=0) + 1.2*(plane-plane.mean(axis=0))
    # Explicit painter order: below-plane product, translucent plane, foreground vectors.
    for v, color, layer in [(-C,'#76529a',1),(A,'#205b9b',3),(B,'#a45b13',3),(C,'#39835a',4)]:
        cone_arrow(ax, np.zeros(3), v, color)
        ax.lines[-1].set_zorder(layer)
        ax.collections[-1].set_zorder(layer)
    ax.add_collection3d(Poly3DCollection([plane], facecolor='#8295a6', edgecolor='#788b9a', alpha=.35, zorder=2))
    t = np.linspace(0, theta, 80); ax.plot(.65*np.cos(t), .65*np.sin(t), np.zeros_like(t), color='#333333', lw=1.5, zorder=5)
    ax.text(1.10*np.cos(theta/2), 1.10*np.sin(theta/2), -.08, r'$\phi$',  fontsize=13, color='#333333', zorder=6)
    for p, label, color in [(A+[.16,-.12,0],r'$\vec A$','#205b9b'),(B+[.12,.12,.03],r'$\vec B$','#a45b13'),(C+[.12,.08,.05],r'$\vec A\times\vec B$','#39835a'),(-C+[.12,.08,-.08],r'$\vec B\times\vec A$','#76529a')]:
        ax.text(*p, label, fontsize=19, color=color, ha='left', va='center', zorder=6)
    ax.scatter(0,0,0,color='#222222',s=18,depthshade=False,zorder=5)
    fig.savefig(OUT,dpi=200,facecolor='white'); from PIL import Image, ImageChops; im=Image.open(OUT).convert('RGB'); bounds=ImageChops.difference(im, Image.new('RGB',im.size,'white')).getbbox(); x0,y0,x1,y1=bounds; im.crop((max(0,x0-65),max(0,y0-65),min(im.width,x1+65),min(im.height,y1+65))).save(OUT); plt.close(fig)

if __name__ == '__main__':
    generate()
