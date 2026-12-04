"""Portolan inset for the German code debate.

The code covers one legal zone. A second bearing reaches all three ports through
their universities. Follow a bearing to its argument. Broken orange strokes
mark a limit to the code's scope and solid blue traces the scientific community.

Params:
  portrait  bool   Recompose the three ports and their bearings vertically.
"""
from . import svg as S


def _route(key, destination, label, shape, colour, label_at, short_label):
    path = S.path(shape, fill="none", stroke=colour, stroke_width=2, class_="rhumb",
                  stroke_dasharray="7 5" if key == "codigo" else None)
    target = S.path(shape, fill="none", stroke=S.PAPER, stroke_width=46,
                    opacity=0, pointer_events="stroke")
    caption = S.text(*label_at, short_label, size=15, family=S.SERIF, anchor="middle",
                     font_style="italic", fill=colour)
    return (f'<a href="#{destination}" data-thread="{key}" tabindex="0" aria-label="{S.esc(label)}">'
            f"{target}{path}{caption}</a>")


def build(params):
    portrait = params.get("portrait", False)
    if portrait:
        width, height = 340, 324
        ports = [(55, 125, "Áustria"), (166, 80, "Prússia"), (282, 125, "Novo código")]
        common = (167, 237)
        code = "M282 125 Q327 138 301 192 M286 201 L316 195"
        bearings = ["M55 125 Q64 207 167 237", "M166 80 L167 237",
                    "M282 125 Q266 206 167 237"]
        rose = (49, 266)
        code_label = (267, 236)
        common_label = (167, 265)
        guide = (20, 23, 320, 295)
    else:
        width, height = 980, 290
        ports = [(262, 90, "Áustria"), (510, 60, "Prússia"), (765, 94, "Territórios do novo código")]
        common = (516, 212)
        code = "M765 94 Q875 90 869 156 M849 160 L890 163"
        bearings = ["M262 90 Q334 174 516 212", "M510 60 L516 212",
                    "M765 94 Q697 175 516 212"]
        rose = (103, 162)
        code_label = (867, 192)
        common_label = (516, 245)
        guide = (20, 18, 960, 269)

    left, top, right, bottom = guide
    out = [S.line(left, top, right, top, stroke=S.GRID, stroke_width=.7),
           S.line(left, bottom, right, bottom, stroke=S.GRID, stroke_width=.7)]
    for x, y, _ in ports:
        out.extend([S.line(x, top, x, bottom, stroke=S.GRID, stroke_width=.6),
                    S.line(left, y, right, y, stroke=S.GRID, stroke_width=.6)])
    x, y = rose
    out.extend([S.circle(x, y, 17, fill="none", stroke=S.GRID, stroke_width=.8),
                S.path(f"M{x} {y-27} L{x+4} {y-4} L{x+23} {y} L{x+4} {y+4} "
                       f"L{x} {y+26} L{x-4} {y+4} L{x-23} {y} L{x-4} {y-4} Z",
                       fill=S.PAPER, stroke=S.INK2, stroke_width=.8),
                S.path(f"M{x} {y-27} L{x+4} {y-4} L{x} {y} Z", fill=S.INK),
                S.text(x, y-33, "SISTEMA", size=12, family=S.SANS, anchor="middle"),
                S.text(x, y+45, "CASO", size=12, family=S.SANS, anchor="middle")])
    common_shape = " ".join(bearings)
    out.append(_route("ciencia", "elemento-comum", "Savigny · ciência compartilhada",
                      common_shape, S.DIF, common_label, "Ciência · Savigny"))
    out.append(_route("codigo", "vocacao", "Thibaut · alcance do novo código",
                      code, S.CONC, code_label, "Código · Thibaut"))
    for x, y, label in ports:
        out.extend([S.circle(x, y, 6, fill=S.PAPER, stroke=S.INK, stroke_width=1.6),
                    S.text(x, y-15, label, size=14, family=S.SANS, anchor="middle", weight="600")])
    x, y = common
    out.append(S.circle(x, y, 7, fill=S.PAPER, stroke=S.DIF, stroke_width=2))
    drawing = S.svg(width, height, "Territórios alemães e duas formas de buscar a unidade", out)
    return drawing.replace('role="img"', 'role="group"', 1), []
