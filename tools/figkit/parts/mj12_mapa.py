"""Aula 12 · base cartográfica (Natural Earth 1:50m via tools/figkit/geo): Atlântico entre Portugal e Brasil.
Reusa Map, T, pin, arc do piloto da aula 5 sem alterá-lo. Warp linear por partes: o Brasil e Portugal cabem na mesma
folha e a Ibéria ganha um detalhe (lente) como na aula 1 e na aula 5."""
from . import svg as S
from .mj05_circuito import Map, T, pin, arc, _mid, _geo  # noqa: F401

DESK = dict(W=1000, H=300, lonk=[(-80, 24), (-34, 430), (-9, 760), (12, 980)], latk=[(51, 0), (-30, 300)], fs=14, fs2=13)
PHONE = dict(W=343, H=560, lonk=[(-80, 6), (-34, 118), (-9, 230), (12, 337)], latk=[(51, 0), (-31, 330)], fs=13, fs2=12)

LIS = (-9.14, 38.72)
RIO = (-43.2, -22.9)
BAH = (-38.5, -13.0)


def lens(x, y, w, h, lon0, lon1, lat0, lat1, only=None, mark=None, fs=13, tone=S.INK):
    """Framed enlarged window on the Iberian coast; returns (svg, projector)."""
    I = Map(w, h, [(lon0, 0), (lon1, w)], [(lat1, h), (lat0, 0)], 1)
    o = [S.rect(0, 0, w, h, fill=S.PAPER)]
    land = I.land(tol=.4, amin=4)
    o.append(S.path(land, fill="none", stroke=S.GRID, stroke_width=8, stroke_linejoin="round", opacity=.7))
    o.append(S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.7, stroke_linejoin="round"))
    if only:
        o.append(S.path(I.land(only=only, tol=.3, amin=2), fill="var(--dif-wash)", stroke=S.DIF, stroke_width=1.1,
                        stroke_linejoin="round"))
    return I, o


def frame(x, y, w, h, inner):
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + "".join(inner) + "</svg>"
            + S.rect(x, y, w, h, fill="none", stroke=S.INK, stroke_width=1.6))
