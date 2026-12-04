"""Weekly Paris timetables. Aligned rails compare the chairs, with one segment per class."""

from . import svg as S
from .savigny_formas import label


def build(params):
    out = []
    for y, subject in ((25, "Código Civil aprofundado"), (99, "Código de Comércio")):
        out.append(label(20, y, subject, size=19, italic=True))
        for left in (20, 143, 266):
            right = left + 104
            out.extend([
                S.line(left, y + 22, right, y + 22, stroke=S.INK, stroke_width=2),
                S.line(left, y + 17, left, y + 27, stroke=S.INK2),
                S.line(right, y + 17, right, y + 27, stroke=S.INK2),
            ])
    out.append(label(20, 158, "Cada segmento marca 1 h 30 min de aula", size=16, italic=True))
    return S.svg(390, 175, "As duas cadeiras especiais de Paris tinham três aulas "
                 "semanais de uma hora e meia cada.", out), []
