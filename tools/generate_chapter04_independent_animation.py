"""Reproduce Figure 4.4 animation: python tools/generate_chapter04_independent_animation.py.
Read the accepted static generator's literal parameters without executing or modifying it.
"""
import ast
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.ticker import MultipleLocator
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'Chapter04/figures'

def parameters():
    tree = ast.parse(Path(__file__).with_name('generate_chapter04_independent.py').read_text())
    values = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0], ast.Tuple):
            names = tuple(x.id for x in node.targets[0].elts if isinstance(x, ast.Name))
            if names in [('g','h','vx'), ('red','blue')]:
                values.update(zip(names, ast.literal_eval(node.value)))
    return tuple(values[k] for k in ('g','h','vx','red','blue'))

def generate():
    g,h,vx,red,blue = parameters()
    T = np.sqrt(2*h/g)
    times = np.linspace(0,T,41)
    snapshots = times[::8]
    y = lambda t: -.5*g*t*t
    assert np.allclose(np.diff(snapshots),T/5)
    assert np.allclose(np.diff(vx*snapshots),vx*T/5)
    assert np.isclose(y(T),-h) and np.all(np.diff(y(snapshots))<0)
    with plt.rc_context({'font.size':20}):
        fig,ax=plt.subplots(figsize=(7,6),dpi=120)
        fig.subplots_adjust(left=.13,right=.98,bottom=.15,top=.98)
        ax.set(xlim=(-.12,3.45),ylim=(-3.15,.55),xlabel='$x$ (m)',ylabel='$y$ (m)')
        ax.set_aspect('equal',adjustable='box')
        for axis in (ax.xaxis,ax.yaxis):
            axis.set_major_locator(MultipleLocator(.5)); axis.set_minor_locator(MultipleLocator(.25))
        ax.tick_params(which='major',direction='out',length=6,width=3)
        ax.tick_params(which='minor',direction='out',length=3,width=2)
        r,=ax.plot([],[],'--',color=red,lw=2); b,=ax.plot([],[],'--',color=blue,lw=2)
        rs=ax.scatter([],[],s=50,color=red,alpha=.65,zorder=4); bs=ax.scatter([],[],s=50,color=blue,marker='o',alpha=.65,zorder=4)
        rp,=ax.plot([],[],'o',color=red,ms=10,zorder=5); bp,=ax.plot([],[],'o',color=blue,ms=10,zorder=6)
        guides=[ax.plot([0,vx*t],[y(t),y(t)],'--',color='#777777',lw=1.3,visible=False)[0] for t in snapshots[1:]]
        top=ax.text(.04,.98,'Horizontal motion:\nconstant velocity',transform=ax.transAxes,va='top',fontsize=14,color='green')
        vertical=ax.text(.96,.98,'Vertical motion:\nconstant acceleration',transform=ax.transAxes,va='top',ha='right',fontsize=14,color='purple')
        note=ax.text(.04,.025,'Dashed guides: equal time intervals',transform=ax.transAxes,va='bottom',fontsize=12,color='#555555')
        from matplotlib.patches import FancyArrowPatch
        velocity=FancyArrowPatch((0,0),(.45,0),arrowstyle='-|>',mutation_scale=18,lw=3,color='green',shrinkA=0,shrinkB=0,zorder=5)
        acceleration=FancyArrowPatch((0,0),(0,-.45),arrowstyle='-|>',mutation_scale=18,lw=3,color='purple',shrinkA=0,shrinkB=0,zorder=5)
        ax.add_patch(velocity); ax.add_patch(acceleration)
        def update(i):
            t=times[i]; tt=times[:i+1]; ss=snapshots[snapshots<=t+1e-12]
            r.set_data(np.zeros_like(tt),y(tt)); b.set_data(vx*tt,y(tt))
            rs.set_offsets(np.column_stack((np.zeros_like(ss),y(ss))))
            bs.set_offsets(np.column_stack((vx*ss,y(ss))))
            rp.set_data([0],[y(t)]); bp.set_data([vx*t],[y(t)]); bp.set_markeredgecolor(red if i==0 else blue); bp.set_markeredgewidth(2 if i==0 else 1)
            start=np.array([vx*t,y(t)])
            dv=np.array([.45,0]); da=np.array([0,-.45])
            velocity.set_positions(start,start+dv); acceleration.set_positions(start,start+da)
            assert np.allclose(velocity._posA_posB[1]-velocity._posA_posB[0],dv)
            assert np.allclose(acceleration._posA_posB[1]-acceleration._posA_posB[0],da)
            for end in (start+dv,start+da):
                assert ax.get_xlim()[0]<end[0]<ax.get_xlim()[1] and ax.get_ylim()[0]<end[1]<ax.get_ylim()[1]
            for line,s in zip(guides,snapshots[1:]): line.set_visible(s<=t+1e-12)
        from matplotlib.transforms import Bbox
        for i in range(len(times)):
            update(i); fig.canvas.draw()
            renderer=fig.canvas.get_renderer()
            boxes=[a.get_window_extent(renderer).expanded(1.015,1.05) for a in (top,vertical,note)]
            for j,box in enumerate(boxes):
                assert ax.bbox.contains(*box.min) and ax.bbox.contains(*box.max), (i,j,'text outside axes')
                assert not any(box.overlaps(other) for other in boxes[j+1:]), (i,j,'text overlap')
                for arrow in (velocity,acceleration):
                    assert not box.overlaps(arrow.get_window_extent(renderer)), (i,j,'arrow overlap')
                for line in (r,b,*guides):
                    if line.get_visible():
                        path=line.get_path().transformed(line.get_transform())
                        assert not path.intersects_bbox(box,filled=False), (i,j,'line overlap')
                for marker in (rp,bp):
                    assert not box.overlaps(marker.get_window_extent(renderer)), (i,j,'ball overlap')
                for scatter in (rs,bs):
                    for x,ypos in ax.transData.transform(scatter.get_offsets()):
                        assert not box.overlaps(Bbox.from_extents(x-7,ypos-7,x+7,ypos+7)), (i,j,'snapshot overlap')
        print('Annotation clearance verified for all 41 motion frames')
        for i,name in [(0,'release'),(24,'midflight'),(40,'landing')]:
            update(i); fig.savefig(OUT/f'independent-animation-{name}.png')
        anim=FuncAnimation(fig,update,frames=[0]*10+list(range(1,41))+[40]*12,interval=100,repeat=True)
        path=OUT/'independent-motion-animation.gif'; anim.save(path,writer=PillowWriter(fps=10),dpi=120)
        plt.close(fig)
    with Image.open(path) as im:
        assert im.size==(840,720) and im.info['loop']==0
        assert im.n_frames>=40
        durations=[]
        for i in range(im.n_frames):
            im.seek(i); durations.append(im.info['duration'])
        assert durations[0]>=900 and durations[-1]>=1000
        print(im.size,im.n_frames,sum(durations),durations[0],durations[-1])
if __name__=='__main__': generate()
