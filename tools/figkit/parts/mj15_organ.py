"""A chart of ends and instruments for the organisation chapter.

Object 'fins': a chart of bearings. Hollow ports mark the forms of
organisation, and solid blue rhumb lines converge on the ultimate end.
Object 'apropriacao': two sets of three. On the left the divine Persons share
one essence, so appropriation is licit; on the right the agents of a legal
person only join their action, and the missing essence is the orange limit.
Touching either half lights its own marks.
"""
from math import cos, sin, pi

from . import svg as S
from .mj15_drawings import _label, _line, _path, _point


def _fins():
    end = (184, 43)
    ports = [
        (140, 91, ("Propriedade",)),
        (140, 143, ("Negócio jurídico",)),
        (140, 195, ("Família",)),
        (228, 91, ("Grupo",)),
        (228, 143, ("Estado",)),
        (228, 195, ("Comunidade", "internacional")),
    ]
    body = [_line(x, y, *end, S.DIF, 2) for x, y, _ in ports]
    for x, y, lines in ports:
        left = x < end[0]
        label_x = x - 12 if left else x + 12
        anchor = "end" if left else "start"
        body.append(_point(x, y))
        for index, line in enumerate(lines):
            baseline = y + 5 + (index - (len(lines) - 1) / 2) * 17
            body.append(_label(label_x, baseline, line, anchor=anchor))
    body.extend([_point(*end, 5, S.DIF), _label(end[0], 24, "Finalidade do homem", color=S.DIF)])
    return "Seis formas de organização convergem para a finalidade do homem", body


def _approp():
    def ring(cx, pts):
        return [(cx + 44 * cos(-pi / 2 + k * 2 * pi / 3), 92 + 44 * sin(-pi / 2 + k * 2 * pi / 3)) for k in range(pts)]
    lx, rx = 86, 246
    left = [S.circle(lx, 92, 54, fill="none", stroke=S.INK2, stroke_width=1, class_="aro")]
    for x, y in ring(lx, 3):
        left.append(_point(x, y, 4.5))
    left.append(S.text(lx, 96, "essência una", 14, S.SERIF, fill=S.INK2, anchor="middle", font_style="italic"))
    left.append(_label(lx, 176, "Três Pessoas"))
    left.append(S.text(lx, 198, "apropriação", 14, S.SERIF, fill=S.INK2, anchor="middle", font_style="italic"))
    pts = ring(rx, 3)
    right = [_path(f"M{pts[0][0]:.1f},{pts[0][1]:.1f} L{pts[1][0]:.1f},{pts[1][1]:.1f} L{pts[2][0]:.1f},{pts[2][1]:.1f} Z", S.INK2, 1, class_="uniao")]
    for x, y in pts:
        right.append(_point(x, y, 4.5))
    right.append(_point(rx, 92, 3, S.CONC))
    right.append(_label(rx, 176, "Pessoa jurídica"))
    right.append(S.text(rx, 198, "órgãos e competências", 14, S.SERIF, fill=S.INK2, anchor="middle", font_style="italic"))
    right.append(S.text(rx, 24, "falta a essência", 14, S.SERIF, fill=S.CONC, anchor="middle", font_style="italic", class_="falta"))
    body = ['<g class="lado trindade" tabindex="0" aria-label="Trindade">' + "".join(left) + "</g>",
            '<g class="lado juridica" tabindex="0" aria-label="Pessoa jurídica">' + "".join(right) + "</g>"]
    return "Apropriação na Trindade e união de ação na pessoa jurídica", body


def _criacao():
    def seta(x, y1, y2):
        d = -9 if y2 > y1 else 9
        return _path(f"M{x - 5},{y2 + d} L{x},{y2} L{x + 5},{y2 + d}", S.DIF, 1.6)
    body = [_point(210, 34, 5, S.DIF), _label(210, 20, "Criador"),
            _point(210, 184, 5, S.DIF), _label(210, 208, "Criatura racional"),
            '<g class="via ont" tabindex="0" aria-label="Ordem ontológica">'
            + _line(170, 42, 170, 176, S.INK2, 1, class_="trilho") + seta(170, 42, 176)
            + _line(152, 42, 188, 176, "transparent", 16)
            + _label(160, 100, "Ordem ontológica", anchor="end")
            + S.text(160, 120, "o ser desce", 14, S.SERIF, fill=S.INK2, anchor="end", font_style="italic") + "</g>",
            '<g class="via mor" tabindex="0" aria-label="Ordem moral">'
            + _line(250, 176, 250, 42, S.INK2, 1, class_="trilho") + seta(250, 176, 42)
            + _label(262, 100, "Ordem moral", anchor="start")
            + S.text(262, 120, "orienta-se ao fim", 14, S.SERIF, fill=S.INK2, anchor="start", font_style="italic") + "</g>"]
    return "As duas ordens da Criação", body


def build(params):
    make, width, height = {
        "fins": (_fins, 368, 224),
        "apropriacao": (_approp, 332, 218),
        "criacao": (_criacao, 420, 218),
    }[params["object"]]
    title, body = make()
    return S.svg(width, height, title, body), []
