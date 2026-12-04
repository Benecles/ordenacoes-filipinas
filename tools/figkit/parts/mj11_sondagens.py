"""Portolan inset of the Portuguese sources after 1769. Rhumbs bring
authorities to the coast, a broken route recedes, and three leads sound the strata.
"""
from . import svg as S
from .mj11_carta import build as draft_chart


def route(key, label, curve, origin, port, label_at, *, broken=False):
    tone = S.CONC if broken else S.DIF
    x, y = label_at
    return (
        f'<g data-thread="{key}" role="button" tabindex="0" aria-pressed="false" aria-label="{S.esc(label)}">'
        + S.path(curve, fill="none", stroke="transparent", stroke_width=44)
        + S.path(curve, fill="none", stroke=tone, stroke_width=2,
                 stroke_dasharray="5 5" if broken else None, class_="rhumb")
        + S.circle(*origin, 4, fill=S.PAPER, stroke=tone, stroke_width=1.4)
        + S.circle(*port, 4, fill=tone)
        + S.text(x, y, label, family=S.SANS, size=16, weight=600)
        + '</g>'
    )


def build(params):
    portrait = params.get("portrait", False)
    if portrait:
        width, height = 320, 422
        coast = "M306 33 Q282 54 252 70 T219 109 Q205 132 218 154 Q224 174 200 187 T170 235 Q157 262 139 274"
        ports = ((218, 154, "Coimbra", 229, 158), (175, 221, "Lisboa", 188, 229))
        routes = (
            ("doutrina", "Direito natural · Heinécio", "M27 64 Q140 71 218 154", (27, 64), (218, 154), (24, 45)),
            ("codigos", "Códigos · Prússia e França", "M27 130 Q109 155 175 221", (27, 130), (175, 221), (24, 115)),
            ("antigo", "Desuso · erro de direito", "M175 221 Q117 247 49 233", (175, 221), (49, 233), (23, 215)),
        )
        lead = (138, 287)
        soundings = ((30, 323), (87, 358), (140, 393))
        rose = (278, 272)
    else:
        width, height = 930, 310
        coast = "M869 20 Q810 58 748 62 T655 113 Q651 133 664 147 Q668 160 639 178 T574 217 Q548 252 518 267"
        ports = ((656, 112, "Coimbra", 675, 117), (599, 198, "Lisboa", 614, 214))
        routes = (
            ("doutrina", "Direito natural · Heinécio", "M92 66 Q388 1 656 112", (92, 66), (656, 112), (86, 43)),
            ("codigos", "Códigos · Prússia e França", "M112 137 Q355 102 599 198", (112, 137), (599, 198), (106, 116)),
            ("antigo", "Desuso · erro de direito", "M599 198 Q436 251 155 220", (599, 198), (155, 220), (150, 201)),
        )
        lead = (570, 257)
        soundings = ((414, 290), (593, 290), (795, 290))
        rose = (817, 163)

    variant = params.get("variant", "soundings")
    if variant == "confluence":
        return draft_chart({"portrait": portrait})
    marks = [S.path(coast, fill="none", stroke=S.INK, stroke_width=1.2)]
    for x, y, name, tx, ty in ports:
        marks += [S.circle(x, y, 7, fill=S.PAPER, stroke=S.INK, stroke_width=1.2),
                  S.text(tx, ty, name, family=S.SANS, size=16, weight=600)]
    marks.extend(route(*values, broken=index == 2) for index, values in enumerate(routes))
    x, y = rose
    marks += [
        S.line(x - 17, y, x + 17, y, stroke=S.GRID),
        S.line(x, y - 17, x, y + 17, stroke=S.INK2),
        S.path(f"M{x-3} {y-9} L{x} {y-17} L{x+3} {y-9}", fill="none", stroke=S.INK),
        S.text(x, y + 35, "Sistema", family=S.SERIF, size=15, anchor="middle", font_style="italic"),
    ]
    labels = ("Escolástico", "Jusnaturalista", "Liberal")
    if variant == "section":
        for depth, label in enumerate(labels):
            offset = 29 * depth
            lx = 16 if portrait else 420
            rx = 306 if portrait else 896
            sy = (320 if portrait else 236) + offset
            marks += [S.line(lx, sy, rx, sy, stroke=S.GRID),
                      S.text(rx - 8, sy - 5, label, family=S.SERIF, size=15, anchor="end")]
    else:
        for (sx, sy), label in zip(soundings, labels):
            landing = sy - 20
            marks += [S.line(*lead, sx, landing, stroke=S.GRID),
                      S.circle(sx, landing, 2.5, fill=S.PAPER, stroke=S.INK2),
                      S.text(sx, sy, label, family=S.SERIF, size=15, anchor="middle", font_style="italic")]
        marks.append(S.circle(*lead, 3, fill=S.INK2))
    return S.svg(width, height, "Lisboa e Coimbra na carta das fontes portuguesas", marks).replace(
        'role="img"', 'role="group"', 1
    ), []
