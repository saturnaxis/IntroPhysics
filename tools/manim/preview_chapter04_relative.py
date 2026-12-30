"""Geometry-only previews and independent model checks, without Manim."""
import ast
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch
from matplotlib import rcParams
rcParams.update({'font.size':20})
root=Path(__file__).parent
scope={'np':np}
tree=ast.parse((root/'chapter04_relative_manim.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,(ast.Assign,ast.FunctionDef))],type_ignores=[]),'geometry','exec'),scope)
state,T,G,U,VY,SCALE,ORIGINS=(scope[k] for k in ('state','T','G','U','VY','SCALE','ORIGINS'))
for t in np.linspace(0,T,361):
    r,q,v,w,a=state(t)
    np.testing.assert_allclose(r-q,[U*t,0,0]);np.testing.assert_allclose(v-w,[U,0,0]);np.testing.assert_allclose(a,[0,-G,0])
    for i in range(2):
        np.testing.assert_allclose((state(t+1e-4)[i]-state(t-1e-4)[i])/2e-4,state(t)[i+2],atol=1e-8)
        np.testing.assert_allclose((state(t+1e-4)[i+2]-state(t-1e-4)[i+2])/2e-4,a,atol=1e-8)
        x=ORIGINS[i]+SCALE*state(t)[i]
        for end in (x,x+.1*state(t)[i+2],x+[.24,-.72,0]):
            assert (-7.1<end[0]<0 if i==0 else 0<end[0]<7.1) and -2.6<end[1]<2.7
np.testing.assert_allclose(state(T)[1],[0,0,0],atol=1e-12)
print('361 synchronized samples: transform, derivatives, acceleration, bounds and landing passed')
for t,name in [(0,'launch'),(T/2,'apex'),(T,'landing')]:
    fig=plt.figure(figsize=(12.8,7.2),dpi=120,facecolor='#101820');ax=fig.add_subplot(111,facecolor='#101820')
    ax.plot([0,0],[-2.5,3.25],color=scope['GRAY'],alpha=.35)
    for i,title in enumerate(['Ground frame','Cart frame']):
        o=ORIGINS[i];x=o+SCALE*state(t)[i];cart=o+np.array([SCALE*U*t if i==0 else 0,0,0])
        ax.text((-3.5,3.5)[i],3.35,title,color='white',ha='center');ax.text((-3.5,3.5)[i],2.8,('S',"S'")[i],color='white',ha='center')
        ax.plot([o[0]-.35,o[0]+4.5],[o[1],o[1]],color=scope['GRAY']);ax.plot([o[0],o[0]],[o[1],o[1]+2.85],color=scope['GRAY'])
        ax.text(o[0]+4.5,o[1]-.25,('x',"x'")[i],color='white',ha='center');ax.text(o[0]-.2,o[1]+2.85,('y',"y'")[i],color='white',ha='right')
        path=np.array([o+SCALE*state(s)[i] for s in np.linspace(0,T/2 if i else T,100)])
        ax.plot(path[:,0],path[:,1],'--',color=scope['BLUE'])
        ax.add_patch(Rectangle((cart[0]-.325,cart[1]-.25),.65,.25,ec=scope['GRAY'],fc='#38434c'))
        for d in (-.22,.22):ax.add_patch(Circle((cart[0]+d,cart[1]-.31),.075,color=scope['GRAY']))
        for delta,col in [(state(t)[i+2]*.1,scope['GREEN']),(np.array([0,-.72,0]),scope['PURPLE'])]:
            start=x+np.array([.24,0,0]) if col==scope['PURPLE'] else x
            if np.linalg.norm(delta)>=.015:ax.add_patch(FancyArrowPatch(start[:2],(start+delta)[:2],arrowstyle='-|>',mutation_scale=15,color=col,lw=2.5,shrinkA=0,shrinkB=0))
        ax.scatter(*x[:2],s=40,c='white',zorder=5)
    ax.text(0,-2.65,r"$x'=x-ut,\qquad y'=y$",color='white',ha='center');ax.text(-2.5,-3.35,'Velocity',color=scope['GREEN'],ha='center');ax.text(1.4,-3.35,'Acceleration (offset)',color=scope['PURPLE'],ha='center')
    ax.set(xlim=(-7.111,7.111),ylim=(-4,4),aspect='equal');ax.axis('off');fig.subplots_adjust(0,0,1,1);fig.savefig(root/f'm04-{name}-storyboard.png');plt.close(fig)
