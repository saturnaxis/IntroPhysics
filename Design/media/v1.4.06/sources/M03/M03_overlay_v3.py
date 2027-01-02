import matplotlib.pyplot as plt
from matplotlib import rcParams, patheffects
from matplotlib.patches import FancyArrow, Rectangle
from PIL import Image
import numpy as np
from pathlib import Path
rcParams.update({'font.size':20,'mathtext.fontset':'stix'})
base=Path(__file__).parent
img=np.asarray(Image.open(base/'image(20270102-162541).webp').convert('RGB'))
h,w=img.shape[:2]
fig=plt.figure(figsize=(w/120,h/120),dpi=120)
ax=fig.add_axes([0,0,1,1]); ax.imshow(img,extent=(0,1649,928,0)); ax.set_xlim(0,1649); ax.set_ylim(928,0); ax.axis('off')
red='#bf2020'; orange='#e77924'; black='#111111'
def arrow(x,y,X,Y,color=red,outline=False):
    a=FancyArrow(x,y,X-x,Y-y,width=7,head_width=23,head_length=23,length_includes_head=True,facecolor=color,edgecolor='white' if outline else color,linewidth=1.4 if outline else 0,zorder=3)
    ax.add_patch(a)
def label(x,y,s,photo=False,fs=22):
    t=ax.text(x,y,s,fontsize=fs,color='white' if photo else black,ha='left',va='center',zorder=5)
    if photo:t.set_path_effects([patheffects.withStroke(linewidth=2,foreground='#163341')])
# panel a
arrow(324,318,324,188,outline=True); arrow(324,355,324,485,outline=True)
arrow(520,332,340,332,outline=True); arrow(340,511,520,511,orange,True)
arrow(233,552,87,552,black)
label(345,204,r'$\vec{\mathrm{BF}}$',True);label(365,271,r'$\vec{F}_{\mathrm{wall\ on\ feet}}$',True,20)
label(285,456,r'$\vec{w}$',True);label(355,547,r'$\vec{F}_{\mathrm{feet\ on\ wall}}$',True,20);label(147,526,r'$\vec{a}$',True)
# panel b
ax.add_patch(Rectangle((601,217),458,218,fill=False,edgecolor=red,linewidth=1.5,linestyle=(0,(4,3)),zorder=2))
arrow(880,285,880,155);arrow(880,337,880,467);arrow(1059,315,879,315);arrow(763,542,617,542,black)
label(893,154,r'$\vec{\mathrm{BF}}$');label(918,248,r'$\vec{F}_{\mathrm{wall\ on\ feet}}$',False,20);label(905,465,r'$\vec{w}$');label(678,514,r'$\vec{a}$')
# panel c
arrow(1353,370,1353,234);arrow(1353,370,1353,506);arrow(1353,370,1173,370)
ax.scatter([1353],[370],s=110,c='black',zorder=6)
label(1365,230,r'$\vec{\mathrm{BF}}$');label(1184,330,r'$\vec{F}_{\mathrm{wall\ on\ feet}}$',False,20);label(1380,503,r'$\vec{w}$')
# Replace the entire force-description block with the corrected PowerPoint artwork.
corrected=Image.open(base/'FBD_3rdLaw_diagram(1).webp').convert('RGB')
x0,y0,x1,y1=360,799,676,917
cw,ch=corrected.size
crop=corrected.crop((round(x0*cw/1649),round(y0*ch/928),round(x1*cw/1649),round(y1*ch/928)))
ax.imshow(crop,extent=(x0,x1,y1,y0),zorder=7,interpolation='bilinear')
ax.set_xlim(0,1649); ax.set_ylim(928,0)
fig.savefig(base/'M03_matplotlib_preview_v3.png',dpi=120)
