"""A carta aproxima as duas margens da travessia. O leitor aponta um destino
e distingue a circulação da lei, em traço firme, do limite do seu programa.

Params: portrait (bool); variant (1: bifurcação, 2: feixe, 3: rumo diagonal).
"""
from functools import lru_cache
from pathlib import Path
import json
import re

from . import svg as S


@lru_cache
def coast():
    front = Path(__file__).resolve().parents[2] / "fronts/data/metodologia-juridica.json"
    art = json.loads(front.read_text(encoding="utf-8"))["drawing"]["html"]
    return re.search(r'<path class="coast" d="([^"]+)"', art)[1]


def inset(x, y, w, h, box):
    outline = S.path(coast(), stroke=S.MUTED, stroke_width=.8,
                     fill=S.PAPER2, vector_effect="non-scaling-stroke")
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{box}" aria-hidden="true">{outline}</svg>'


def label(x, y, value, *, italic=False, anchor="start", fill=S.INK, size=16):
    return S.text(x, y, value, size=size, family=S.SERIF if italic else S.SANS,
                  anchor=anchor, fill=fill, font_style="italic" if italic else None)


def rose(x, y, r):
    marks = []
    for dx, dy in ((r, 0), (0, r), (r * .7, r * .7), (r * .7, -r * .7)):
        marks.append(S.line(x - dx, y - dy, x + dx, y + dy, stroke=S.MUTED, stroke_width=.65))
    marks.append(S.path(f"M{x},{y-r} l4,{r} l-4,{-r/3} l-4,{r/3} Z", fill=S.INK))
    return marks


def trace(key, target, path, x, y, legends, align, color):
    anchor = "end" if align == "left" else "start"
    shift = -18 if align == "left" else 18
    hit_x = x - 164 if align == "left" else x - 10
    return (f'<a href="#{target}" tabindex="0" data-thread="{key}" aria-label="{S.esc(legends[0])}">'
            + S.rect(hit_x, y - 22, 174, 51, fill=S.PAPER, opacity=0)
            + S.path(path, stroke=color, stroke_width=16, fill="none", opacity=0)
            + S.path(path, stroke=color, stroke_width=2, fill="none", class_="rota12-rumo")
            + S.circle(x, y, 5, stroke=color, stroke_width=2, fill=S.PAPER)
            + label(x + shift, y - 10, legends[0], anchor=anchor)
            + label(x + shift, y + 22, legends[1], anchor=anchor, italic=True, fill=color)
            + "</a>")


def build(params):
    variant = params.get("variant", 1)
    if params.get("portrait"):
        w, h = 320, 338
        art = [inset(147, 4, 164, 104, "657 32 164 104"),
               inset(2, 192, 151, 144, "403 371 151 144")]
        port, arrival, limit = (183, 76), (94, 199), (116, 279)
        paths = ("M183 76 Q112 119 94 199", "M183 76 Q193 164 116 279")
        tx, ty, anchor = 201, 91, "start"
        rx, ry, r = 266, 177, 20
        place = (32, 328)
        sea = (49, 141)
    else:
        w, h = 1040, 287
        art = [inset(83, 37, 295, 231, "379 354 236 184.8"),
               inset(788, 3, 251, 219, "649 5 175 152.7")]
        port, arrival, limit = (822, 112), (288, 85), (251, 210)
        paths = {
            1: ("M822 112 Q676 128 591 99 T288 85", "M822 112 Q689 131 610 173 T251 210"),
            2: ("M822 112 C732 51 623 44 288 85", "M822 112 C740 241 590 253 251 210"),
            3: ("M822 112 L610 55 L288 85", "M822 112 L565 244 L251 210"),
        }[variant]
        tx, ty, anchor = 849, 118, "start"
        rx, ry, r = 512, 145, 28
        place = (105, 246)
        sea = (660, 251)

    art.extend(rose(rx, ry, r))
    if params.get("portrait"):
        art.extend([label(rx, ry-r-10, "SISTEMA", anchor="middle"),
                    label(rx, ry+r+18, "CASO", anchor="middle")])
    else:
        art.extend([label(rx + 39, ry - 14, "SISTEMA"),
                    label(rx - 40, ry + 25, "CASO", anchor="end")])
    art.extend([
        label(*place, "BRASIL"),
        label(*sea, "Atlântico", italic=True, fill=S.INK2),
        trace("lei", "c4", paths[0], *arrival, ("Lei no foro", "ordem já praticada"),
              "right", S.DIF),
        trace("programa", "c2", paths[1], *limit, ("Programa de Pombal", "alcance limitado"),
              "right", S.CONC),
        S.circle(*port, 6, stroke=S.INK, stroke_width=1.7, fill=S.PAPER),
        label(tx, ty, "PORTUGAL", anchor=anchor),
        S.text(tx, ty + 22, "1769", size=16, family=S.MONO, anchor=anchor),
    ])
    chart = S.svg(w, h, "Carta da Lei da Boa Razão entre Portugal e Brasil", art)
    return chart.replace('role="img"', 'role="group"', 1), []
