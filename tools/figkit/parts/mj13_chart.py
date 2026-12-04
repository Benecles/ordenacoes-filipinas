"""Portolan inset: trace the shared blue bearing or the orange limit of the proposed code."""

from . import svg as S


def trace(key, target, route, label_at, label, ink):
    x, y = label_at
    return "".join([
        f'<a href="#{target}" data-thread="{key}" tabindex="0" aria-label="{label}">',
        S.path(route, fill="none", stroke=S.PAPER, stroke_width=48, opacity=0, pointer_events="stroke"),
        S.path(route, fill="none", stroke=ink, stroke_width=2, class_="rhumb"),
        S.text(x, y, label, size=15, family=S.SERIF, font_style="italic", fill=ink),
        '</a>',
    ])


def rose(x, y):
    return [
        S.circle(x, y, 18, fill="none", stroke=S.GRID),
        S.path(f"M{x} {y-23} l4 19 18 4 -18 4 -4 19 -4 -19 -18 -4 18 -4 Z",
               fill=S.PAPER, stroke=S.INK2, stroke_width=1),
        S.path(f"M{x} {y-23} l4 19 -4 4 Z", fill=S.INK),
        S.text(x, y-30, "SISTEMA", family=S.SANS, size=14, anchor="middle"),
        S.text(x, y+39, "CASO", family=S.SANS, size=14, anchor="middle"),
    ]


def build(params):
    variant = params.get("variant", 3)
    if params.get("portrait"):
        width, height = 340, 319
        ports = [(111, 60, "Áustria"), (112, 140, "Prússia"), (128, 224, "Territórios do novo código")]
        coast = "M18 53 Q46 22 78 42 T111 60 T151 56 M19 142 Q55 110 81 124 T112 140 T149 134 M19 224 Q62 193 91 208 T128 224 T160 226"
        border = "M126 226 Q172 256 217 246 l0 -10 m0 10 v10"
        common = "M111 60 L180 93 L180 212 M112 140 H180 M128 224 L180 212 L199 200"
        tracks = [(common, (154, 120)), (border, (97, 282))]
        compass = (284, 67)
    else:
        width, height = 960, 248
        ports = [(242, 111, "Áustria"), (461, 83, "Prússia"), (681, 113, "Territórios do novo código")]
        coast = ("M130 132 Q157 118 178 127 T242 111 Q268 88 304 103 L332 98 "
                 "M361 108 Q386 81 421 94 T461 83 Q497 55 526 70 L550 63 "
                 "M580 122 Q604 98 635 112 T681 113 Q712 94 741 113 T792 116")
        border = "M681 113 Q734 144 791 134 l24 -4 m-2 -8 l4 16"
        common = {
            1: "M242 111 L453 192 L461 83 M453 192 L681 113",
            2: "M242 111 L461 83 L681 113",
            3: "M242 111 L310 157 L644 157 L681 113 M461 83 L511 157",
        }[variant]
        tracks = [(common, (337, 184 if variant != 1 else 219)), (border, (704, 169))]
        compass = (76, 125)

    x, y = compass
    out = [
        S.line(10, 12, width-10, height-12, stroke=S.GRID, stroke_width=.55),
        S.line(10, height-12, width-10, 12, stroke=S.GRID, stroke_width=.55),
        S.line(x, 12, x, height-12, stroke=S.GRID, stroke_width=.55),
        S.path(coast, fill="none", stroke=S.INK2, stroke_width=1),
        *rose(x, y),
    ]
    out.append(trace("ciencia", "elemento-comum", *tracks[0], "Ciência · Savigny", S.DIF))
    out.append(trace("codigo", "vocacao", *tracks[1], "Código · Thibaut", S.CONC))
    for x, y, label in ports:
        out.extend([
            S.circle(x, y, 5, fill=S.PAPER, stroke=S.INK, stroke_width=1.6, pointer_events="none"),
            S.text(x, y-17, label, size=15, family=S.SANS, weight="600",
                   anchor=None if params.get("portrait") else "middle"),
        ])
    return S.svg(width, height, "A extensão do código e da ciência nos territórios alemães", out).replace(
        'role="img"', 'role="group"', 1
    ), []
