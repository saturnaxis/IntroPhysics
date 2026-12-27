"""Check rendered text bounds and pairwise collisions (not arbitrary artwork geometry)."""
from matplotlib.text import Text

def check_graph_layout(fig):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    excluded = {id(t) for ax in fig.axes for axis in (ax.xaxis, ax.yaxis) for tick in axis.get_major_ticks()+axis.get_minor_ticks() if not min(axis.get_view_interval()) <= tick.get_loc() <= max(axis.get_view_interval()) or not ax.axison for t in (tick.label1,tick.label2)}
    texts = [(t.get_text(), t.get_window_extent(renderer)) for t in fig.findobj(Text) if id(t) not in excluded and t.get_visible() and t.get_text().strip()]
    errors = []
    for i,(name,b) in enumerate(texts):
        if not b.width or not b.height: continue
        if b.x0 < -1 or b.y0 < -1 or b.x1 > fig.bbox.x1+1 or b.y1 > fig.bbox.y1+1: errors.append(f'clipped: {name}')
        for other,c in texts[:i]:
            if min(b.x1,c.x1)-max(b.x0,c.x0)>2 and min(b.y1,c.y1)-max(b.y0,c.y0)>2: errors.append(f'overlap: {name} / {other}')
    if errors: raise ValueError('; '.join(errors))
