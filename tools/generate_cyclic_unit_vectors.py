"""Reproduce the schematic cyclic unit-vector mnemonic (not a physical plane)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

OUT = Path(__file__).resolve().parents[1]/'Chapter02/figures/cross-unit-vectors.png'

def verify():
    basis = np.eye(3)
    for i in range(3):
        for j in range(3):
            expected = np.zeros(3) if i == j else (1 if (j-i)%3 == 1 else -1)*basis[3-i-j]
            np.testing.assert_array_equal(np.cross(basis[i], basis[j]), expected)

def generate():
    verify()
    fig, ax = plt.subplots(figsize=(8.5,4.5), facecolor='white')
    ax.set(xlim=(-1.5,4.25), ylim=(-1.6,1.4), aspect='equal')
    ax.axis('off')
    angles = np.deg2rad([90,-30,-150])
    for i, label in enumerate([r'$\hat{i}$',r'$\hat{j}$',r'$\hat{k}$']):
        x,y = np.cos(angles[i]),np.sin(angles[i])
        ax.text(x,y,label,fontsize=30,ha='center',va='center',color='#222222')
        t = np.linspace(angles[i]-.25,angles[i]-2*np.pi/3+.25,80)
        ax.plot(np.cos(t[:-5]),np.sin(t[:-5]),color='#39835a',lw=2.5)
        ax.add_patch(FancyArrowPatch((np.cos(t[-5]),np.sin(t[-5])),(np.cos(t[-1]),np.sin(t[-1])),arrowstyle='-|>',mutation_scale=18,color='#39835a',lw=2.5))
    ax.text(0,.19,'Forward: positive',ha='center',fontsize=14,color='#286846')
    ax.text(0,-.08,'Reverse: negative',ha='center',fontsize=14,color='#8a4812')
    ax.text(0,-1.29,'Same unit vector: zero',ha='center',fontsize=14,color='#222222')
    ax.text(2.65,.48,r'$\hat{i}\times\hat{j}=\hat{k}$',ha='center',va='center',fontsize=25,color='#286846')
    ax.text(2.65,-.48,r'$\hat{j}\times\hat{i}=-\hat{k}$',ha='center',va='center',fontsize=25,color='#8a4812')
    fig.savefig(OUT,dpi=240,bbox_inches='tight',pad_inches=.12,facecolor='white')
    plt.close(fig)

if __name__ == '__main__':
    generate()
