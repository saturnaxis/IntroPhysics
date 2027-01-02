"""Render six approved Chapter 5 figures from retained artwork.
Run from any directory: python Design/media/v1.4.07.03/render_figures.py
Optional --output specifies an alternate output directory.
All coordinates are in display pixels; arrow lengths share each figure's force
scale. Velocities and accelerations use independent schematic scales.
"""
from pathlib import Path
import argparse
import numpy as np
from PIL import Image, ImageFilter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams, patheffects
from matplotlib.patches import FancyArrowPatch, Polygon

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--output', type=Path, default=ROOT.parents[2]/'Chapter05')
OUT = parser.parse_args().output
OUT.mkdir(parents=True, exist_ok=True)
rcParams.update({'font.size': 20, 'mathtext.fontset':'dejavusans', 'font.family':'DejaVu Sans'})
FORCE, MOTION = '#bb202b', '#125daf'
DPI = 120
art = {s: Image.open(ROOT.parent/'v1.4.07.03'/'artwork'/f'{s}.jpg').convert('RGB') for s in 'DEF'}
abc = Image.open(ROOT.parent/'v1.4.07.03'/'artwork/ABC.jpg').convert('RGB')
student = abc.crop((15,26,1009,625))
table = abc.crop((15,656,824,1084))
car = abc.crop((15,1112,1009,1520))
puck = np.array(abc.crop((870,816,981,889)))
# Separate realistic cutout from its white surround by color (not generated overlays).
red = (puck[:,:,0].astype(float)-puck[:,:,1] > 28) & (puck[:,:,0].astype(float)-puck[:,:,2] > 22)
mask = Image.fromarray(red.astype('uint8')*255).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.55))
puck = Image.fromarray(np.dstack([puck, np.asarray(mask)]), 'RGBA')

def canvas(W,H):
    fig = plt.figure(figsize=(W/DPI,H/DPI),dpi=DPI,facecolor='white')
    ax = fig.add_axes([0,0,1,1])
    ax.set(xlim=(0,W),ylim=(H,0),aspect='equal')
    ax.axis('off')
    return fig,ax

def place(ax,im,x,y,w,h):
    iw,ih = im.size
    scale=min(w/iw,h/ih)
    sw,sh=iw*scale,ih*scale
    x,y=x+(w-sw)/2,y+(h-sh)/2
    ax.imshow(im,extent=(x,x+sw,y+sh,y),interpolation='lanczos',zorder=1)
    return x,y,sw,sh

def pt(rect,x,y):
    X,Y,W,H=rect
    return X+x*W,Y+y*H

def txt(ax,x,y,s,*,size=20,ha='center',scene=False,color='#171717'):
    t=ax.text(x,y,s,ha=ha,va='center',fontsize=size,color=color,zorder=7)
    if scene:
        t.set_path_effects([patheffects.withStroke(linewidth=3,foreground='white')])
    return t

def arrow(ax,origin,delta,label=None,offset=(0,-22),*,color=FORCE,scene=False,z=4):
    x,y=origin; dx,dy=delta
    end=(x+dx,y+dy)
    a=FancyArrowPatch((x,y),end,arrowstyle='-|>',mutation_scale=15,
                      linewidth=2.25,shrinkA=0,shrinkB=0,color=color,zorder=z)
    if scene:
        a.set_path_effects([patheffects.withStroke(linewidth=3.5,foreground='white')])
    ax.add_patch(a)
    if label:
        txt(ax,end[0]+offset[0],end[1]+offset[1],label,scene=scene)
    return end

def dot(ax,x,y):
    ax.plot(x,y,'o',ms=7,color='#161616',zorder=6)

def panel(ax,x,y,s):
    txt(ax,x,y,s,size=15,ha='left')

def save(fig,name):
    fig.savefig(OUT/f'{name}.png',dpi=DPI,facecolor='white',metadata={'Software':'IntroPhysics Matplotlib overlays'})
    plt.close(fig)

# A: full student, static vertical equilibrium; torso-only equivalent model.
fig,ax=canvas(1240,552)
r=place(ax,student,16,12,865,528)
# All lengths are representative. C + F + T = w.
C,F,T=100,45,35
w=C+F+T
arrow(ax,pt(r,.345,.633),(0,-C),r'$\vec{C}$',(-25,-7),scene=True)
arrow(ax,pt(r,.546,.922),(0,-F),r'$\vec{F}$',(28,-3),scene=True)
arrow(ax,pt(r,.529,.443),(0,-T),r'$\vec{T}$',(25,-5),scene=True)
arrow(ax,pt(r,(C*.345+F*.546+T*.529)/w,.48),(0,w),r'$\vec{w}$',(26,0),scene=True)
panel(ax,22,25,'(a)')
panel(ax,895,25,'(b)')
txt(ax,1053,95,'Reduced torso model',size=16)
cx,cy=1054,300
arrow(ax,(cx,cy),(0,-115),r'$\vec{C}_{\rm eff}$',(12,-22))
arrow(ax,(cx,cy),(0,115),r'$\vec{w}_{\rm torso}$',(12,23))
dot(ax,cx,cy)
assert C+F+T==w
save(fig,'force-student')

# B: equal time steps and equal initial displacement, reduced resistance.
fig,ax=canvas(1440,444)
off=np.array([.22,.39,.50,.55]); on=np.array([.22,.39,.56,.73])
assert np.isclose(np.diff(off)[0],np.diff(on)[0])
assert np.all(np.diff(np.diff(off))<0) and np.allclose(np.diff(on),np.diff(on)[0])
for i,(label,seq) in enumerate([('Air off',off),('Air on',on)]):
    r=place(ax,table,10+i*720,54,700,377)
    txt(ax,360+i*720,25,label,size=18)
    for j,q in enumerate(seq):
        x,y=pt(r,q,.343)
        # The same realistic puck is stamped at each equal elapsed-time instant.
        ax.imshow(puck,extent=(x-27,x+27,y+15,y-15),alpha=1 if j==3 else .29,
                  interpolation='lanczos',zorder=3)
    x,y=pt(r,seq[-1],.343)
    speed=round(108*np.diff(seq)[-1]/np.diff(on)[-1])
    arrow(ax,(x,y-43),(speed,0),r'$\vec{v}$',(0,-21),color=MOTION,scene=True)
    if i==0:
        arrow(ax,(x,y+21),(-65,0),r'$\vec{f}$',(0,22),scene=True)
save(fig,'inertia-air-hockey')

# C: parked and steady driven car, matching imagery and force scale.
fig,ax=canvas(1440,396)
for i,label in enumerate(['Parked','Steady motion']):
    r=place(ax,car,10+i*720,55,700,325)
    txt(ax,360+i*720,25,label,size=18)
    if i:
        x,y=pt(r,.68,.11)
        arrow(ax,(x,y),(112,0),r'$\vec{v}$',(0,-19),color=MOTION,scene=True)
save(fig,'car-equilibrium')

# D: same mass, greater net force. Lengths are illustrative, exact in each panel.
fig,ax=canvas(1600,820)
push1,push2,resistance,tow,N=72,53,40,160,105
net1,net2=push1+push2-resistance,tow-resistance
assert net2>net1>0
# source crop rectangles and manually calibrated origins in each retained image.
d_crops=[(5,5,969,444),(5,453,969,890)]
d_iso=art['D'].crop((982,10,1749,443))
def boundary(ax,r,points):
    p=Polygon([pt(r,*q) for q in points],closed=True,fill=False,
              edgecolor='white',linewidth=2,linestyle='--',zorder=3)
    p.set_path_effects([patheffects.withStroke(linewidth=3.3,foreground='#222')])
    ax.add_patch(p)
def forces_d(ax,o,row,scene):
    x,y=o
    arrow(ax,o,(0,-N),r'$\vec{N}$',(23,-7),scene=scene)
    arrow(ax,o,(0,N),r'$\vec{w}$',(23,5),scene=scene)
    arrow(ax,o,(-resistance,0),r'$\vec{f}$',(-12,-22),scene=scene)
    if row==0:
        # Offset parallel arrows for legibility; the offset is not a new point of application.
        arrow(ax,(x,y-15),(push1,0),r'$\vec{F}_1$',(28,-11),scene=scene)
        arrow(ax,(x,y+15),(push2,0),r'$\vec{F}_2$',(28,11),scene=scene,z=5)
    else:
        arrow(ax,o,(tow,0),r'$\vec{F}_T$',(-5,-24),scene=scene)
    dot(ax,x,y)
for row in range(2):
    y=12+row*410
    r=place(ax,art['D'].crop(d_crops[row]),12,y+36,650,345)
    s=place(ax,d_iso,680,y+36,490,345)
    panel(ax,20,y+12,f'({chr(97+row)})')
    # Source geometry traced around car, not the students or the tow vehicle.
    points=([(0.26,.57),(.27,.71),(.27,.81),(.37,.86),(.74,.86),(.82,.76),(.84,.62),(.78,.51),(.62,.42),(.42,.43),(.33,.52)]
            if row==0 else [(.06,.62),(.06,.75),(.10,.79),(.45,.79),(.51,.71),(.49,.61),(.38,.48),(.23,.46),(.13,.52)])
    boundary(ax,r,points)
    o=pt(r,.55 if row==0 else .27,.64 if row==0 else .62)
    forces_d(ax,o,row,True)
    o2=pt(s,.50,.64)
    forces_d(ax,o2,row,True)
    forces_d(ax,(1345,y+210),row,False)
    net=[net1,net2][row]
    for q in [r,s]:
        x,y0=pt(q,.42,.12)
        arrow(ax,(x,y0),(net,0),r'$\vec{a}$' if row==0 else r'$\vec{a}^{\prime}$',(3,-20),color=MOTION,scene=q==r)
save(fig,'external-car-forces')

# E: equal net horizontal force, qualitatively different accelerations.
fig,ax=canvas(1600,820)
e_scene=[(9,9,873,463),(9,474,873,888)]
e_obj=[(886,9,1745,463),(886,474,1745,888)]
Fnet=105
for row in range(2):
    y=12+row*410
    r=place(ax,art['E'].crop(e_scene[row]),12,y+36,650,345)
    s=place(ax,art['E'].crop(e_obj[row]),680,y+36,490,345)
    panel(ax,20,y+12,f'({chr(97+row)})')
    # A distinct schematic acceleration scale; mass ratio is not quantitative.
    acc=[130,25][row]
    for q,o,scene in [(r,pt(r,.66 if row==0 else .64,.55 if row==0 else .63),True),
                      (s,pt(s,.50,.55 if row==0 else .64),True)]:
        arrow(ax,o,(Fnet,0),r'$\vec{F}$',(4,-25),scene=scene)
        x,y0=pt(q,.48,.15)
        arrow(ax,(x,y0),(acc,0),r'$\vec{a}$',(0,-24),color=MOTION,scene=scene)
    o=(1350,y+206)
    arrow(ax,o,(Fnet,0),r'$\vec{F}$',(10,-25))
    dot(ax,*o)
    arrow(ax,(1350,y+104),(acc,0),r'$\vec{a}$',(0,-22),color=MOTION)
save(fig,'force-mass-comparison')

# F: the horizontal third-law pair, distinct respective bodies at contact.
fig,ax=canvas(1440,540)
for i in range(2):
    r=place(ax,art['F'],9+i*720,29,700,470)
    panel(ax,18+i*720,15,f'({chr(97+i)})')
    x,y=pt(r,.248,.862)
    dx=[-130,130][i]
    yy=y+3 if i==0 else y-8
    a=FancyArrowPatch((x,yy),(x+dx,yy),arrowstyle='-|>',mutation_scale=20,
                      linewidth=4.0,shrinkA=0,shrinkB=0,color=FORCE,zorder=4)
    a.set_path_effects([patheffects.withStroke(linewidth=7,foreground='white')])
    ax.add_patch(a)
    txt(ax,360+i*720,516,r'$\vec{F}_{\mathrm{runner\ on\ ground}}$' if i==0 else r'$\vec{F}_{\mathrm{ground\ on\ runner}}$',size=16)
save(fig,'runner-third-law')
