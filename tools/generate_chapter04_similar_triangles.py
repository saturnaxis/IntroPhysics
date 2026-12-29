"""Exact finite-angle position and velocity triangles for circular motion."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import FancyArrowPatch, Arc
rcParams.update({'font.size':20,'svg.hashsalt':'circular-triangles'})
root = Path(__file__).resolve().parents[1]/'Chapter04/figures'
angles = np.radians([-25,35])
r = np.column_stack((np.cos(angles),np.sin(angles)))
rotation = np.array([[0,-1],[1,0]])
v = r @ rotation.T
assert np.allclose(np.linalg.norm(r,axis=1),1)
assert np.allclose(np.linalg.norm(v,axis=1),1)
assert np.allclose(np.sum(r*v,axis=1),0)
assert np.isclose(np.linalg.norm(r[1]-r[0]),2*np.sin(np.diff(angles)[0]/2))
assert np.allclose(v[1]-v[0],rotation@(r[1]-r[0]))
fig = plt.figure(figsize=(10,5),dpi=120)
ax = fig.add_subplot(121)
bx = fig.add_subplot(122)
blue,green,orange,purple = '#174d91','#17632d','#b54b10','#762080'
def arrow(axis,start,end,color):
    axis.add_patch(FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=18,lw=2.5,color=color,shrinkA=0,shrinkB=0,zorder=3))
phi = np.linspace(-.85,1.0,150)
ax.plot(np.cos(phi),np.sin(phi),'--',color='#888888',lw=1.5)
for i in range(2):
    arrow(ax,(0,0),r[i],blue)
    arrow(ax,r[i],r[i]+.38*v[i],green)
    arrow(bx,(0,0),v[i],green)
arrow(ax,r[0],r[1],orange)
arrow(bx,v[0],v[1],purple)
ax.add_patch(Arc((0,0),.52,.52,theta1=-25,theta2=35,color='#444444',lw=1.5))
bx.add_patch(Arc((0,0),.52,.52,theta1=65,theta2=125,color='#444444',lw=1.5))
ax.text(.33,.02,r'$\Delta\theta$',ha='left',va='center',fontsize='large')
bx.text(-.03,.35,r'$\Delta\theta$',ha='center',va='bottom',fontsize='large')
ax.text(.45,-.43,r'$\vec r(t)$',color=blue,ha='center')
ax.text(.35,.51,r'$\vec r(t+\Delta t)$',color=blue,ha='center')
ax.text(1.03,.12,r'$\Delta\vec r$',color=orange,ha='left')
ax.text(1.23,-.22,r'$\vec v(t)$',color=green,ha='left',fontsize='large')
ax.text(.60,1.02,r'$\vec v(t+\Delta t)$',color=green,ha='center',fontsize='large')
bx.text(.47,.47,r'$\vec v(t)$',color=green,ha='left')
bx.text(-.50,.43,r'$\vec v(t+\Delta t)$',color=green,ha='right')
bx.text(-.07,1.02,r'$\Delta\vec v$',color=purple,ha='center')
for axis in (ax,bx):
    axis.scatter(0,0,s=22,c='#222222',zorder=5)
    axis.set_aspect('equal')
    axis.axis('off')
ax.text(-.06,-.06,'$O$',ha='right',va='top')
ax.set(xlim=(-.22,1.72),ylim=(-.68,1.22))
bx.set(xlim=(-1.38,1.02),ylim=(-.25,1.65))
ax.set_position([.025,.07,.45,.86])
bx.set_position([.39,.07,.55,.86])
fig.savefig(root/'circular-similar-triangles.svg',metadata={'Date':None})
fig.savefig(root/'circular-similar-triangles-preview.png')
