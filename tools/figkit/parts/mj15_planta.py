"""A portolan chart's grid and tracks. Follow a track from prescription or
lived relation to their shared ground. Fine solid rules model prescribed
positions; ink curves show relations in action. Blue identifies a traced route.

Params:
    portrait: redraw the crossings and ports on a 330-unit upright chart.
"""
from . import svg as S


def _route(path, port, label, secondary, href, key, label_x, label_y):
    x, y = port
    marks = [
        S.path(path, fill="none", stroke=S.INK, stroke_width=1.65, class_="rumo"),
        S.rect(x - 22, y - 22, 44, 44, fill="transparent"),
        S.circle(x, y, 5, fill=S.PAPER, stroke=S.INK, stroke_width=1.6, class_="porto"),
        S.text(label_x, label_y, label, 15, S.SANS, weight=650),
        S.text(label_x, label_y + 21, secondary, 14, S.SERIF, font_style="italic"),
    ]
    attrs = S.attrs(href=href, tabindex=0, data_thread=key, aria_label=f"{label} — {secondary}")
    return f'<a {attrs}>' + "".join(marks) + "</a>"


def _rose(x, y, radius):
    vertices = [(x, y - radius), (x + 6, y - 6), (x + radius, y),
                (x + 6, y + 6), (x, y + radius), (x - 6, y + 6),
                (x - radius, y), (x - 6, y - 6)]
    perimeter = 'M' + ' L'.join(f'{px},{py}' for px, py in vertices) + ' Z'
    return [
        S.circle(x, y, radius * .76, fill="none", stroke=S.GRID, stroke_width=1),
        S.path(perimeter, fill=S.PAPER, stroke=S.INK2, stroke_width=.85),
        S.path(f'M{x},{y} L{x + 6},{y + 6} L{x},{y + radius} Z', fill=S.INK),
        S.text(x, y - radius - 10, 'CASO', 13, S.SANS, anchor='middle'),
        S.text(x, y + radius + 20, 'SISTEMA', 13, S.SANS, anchor='middle'),
    ]


def _field(xs, ys):
    return (
        [S.line(x, ys[0], x, ys[-1], stroke=S.GRID, stroke_width=.85) for x in xs]
        + [S.line(xs[0], y, xs[-1], y, stroke=S.GRID, stroke_width=.85) for y in ys]
    )


def _desktop():
    body = _field(range(48, 945, 64), range(65, 194, 32))
    body += [
        S.path('M48,176 Q190,216 380,185 T944,176 M48,187 Q193,229 382,196 T944,187',
               fill='none', stroke=S.GRID, stroke_width=.85),
        S.path('M240,161 Q374,132 467,146 T720,143 M318,181 Q414,173 467,146 T672,124',
               fill='none', stroke=S.INK2, stroke_width=1, opacity=.68),
        *_rose(112, 119, 24),
        _route('M241,97 H461 Q506,97 533,123 Q587,174 660,147 L804,119',
               (241, 97), 'Normas', 'arquétipo estático', '#organizacao', 'normas', 235, 36),
        _route('M240,161 Q374,132 467,146 T660,147 Q727,143 804,119',
               (240, 161), 'Relações', 'organização dinâmica', '#coaptacao', 'relacoes', 235, 220),
        S.circle(467, 146, 4, fill=S.PAPER, stroke=S.INK2),
        S.circle(660, 147, 5, fill=S.PAPER, stroke=S.INK2),
        S.text(486, 116, 'Fato social', 14, S.SERIF, font_style='italic'),
        S.line(482, 119, 468, 140, stroke=S.MUTED, stroke_width=.8),
        S.circle(804, 119, 7, fill=S.PAPER, stroke=S.INK, stroke_width=1.6),
        S.circle(804, 119, 2.5, fill=S.INK),
        S.text(821, 114, 'Direito natural', 15, S.SANS, weight=650),
        S.text(821, 135, 'fundamento comum', 14, S.SERIF, font_style='italic'),
    ]
    return 992, 259, body


def _portrait():
    body = _field(range(25, 306, 40), range(62, 207, 28))
    body += [
        S.path('M25,193 Q104,219 178,203 T305,192 M25,202 Q104,228 178,212 T305,201',
               fill='none', stroke=S.GRID, stroke_width=.85),
        S.path('M232,92 C257,135 179,109 167,152 M261,114 Q212,138 167,152',
               fill='none', stroke=S.INK2, stroke_width=.85, opacity=.65),
        _route('M75,67 H113 V110 Q113,151 167,152 Q202,153 202,201',
               (75, 67), 'Normas', 'arquétipo estático', '#organizacao', 'normas', 27, 20),
        _route('M232,92 C257,135 179,109 167,152 Q202,153 202,201',
               (232, 92), 'Relações', 'organização dinâmica', '#coaptacao', 'relacoes', 172, 26),
        S.circle(167, 152, 4.5, fill=S.PAPER, stroke=S.INK),
        S.text(153, 174, 'Fato social', 14, S.SERIF, anchor='end', font_style='italic'),
        *_rose(58, 208, 17),
        S.circle(202, 201, 6, fill=S.PAPER, stroke=S.INK, stroke_width=1.6),
        S.circle(202, 201, 2, fill=S.INK),
        S.text(202, 230, 'Direito natural', 15, S.SANS, anchor='middle', weight=650),
        S.text(202, 250, 'fundamento comum', 14, S.SERIF, anchor='middle', font_style='italic'),
    ]
    return 330, 263, body


def build(params):
    width, height, body = _portrait() if params.get('portrait') else _desktop()
    drawing = S.svg(width, height, 'Normas e relações na carta de marear', body)
    return drawing.replace('role="img"', 'role="group"', 1), []
