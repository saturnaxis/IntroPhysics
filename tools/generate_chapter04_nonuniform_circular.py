"""Nonuniform circular motion: exact acceleration component construction."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import Circle, FancyArrowPatch
rcParams.update({'font.size': 20, 'svg.hashsalt': 'nonuniform-circular'})
root = Path(__file__).resolve().parents[1] / 'Chapter04/figures'
fig = plt.figure(figsize=(10,5), dpi=120)
ax = fig.add_subplot(111)
ax.imshow(plt.imread(root/'rotating-disk.png'), extent=(-1.16,1.16,-1.16,1.16))
angle = np.radians(25)
er = np.array([np.cos(angle), np.sin(angle)])
et = np.array([-np.sin(angle), np.cos(angle)])
r = .88*er
ac = -.64*er
at = .48*et
a = ac+at
assert np.isclose(ac@at,0) and ac@r<0 and at@et>0
assert np.isclose(np.linalg.norm(a),.8)
ax.add_patch(Circle((0,0),.88,fill=False,ls='--',lw=1.5,ec='#444444'))
ax.plot([0,r[0]],[0,r[1]],ls='--',color='#444444',lw=1.5)
for p,q in [(r+ac,r+a),(r+at,r+a)]:
    ax.plot([p[0],q[0]],[p[1],q[1]],ls=':',color='#555555',lw=1.8)
def arrow(start,end,color):
    ax.add_patch(FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=20,lw=3,color=color,shrinkA=0,shrinkB=0,zorder=4))
arrow(r,r+ac,'#762080')
arrow(r,r+at,'#17632d')
arrow(r,r+a,'#a34b16')
ax.scatter(*r,s=85,c='#202020',zorder=5)
ax.scatter(0,0,s=25,c='#202020',zorder=5)
ax.text(-.09,-.10,'$O$',ha='right',va='top')
ax.text(.48,.07,r'$\vec{a}_c$',color='#762080',ha='center',va='top')
ax.text(.75,.61,r'$\vec{a}_T$',color='#17632d',ha='left')
ax.text(.43,.49,r'$\vec{a}$',color='#a34b16',ha='right')
phi = np.linspace(2.1,3.3,100)
ax.plot(1.07*np.cos(phi),1.07*np.sin(phi),color='#333333',lw=2)
arrow(1.07*np.array([np.cos(phi[-5]),np.sin(phi[-5])]),1.07*np.array([np.cos(phi[-1]),np.sin(phi[-1])]),'#333333')
ax.set(xlim=(-1.2,1.2),ylim=(-1.2,1.2),aspect='equal')
ax.axis('off')
fig.subplots_adjust(left=.02,right=.98,bottom=.02,top=.98)
fig.savefig(root/'nonuniform-circular-motion.svg',bbox_inches='tight',pad_inches=.04,metadata={'Date':None})
fig.savefig(root/'nonuniform-circular-motion-preview.png',bbox_inches='tight',pad_inches=.04)
