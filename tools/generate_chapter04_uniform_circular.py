"""Compose an illustrative disk asset with exact circular-motion geometry."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import FancyArrowPatch, Circle
rcParams.update({'font.size': 20, 'svg.hashsalt': 'uniform-circular'})
root = Path(__file__).resolve().parents[1] / 'Chapter04/figures'
fig = plt.figure(figsize=(10,5), dpi=120)
ax = fig.add_subplot(111)
ax.imshow(plt.imread(root/'rotating-disk.png'), extent=(-1.16,1.16,-1.16,1.16))
angle = np.radians(35)
r = .88*np.array([np.cos(angle),np.sin(angle)])
v = .65*np.array([-np.sin(angle),np.cos(angle)])
a = -.48*r/np.linalg.norm(r)
assert abs(r@v)<1e-12 and r@a<0 and abs(r[0]*a[1]-r[1]*a[0])<1e-12
ax.add_patch(Circle((0,0),np.linalg.norm(r),fill=False,ls='--',lw=1.5,ec='#444444'))
def arrow(start,end,color):
    ax.add_patch(FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=20,lw=3,color=color,shrinkA=0,shrinkB=0,zorder=3))
# Show the radius at an earlier angular position to avoid overlapping arrows.
angle_r = angle - np.radians(60)
r_earlier = np.linalg.norm(r)*np.array([np.cos(angle_r),np.sin(angle_r)])
assert np.isclose(np.linalg.norm(r_earlier),np.linalg.norm(r))
assert np.isclose(r_earlier@r/np.linalg.norm(r)**2,.5)
arrow((0,0),r_earlier,'#174d91')
# Radial guide lies behind the inward acceleration vector.
ax.plot([0,r[0]],[0,r[1]],color='#444444',ls='--',lw=1.5,zorder=1.5)
arrow(r,r+a,'#762080')
arrow(r,r+v,'#17632d')
ax.scatter(*r,s=85,c='#202020',zorder=5)
ax.scatter(0,0,s=25,c='#202020',zorder=5)
ax.text(-.13,-.12,'$O$',ha='right',va='top')
ax.text(.42,-.34,r'$\vec{r}$',color='#174d91',ha='center')
ax.text(.62,.16,r'$\vec{a}_c$',color='#762080',ha='left')
ax.text(.45,.98,r'$\vec{v}$',color='#17632d',ha='left')
phi=np.linspace(2.1,3.3,100)
ax.plot(1.07*np.cos(phi),1.07*np.sin(phi),color='#333333',lw=2)
arrow((1.07*np.cos(phi[-5]),1.07*np.sin(phi[-5])),(1.07*np.cos(phi[-1]),1.07*np.sin(phi[-1])),'#333333')
ax.set(xlim=(-1.2,1.2),ylim=(-1.2,1.2),aspect='equal')
ax.axis('off')
fig.subplots_adjust(left=.02,right=.98,bottom=.02,top=.98)
fig.savefig(root/'uniform-circular-motion.svg',bbox_inches='tight',pad_inches=.04,metadata={'Date':None})
fig.savefig(root/'uniform-circular-motion-preview.png',bbox_inches='tight',pad_inches=.04)
