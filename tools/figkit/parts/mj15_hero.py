"""Object: the chart's own grid laid over the sea it describes (Aula 15 hero).
Under the reader's hand: hover or focus a route and it turns blue and its line
is written under the sea. Solid blue-on-hover rhumb = the route traced; hairline
grid = the model; ink curves = relations in action; hollow dots = ports.
Concentric rings = the social scale of lived relations; lattice = the norms' archetype.
"""
from . import svg as S
from .mj15_planta import _rose

W, H = 1000, 440
LN = {"normas": "o modelo da norma vem antes da ação",
      "relacoes": "a ação dos agentes mantém a relação"}


def _l(x1, y1, x2, y2, c=S.GRID, w=1):
    return S.line(x1, y1, x2, y2, stroke=c, stroke_width=w)


def _p(d, c=S.INK2, w=1, **a):
    return S.path(d, fill="none", stroke=c, stroke_width=w, **a)


def _t(x, y, s, size=13, italic=False, anchor=None, **kw):
    return S.text(x, y, s, size, S.SERIF if italic else S.SANS, anchor=anchor,
                  weight=None if italic else 650, font_style="italic" if italic else None, **kw)


def _port(x, y, r=5):
    return S.circle(x, y, r, fill=S.PAPER, stroke=S.INK, stroke_width=1.5, class_="porto")


def _route(d, port, label, sub, href, key, at, anchor=None, read=(570, 436)):
    x, y = port
    tx, ty = at
    marks = [_p(d, S.INK, 2, class_="rumo"), S.circle(x, y, 22, fill=S.PAPER, opacity=0),
             _port(x, y), _t(tx, ty, label, 13, anchor=anchor),
             _t(tx, ty + 19, sub, 12, True, anchor=anchor),
             S.text(read[0], read[1], LN[key], 12, S.SERIF, font_style="italic",
                    class_="leitura", fill=S.INK)]
    a = S.attrs(href=href, tabindex=0, data_thread=key, aria_label=f"{label}: {LN[key]}")
    return f"<a {a}>" + "".join(marks) + "</a>"


def _end(x, y, dx=20):
    return [_port(x, y, 9), S.circle(x, y, 3, fill=S.INK),
            _t(x + dx, y - 2, "Direito natural", 14), _t(x + dx, y + 17, "fundamento comum", 12, True)]


def _lattice(x0, x1, y0, y1, dx=40, dy=30):
    out = []
    for x in range(x0, x1 + 1, dx):
        out.append(_l(x, y0, x, y1))
    for y in range(y0, y1 + 1, dy):
        out.append(_l(x0, y, x1, y))
    return out


def hero():
    cx, cy = 330, 220
    b = [S.circle(cx, cy, r, fill="none", stroke=S.GRID, stroke_width=1) for r in (46, 100, 158, 206)]
    b += _lattice(560, 760, 70, 370, 40, 30)
    b += [*_rose(80, 220, 30),
          _p(f"M{cx},{cy} C380,230 440,300 520,300 S700,320 830,222", S.INK2, .8),
          _route(f"M{cx},{cy} C400,190 470,120 560,130 L700,130 L760,160 L830,222", (cx, cy), "Normas",
                 "arquétipo estático", "#organizacao", "normas", (570, 100)),
          _route(f"M{cx},{cy} C380,250 440,330 560,340 S760,320 830,222", (cx, cy), "Relações",
                 "organização dinâmica", "#coaptacao", "relacoes", (570, 392)),
          _port(cx + 100, cy, 3), _t(cx + 108, cy - 10, "Fato social", 12, True),
          *_end(830, 222)]
    return b




def build(params):
    body = hero()
    d = S.svg(W, H, "A quadrícula das normas sobre a ordem das relações", body)
    return d.replace('role="img"', 'role="group"', 1), []
