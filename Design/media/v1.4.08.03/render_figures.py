"""Reproducible Chapter 5 common-force illustrations, from unannotated source art.
All mathematical marks are Matplotlib artists, never image-generated.
Run: python Design/media/v1.4.08.03/render_figures.py --output /tmp/f08
"""
from pathlib import Path
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams, patheffects
from matplotlib.patches import FancyArrowPatch, Rectangle

ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--output',type=Path,default=ROOT.parents[2]/'Chapter05')
OUT=parser.parse_args().output
OUT.mkdir(parents=True,exist_ok=True)
rcParams.update({'font.size':20,'mathtext.fontset':'dejavusans','font.family':'DejaVu Sans'})
DPI=120
FORCE='#bb202b'; MOTION='#125daf'; BLACK='#171717'
bc=Image.open(ROOT/'artwork/BC.jpg').convert('RGB')
d=Image.open(ROOT/'artwork/D.jpg').convert('RGB')
ef=Image.open(ROOT/'artwork/EF.jpg').convert('RGB')

def canvas(W,H):
    fig=plt.figure(figsize=(W/DPI,H/DPI),dpi=DPI,facecolor='white')
    ax=fig.add_axes([0,0,1,1]); ax.set(xlim=(0,W),ylim=(H,0),aspect='equal'); ax.axis('off')
    return fig,ax

def place(ax,im,x,y,w,h,z=1):
    iw,ih=im.size; scale=min(w/iw,h/ih); sw,sh=scale*iw,scale*ih
    x,y=x+(w-sw)/2,y+(h-sh)/2
    ax.imshow(im,extent=(x,x+sw,y+sh,y),interpolation='lanczos',zorder=z)
    return np.array([x,y,sw,sh])

def pt(rect,x,y):
    return rect[:2]+np.array([x,y])*rect[2:]

def txt(ax,p,s,*,size=20,scene=False,ha='center',color=BLACK):
    t=ax.text(*p,s,ha=ha,va='center',fontsize=size,color=color,zorder=8)
    if scene: t.set_path_effects([patheffects.withStroke(linewidth=3,foreground='white')])
    return t

def mark(ax,p,label): txt(ax,p,label,size=15,ha='left')

def line(ax,p,q,*,color=BLACK,lw=1.5,ls='-',scene=False,z=3):
    a=ax.plot([p[0],q[0]],[p[1],q[1]],color=color,lw=lw,ls=ls,zorder=z)[0]
    if scene: a.set_path_effects([patheffects.withStroke(linewidth=lw+1.6,foreground='white')])
    return a

def arrow(ax,o,v,label=None,offset=(0,-23),*,color=FORCE,scene=False,lw=2.4,head=15,z=5,labelcolor=BLACK):
    o=np.asarray(o,float); v=np.asarray(v,float); end=o+v
    a=FancyArrowPatch(o,end,arrowstyle='-|>',mutation_scale=head,linewidth=lw,
                      shrinkA=0,shrinkB=0,color=color,zorder=z)
    if scene:a.set_path_effects([patheffects.withStroke(linewidth=lw+1.6,foreground='white')])
    ax.add_patch(a)
    if label:txt(ax,end+offset,label,scene=scene,color=labelcolor)
    return end

def dot(ax,o):ax.plot(*o,'o',ms=7,color=BLACK,zorder=7)
def arc(ax,o,r,a0,a1,*,label=None,labelr=None,scene=False,lw=1.7):
    a=np.linspace(a0,a1,65); o=np.asarray(o,float)
    p=o+np.c_[np.cos(a),np.sin(a)]*r
    l=ax.plot(p[:,0],p[:,1],color=BLACK,lw=lw,zorder=6)[0]
    if scene:l.set_path_effects([patheffects.withStroke(linewidth=lw+1.5,foreground='white')])
    if label:
        mid=(a0+a1)/2; rr=labelr or r+23
        txt(ax,o+rr*np.array([np.cos(mid),np.sin(mid)]),label,scene=scene)
def squiggle(ax,o,v,*,fraction=.58,color=MOTION):
    v=np.asarray(v,float); unit=v/np.linalg.norm(v); perp=np.array([-unit[1],unit[0]])
    t=np.linspace(-24,24,80); p=np.asarray(o)+v*fraction+t[:,None]*unit+5*np.sin(t*np.pi/10)[:,None]*perp
    ax.plot(p[:,0],p[:,1],lw=2.4,color=color,zorder=6)
def save(fig,name):
    fig.savefig(OUT/f'{name}.png',dpi=DPI,facecolor='white',metadata={'Software':'IntroPhysics Matplotlib overlays'})
    plt.close(fig)
def cutout(im):
    # Remove only connected near-white exterior; internal bright details remain.
    a=np.asarray(im.convert('RGB')); b=(a.min(axis=2)>232).astype('uint8')*255
    mask=Image.fromarray(b).copy(); ImageDraw.floodfill(mask,(0,0),128,thresh=0)
    alpha=Image.fromarray(np.where(np.asarray(mask)==128,0,255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.65))
    im=im.convert('RGBA'); im.putalpha(alpha); return im

# F08-B: measured ramp angle (not rounded to a new numerical given).
# Artwork pixels of the straight upper ramp edge, in original full sheet.
p0=np.array([40.,465.]);p1=np.array([685.,150.])
theta=np.arctan2(p0[1]-p1[1],p1[0]-p0[0])
beta=np.pi/2-theta
ex=np.array([np.cos(theta),-np.sin(theta)])
ey=np.array([-np.sin(theta),-np.cos(theta)])
assert np.isclose(ex@ey,0) and np.isclose(np.linalg.norm(ex),1) and np.isclose(np.linalg.norm(ey),1)
fig,ax=canvas(1440,555)
r=place(ax,bc.crop((10,10,717,536)),14,25,700,520)
o=pt(r,(369-10)/707,(233-10)/526)
w=np.array([0.,180.]); N=-(w@ey)*ey
arrow(ax,o,N,r'$\vec{N}$',(-21,-19),scene=True)
arrow(ax,o,w,r'$\vec{w}$',(25,2),scene=True)
dot(ax,o)
foot=pt(r,(p0[0]-10)/707,(p0[1]-10)/526)
line(ax,foot,foot+np.array([180,0]),scene=True)
arc(ax,foot,125,-theta,0,label=r'$\theta$',labelr=160,scene=True)
# An independent orientation marker links the photographic ramp to the component axes.
q=pt(r,.79,.22)
arrow(ax,q,68*ex,r'$x$',(11,-9),color=BLACK,scene=True,lw=1.7,head=11)
arrow(ax,q,68*ey,r'$y$',(-12,-9),color=BLACK,scene=True,lw=1.7,head=11)
mark(ax,(23,13),'(a)')
mark(ax,(736,13),'(b)')
# Exact mathematical diagram; gravity components are projections onto the rotated basis.
o=np.array([1065.,183.]);w=np.array([0.,270.]);wx=(w@ex)*ex;wy=(w@ey)*ey
assert np.allclose(wx+wy,w) and np.isclose(np.linalg.norm(wx),270*np.sin(theta))
assert np.isclose(np.linalg.norm(wy),270*np.cos(theta))
arrow(ax,o,205*ex,r'$x$',(7,-12),color=BLACK)
arrow(ax,o,166*ey,r'$y$',(-15,-13),color=BLACK)
# right-angle square between +x and +y
a=o+25*ex;b=a+25*ey;c=o+25*ey
line(ax,a,b,lw=1.3);line(ax,b,c,lw=1.3)
arrow(ax,o,w,r'$\vec{w}$',(0,33),color=FORCE)
arrow(ax,o,wx,r'$\vec{w}_x$',(-32,2))
arrow(ax,o,wy,r'$\vec{w}_y$',(35,-2))
line(ax,o+wx,o+w,color='#5c5c5c',ls='--');line(ax,o+wy,o+w,color='#5c5c5c',ls='--')
arc(ax,o,79,np.pi/2,np.pi-theta,label=r'$\beta$',labelr=110)
arc(ax,o,111,np.pi/2-theta,np.pi/2,label=r'$\theta$',labelr=145)
squiggle(ax,o,w,fraction=.72)
dot(ax,o)
save(fig,'incline-weight-components')

# F08-C: ideal massless rope; equal tension on hand and mass is not one third-law pair.
fig,ax=canvas(1500,500)
r=place(ax,bc.crop((10,550,717,1077)),10,27,555,460)
s=place(ax,bc.crop((732,550,1439,1077)),580,27,495,460)
mark(ax,(20,15),'(a)');mark(ax,(590,15),'(b)');mark(ax,(1100,15),'(c)')
L=112
# Separate arrow anchors on the two interacting bodies to avoid overlap.
hand=pt(r,.48,.24);mass_ring=pt(r,.54,.55)
arrow(ax,hand,(0,L),r'$\vec{T}$',(-25,4),scene=True)
arrow(ax,mass_ring,(0,-L),r'$\vec{T}$',(26,-4),scene=True)
txt(ax,pt(r,.75,.76),'5.0 kg',size=18,scene=True)
# Isolated mass, weight and rope tension.
center=pt(s,.50,.73)
arrow(ax,center,(0,-L),r'$\vec{T}$',(32,-1),scene=True)
arrow(ax,center,(0,L),r'$\vec{w}$',(30,-2),scene=True)
dot(ax,center)
txt(ax,pt(s,.76,.73),'5.0 kg',size=18)
o=np.array([1270.,249.])
arrow(ax,o,(0,-L),r'$\vec{T}$',(29,-4))
arrow(ax,o,(0,L),r'$\vec{w}$',(30,3))
dot(ax,o)
save(fig,'tension-supported-mass')

# F08-D: exact symmetric 5-degree line, wire on realistic posts, walker cutout.
fig,ax=canvas(1440,540)
r=place(ax,d.crop((0,0,1536,575)),0,0,1440,540)
left=pt(r,118/1536,283/575);right=pt(r,1417/1536,283/575)
mid=(left+right)/2;theta_wire=np.deg2rad(5)
mid[1]+=(right[0]-left[0])/2*np.tan(theta_wire)
assert np.isclose(np.arctan2(mid[1]-left[1],mid[0]-left[0]),theta_wire)
assert np.isclose(np.arctan2(mid[1]-right[1],right[0]-mid[0]),theta_wire)
for a,b in [(left,mid),(mid,right)]:
    line(ax,a,b,color='#403b36',lw=3.3,z=2)
    line(ax,a,b,color='#b0a79b',lw=1.1,z=3)
# Cutout from original unannotated art; the foot soles are anchored at wire midpoint.
walker=cutout(d.crop((596,598,934,1007)))
iw,ih=walker.size;hh=255;ww=hh*iw/ih
place(ax,walker,mid[0]-ww/2,mid[1]-hh+2,ww,hh,z=4)
# Horizontal tangent references at the anchor rings; angles physically meet at their vertices.
line(ax,left,left+np.array([257,0]),color=BLACK,ls='--',lw=1.4,scene=True)
line(ax,right,right-np.array([257,0]),color=BLACK,ls='--',lw=1.4,scene=True)
arc(ax,left,210,0,theta_wire,scene=True)
arc(ax,right,210,np.pi-theta_wire,np.pi,scene=True)
txt(ax,left+np.array([210,46]),r'$5.0^\circ$',scene=True)
txt(ax,right+np.array([-210,46]),r'$5.0^\circ$',scene=True)
save(fig,'tightrope-sag')

# F08-E: same realistic block and mathematically identical spring coils across states.
fig,ax=canvas(1500,408)
block=cutout(ef.crop((112,278,483,659)))
pitch_states=(-76,0,76);nturns=9;x0=294;bh=104;bw=104
for j,disp in enumerate(pitch_states):
    X=500*j; center=X+x0+disp; y=210
    txt(ax,(X+250,35),['Compressed','Relaxed','Stretched'][j],size=18)
    # Fixed wall and level support; same physical scale and rest position.
    ax.add_patch(Rectangle((X+35,104),34,186,facecolor='#a7a7a7',edgecolor='#5d5d5d',lw=1.4,zorder=2))
    line(ax,(X+35,290),(X+475,290),color='#6e6e6e',lw=1.4)
    line(ax,(X+x0,82),(X+x0,323),color='#4f4f4f',lw=1.4,ls='--',z=1)
    xstart=X+69;xend=center-bw/2
    t=np.linspace(0,1,1300);xx=xstart+(xend-xstart)*t;yy=y+23*np.sin(2*np.pi*nturns*t)
    # Metallic shaded coil, exact same turn count and amplitude.
    for lw,col in [(6.2,'#54565a'),(4.3,'#93979a'),(1.5,'#d8d9da')]:
        ax.plot(xx,yy,color=col,lw=lw,zorder=3,solid_capstyle='round')
    place(ax,block,center-bw/2,186,bw,bh,z=4)
    txt(ax,(X+x0,354),r'$x_0$',size=18)
    if disp:
        arrow(ax,(center,y+22),(-np.sign(disp)*76,0),r'$\vec{F}$',(np.sign(disp)*35,-26),scene=True)
        arrow(ax,(X+x0,321),(disp,0),r'$x-x_0$',(np.sign(disp)*24,28),color=MOTION)
assert pitch_states[0]==-pitch_states[2] and nturns==9
save(fig,'spring-restoring-force')

# F08-F: applied pull at 30 degrees; exact vertical force balance, components replace original P.
fig,ax=canvas(1600,550)
r=place(ax,ef.crop((623,9,1764,876)),12,33,604,488)
mark(ax,(22,15),'(a)');mark(ax,(640,15),'(b)');mark(ax,(1110,15),'(c)')
angle=np.deg2rad(30)
P=138.;W=185.;px=P*np.cos(angle);py=P*np.sin(angle);N=W-py;f=80.
assert np.isclose(N+py,W) and np.isclose(np.hypot(px,py),P)
# Actual rope line, parallel to applied force, anchored at visible sled front.
attach=pt(r,.84,.65); rope_dx=(r[0]+r[2]-attach[0]);rope_end=attach+np.array([rope_dx,-rope_dx*np.tan(angle)])
line(ax,attach,rope_end,color='#745b39',lw=3.6,z=2);line(ax,attach,rope_end,color='#c3a77c',lw=1.1,z=3)
def fbd(o,scene=False,resolved=False):
    o=np.asarray(o,float)
    arrow(ax,o,(-f,0),r'$\vec{f}$',(-15,-24),scene=scene)
    arrow(ax,o,(0,-N),r'$\vec{N}$',(-22,-10),scene=scene)
    arrow(ax,o,(0,W),r'$\vec{w}$',(31,-2),scene=scene)
    if not resolved:
        arrow(ax,o,(px,-py),r'$\vec{P}$',(19,-11),scene=scene)
        # Horizontal reference is not another force.
        line(ax,o,o+np.array([166,0]),color='#555',ls='--',scene=scene,lw=1.2)
        arc(ax,o,76,-angle,0,scene=scene)
        # Place the label beyond the arc and clear of both the force and reference lines.
        label_pos=o+np.array([112.,-23.])
        txt(ax,label_pos,r'$30^\circ$',size=18,scene=scene)
    else:
        # Faint replaced original and exact projection; y-component offset only for visibility.
        a=arrow(ax,o,(px,-py),r'$\vec{P}$',(20,-13),color='#999999',lw=1.5,head=11,z=3,labelcolor='#666666')
        line(ax,o+np.array([px,0]),a,color='#888',ls='--',lw=1.2)
        line(ax,o+np.array([27,-py]),a,color='#888',ls='--',lw=1.2)
        squiggle(ax,o,(px,-py),color='#6c6c6c')
        arrow(ax,o,(px,0),r'$\vec{P}_x$',(18,24))
        arrow(ax,o+np.array([27,0]),(0,-py),r'$\vec{P}_y$',(32,-22))
    dot(ax,o)
fbd(pt(r,.48,.65),scene=True)
fbd((835,280))
fbd((1335,280),resolved=True)
save(fig,'sled-force-components')
