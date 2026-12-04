"""Phone form of the Aula 15 hero (the desktop one is mj15_hero). Chart grid over the lived relations. Follow either route to the common
ground. Fine grid lines carry the model and the solid rhumbs carry the traces.
"""
from . import svg as S
from .mj15_planta import _rose


def _line(x1, y1, x2, y2, color=S.GRID, width=1):
    return S.line(x1, y1, x2, y2, stroke=color, stroke_width=width)


def _path(d, color=S.INK2, width=1, **attrs):
    return S.path(d, fill="none", stroke=color, stroke_width=width, **attrs)


def _name(x, y, label, anchor="start", italic=False):
    return S.text(x, y, label, 15, S.SERIF if italic else S.SANS, anchor=anchor,
                  weight=None if italic else 650, font_style="italic" if italic else None)


def _port(x, y, radius=5):
    return S.circle(x, y, radius, fill=S.PAPER, stroke=S.INK, stroke_width=1.5,
                    class_="porto")


def _route(d, port, label, text_at, href, key, anchor="start"):
    x, y = port
    attrs = S.attrs(href=href, tabindex=0, data_thread=key, aria_label=label)
    marks = [_path(d, S.INK, 2, class_="rumo"),
             S.circle(x, y, 22, fill=S.PAPER, opacity=0), _port(x, y),
             _name(*text_at, label, anchor)]
    return f"<a {attrs}>" + "".join(marks) + "</a>"


def _grid(xs, ys):
    return ([_line(x, ys[0], x, ys[-1]) for x in xs] +
            [_line(xs[0], y, xs[-1], y) for y in ys])


def _portrait():
    body = _grid(range(43, 295, 50), range(72, 253, 36))
    body += [
        _path("M29,232 Q122,265 183,247 T303,232", S.GRID),
        _path("M29,242 Q122,275 183,257 T303,242", S.GRID),
        *_rose(56, 249, 17),
        _path("M218,158 Q214,183 194,191 M258,204 Q218,218 194,191"),
        _port(218, 158, 3), _port(258, 204, 3),
        _route("M78,72 V140 Q78,180 112,204 L176,249", (78, 72), "Normas", (24, 26),
               "#organizacao", "normas"),
        _route("M252,106 C229,142 163,148 194,191 Q221,221 176,249", (252, 106),
               "Relações", (306, 56), "#coaptacao", "relacoes", "end"),
        _name(24, 46, "arquétipo estático", italic=True),
        _name(306, 76, "organização dinâmica", "end", italic=True),
        _port(176, 249, 7), S.circle(176, 249, 2.5, fill=S.INK),
        _name(176, 282, "Direito natural", "middle"),
    ]
    return 330, 300, body



def build(params):
    width, height, body = _portrait()
    drawing = S.svg(width, height, "A quadrícula das normas sobre a ordem das relações", body)
    return drawing.replace('role="img"', 'role="group"', 1), []
