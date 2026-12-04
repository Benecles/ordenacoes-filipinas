"""Open mating profiles, circles of inclusion, a fork with a stop, and a
reciprocal loop. Fine ink shows structure and the solid trace shows the active
relation. Only the stop uses orange.
"""
from math import cos, sin

from . import svg as S
from .mj15_drawings import _label, _line, _path, _point


def _joint(state):
    gap = 25 if state == 1 else 0
    profile = "v24 l22,12 v26 l-22,12 v24"
    body = [
        _path(f"M28,73 H{162-gap} {profile} H28", S.INK2, 1),
        _path(f"M305,73 H{162+gap} {profile} H305", S.INK2, 1),
        _label(58, 195, "Sujeito"),
        _label(274, 195, "Termo"),
    ]
    if state == 1:
        for y in (84, 159):
            body += [_point(162-gap, y, 2.8), _point(162+gap, y, 2.8)]
        body.append(_label(166, 51, "aptidão recíproca", note=True))
    else:
        body.append(_path(f"M162,73 {profile}", S.DIF, 2.2))
        if state == 2:
            body.append(_label(166, 51, "encaixe", note=True))
        else:
            body += [_line(108, 53, 226, 53, S.DIF, 2),
                     _line(166, 53, 166, 66, S.DIF),
                     _label(166, 40, "Princípio de ordem")]
    return "A coaptação de dois termos", body


def _scale(_state):
    # Object: nested circles of inclusion. Under the reader's hand: hover or focus
    # a circle and it, with every circle that includes it, turns blue. Inner
    # circles are drawn first so the later (outer) siblings are the ones lit.
    center_x, center_y = 109, 107
    body = []
    for radius, label, angle, end_y in [(23, "Família", -1, 171), (46, "Grupo", -.28, 127),
                                         (68, "Estado", .4, 80), (90, "Humanidade", .85, 40)]:
        start_x = center_x + radius * cos(angle)
        start_y = center_y - radius * sin(angle)
        body.append(
            f'<g class="anel" tabindex="0" aria-label="{label}">'
            + S.circle(center_x, center_y, radius, fill="none", stroke="transparent", stroke_width=14)
            + S.circle(center_x, center_y, radius, fill="none", stroke=S.INK2, stroke_width=1, class_="aro")
            + _path(f"M{start_x:.1f},{start_y:.1f} L204,{end_y} H223", S.MUTED, .8)
            + _label(230, end_y + 5, label, anchor="start") + "</g>")
    body.append(_point(center_x, center_y, 3, S.DIF))
    return "Família, grupo e Estado no interior da sociedade universal", body


def _fork(state):
    upper, lower = S.DIF if state == 2 else S.INK2, S.DIF if state == 3 else S.INK2
    body = [
        _line(24, 112, 81, 112, S.INK),
        _label(24, 96, "Ação", anchor="start"),
        _point(81, 112),
    ]
    # Each branch answers the hand: hover or focus lights it (the dote's stop turns orange).
    dom = [S.path("M81,112 C111,112 113,63 159,63 H218", fill="none", stroke=upper, stroke_width=2 if state == 2 else 1, class_="fio"),
           _label(159, 42, "Domínio"), _label(302, 23, "a vontade determina", anchor="end", note=True)]
    for y in (45, 63, 80):
        dom.append(S.path(f"M218,63 C245,63 251,{y} 279,{y} H302", fill="none", stroke=upper, stroke_width=2 if state == 2 else 1, class_="fio"))
    dot = [S.path("M81,112 C111,112 113,155 159,155 H273", fill="none", stroke=lower, stroke_width=2 if state == 3 else 1, class_="fio"),
           _label(150, 139, "Dote"), _label(225, 186, "a finalidade delimita", note=True),
           _line(273, 145, 273, 165, S.CONC if state == 3 else S.INK2, 2),
           _line(281, 155, 304, 155, S.GRID, 1, stroke_dasharray="2 4")]
    body += [f'<g class="ramo dominio" tabindex="0" aria-label="Domínio: a vontade determina">' + "".join(dom) + "</g>",
             f'<g class="ramo dote" tabindex="0" aria-label="Dote: a finalidade delimita">' + "".join(dot) + "</g>"]
    return "Domínio e dote sob duas formas de determinação", body


def _loop(state):
    production = S.DIF if state == 1 else S.INK2
    regulation = S.DIF if state == 2 else S.INK2
    body = [
        _path("M71,104 C80,42 229,41 252,92", production, 2 if state == 1 else 1),
        _path("M242,87 L252,92 L251,81", production),
        _path("M261,104 C250,154 101,164 78,116", regulation, 2 if state == 2 else 1),
        _path("M89,121 L78,116 L79,127", regulation),
        _point(71, 104, 4.5), _point(261, 104, 4.5),
        _label(60, 108, "Estado", anchor="end"),
        _label(271, 108, "Leis", anchor="start"),
        _label(166, 47, "produção", note=True),
        _label(166, 119, "regulação", note=True),
    ]
    if state == 3:
        body += [
            _path("M71,116 Q103,178 166,182 Q225,178 261,116", S.DIF, 2),
            _point(166, 182, 4.5, S.DIF),
            _label(166, 204, "Lei natural"),
        ]
    return "A reciprocidade das leis positivas e seu fundamento comum", body


DRAWINGS = {"junta": _joint, "escala": _scale, "garfo": _fork, "laco": _loop}


def build(params):
    title, body = DRAWINGS[params["object"]](params.get("state", 1))
    return S.svg(332, 218, title, body), []
