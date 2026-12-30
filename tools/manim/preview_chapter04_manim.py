"""Geometry-only storyboard, not a Manim render."""
import ast
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
root=Path(__file__).parent
source=ast.parse((root/'chapter04_manim.py').read_text())
scope={'np':np}
exec(compile(ast.Module(body=[n for n in source.body if isinstance(n,(ast.Assign,ast.FunctionDef))],type_ignores=[]),'scene','exec'),scope)
r,p,v,a=[scope[k] for k in ('position','point','velocity','average_velocity')]
rcParams.update({'font.size':20})
for h,name in [(1,'initial'),(.32,'intermediate'),(.02,'limit')]:
    fig=plt.figure(figsize=(12.8,7.2),dpi=100,facecolor='#101820')
    ax=fig.add_subplot(111)
    ax.set_facecolor('#101820'); ax.set_xlim(-7.11,7.11); ax.set_ylim(-4,4); ax.set_aspect('equal'); ax.axis('off')
    fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
    def arrow(s,e,c):
        ax.annotate('',e[:2],s[:2],arrowprops={'arrowstyle':'-|>','color':c,'lw':2,'mutation_scale':min(16, max(2, 35*np.linalg.norm(e-s))),'shrinkA':0,'shrinkB':0})
    def text(x,y,s,c='white',size=20): ax.text(x,y,s,color=c,fontsize=size,ha='center',va='center')
    o,b,q=p(np.zeros(3)),p(r(0)),p(r(h))
    for end,label in [(np.array([4.3,0,0]),'x'),(np.array([0,4.5,0]),'y'),(np.array([0,0,4.1]),'z')]:
        e=p(end); arrow(o,e,'#b7c2cc'); text(e[0]+.15,e[1]+.2,label)
    curve=np.array([p(r(t)) for t in np.linspace(-.12,1.2,180)])
    ax.plot(curve[:,0],curve[:,1],color='#b7c2cc',lw=2)
    arrow(o,b,'#75b8ff');
    if name!='limit': arrow(o,q,'#75b8ff'); arrow(b,q,'#ffab70')
    e=p(r(0)+.57*v(0)); arrow(b,e,'#77d9a4')
    ax.scatter([b[0]],[b[1]],c=['white'],s=30)
    if name!='limit': ax.scatter([q[0]],[q[1]],c=['#ffab70'],s=30)
    text(o[0],o[1]-.25,'O'); text(b[0]-.3,b[1],r'$P_1$'); text(e[0],e[1]+.25,r'$\vec{v}(t_1)$','#77d9a4')
    mid=o+.72*(b-o)+np.array([-.55,0,0]); text(mid[0],mid[1],r'$\vec r(t_1)$','#75b8ff')
    anchor=np.array([2.15,-1.7,0.]); arrow(anchor,anchor+.66*scope['project'](v(0)),'#77d9a4')
    if name!='limit':
        arrow(np.array([-5.2,3.45,0]),np.array([-4.65,3.45,0]),'#75b8ff'); text(-4.05,3.45,r'$\vec r(t_2)$','#75b8ff')
        arrow(np.array([-3.1,3.45,0]),np.array([-2.55,3.45,0]),'#ffab70'); text(-1.95,3.45,r'$\Delta\vec r$','#ffab70')
        text(3.55,2.1,rf'$\Delta t={h:.2f}$'); text(3.55,1.05,r'$\bar{\vec{v}}=\frac{\Delta\vec r}{\Delta t}$','#ffab70',25)
        arrow(anchor,anchor+.66*scope['project'](a(h)),'#ffab70'); text(3.05,-2.5,r'$\bar{\vec{v}}$','#ffab70')
    else: text(3.55,1.05,r'$\vec v(t_1)=\lim_{\Delta t\to0}\frac{\Delta\vec r}{\Delta t}$','#77d9a4',23)
    text(4.05,-2.5,r'$\vec v(t_1)$','#77d9a4')
    fig.savefig(root/f'm01-{name}-storyboard.png'); plt.close(fig)
