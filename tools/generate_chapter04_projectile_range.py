"""Figure 4.9: controlled comparisons for level-ground projectile motion."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.ticker import MultipleLocator
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

rcParams.update({'font.size': 20})
rcParams.update({'svg.hashsalt': 'chapter04-projectile-range'})
g = 9.81
drag = .012  # illustrative quadratic-drag coefficient (1/m) in still air

def ideal(v0, angle):
    theta = np.radians(angle)
    t = np.linspace(0,2*v0*np.sin(theta)/g,401)
    x = v0*np.cos(theta)*t
    y = v0*np.sin(theta)*t-g*t**2/2
    y[-1] = 0
    assert np.isclose(x[-1],v0**2*np.sin(2*theta)/g)
    return x,y

def motion(t, state):
    x,y,vx,vy = state
    speed = np.hypot(vx,vy)
    return vx,vy,-drag*speed*vx,-g-drag*speed*vy

def ground(t, state):
    return state[1]

ground.terminal = True
ground.direction = -1

def resisted(v0, angle, tolerance=1e-10):
    theta = np.radians(angle)
    state = [0,0,v0*np.cos(theta),v0*np.sin(theta)]
    solution = solve_ivp(motion,(0,2*v0/g+10),state,events=ground,rtol=tolerance,atol=tolerance*.01,dense_output=True,max_step=.05)
    assert solution.success and len(solution.t_events[0]) == 1
    t = np.linspace(0,solution.t_events[0][0],401)
    x,y,vx,vy = solution.sol(t)
    assert abs(y[-1]) < 1e-8 and vy[-1] < 0
    assert np.all(vx > 0) and np.all(np.diff(vx) < 0)
    y[-1] = 0
    return x,y

low = ideal(20,45)
high = ideal(30,45)
shallow = ideal(25,15)
middle = ideal(25,45)
steep = ideal(25,75)
resistance = resisted(30,45)
assert np.isclose(high[0][-1]/low[0][-1],(30/20)**2)
assert np.isclose(shallow[0][-1],steep[0][-1])
assert middle[0][-1] > steep[0][-1]
assert steep[1].max() > shallow[1].max()
assert resistance[0][-1] < high[0][-1] and resistance[1].max() < high[1].max()
assert np.isclose(resisted(30,45,1e-12)[0][-1],resistance[0][-1],rtol=1e-8)
opt = minimize_scalar(lambda angle: -resisted(30,angle)[0][-1],bounds=(1,89),method='bounded')
assert opt.success and 0 < opt.x < 45
print(f'Illustrative drag maximum at {opt.x:.2f} degrees, same launch/landing height; convergence verified.')

fig = plt.figure(figsize=(10,13.5),dpi=120)
ax1 = fig.add_subplot(311)
ax2 = fig.add_subplot(312)
ax3 = fig.add_subplot(313)
blue,orange,purple,green = '#1767a3','#b34e13','#7646a0','#187648'
lw = 2.6
ax1.plot(*low,color=blue,ls='--',lw=lw,label='20 m/s')
ax1.plot(*high,color=orange,lw=lw,label='30 m/s')
ax2.plot(*shallow,color=blue,ls='--',lw=lw,label=r'$15^\circ$')
ax2.plot(*middle,color=orange,lw=lw,label=r'$45^\circ$')
ax2.plot(*steep,color=purple,ls='-.',lw=lw,label=r'$75^\circ$')
ax3.plot(*high,color=orange,lw=lw,label='No drag')
ax3.plot(*resistance,color=green,ls='--',lw=lw,label='With drag')
for ax, panel, condition in [(ax1,'(a)',r'$\theta_o=45^\circ$'),(ax2,'(b)',r'$v_o=25\ \mathrm{m/s}$'),(ax3,'(c)',r'$30\ \mathrm{m/s},\ 45^\circ$')]:
    ax.set_xlim(0,100)
    ax.set_ylim(0,35)
    ax.set_aspect('equal')
    ax.set_ylabel('$y$ (m)',fontsize='large')
    ax.set_xlabel('$x$ (m)',fontsize='large')
    ax.xaxis.set_major_locator(MultipleLocator(20))
    ax.yaxis.set_major_locator(MultipleLocator(10))
    ax.xaxis.set_minor_locator(MultipleLocator(10))
    ax.yaxis.set_minor_locator(MultipleLocator(5))
    ax.tick_params(axis='both',which='major',labelsize='large',length=6,width=3,direction='out')
    ax.tick_params(axis='both',which='minor',length=3,width=2,direction='out')
    ax.grid(alpha=.19)
    ax.text(.015,1.04,panel,transform=ax.transAxes,ha='left',va='bottom')
    ax.text(.105,1.04,condition,transform=ax.transAxes,ha='left',va='bottom',fontsize='large')
    ax.legend(loc='lower right',bbox_to_anchor=(1,1.025),ncol=len(ax.lines),fontsize=20,frameon=False,borderaxespad=0,columnspacing=.8,handlelength=1.5)
    assert np.isclose(ax.get_aspect(),1)
fig.subplots_adjust(left=.12,right=.97,bottom=.08,top=.95,hspace=.56)
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
for ax in [ax1,ax2,ax3]:
    boxes = [a.get_window_extent(renderer) for a in ax.texts if a.get_text()]
    boxes += [ax.xaxis.label.get_window_extent(renderer),ax.yaxis.label.get_window_extent(renderer),ax.get_legend().get_window_extent(renderer)]
    assert all(fig.bbox.contains(*b.p0) and fig.bbox.contains(*b.p1) for b in boxes)
    assert not any(a.overlaps(b) for i,a in enumerate(boxes) for b in boxes[i+1:])
    legend = ax.get_legend().get_window_extent(renderer)
    for line in ax.lines:
        points = ax.transData.transform(np.column_stack(line.get_data()))
        assert not np.any((points[:,0] > legend.x0)&(points[:,0] < legend.x1)&(points[:,1] > legend.y0)&(points[:,1] < legend.y1))
out = Path(__file__).resolve().parents[1]/'Chapter04/figures'
fig.savefig(out/'projectile-range-comparisons.svg',metadata={'Date':None})
fig.savefig(out/'projectile-range-comparisons-preview.png')

# Full-width comparison tabs; retain the original combined artwork.
for original, name in [(ax1,'speed'),(ax2,'angle'),(ax3,'drag')]:
    panel_fig = plt.figure(figsize=(10,5),dpi=120)
    ax = panel_fig.add_subplot(111)
    for line in original.lines:
        ax.plot(*line.get_data(),color=line.get_color(),ls=line.get_linestyle(),lw=line.get_linewidth(),label=line.get_label())
    ax.set_xlim(0,100)
    ax.set_ylim(0,35)
    ax.set_aspect('equal')
    ax.set_xlabel('$x$ (m)',fontsize='large')
    ax.set_ylabel('$y$ (m)',fontsize='large')
    ax.xaxis.set_major_locator(MultipleLocator(20))
    ax.yaxis.set_major_locator(MultipleLocator(10))
    ax.xaxis.set_minor_locator(MultipleLocator(10))
    ax.yaxis.set_minor_locator(MultipleLocator(5))
    ax.tick_params(axis='both',which='major',labelsize='large',length=6,width=3,direction='out')
    ax.tick_params(axis='both',which='minor',length=3,width=2,direction='out')
    ax.grid(alpha=.19)
    ax.text(.015,1.04,original.texts[0].get_text(),transform=ax.transAxes,ha='left',va='bottom')
    ax.text(.105,1.04,original.texts[1].get_text(),transform=ax.transAxes,ha='left',va='bottom',fontsize='large')
    ax.legend(loc='lower right',bbox_to_anchor=(1,1.025),ncol=len(ax.lines),fontsize=20,frameon=False,borderaxespad=0,columnspacing=.8,handlelength=1.5)
    panel_fig.subplots_adjust(left=.13,right=.95,bottom=.16,top=.83)
    panel_fig.canvas.draw()
    renderer = panel_fig.canvas.get_renderer()
    boxes = [a.get_window_extent(renderer) for a in ax.texts]+[ax.get_legend().get_window_extent(renderer),ax.xaxis.label.get_window_extent(renderer),ax.yaxis.label.get_window_extent(renderer)]
    assert all(panel_fig.bbox.contains(*b.p0) and panel_fig.bbox.contains(*b.p1) for b in boxes)
    assert not any(a.overlaps(b) for i,a in enumerate(boxes) for b in boxes[i+1:])
    assert all(np.array_equal(a.get_data(),b.get_data()) for a,b in zip(ax.lines,original.lines))
    assert np.isclose(ax.transData.transform((1,1))[0]-ax.transData.transform((0,0))[0],ax.transData.transform((1,1))[1]-ax.transData.transform((0,0))[1])
    panel_fig.savefig(out/f'projectile-range-{name}.svg',metadata={'Date':None})
    panel_fig.savefig(out/f'projectile-range-{name}-preview.png')
