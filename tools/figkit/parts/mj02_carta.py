"""Heroes for Metodologia Aula 02: three variants of the lesson's planta (carta de marear, close-up of Portugal).

Object: a portolan chart of the Portuguese coast. Three rhumb lines bring the ius commune in (canon law 1211,
university 1290/1309 in blue; the Castilian route 1348/1361 in orange, because it arrives mediated and is broken by
the direct texts of 1361). A lead line (sonda) hangs off Lisboa and shows the five degrees of the Ordenações.
Under the reader's hand: hover/focus a rhumb or the sonda and it thickens, the rest fades (page script).
Three variants were drawn (planar chart, profile with depth section, radial star; renders in the run's hero-variants/); the planar chart won: it is a place.
"""
import math
from . import svg as S
from .mj02_portulano import line, path, label, port, thread_group

STOPS = [
    ("1º Direito pátrio", S.DIF),
    ("2º Romano · canônico", S.INK),
    ("3º Acúrsio · Bártolo", S.INK),
    ("4º Opinio communis", S.CONC),
    ("5º Rei", S.INK2),
]
ROUTES = {
    "canonico": ("Canal canônico (1211)", "Direito canônico · 1211", S.DIF),
    "universidade": ("Estudo universitário (1290 · 1309)", "Universidade · 1290 · 1309", S.DIF),
    "castela": ("Via hispanizada · Siete Partidas (1348–1361)", "Castela · Partidas · 1348 · 1361", S.CONC),
}


def rose(x, y, r=30):
    """Compass rose: N-S and E-W hairlines, a heavy arrow toward CASO (west), SISTEMA at the east pole."""
    out = []
    for a in range(0, 180, 22):
        dx, dy = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        out.append(line(x - dx, y - dy, x + dx, y + dy, S.GRID if a % 45 else S.MUTED, 0.8))
    out += [
        S.circle(x, y, r * 0.55, fill="none", stroke=S.MUTED, stroke_width=0.8),
        S.path(f"M{x-r-4},{y} L{x-6},{y-5} L{x-6},{y+5} Z", fill=S.INK),
        label(x - r - 10, y + 5, "Caso", kind="gloss", anchor="end", size=12),
        label(x + r + 10, y + 5, "Sistema", kind="gloss", size=12),
    ]
    return out


def web(hubs, reach=700, n=14, skip=()):
    out = []
    for hx, hy in hubs:
        for i in range(n):
            a = math.radians(i * 360 / n + 8)
            out.append(line(hx, hy, hx + reach * math.cos(a), hy + reach * math.sin(a), S.GRID, 0.6))
    return out


def route(key, d, end, lx, ly, anchor, near):
    title, lbl, tone = ROUTES[key]
    return thread_group(key, title, [
        path(d, tone, 2.2, class_="mj02-rhumb"),
        path(d, "transparent", 20),
        port(*end, tone, 5),
        label(lx, ly, lbl, anchor=anchor, size=11.5, tone=tone),
    ], near)


def sonda_group(x, ys, anchor_to, side, title_xy, hit):
    items = [
        line(*anchor_to, x, ys[-1] + 26, S.MUTED, 1, stroke_dasharray="3 3"),
        line(x, ys[0], x, ys[-1] + 26, S.DIF, 2.2, class_="mj02-rhumb"),
        line(x, ys[0], x, ys[-1] + 26, "transparent", 24),
        label(title_xy[0], title_xy[1], "Sonda das Ordenações · 1446–1603", kind="gloss", anchor=title_xy[2], size=12),
    ]
    for y, (t, tone) in zip(ys, STOPS):
        items.append(port(x, y, tone, 4.5))
        items.append(label(x + side * 14, y + 5, t, anchor="start" if side > 0 else "end", size=11.5, tone=tone,
                           kind="gloss" if "Opinio" in t else "place"))
    return thread_group("sonda", "Ordem subsidiária das Ordenações", items, hit)


# ---------------------------------------------------------------- v1: planar chart
def _carta():
    w, h = 1000, 350
    cc = (470, 160)   # Coimbra
    lx = (440, 258)   # Lisboa
    coast = ("M520,8 L492,30 L476,56 L468,92 L472,122 L458,146 L446,172 L436,200 L428,226 L414,248 "
             "L440,262 L452,280 L466,306 L502,326 L560,342")
    out = web([(110, 205), (300, 60)], 520, 16)
    out += [
        path(coast, S.INK2, 1.3),
        path("M560,10 Q574,120 556,214 T580,340", S.MUTED, 0.9, stroke_dasharray="4 4"),
        port(*cc, S.INK, 5), port(*lx, S.INK, 5.5),
        label(cc[0] + 14, cc[1] + 24, "Coimbra", size=12.5),
        label(lx[0] - 14, lx[1] + 22, "Lisboa", anchor="end", size=13),
        *rose(100, 262, 36),
    ]
    out += route("canonico", f"M960,40 Q700,18 {cc[0]},{cc[1]}", (960, 40), 960, 24, "end", (620, 4, 350, 60))
    out += route("universidade", f"M930,138 Q700,112 {cc[0]},{cc[1]}", (930, 138), 930, 124, "end", (560, 100, 380, 50))
    out += route("castela", f"M940,262 Q700,286 {lx[0]},{lx[1]}", (940, 262), 940, 290, "end", (520, 240, 440, 66))
    out += sonda_group(250, [58, 100, 142, 184, 226], lx, 1, (250, 26, "start"), (230, 8, 220, 240))
    return S.svg(w, h, "Carta de Portugal: três canais de recepção e a sonda das Ordenações", out).replace('role="img"', 'role="group"')


def _portrait():
    w, h = 360, 560
    lx, cc = (112, 230), (136, 150)
    out = web([(60, 300)], 420, 12)
    out += [
        path("M200,8 L176,40 L160,78 L150,110 L152,134 L140,158 L124,196 L108,226 L128,244 L142,270 L170,296 L230,312", S.INK2, 1.3),
        port(*cc, S.INK, 4.8), port(*lx, S.INK, 5.2),
        label(cc[0] - 12, cc[1] - 10, "Coimbra", anchor="end", size=14),
        label(lx[0] - 12, lx[1] + 20, "Lisboa", anchor="end", size=14.5),
    ]

    def r(key, d, end, lx_, ly, near):
        title, lbl, tone = ROUTES[key]
        short = {"canonico": "Canônico · 1211", "universidade": "Universidade · 1309", "castela": "Castela · 1361"}[key]
        return thread_group(key, title, [path(d, tone, 2.2, class_="mj02-rhumb"), path(d, "transparent", 20),
                                         port(*end, tone, 4.5), label(lx_, ly, short, anchor="end", size=13.5, tone=tone)], near)
    out += r("canonico", f"M340,34 Q250,40 {cc[0]},{cc[1]}", (340, 34), 340, 20, (160, 10, 190, 50))
    out += r("universidade", f"M340,104 Q250,100 {cc[0]},{cc[1]}", (340, 104), 340, 78, (160, 80, 190, 40))
    out += r("castela", f"M340,200 Q250,220 {lx[0]},{lx[1]}", (340, 200), 340, 240, (160, 190, 190, 50))
    # sonda below
    sx = 40
    ys = [350, 392, 434, 476, 518]
    items = [line(*lx, sx, ys[0], S.MUTED, 1, stroke_dasharray="3 3"),
             line(sx, ys[0], sx, ys[-1], S.DIF, 2.2, class_="mj02-rhumb"),
             line(sx, ys[0], sx, ys[-1], "transparent", 24),
             label(sx, 330, "Sonda das Ordenações", kind="gloss", size=14.5)]
    for y, (t, tone) in zip(ys, STOPS):
        items += [port(sx, y, tone, 4.5), label(sx + 14, y + 5, t, size=14, tone=tone, kind="gloss" if "Opinio" in t else "place")]
    out += thread_group("sonda", "Ordem subsidiária das Ordenações", items, (20, 320, 250, 220))
    out += rose(270, 470, 24)[:-2]
    return S.svg(w, h, "Carta de Portugal para telefone", out).replace('role="img"', 'role="group"')


def build(params):
    if params.get("portrait"):
        return _portrait(), []
    v = params.get("variant", "carta")
    return _carta(), []
