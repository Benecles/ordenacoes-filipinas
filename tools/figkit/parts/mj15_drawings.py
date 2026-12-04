"""Draw a joint, nested social circles, a fork, tracing films or a return loop.
In the stepped figures, guides are fine, the determined connection is solid,
and an orange mark indicates a limit. Scroll changes the selected state in place.

Params:
    object: junta | escala | garfo | laminas | laco
    state: 1, 2 or 3 for junta, garfo and laco; omitted for a static object.
"""
from . import svg as S

WIDTH = 332
HEIGHT = 218


def _line(x1, y1, x2, y2, color=S.INK, width=1, **attrs):
    return S.line(x1, y1, x2, y2, stroke=color, stroke_width=width, **attrs)


def _path(d, color=S.INK, width=1.4, **attrs):
    return S.path(d, fill='none', stroke=color, stroke_width=width, **attrs)


def _label(x, y, label, *, anchor='middle', note=False, color=S.INK):
    return S.text(x, y, label, 15 if note else 14, S.SERIF if note else S.SANS,
                  fill=color, anchor=anchor, font_style='italic' if note else None,
                  weight=None if note else 650)


def _point(x, y, radius=4, color=S.INK):
    return S.circle(x, y, radius, fill=S.PAPER, stroke=color, stroke_width=1.5)


def _joint(state):
    gap = 26 if state == 1 else 0
    x = 164
    # Both pieces share exactly the same edge after the translation is removed.
    edge = f'L{x},90 V109 L{x + 22},118 V139 L{x},147 V170'
    left = f'M45,90 {edge} H45 Z'
    right = f'M283,90 {edge} H283 Z'
    body = [
        _line(36, 130, 297, 130, S.GRID, .9, stroke_dasharray='2 4'),
        f'<g transform="translate({-gap} 0)">{_path(left)}</g>',
        f'<g transform="translate({gap} 0)">{_path(right)}</g>',
        _label(91 - gap / 2, 190, 'Sujeito'),
        _label(239 + gap / 2, 190, 'Termo'),
    ]
    if state == 1:
        body += [
            _path(f'M{156-gap},82 Q163,66 {156+gap+22},82', S.MUTED, 1, stroke_dasharray='2 4'),
            _label(164, 61, 'aptidão recíproca', note=True),
        ]
    if state == 2:
        body += [_path('M164,91 V109 L186,118 V139 L164,147 V169', S.DIF, 2.3),
                 _label(164, 62, 'encaixe dos termos', note=True)]
    if state == 3:
        body += [
            _line(59, 51, 273, 51, S.DIF, 2.2),
            _line(59, 46, 59, 56, S.DIF),
            _line(273, 46, 273, 56, S.DIF),
            _line(166, 51, 166, 84, S.GRID, 1, stroke_dasharray='2 4'),
            _path('M164,91 V109 L186,118 V139 L164,147 V169', S.DIF, 2.3),
            _label(166, 33, 'Princípio de ordem', color=S.DIF),
        ]
    return 'A coaptação de dois termos', body


def _scale(_state):
    x, y = 117, 109
    circles = [(94, 'Humanidade', 46), (70, 'Estado', 86), (47, 'Grupo', 126), (24, 'Família', 165)]
    body = [_point(x, y, 3, S.DIF)]
    for radius, label, baseline in circles:
        cy = baseline - 4
        edge = x + (radius ** 2 - (cy - y) ** 2) ** .5 if abs(cy - y) < radius else x + radius
        lead_y = cy if abs(cy - y) < radius else y
        body += [
            S.circle(x, y, radius, fill='none', stroke=S.INK2, stroke_width=1.2),
            _path(f'M{edge},{lead_y} L218,{cy} H226', S.MUTED, .8),
            _label(232, baseline, label, anchor='start'),
        ]
    return 'A família, o grupo e o Estado inseridos na sociedade universal', body


def _fork(state):
    upper = 'M79,111 C112,111 120,60 164,60 H243'
    lower = 'M79,111 C112,111 120,162 164,162 H253'
    body = [
        _line(28, 111, 79, 111, S.INK, 1.5),
        _point(79, 111, 5),
        _label(29, 97, 'Ação', anchor='start'),
        _path(upper, S.DIF if state == 2 else S.GRID, 2 if state == 2 else 1),
        _path(lower, S.DIF if state == 3 else S.GRID, 2 if state == 3 else 1),
        _label(177, 40, 'Domínio'),
        _label(172, 144, 'Dote'),
    ]
    if state in (1, 2):
        for end_y in (45, 60, 76):
            body.append(_path(f'M225,60 Q244,60 270,{end_y} H298', S.DIF if state == 2 else S.GRID))
        body.append(_label(190, 91, 'a vontade determina', note=True))
    if state in (1, 3):
        body += [
            _path('M253,151 V173', S.CONC if state == 3 else S.MUTED, 2),
            _line(257, 162, 299, 162, S.GRID, 1, stroke_dasharray='2 4'),
            _label(175, 192, 'a finalidade delimita', note=True),
        ]
    return 'Duas formas de determinar o conteúdo da vontade', body


def _layers(_state):
    body = [
        _label(21, 26, 'Arquétipo estático', anchor='start'),
        _label(21, 112, 'Organização', anchor='start'),
        _label(21, 130, 'dinâmica', anchor='start'),
        _path('M182,40 H284 M163,57 H282 M144,74 H280 M192,37 L143,82 M226,37 L177,82 M260,37 L211,82',
              S.INK2, .9),
        _path('M128,57 H164 M128,74 H144 M128,40 H181', S.MUTED, .8, stroke_dasharray='2 4'),
        _path('M140,81 V138 M177,81 V153 M217,81 V177', S.GRID, .9, stroke_dasharray='2 4'),
        _path('M117,143 C166,143 207,170 263,170 H299 M117,164 C172,164 217,170 263,170 M117,185 C169,185 216,170 263,170',
              S.INK, 1.4),
        _line(263, 170, 299, 170, S.DIF, 2.3),
        _point(263, 170, 4.5, S.DIF),
        _label(20, 166, 'agentes', anchor='start', note=True),
        _label(303, 198, 'ação comum', anchor='end', note=True),
    ]
    for y in (143, 164, 185):
        body.append(_point(117, y, 3.8))
    return 'A norma prescreve e a organização reúne capacidades em ato', body


def _loop(state):
    upper = 'M77,100 C96,44 229,44 255,100'
    lower = 'M255,126 C229,176 96,176 77,126'
    body = [
        _path(upper, S.DIF if state == 1 else S.INK2, 2.1 if state == 1 else 1.2),
        _path(lower, S.DIF if state == 2 else S.INK2 if state == 3 else S.GRID, 2.1 if state == 2 else 1.2),
        _path('M244,94 L255,100 L252,89', S.DIF if state == 1 else S.INK2),
        _path('M88,133 L77,126 L80,137', S.DIF if state == 2 else S.INK2 if state == 3 else S.GRID),
        _point(77, 113, 5), _point(255, 113, 5),
        _label(65, 117, 'Estado', anchor='end'),
        _label(269, 119, 'Leis', anchor='start'),
        _label(166, 47, 'produção', note=True),
        _label(166, 146, 'regulação', note=True),
    ]
    if state == 3:
        body += [
            _path('M77,120 V178 H255 V120', S.GRID, 1, stroke_dasharray='2 4'),
            _line(77, 178, 255, 178, S.DIF, 1.8),
            _point(166, 178, 5, S.DIF),
            _label(166, 204, 'Lei natural', color=S.DIF),
        ]
    return 'O círculo das leis positivas e o fundamento dos dois planos', body


DRAWINGS = {'junta': _joint, 'escala': _scale, 'garfo': _fork, 'laminas': _layers, 'laco': _loop}


def build(params):
    title, body = DRAWINGS[params['object']](params.get('state', 1))
    return S.svg(WIDTH, HEIGHT, title, body), []
