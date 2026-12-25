"""Reproduce the wrench problem diagram; force arrows share a schematic scale."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import matplotlib.patheffects as pe

OUT = Path(__file__).resolve().parents[1]/'Chapter02/figures/wrench-torque.png'
R, F = .25, 20.
ANGLES = (40., -45.)

def generate():
    # Pixel calibration: nut center (246, 365), force application (1810, 365).
    # Isotropic mapping preserves the overhead photograph's aspect ratio.
    image = plt.imread(OUT.with_name('wrench-original.png'))
    h, w = image.shape[:2]
    scale = R / (1810 - 246)
    extent = (-246*scale, (w-246)*scale, (365-h)*scale, 365*scale)
    fig, axes = plt.subplots(2, 1, figsize=(7, 5.3), facecolor='white')
    for ax, angle, panel in zip(axes, ANGLES, ('(a)', '(b)')):
        t = np.deg2rad(angle)
        force = F*np.array([np.cos(t), np.sin(t)])
        np.testing.assert_allclose(np.linalg.norm(force), F)
        np.testing.assert_allclose(np.rad2deg(np.arctan2(force[1], force[0])), angle)
        assert np.sign(np.cross([R,0,0], [*force,0])[2]) == np.sign(angle)
        ax.set(xlim=(-.075,.43), ylim=(-.105,.105), aspect='equal')
        ax.axis('off')
        ax.imshow(image, extent=extent, zorder=0)
        ax.plot(0,0,'ko',ms=4,zorder=5)
        ax.plot([R,.39],[0,0],ls='--',color='#999999',lw=1)
        position = ax.annotate('',xy=(R,0),xytext=(0,0),arrowprops=dict(arrowstyle='->',color='#245b94',lw=2.5,shrinkA=0,shrinkB=0))
        position.arrow_patch.set_path_effects([pe.Stroke(linewidth=4.5, foreground='white'), pe.Normal()])
        tip=np.array([R,0])+.115*force/F
        applied = ax.annotate('',xy=tip,xytext=(R,0),arrowprops=dict(arrowstyle='->',color='#a45b13',lw=2.8,mutation_scale=17,shrinkA=0,shrinkB=0))
        applied.arrow_patch.set_path_effects([pe.Stroke(linewidth=4.8, foreground='white'), pe.Normal()])
        ax.add_patch(Arc((R,0),.095,.095,theta1=min(0,angle),theta2=max(0,angle),color='#a45b13',lw=1.6))
        ax.text(R+.085*np.cos(t/2),.085*np.sin(t/2),f'{abs(angle):.0f}°',fontsize=15,color='#a45b13',ha='left',va='bottom' if angle>0 else 'top')
        ax.text(tip[0]+.008,tip[1],r'$\vec F$',fontsize=18,color='#a45b13',va='center')
        ax.text(.13,.046 if angle<0 else -.046,r'$\vec R$ = 0.25 m',fontsize=16,color='#245b94',ha='center',va='center')
        ax.text(.30,.095 if angle>0 else -.095,'20.0 N',fontsize=14,color='#a45b13',ha='right',va='center')
        ax.text(-.065,.075,panel,fontsize=16)
    fig.subplots_adjust(hspace=.06)
    fig.savefig(OUT,dpi=240,bbox_inches='tight',pad_inches=.12,facecolor='white')
    plt.close(fig)

if __name__ == '__main__':
    generate()
