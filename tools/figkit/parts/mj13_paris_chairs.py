"""Two chair timetables compare weekly teaching. Each solid segment is one 90-minute class."""

from . import svg as S
from .mj13_sections import dot
from .savigny_formas import label


def build(params):
    out = [label(210, 25, "As cadeiras especiais de Paris", size=17, anchor="middle")]
    for center, subject in ((106, "Código Civil aprofundado"), (314, "Código de Comércio")):
        out.extend([
            dot(center, 54),
            label(center, 82, subject, size=16, anchor="middle", italic=True),
        ])
        for offset in (-53, 0, 53):
            left, right = center + offset - 20, center + offset + 20
            out.extend([
                S.line(left, 110, right, 110, stroke=S.INK, stroke_width=2),
                S.line(left, 105, left, 115, stroke=S.INK2),
                S.line(right, 105, right, 115, stroke=S.INK2),
            ])
    out.append(label(210, 143, "Três aulas semanais de 1 h 30 min em cada cadeira",
                     size=15, anchor="middle", italic=True))
    return S.svg(420, 160, "Paris: Código Civil aprofundado e Código de Comércio, "
                 "com três aulas semanais de uma hora e meia em cada cadeira", out), []
