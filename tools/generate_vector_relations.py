"""Generate Figure 2.4; all panels use the same Cartesian scale."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

A = np.array([2., 1.])
RELATIONS = [('Equal', A, r'$\vec{B}=\vec{A}$'), ('Parallel', 1.5*A, r'$\vec{B}=1.5\vec{A}$'), ('Antiparallel', -1.5*A, r'$\vec{B}=-1.5\vec{A}$'), ('Negative', -A, r'$\vec{B}=-\vec{A}$'), ('Orthogonal', np.array([-1., 2.]), r'$\vec{A}\cdot\vec{B}=0$'), ('Scalar multiple', .5*A, r'$\vec{B}=0.5\vec{A}$')]


def build_figure():
    fig, axes = plt.subplots(3, 2, figsize=(9, 9.5), layout='constrained')
    fs, lw, ms = 'large', 2.6, 17
    for ax, (name, B, equation) in zip(axes.flat, RELATIONS):
        ax.set(xlim=(-4, 4), ylim=(-2.5, 2.5), aspect='equal', xticks=np.arange(-4, 5), yticks=np.arange(-2, 3))
        ax.grid(color='#e0e4e8', linewidth=.65)
        ax.tick_params(length=0, labelbottom=False, labelleft=False)
        for spine in ax.spines.values():
            spine.set_color('#c8cdd2')
        # Separate tails emphasize that free vectors can be translated.
        tails = [np.array([-1.5, .65]), np.array([.3, -1.65]) if B[0] >= 0 else np.array([1.8, -.65])]
        for vector, tail, color, label in zip([A, B], tails, ['#205b9b', '#a45b13'], [r'$\vec{A}$', r'$\vec{B}$']):
            tip = tail + vector
            ax.annotate('', xy=tip, xytext=tail, arrowprops=dict(arrowstyle='->', color=color, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0))
            ax.plot(*tail, 'o', color=color, ms=4)
            mid = (tail+tip)/2
            ax.text(mid[0], mid[1]+.28, label, color=color, fontsize=fs, ha='center', va='bottom', bbox=dict(facecolor='white', edgecolor='none', pad=1))
        ax.set_title(name, fontsize=15, fontweight='semibold', pad=7)
        ax.set_xlabel(equation, fontsize=15, labelpad=5)
    return fig


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1]/'Chapter02/figures/vector-relations.png'
    fig = build_figure()
    fig.savefig(path, dpi=220, facecolor='white')
    plt.close(fig)
