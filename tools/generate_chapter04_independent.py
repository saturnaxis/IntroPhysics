"""Printable equal-time comparison, adapted from the course two-ball GIF."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
OUT = Path(__file__).resolve().parents[1] / 'Chapter04/figures'

def generate():
    g, h, vx = 9.8, 2.45, 4.0
    t = np.linspace(0, np.sqrt(2*h/g), 6)
    y = h - .5*g*t**2
    x = vx*t
    red, blue = '#b32632', '#205b9b'
    with plt.rc_context({'font.size':20, 'svg.fonttype':'path', 'svg.hashsalt':'chapter04-independent'}):
        fig, ax = plt.subplots(figsize=(10,5), dpi=120)
        tt = np.linspace(0,t[-1],200)
        ax.plot(np.zeros_like(tt), h-.5*g*tt**2, '--', color=red, lw=2)
        ax.plot(vx*tt,h-.5*g*tt**2,'--',color=blue,lw=2)
        for i in range(1,len(t)):
            ax.plot([0,x[i]],[y[i],y[i]],'--',color='#777777',lw=1.3,zorder=1)
        ax.scatter(np.zeros_like(t),y,s=50,color=red,zorder=4,marker='o')
        ax.scatter(x[1:],y[1:],s=50,color=blue,zorder=4,marker='s')
        ax.scatter([0],[h],s=90,facecolor=blue,edgecolor=red,linewidth=2,zorder=5)
        ax.axhline(0,color='#555555',lw=2)
        ax.axhspan(-.12,0,color='#e2e5e7',zorder=0)
        ax.annotate('',(.65,h),(0.1,h),arrowprops=dict(arrowstyle='-|>',color=blue,lw=2))
        ax.text(.72,h+.04,r'$v_{0x}$',color=blue,va='bottom',fontsize=20)
        ax.text(-.12,h+.14,'Release',ha='right',va='bottom',fontsize=16)
        ax.text(-.13,1.25,'Dropped',color=red,ha='right',va='center',fontsize=17)
        ax.text(1.72,2.36,'Launched horizontally',color=blue,ha='left',fontsize=17)
        ax.text(2.96,.08,'Ground',ha='left',va='bottom',fontsize=16)
        ax.text(1.22,.48,r'Equal time intervals $\Delta t$',ha='center',fontsize=14)
        ax.set(xlim=(-1.12,3.95),ylim=(-.12,2.85),xlabel='$x$ (m)',ylabel='$y$ (m)')
        ax.set_aspect('equal'); ax.xaxis.set_major_locator(MultipleLocator(1)); ax.yaxis.set_major_locator(MultipleLocator(1))
        ax.xaxis.set_minor_locator(MultipleLocator(.5)); ax.yaxis.set_minor_locator(MultipleLocator(.5))
        ax.tick_params(which='major',direction='out',length=6,width=3); ax.tick_params(which='minor',direction='out',length=3,width=2)
        fig.subplots_adjust(left=.10,right=.98,bottom=.17,top=.97)
        fig.savefig(OUT/'independent-motion.svg',metadata={'Date':None}); fig.savefig(OUT/'independent-motion-preview.png'); plt.close(fig)
    assert np.allclose(np.diff(t),t[1]); assert np.allclose(np.diff(x),vx*t[1]); assert np.isclose(y[-1],0); assert np.all(np.diff(y)<0)
if __name__=='__main__': generate()
