"""Original qualitative skier schematic; run from repository root."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
out=Path(__file__).resolve().parents[1]/'Chapter04/figures'
with plt.rc_context({'font.size':20,'svg.fonttype':'none'}):
    fig,ax=plt.subplots(figsize=(10,5),dpi=120)
    m=np.tan(np.deg2rad(15)); x=np.array([0,9]); y=-m*x
    ax.fill_between(x,y,-3.2,color='#dceaf2'); ax.plot(x,y,color='#607d8b',lw=2)
    ax.add_patch(Polygon([(-1.5,0),(-1.5,0.9),(-.2,.9),(-.2,0)],facecolor='#b98a62',edgecolor='#59483d'))
    ax.add_patch(Polygon([(-1.7,.9),(-.85,1.5),(0,.9)],facecolor='#526878',edgecolor='#394c58'))
    ax.text(-1.05,1.65,'Ski lodge',ha='center')
    ax.annotate('',(9.4,0),(0,0),arrowprops=dict(arrowstyle='->',lw=1.8,color='black'))
    ax.annotate('',(0,1.7),(0,-.4),arrowprops=dict(arrowstyle='->',lw=1.8,color='black'))
    ax.text(9.45,0,'$x$',va='center'); ax.text(.12,1.65,'$y$'); ax.text(-.15,-.3,'$O$',ha='right')
    th=np.linspace(0,-np.deg2rad(15),40); ax.plot(2*np.cos(th),2*np.sin(th),color='black',lw=1.3); ax.text(2.15,-.23,r'$15^\circ$',va='center')
    sx=4.8; sy=-m*sx
    # Simple original skier silhouette, with skis parallel to the slope.
    ax.plot([sx-.5,sx+.6],[sy+.05+m*.5,sy+.05-m*.6],color='#334155',lw=3)
    ax.plot([sx-.18,sx+.12,sx-.05],[sy+.1,sy+.48,sy+.83],color='#273c56',lw=5,solid_capstyle='round')
    ax.plot([sx+.12,sx+.42],[sy+.48,sy+.12],color='#273c56',lw=4)
    ax.plot([sx-.05,sx+.37],[sy+.83,sy+.6],color='#b84d38',lw=5,solid_capstyle='round')
    ax.add_patch(Circle((sx+.06,sy+1.03),.15,facecolor='#e1ad83',edgecolor='#273c56'))
    start=np.array([sx+.65,sy+.55]); d=2.4*np.array([np.cos(np.deg2rad(15)),-np.sin(np.deg2rad(15))]); end=start+d
    ax.annotate('',end,start,arrowprops=dict(arrowstyle='-|>',lw=2.5,color='#7b3294'))
    ax.plot([start[0],end[0],end[0]],[start[1],start[1],end[1]],'--',color='#7b3294',lw=1.5)
    ax.text(start[0]+d[0]/2,start[1]+.12,r'$a_x$',ha='center',color='#7b3294')
    ax.text(end[0]+.12,start[1]+d[1]/2,r'$a_y$',va='center',color='#7b3294')
    ax.text(start[0]+d[0]/2,start[1]+d[1]/2-.63,r'$a=2.1\ \mathrm{m/s^2}$',ha='center',color='#7b3294')
    ax.set(xlim=(-2,10),ylim=(-3.1,2.1),aspect='equal'); ax.axis('off'); fig.tight_layout()
    fig.savefig(out/'skier-schematic.svg'); fig.savefig(out/'skier-schematic-preview.png'); plt.close(fig)
