"""Recompose existing course vehicle artwork with exact velocity overlays."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import Rectangle, FancyArrowPatch

rcParams.update({'font.size': 20, 'svg.hashsalt': 'car-truck-relative'})
root = Path(__file__).resolve().parents[1]
out = root / 'Chapter04/figures'
original = Image.open(root / 'Chapter04/earth_frame_and_truck_frame_kinematics.png').convert('RGBA')
# Extract the existing overhead vehicle illustrations, without their road background.
def extract(name, bounds, polygon):
    asset = original.crop(bounds)
    mask = Image.new('L', asset.size, 0)
    ImageDraw.Draw(mask).polygon(polygon, fill=255)
    asset.putalpha(mask)
    asset.save(out / name)
    return np.asarray(asset)

car = extract('relative-car.png', (65,557,193,627), [(2,23),(12,9),(30,3),(104,3),(120,12),(126,27),(124,49),(111,60),(25,65),(9,55),(2,42)])
truck = extract('relative-truck.png', (371,150,439,364), [(8,0),(58,0),(64,8),(64,187),(58,204),(43,212),(19,211),(4,199),(0,181),(0,12)])
# Road geometry is intentionally schematic; no change of orientation between panels.
fig = plt.figure(figsize=(10,5.6),dpi=120)
ax = fig.add_subplot(121)
bx = fig.add_subplot(122)
fig.subplots_adjust(left=.025,right=.985,bottom=.04,top=.89,wspace=.08)
blue, red, purple = '#174d91','#a52725','#762080'
scale = .020
vce = np.array([80.,0.]); vte = np.array([0.,-70.]); vct = vce-vte
assert np.array_equal(vct,[80,70])
assert np.isclose(np.linalg.norm(vct),np.hypot(80,70))

def arrow(axis, start, delta, color, dashed=False):
    axis.add_patch(FancyArrowPatch(start, np.array(start)+delta, arrowstyle='-|>', mutation_scale=17, lw=2.5, color=color, linestyle='--' if dashed else '-', shrinkA=0,shrinkB=0,zorder=6))

def setup(axis, title):
    axis.set(xlim=(0,6),ylim=(0,6),aspect='equal')
    axis.axis('off')
    axis.set_title(title,fontsize='large',pad=8)
    arrow(axis,(5.05,5.0),(0,.58),'#222222')
    arrow(axis,(5.05,5.0),(.58,0),'#222222')
    axis.text(5.05,5.65,'N',ha='center',va='bottom',fontsize=12)
    axis.text(5.72,5.0,'E',ha='left',va='center',fontsize=12)

def vehicles(axis):
    axis.imshow(car,extent=(.42,1.65,2.37,3.04),zorder=4)
    axis.imshow(truck,extent=(3.75,4.36,3.65,5.57),zorder=4)

setup(ax,'(a) Earth frame')
ax.add_patch(Rectangle((0,0),6,6,fc='#dce8d2',zorder=0))
ax.add_patch(Rectangle((2.15,0),2.4,6,fc='#c4c6c8',zorder=1))
ax.add_patch(Rectangle((0,2.0),6,1.75,fc='#c4c6c8',zorder=1))
for x,y in [([0,2.15],[2.87,2.87]),([4.55,6],[2.87,2.87]),([3.15,3.15],[0,2]),([3.15,3.15],[3.75,6])]:
    ax.plot(x,y,'--',color='white',lw=1.6,zorder=2)
vehicles(ax)
arrow(ax,(1.65,2.7),scale*vce,blue)
arrow(ax,(4.05,3.65),scale*vte,red)
ax.text(1.7,2.22,r'$\vec{\rm v}_{CE}$ = 80 km/h',color=blue,fontsize=14,ha='center',bbox=dict(fc='white',ec='none',alpha=.9,pad=2))
ax.text(4.45,4.05,r'$\vec{\rm v}_{TE}$',color=red,fontsize=14,ha='left')
ax.text(4.45,3.66,'70 km/h',color=red,fontsize=12,ha='left')
setup(bx,'(b) Truck frame')
vehicles(bx)
bx.text(4.05,5.78,'Truck at rest',ha='center',fontsize=13)
start=np.array([1.65,2.7]); end=start+scale*vct
arrow(bx,start,scale*vce,blue,True)
arrow(bx,start+scale*vce,-scale*vte,red,True)
arrow(bx,start,scale*vct,purple)
bx.text(2.45,2.40,r'$\vec{\rm v}_{CE}$',color=blue,ha='center',fontsize=15)
bx.text(3.5,3.45,r'$-\vec{\rm v}_{TE}$',color=red,ha='left',fontsize=15)
bx.text(2.35,3.65,r'$\vec{\rm v}_{CT}$',color=purple,ha='right',fontsize=15)
# Same physical vehicle orientation and position at the instant of comparison.
fig.savefig(out/'car-truck-relative-velocity.svg',metadata={'Date':None})
fig.savefig(out/'car-truck-relative-velocity-preview.png')
