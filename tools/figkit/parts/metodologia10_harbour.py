"""Two harbour plans set the same problem of order on paper.

The coast and local streets are hairlines. A heavier rhumb appears under each
route's focus or hover, linking one field of inquiry to the planned town.
"""
from . import svg as S
from .metodologia10 import ROADS, label, pen, street_net


def planned_town(cx, cy, step):
    lines = []
    for i in (-3, -2, -1, 1, 2, 3):
        x, y = cx + i * step, cy + i * step
        lines.append(pen(f"M{x} {cy-3*step} V{cy+3*step} M{cx-3*step} {y} H{cx+3*step}", S.INK2))
    return lines


def rose(x, y):
    return [
        pen(f"M{x-20} {y} H{x+20} M{x} {y-20} V{y+20}", S.MUTED, .8),
        pen(f"M{x-14} {y} L{x} {y-5} L{x+15} {y} L{x} {y+5} Z", S.INK, 1),
    ]


def build(p):
    portrait = p.get("portrait", False)
    variant = p.get("variant", 1)
    if portrait:
        w, h, cx, cy, step = 330, 355, 164, 250, 18
        old = (105, 37, .68)
        coast = "M91 30 C54 57 78 95 59 124 Q44 147 78 157 T183 159 Q235 154 246 130"
        name_old, name_new, compass = (17, 23), (cx, 181), (278, 99)
        left, right, rows = 16, 314, (201, 245, 289, 333)
    else:
        w, h, cx, cy, step = 890, 250, 592, 129, 23
        old = (88, 65, 1.03)
        coast = "M54 47 C24 82 60 113 38 156 S55 224 136 227 Q211 227 256 203"
        name_old, name_new, compass = (85, 33), (cx, 33), (797, 209)
        left, right, rows = 309, 867, (64, 105, 146, 187)
        if variant == 2:
            old = (49, 63, 1.13)
            coast = "M265 45 C219 78 270 122 242 166 S218 205 251 222 M692 49 Q719 101 690 147 T700 218"
        if variant == 3:
            old = (124, 92, .79)
            coast = "M61 47 C39 98 90 124 67 168 Q53 206 109 223 Q165 239 229 207"
            compass = (76, 211)

    out = [pen(coast, S.MUTED), street_net(*old), *planned_town(cx, cy, step)]
    heading_size = 15 if portrait else 11
    out += [label(*name_old, "Traçado medieval", size=heading_size, weight=600),
            label(*name_new, "Índias · 1573", size=heading_size, weight=600, anchor="middle"),
            *rose(*compass)]
    for n, (key, name, target) in enumerate(ROADS):
        west = n < 4
        side = -1 if west else 1
        x, y = (left, rows[n]) if west else (right, rows[n-4])
        size = 12 if portrait else 10.5
        start = x - side * (max(47, len(name) * (6.1 if portrait else 6)) + 4)
        edge = cx + side * step * 3
        road_y = cy + ((n if west else n-4) - 2) * step
        if not west:
            road_y += step
        lead = (start + edge) / 2
        plaza_y = max(cy - step, min(cy + step, road_y))
        route = f"M{start} {y+6} H{lead} L{edge} {road_y} H{cx+side*step} V{plaza_y}"
        out += [
            f'<g data-fio="{key}">',
            pen(route, S.INK2, 1, class_="mj10-road"),
            S.circle(start, y+6, 2.6, fill=S.PAPER, stroke=S.INK2),
            f'<a href="#{target}" tabindex="0" data-lk="{key}" aria-label="{S.esc(name)}">',
            S.line(x, y-5, start, y-5, stroke=S.INK, stroke_opacity=0,
                   stroke_width=46 if portrait else 38, pointer_events="stroke"),
            label(x, y, name, size=size, anchor="start" if west else "end"),
            "</a></g>",
        ]
    return S.svg(w, h, "Traçado medieval e grade das Índias com sete vias que chegam à praça central", out), []
