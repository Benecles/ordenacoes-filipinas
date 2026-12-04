"""Portolan inset of the sources in Portuguese law. A route can be traced from
its point of entry to the coast. The broken shore marks displaced authorities.

Params: portrait (bool) recomposes the same relations for a narrow sheet.
"""
from . import svg as S


ROUTES = (
    ("doutrina", "Doutrina romanista moderna", "Heinécio · uso moderno"),
    ("codigos", "Códigos europeus", "Prússia · França"),
    ("antigo", "Direito comum", "Desuso · erro de direito"),
)


def _route(index, points, position):
    key, name, detail = ROUTES[index]
    x, y = position
    tone = S.CONC if index == 2 else S.DIF
    start, finish, curve = points
    return (
        f'<g data-thread="{key}" role="button" tabindex="0" aria-pressed="false" '
        f'aria-label="{S.esc(name)}">'
        + S.path(curve, fill="none", stroke="transparent", stroke_width=44)
        + S.path(curve, fill="none", stroke=tone, stroke_width=1.65,
                 stroke_dasharray="5 5" if index == 2 else None, class_="rhumb")
        + S.circle(*start, 5, stroke=tone, fill=S.PAPER, stroke_width=1.6)
        + S.circle(*finish, 4, fill=tone)
        + S.rect(x - 8, y - 23, 226, 51, fill="transparent")
        + S.text(x, y, name, size=16, family=S.SANS, weight=600)
        + S.text(x, y + 19, detail, size=15, family=S.SERIF, fill=S.INK2)
        + "</g>"
    )


def build(params):
    portrait = params.get("portrait", False)
    if portrait:
        width, height = 350, 367
        coast = "M337 60 Q302 93 253 108 T202 160 Q212 174 190 190 T171 222 Q164 226 157 231 T137 264 Q134 284 112 307 L103 333"
        echoes = [
            "M343 75 Q304 106 267 120 T216 166 Q223 183 203 197 T184 230 Q159 256 151 277 T118 344",
            "M351 89 Q310 123 284 128 T232 176 Q230 204 215 212 T196 240 Q173 261 166 284 T135 350",
            "M355 103 Q326 134 298 143 T247 189 Q242 217 220 230 T200 255 Q190 276 177 296 T150 355",
        ]
        ports = ((144, 250, "Lisboa", 157, 267), (224, 134, "Coimbra", 240, 151))
        routes = (
            ((66, 68), (224, 134), "M66 68 Q151 77 224 134", (24, 33)),
            ((50, 157), (144, 250), "M50 157 Q101 190 144 250", (23, 119)),
            ((144, 250), (59, 323), "M144 250 Q100 283 59 323", (23, 280)),
        )
        chart_label = (223, 328)
        strata = (206, 349)
        north = (308, 214)
    else:
        width, height = 960, 310
        coast = "M916 15 Q852 57 786 60 T703 112 Q700 128 683 145 T638 158 Q624 160 621 174 T601 203 Q573 216 557 238 T531 267 Q522 283 502 297"
        echoes = [
            "M928 25 Q864 67 804 72 T719 114 Q714 141 694 151 T650 172 Q641 173 637 188 T614 217 Q580 238 571 252 T545 282",
            "M942 36 Q876 76 818 84 T735 129 Q725 153 703 166 T663 186 Q652 193 648 204 T628 232 Q596 246 586 266 T560 295",
            "M957 46 Q898 88 839 95 T754 138 Q739 161 718 177 T676 202 Q666 214 660 218 T640 245 Q617 261 602 274 T579 306",
        ]
        ports = ((607, 198, "Lisboa", 634, 224), (708, 103, "Coimbra", 726, 116))
        routes = (
            ((207, 77), (708, 103), "M207 77 Q478 37 708 103", (74, 47)),
            ((258, 158), (607, 198), "M258 158 Q454 142 607 198", (82, 127)),
            ((607, 198), (293, 253), "M607 198 Q428 281 293 253", (84, 242)),
        )
        chart_label = (795, 243)
        strata = (795, 267)
        north = (736, 230)

    out = [S.path(d, fill="none", stroke=S.GRID, stroke_width=.7) for d in echoes]
    out.append(S.path(coast, fill="none", stroke=S.INK, stroke_width=1.7))
    for x, y, name, tx, ty in ports:
        out.append(S.circle(x, y, 8, stroke=S.INK, stroke_width=1.2, fill=S.PAPER))
        out.append(S.text(tx, ty, name, size=16, family=S.SANS, weight=600))
    out.extend(_route(index, route[:3], route[3]) for index, route in enumerate(routes))
    x, y = north
    out.extend([
        S.path(f"M{x-14} {y} H{x+14} M{x} {y-22} V{y+22}", fill="none", stroke=S.GRID),
        S.path(f"M{x-4} {y-12} L{x} {y-23} L{x+4} {y-12} L{x} {y-15} Z", fill=S.INK),
        S.text(x, y-29, "N", size=13, anchor="middle"),
        S.text(*chart_label, "Sistema · 1769", size=17, family=S.SANS, weight=600),
        S.text(*strata, "Portugal · fontes do direito", size=14, family=S.SERIF, fill=S.INK2),
    ])
    return S.svg(width, height, "Lisboa e Coimbra na carta das fontes portuguesas", out).replace('role="img"', 'role="group"', 1), []
