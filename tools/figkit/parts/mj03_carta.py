"""Carta de marear da Aula 03: o caso como crença social no mundo hispânico.

Object: a portolan close-up of the Mediterranean-Atlantic crossing from Rome and Bologna
through Salamanca and Castile to New Spain, Lima and Cuzco, with a compass rose pointing
west to CASO.
Under the reader's hand: hover/focus/click one of the four routes (tradicao, teologia,
barroco, indias) to thicken its rhumb line and highlight the matching lesson passage.
Variants: carta (winner, default), ventos (radial wind-rose), circulos (concentric circles).
"""
import math
from . import svg as S
from .mj02_portulano import line, path, label, port

COAST_IBERIA_DESK = (
    "M624,14 L600,32 586,58 576,88 578,118 564,142 552,168 542,196 558,214 "
    "582,232 616,238 648,224 668,198 696,192 722,208"
)
COAST_ITALIA_DESK = (
    "M756,214 L786,196 814,210 838,244 854,274 872,262 862,226 842,196 848,176"
)
COAST_LEVANT_DESK = "M878,162 L924,168 958,154"

COAST_N_IND_DESK = (
    "M28,68 L62,84 80,104 110,112 124,132 104,144 82,148 76,172 96,190"
)
COAST_S_IND_DESK = (
    "M128,192 L158,212 184,230 172,264 148,284 134,316 M112,316 L104,284 "
    "92,254 88,224 64,204"
)

COAST_EUR_PORT = (
    "M218,16 L196,34 184,56 178,84 166,106 158,128 176,144 206,154 236,144 "
    "258,126 286,124 310,136 334,126"
)
COAST_IND_PORT = (
    "M22,292 L54,306 72,324 98,334 84,354 64,364 78,384 108,396 138,412 "
    "156,438 142,468 122,488 106,502 M78,502 L72,472 62,442 54,412 32,390 22,368"
)


def _rhumb_web(hubs, reach=420, n=12):
    out = []
    for hx, hy in hubs:
        for i in range(n):
            a = math.radians(i * 360 / n + 12)
            out.append(line(hx, hy, hx + reach * math.cos(a), hy + reach * math.sin(a), S.GRID, 0.55))
    return out


def _thread_group(key, title, items):
    return [
        f'<g data-thread="{key}" data-fio="{key}" data-lk="{key}" tabindex="0" '
        f'role="button" aria-pressed="false" aria-label="{S.esc(title)}">',
        *items,
        "</g>",
    ]


def _compass_west(x, y, r=19, label_size=11.5):
    return [
        line(x - r, y, x + r, y, S.MUTED, 0.9),
        line(x, y - r * 0.72, x, y + r * 0.72, S.MUTED, 0.9),
        line(x - r * 0.58, y - r * 0.58, x + r * 0.58, y + r * 0.58, S.GRID, 0.7),
        line(x - r * 0.58, y + r * 0.58, x + r * 0.58, y - r * 0.58, S.GRID, 0.7),
        S.circle(x, y, r * 0.34, fill=S.PAPER, stroke=S.INK2, stroke_width=0.9),
        S.path(f"M{x - r - 6},{y} L{x - 3},{y - 4.2} L{x - 3},{y + 4.2} Z", fill=S.INK),
        label(x - r - 10, y + 4, "Caso", kind="gloss", anchor="end", size=label_size),
        label(x + r + 8, y + 4, "Sistema", kind="gloss", size=label_size),
    ]


def _hero_desktop():
    w, h = 1000, 355
    roma = (836, 204)
    bolonha = (812, 160)
    salamanca = (618, 128)
    castela = (646, 174)
    sevilha = (608, 224)
    nova_esp = (96, 134)
    lima = (144, 248)
    cuzco = (176, 268)

    out = _rhumb_web([(390, 175), (720, 90)], 440, 12)
    out += [
        path(COAST_IBERIA_DESK, S.INK2, 1.15),
        path(COAST_ITALIA_DESK, S.INK2, 1.15),
        path(COAST_LEVANT_DESK, S.INK2, 1.15),
        path(COAST_N_IND_DESK, S.INK2, 1.15),
        path(COAST_S_IND_DESK, S.INK2, 1.15),
        port(*roma, S.INK, 4.2),
        port(*bolonha, S.INK, 4.2),
        port(*salamanca, S.INK, 4.5),
        port(*castela, S.INK, 4.5),
        port(*sevilha, S.INK, 4.0),
        port(*nova_esp, S.INK, 4.2),
        port(*lima, S.INK, 4.5),
        port(*cuzco, S.INK, 4.0),
        # Hairline leaders into clear paper
        line(roma[0], roma[1], 880, 204, S.MUTED, 0.8),
        line(bolonha[0], bolonha[1], 812, 120, S.MUTED, 0.8),
        line(salamanca[0], salamanca[1], 534, 62, S.MUTED, 0.8),
        line(castela[0], castela[1], 666, 286, S.MUTED, 0.8),
        line(nova_esp[0], nova_esp[1], 96, 56, S.MUTED, 0.8),
        line(cuzco[0], cuzco[1], 194, 294, S.MUTED, 0.8),
        label(886, 209, "Roma · Celso", size=12),
        label(812, 114, "Bolonha", anchor="middle", size=12),
        label(530, 62, "Salamanca · 1583", anchor="end", size=12),
        label(672, 294, "Castela · Bermúdez", size=12),
        label(96, 50, "Nova Espanha", size=12),
        label(198, 298, "Lima · Cuzco · Solórzano", size=12),
        label(198, 314, "1582", kind="date", size=11.5),
        *_compass_west(468, 328, 19, label_size=11.5),
    ]

    # 1. Tradição romano-medieval (blue)
    d_trad = f"M{roma[0]},{roma[1]} Q796,174 {bolonha[0]},{bolonha[1]} Q734,126 {castela[0]},{castela[1]}"
    r_trad = [
        path(d_trad, S.DIF, 2.2, class_="mj03-rhumb"),
        path(d_trad, "transparent", 24),
        port(*roma, S.DIF, 4.5),
        port(*castela, S.DIF, 4.5),
        label(824, 92, "Tradição romano-medieval", kind="gloss", anchor="middle", size=12, tone=S.DIF),
    ]
    out += _thread_group("tradicao", "Tradição romano-medieval: Roma, Bolonha e Castela", r_trad)

    # 2. Teologia e casos morais (blue)
    d_teol = f"M{salamanca[0]},{salamanca[1]} Q416,74 {nova_esp[0]},{nova_esp[1]}"
    r_teol = [
        path(d_teol, S.DIF, 2.1, class_="mj03-rhumb"),
        path(d_teol, "transparent", 24),
        port(*salamanca, S.DIF, 4.5),
        port(*nova_esp, S.DIF, 4.5),
        label(292, 68, "Providência e casos morais", kind="gloss", anchor="middle", size=12, tone=S.DIF),
    ]
    out += _thread_group("teologia", "Teologia moral e providência: Salamanca às Índias", r_teol)

    # 3. Cultura barroca (orange)
    d_bar = f"M{castela[0]},{castela[1]} Q634,204 {sevilha[0]},{sevilha[1]} Q428,228 {lima[0]},{lima[1]}"
    r_bar = [
        path(d_bar, S.CONC, 2.1, class_="mj03-rhumb"),
        path(d_bar, "transparent", 24),
        port(*sevilha, S.CONC, 4.2),
        label(358, 160, "Barroco · ocasião e variedade", kind="gloss", anchor="middle", size=12, tone=S.CONC),
    ]
    out += _thread_group("barroco", "Noções barrocas: movimento, ocasião e hierarquia", r_bar)

    # 4. Experiência indiana (orange dashed)
    d_ind = f"M{sevilha[0]},{sevilha[1]} Q420,276 {cuzco[0]},{cuzco[1]}"
    r_ind = [
        path(d_ind, S.CONC, 2.1, stroke_dasharray="6 4", class_="mj03-rhumb"),
        path(d_ind, "transparent", 24),
        port(*cuzco, S.CONC, 4.5),
        label(494, 292, "Experiência e particularismo", kind="gloss", anchor="middle", size=12, tone=S.CONC),
    ]
    out += _thread_group("indias", "Caso, lugar e tempo nas Índias", r_ind)

    return S.svg(w, h, "Carta portulana da crença casuísta entre Europa e Índias", out).replace('role="img"', 'role="group"')


def _hero_ventos():
    """Variant v2: radial wind-rose chart centred on Seville/Salamanca."""
    w, h = 1000, 355
    hub = (520, 178)
    out = _rhumb_web([hub], 430, 16) + [
        S.circle(*hub, 72, fill="none", stroke=S.GRID, stroke_width=1.0),
        S.circle(*hub, 150, fill="none", stroke=S.GRID, stroke_width=0.8, stroke_dasharray="4 4"),
        port(*hub, S.INK, 5),
        label(520, 206, "Castela · Salamanca", anchor="middle", size=12),
        *_compass_west(520, 318, 18, label_size=11.5),
    ]
    spokes = [
        ("tradicao", "Tradição romano-medieval", (760, 96), "Roma · Bolonha · Celso", S.DIF, "start"),
        ("teologia", "Providência e moral", (245, 82), "Nova Espanha · 1583", S.DIF, "end"),
        ("barroco", "Barroco · ocasião", (245, 256), "Lima · Bermúdez · Bobadilla", S.CONC, "end"),
        ("indias", "Particularismo indiano", (760, 256), "Cuzco 1582 · Solórzano", S.CONC, "start"),
    ]
    for key, title, (px, py), lbl, tone, anc in spokes:
        dx = 12 if anc == "start" else -12
        grp = [
            line(hub[0], hub[1], px, py, tone, 2.2, class_="mj03-rhumb"),
            line(hub[0], hub[1], px, py, "transparent", 24),
            port(px, py, tone, 4.8),
            label(px + dx, py - 4, title, kind="gloss", anchor=anc, size=12, tone=tone),
            label(px + dx, py + 14, lbl, anchor=anc, size=11.5, tone=S.INK),
        ]
        out += _thread_group(key, title, grp)
    return S.svg(w, h, "Rosa dos ventos da crença casuísta", out).replace('role="img"', 'role="group"')


def _hero_circulos():
    """Variant v3: Tau's widening circles centred on the case."""
    w, h = 1000, 355
    cx, cy = 440, 178
    out = [
        S.circle(cx, cy, 52, fill="none", stroke=S.DIF, stroke_width=1.4),
        S.circle(cx, cy, 98, fill="none", stroke=S.DIF, stroke_width=1.2),
        S.circle(cx, cy, 144, fill="none", stroke=S.CONC, stroke_width=1.2, stroke_dasharray="5 4"),
        port(cx, cy, S.INK, 5.5),
        label(cx, cy - 12, "CASO", anchor="middle", size=12.5, tone=S.DIF),
        *_compass_west(835, 304, 18, label_size=11.5),
    ]
    rings = [
        ("tradicao", "Tradição romano-medieval", (492, 178), (620, 76), "Roma · Bolonha · Celso", S.DIF),
        ("teologia", "Providência e moral", (538, 178), (620, 144), "Frei Luis 1583 · probabilismo", S.DIF),
        ("barroco", "Barroco · ocasião", (584, 178), (620, 212), "Movimento · variedade · harpa", S.CONC),
        ("indias", "Particularismo indiano", (296, 178), (262, 272), "Cuzco 1582 · Solórzano · Bermúdez", S.CONC),
    ]
    for key, title, (sx, sy), (lx, ly), sub, tone in rings:
        anc = "start" if lx > cx else "end"
        grp = [
            line(sx, sy, lx, ly, tone, 2.0, class_="mj03-rhumb"),
            line(sx, sy, lx, ly, "transparent", 24),
            port(sx, sy, tone, 4.2),
            label(lx + (8 if anc == "start" else -8), ly - 4, title, kind="gloss", anchor=anc, size=12, tone=tone),
            label(lx + (8 if anc == "start" else -8), ly + 14, sub, anchor=anc, size=11.5, tone=S.INK2),
        ]
        out += _thread_group(key, title, grp)
    return S.svg(w, h, "Círculos concêntricos da crença casuísta", out).replace('role="img"', 'role="group"')


def _hero_portrait():
    w, h = 350, 520
    roma = (304, 128)
    bolonha = (284, 92)
    salamanca = (194, 72)
    castela = (212, 108)
    sevilha = (182, 138)
    nova_esp = (104, 326)
    lima = (114, 434)
    cuzco = (128, 454)

    out = _rhumb_web([(175, 250)], 260, 10)
    out += [
        path(COAST_EUR_PORT, S.INK2, 1.15),
        path(COAST_IND_PORT, S.INK2, 1.15),
        port(*roma, S.INK, 4),
        port(*bolonha, S.INK, 4),
        port(*salamanca, S.INK, 4.2),
        port(*castela, S.INK, 4.2),
        port(*sevilha, S.INK, 3.8),
        port(*nova_esp, S.INK, 4.2),
        port(*lima, S.INK, 4.2),
        port(*cuzco, S.INK, 4),
        line(roma[0], roma[1], 296, 174, S.MUTED, 0.8),
        line(bolonha[0], bolonha[1], 150, 44, S.MUTED, 0.8),
        line(salamanca[0], salamanca[1], 148, 62, S.MUTED, 0.8),
        line(castela[0], castela[1], 280, 176, S.MUTED, 0.8),
        line(nova_esp[0], nova_esp[1], 68, 274, S.MUTED, 0.8),
        line(cuzco[0], cuzco[1], 240, 444, S.MUTED, 0.8),
        label(268, 192, "Roma", anchor="end", size=13),
        label(144, 44, "Bolonha", anchor="end", size=13),
        label(144, 62, "Salamanca", anchor="end", size=13),
        label(284, 192, "Castela", size=13),
        label(96, 270, "Nova Espanha", anchor="end", size=13),
        label(244, 448, "Lima · Cuzco", size=13),
        *_compass_west(246, 488, 16, label_size=13),
    ]

    d_trad = f"M{roma[0]},{roma[1]} L{bolonha[0]},{bolonha[1]} L{castela[0]},{castela[1]}"
    r_trad = [
        path(d_trad, S.DIF, 2.1, class_="mj03-rhumb"),
        path(d_trad, "transparent", 24),
        label(144, 24, "Tradição romana", kind="gloss", anchor="end", size=13.5, tone=S.DIF),
    ]
    out += _thread_group("tradicao", "Tradição romano-medieval", r_trad)

    d_teol = f"M{salamanca[0]},{salamanca[1]} Q106,184 {nova_esp[0]},{nova_esp[1]}"
    r_teol = [
        path(d_teol, S.DIF, 2.1, class_="mj03-rhumb"),
        path(d_teol, "transparent", 24),
        label(342, 224, "Providência e moral", kind="gloss", anchor="end", size=13.5, tone=S.DIF),
    ]
    out += _thread_group("teologia", "Teologia moral e providência", r_teol)

    d_bar = f"M{sevilha[0]},{sevilha[1]} Q176,284 {lima[0]},{lima[1]}"
    r_bar = [
        path(d_bar, S.CONC, 2.1, class_="mj03-rhumb"),
        path(d_bar, "transparent", 24),
        label(342, 266, "Barroco · ocasião", kind="gloss", anchor="end", size=13.5, tone=S.CONC),
    ]
    out += _thread_group("barroco", "Noções barrocas", r_bar)

    d_ind = f"M{sevilha[0]},{sevilha[1]} Q202,320 {cuzco[0]},{cuzco[1]}"
    r_ind = [
        path(d_ind, S.CONC, 2.0, stroke_dasharray="5 4", class_="mj03-rhumb"),
        path(d_ind, "transparent", 24),
        label(342, 326, "Particularismo", kind="gloss", anchor="end", size=13.5, tone=S.CONC),
    ]
    out += _thread_group("indias", "Particularismo indiano", r_ind)

    return S.svg(w, h, "Carta portulana da crença casuísta (telefone)", out).replace('role="img"', 'role="group"')


def build(params):
    if params.get("portrait", False):
        return _hero_portrait(), []
    variant = params.get("variant", "carta")
    fn = {"carta": _hero_desktop, "ventos": _hero_ventos, "circulos": _hero_circulos}[variant]
    return fn(), []
