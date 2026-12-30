"""Geometry-only storyboard; no Manim installation required."""
import ast
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from matplotlib import rcParams
rcParams.update({'font.size':20})
root=Path(__file__).parent
scope={'np':np}
tree=ast.parse((root/'chapter04_circular_manim.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,(ast.Assign,ast.FunctionDef))],type_ignores=[]),'geometry','exec'),scope)
for t,name in [(0,'initial'),(2,'quarter'),(4,'half')]:
    r,v,a=scope['state'](t); c=scope['CENTER']; x=c+r
    fig=plt.figure(figsize=(12.8,7.2),dpi=120,facecolor='#101820'); ax=fig.add_subplot(111,facecolor='#101820')
    ax.add_patch(Circle(c[:2],scope['R'],fill=False,ls='--',ec=scope['GRAY'],lw=1.5))
    for start,end,color in [(c,x,scope['BLUE']),(x,x+.85*a,scope['PURPLE']),(x,x+.85*v,scope['GREEN'])]:
        ax.add_patch(FancyArrowPatch(start[:2],end[:2],arrowstyle='-|>',mutation_scale=18,lw=3,color=color,shrinkA=0,shrinkB=0))
    ax.scatter([c[0],x[0]],[c[1],x[1]],s=[20,45],c='white',zorder=5)
    for y,s,col in [(2.2,r'$\vec r$   Position',scope['BLUE']),(1.55,r'$\vec{\rm v}$   Velocity',scope['GREEN']),(.9,r'$\vec a_c$   Acceleration',scope['PURPLE']),(-.5,r'${\rm v}=r\omega=\mathrm{constant}$',scope['GREEN']),(-1.25,r'$a_c=\frac{{\rm v}^2}{r}$',scope['PURPLE']),(-2,r'$\vec{\rm v}\perp\vec a_c$','white')]:
        ax.text(1.1,y,s,color=col,va='center')
    ax.set(xlim=(-7.111,7.111),ylim=(-4,4),aspect='equal');ax.axis('off');fig.subplots_adjust(0,0,1,1)
    fig.savefig(root/f'm03-{name}-storyboard.png',facecolor=fig.get_facecolor());plt.close(fig)
