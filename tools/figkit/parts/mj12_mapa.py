"""Natural Earth coastlines shared by the two Aula 12 Atlantic plates."""
from ..mj_atlas import graticule
from . import svg as S

LIS = (-9.14, 38.72)
RIO = (-43.2, -22.9)
BAH = (-38.5, -13.0)


def ground(chart):
    shapes = list(chart.land(tol=.5).values())
    out = [
        S.rect(0, 0, chart.W, chart.H, fill=S.PAPER),
        graticule(chart, [-20, 0, 20, 40], [-80, -60, -40, -20, 0]),
    ]
    # The neighboring fills cover internal strokes, leaving modern borders off the plate.
    out += [S.path(d, fill="none", stroke=S.INK2, opacity=.7, stroke_width=1.6) for d in shapes]
    out += [S.path(d, fill=S.PAPER2) for d in shapes]
    return (f'<svg width="{chart.W}" height="{chart.H}" viewBox="0 0 {chart.W} {chart.H}" aria-hidden="true">'
            + "".join(out) + '</svg>')
