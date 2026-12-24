"""Reproduce the Chapter 2 geometric construction illustrations and GIF."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'Chapter02/figures'
# Illustrative components: the textbook specifies order, not numerical components.
V = np.array([[2, 0.5], [2, 2], [-1, 2], [3, -1]], dtype=float)
NAMES = ['D', 'A', 'C', 'B']
COLORS = ['#205b9b', '#a45b13', '#39835a', '#80569b']
TAILS = np.array([[0, 0], [0, 3], [5, 1], [4, 4]], dtype=float)
CHAIN = np.vstack(([0, 0], np.cumsum(V, axis=0)))

def arrow(ax, tail, vector, name, color, offset=(0, 12)):
    head = tail + vector
    ax.annotate('', xy=head, xytext=tail, arrowprops=dict(arrowstyle='->', color=color, lw=3, mutation_scale=19, shrinkA=0, shrinkB=0))
    ax.plot(*tail, 'o', color=color, ms=4)
    ax.annotate(r'$\vec{%s}$' % name, xy=(tail+head)/2, xytext=offset, textcoords='offset points', ha='center', va='center', color=color, fontsize=15, bbox=dict(facecolor='white', edgecolor='none', pad=1))

def setup(ax):
    ax.set(xlim=(-.8, 8), ylim=(-.8, 6.8), aspect='equal')
    ax.set_xticks(range(9)); ax.set_yticks(range(7))
    ax.grid(color='#dfe3e7'); ax.set_axisbelow(True)
    ax.tick_params(labelbottom=False, labelleft=False, length=0)
    for spine in ax.spines.values(): spine.set_color('#b7bec6')

def draw(ax, tails, resultant=False):
    ax.clear(); setup(ax)
    for i in range(4): arrow(ax, tails[i], V[i], NAMES[i], COLORS[i], (0, -16 if i == 0 else (16 if i != 2 else -16)))
    if resultant: arrow(ax, CHAIN[0], CHAIN[-1], 'R', '#222222', (0, -17))

def main():
    OUT.mkdir(exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), layout='constrained')
    draw(axes[0], TAILS); draw(axes[1], CHAIN[:-1], True)
    axes[0].set_title('Individual vectors', fontsize=15); axes[1].set_title('Tail-to-head construction', fontsize=15)
    fig.savefig(OUT/'geometric-construction.png', dpi=180); plt.close(fig)
    fig, ax = plt.subplots(figsize=(6.4, 5.4), layout='constrained')
    def frame(i):
        tails = TAILS.copy()
        for j in range(1, 4):
            t = np.clip((i-8-(j-1)*12)/10, 0, 1)
            tails[j] = (1-t)*TAILS[j]+t*CHAIN[j]
        draw(ax, tails, i>=46)
    animation = FuncAnimation(fig, frame, frames=64, repeat=False)
    animation.save(OUT/'geometric-construction.gif', writer=PillowWriter(fps=8), dpi=105); plt.close(fig)
    angles = np.deg2rad([35, -110, 30]); lengths = np.array([10, 7, 8])
    vectors = lengths[:,None]*np.column_stack((np.cos(angles), np.sin(angles)))
    fig, axes = plt.subplots(1, 3, figsize=(10, 4.2), layout='constrained')
    for ax, v, name, color in zip(axes, vectors, ['A','B','C'], COLORS):
        ax.set(xlim=(-11,11), ylim=(-11,11), aspect='equal', xlabel='x (cm)')
        ax.set_xticks([-10,-5,0,5,10]); ax.set_yticks([-10,-5,0,5,10]); ax.grid(color='#dfe3e7'); ax.set_axisbelow(True)
        ax.axhline(0,color='#888',lw=.8); ax.axvline(0,color='#888',lw=.8)
        arrow(ax, np.zeros(2), v, name, color, ( -14, 15) if name != 'B' else (15, 0))
    axes[0].set_ylabel('y (cm)')
    fig.savefig(OUT/'geometric-problem.png', dpi=200); plt.close(fig)

if __name__ == '__main__': main()
