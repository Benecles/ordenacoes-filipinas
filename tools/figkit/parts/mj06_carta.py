"""Carta portulana da Aula 06: trajetória de Solórzano e sonda do justo título (Flores & Risso 2022).

Object: a portolan close-up linking Salamanca (1599–1608), Madrid (1626–1647), Rome (1647) and Holland
(Grotius 1609) across the Atlantic to Lima (1610–1626), paired with a vertical sounding line for the
four layers of Book I's just-title argument and the compass rose pointing west to CASO vs. SISTEMA.
Under the reader's hand: hover/focus/click one of the four routes (carreira, metodo, titulo, critica)
to highlight its rhumb line or sounding line and trace the corresponding chapter.
"""
import math
from . import svg as S
from .mj02_portulano import line, path, label, port

COAST_EUR_DESK = (
    "M774,26 L750,42 730,60 714,82 712,102 726,118 752,126 784,122 812,104 "
    "M828,104 L854,92 878,104 888,122 "
    "M774,26 L792,18 812,20 826,30"
)
COAST_AMER_DESK = (
    "M244,46 L268,66 290,90 314,106 338,106 "
    "M290,90 L282,132 294,172 282,214 296,254 320,290 348,324 "
    "M294,172 L338,178 386,204 420,242 412,288 392,322"
)

COAST_EUR_PORT = "M214,24 L188,42 174,64 168,90 180,108 210,112 238,98 270,100 294,114"
COAST_AMER_PORT = (
    "M72,188 L100,208 122,232 132,262 126,296 146,326 "
    "M122,232 L162,246 210,270 250,304 254,342 244,386"
)


def _rhumb_web(hubs, reach=390, n=12):
    out = []
    for hx, hy in hubs:
        for i in range(n):
            a = math.radians(i * 360 / n + 14)
            out.append(line(hx, hy, hx + reach * math.cos(a), hy + reach * math.sin(a), S.GRID, 0.55))
    return out


def _thread_group(key, title, items):
    return [
        f'<g data-thread="{key}" data-fio="{key}" data-lk="{key}" tabindex="0" '
        f'role="button" aria-pressed="false" aria-label="{S.esc(title)}">',
        *items,
        "</g>",
    ]


def _compass_west(x, y, r=18, label_size=12.5):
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


def _hero_desktop(variant="atlantica"):
    w, h = 920, 335
    holanda = (798, 28)
    roma = (862, 108)
    salamanca = (726, 78)
    madrid = (756, 92)
    lima = (292, 224)

    out = _rhumb_web([(530, 174), (668, 232)], 390, 12) + [
        path(COAST_EUR_DESK, S.INK2, 1.15),
        path(COAST_AMER_DESK, S.INK2, 1.15),
        port(*holanda, S.CONC, 4.0),
        port(*roma, S.CONC, 4.0),
        port(*salamanca, S.INK, 4.6),
        port(*madrid, S.INK, 4.4),
        port(*lima, S.INK, 5.0),
        line(holanda[0], holanda[1], 774, 18, S.MUTED, 0.8),
        line(roma[0], roma[1], 872, 184, S.MUTED, 0.8),
        line(salamanca[0], salamanca[1], 696, 56, S.MUTED, 0.8),
        line(madrid[0], madrid[1], 774, 146, S.MUTED, 0.8),
        line(lima[0], lima[1], 266, 246, S.MUTED, 0.8),
        label(768, 18, "Holanda · Grotius 1609", anchor="end", size=11.0, tone=S.CONC),
        label(906, 198, "Roma · Índice 1647", anchor="end", size=11.0, tone=S.CONC),
        label(690, 56, "Salamanca · 1599–1608", anchor="end", size=11.0),
        label(838, 160, "Madri · 1626–1647", anchor="end", size=11.0),
        label(262, 250, "Lima · 1610–1626", anchor="end", size=11.0),
        *_compass_west(598, 304, 18, label_size=11.0),
    ]

    sx = 200
    if variant == "sonda":
        c_car = f"M{salamanca[0]},{salamanca[1]} L{lima[0]},{lima[1]} L{madrid[0]},{madrid[1]}"
        c_met = f"M{lima[0]},{lima[1]} L{madrid[0]},{madrid[1]}"
        c_crt = f"M{holanda[0]},{holanda[1]} L{lima[0]},{lima[1]} M{roma[0]},{roma[1]} L{madrid[0]},{madrid[1]}"
    elif variant == "meridiano":
        c_car = f"M{salamanca[0]},{salamanca[1]} C540,18 400,94 {lima[0]},{lima[1]} C440,206 600,174 {madrid[0]},{madrid[1]}"
        c_met = f"M{lima[0]},{lima[1]} C460,282 620,256 {madrid[0]},{madrid[1]}"
        c_crt = f"M{holanda[0]},{holanda[1]} C580,104 430,148 {lima[0]},{lima[1]} M{roma[0]},{roma[1]} L{madrid[0]},{madrid[1]}"
    else:  # atlantica (default winner)
        c_car = f"M{salamanca[0]},{salamanca[1]} Q448,4 {lima[0]},{lima[1]} Q538,192 {madrid[0]},{madrid[1]}"
        c_met = f"M{lima[0]},{lima[1]} Q548,274 {madrid[0]},{madrid[1]}"
        c_crt = f"M{holanda[0]},{holanda[1]} Q578,176 {lima[0]},{lima[1]} M{roma[0]},{roma[1]} Q808,106 {madrid[0]},{madrid[1]}"

    # 1. Carreira de ambos os mundos (blue upper arc: Salamanca -> Lima -> Madri)
    out += _thread_group("carreira", "Carreira de Solórzano: Salamanca, Lima e Conselho das Índias", [
        path(c_car, S.DIF, 2.2, class_="mj06-rhumb"),
        path(c_car, "transparent", 22),
        port(*salamanca, S.DIF, 4.6),
        port(*lima, S.DIF, 5.0),
        label(436, 30, "Oidor em Lima · 1610–1626", kind="gloss", anchor="middle", size=11.0, tone=S.DIF),
    ])

    # 2. Método e Política Indiana (blue lower dashed arc: Lima -> Madri 1647)
    out += _thread_group("metodo", "Método heurístico e Política Indiana (1647)", [
        path(c_met, S.DIF, 2.1, stroke_dasharray="6 4", class_="mj06-rhumb"),
        path(c_met, "transparent", 22),
        port(*madrid, S.DIF, 4.6),
        label(548, 258, "Política Indiana (1647) · 4 fontes", kind="gloss", anchor="middle", size=11.0, tone=S.DIF),
    ])

    # 3. Sonda vertical do justo título off Lima (left sea)
    stops = [
        (60, "1º Tempo e posse civil", S.DIF),
        (100, "2º Providência (dúbia)", S.CONC),
        (140, "3º Ocupação e guerra justa", S.DIF),
        (180, "4º Intenção pública", S.DIF),
    ]
    r_tit = [
        line(lima[0], lima[1], sx, 180, S.MUTED, 1.0, stroke_dasharray="3 3"),
        line(sx, 60, sx, 180, S.DIF, 2.2, class_="mj06-rhumb"),
        line(sx, 60, sx, 180, "transparent", 24),
        label(sx - 10, 36, "Sonda do justo título", kind="gloss", anchor="end", size=11.5, tone=S.INK),
    ]
    for sy, txt, tone in stops:
        r_tit.append(port(sx, sy, tone, 4.0))
        r_tit.append(label(sx - 10, sy + 4, txt, kind="gloss" if "Providência" in txt else "place", anchor="end", size=11.0, tone=tone))
    out += _thread_group("titulo", "Sonda do justo título no Livro I", r_tit)

    # 4. Críticas externas e censura (orange arcs: Grotius 1609, Roma 1647)
    crt_lbl = (566, 98) if variant == "sonda" else (514, 108)
    out += _thread_group("critica", "Críticas de Grotius (1609) e censura romana retida pelo Pase Regio (1647)", [
        path(c_crt, S.CONC, 2.0, class_="mj06-rhumb"),
        path(c_crt, "transparent", 22),
        port(*holanda, S.CONC, 4.2),
        port(*roma, S.CONC, 4.2),
        label(crt_lbl[0], crt_lbl[1], "Ataque ao domínio · Grotius", kind="gloss", anchor="middle", size=11.0, tone=S.CONC),
    ])

    return S.svg(w, h, "Carta portulana de Juan de Solórzano Pereira e da Política Indiana", out).replace('role="img"', 'role="group"')


def _hero_portrait():
    w, h = 350, 500
    holanda = (252, 24)
    salamanca = (186, 70)
    madrid = (218, 86)
    roma = (284, 114)
    lima = (128, 286)

    out = _rhumb_web([(175, 215)], 240, 10) + [
        path(COAST_EUR_PORT, S.INK2, 1.15),
        path(COAST_AMER_PORT, S.INK2, 1.15),
        port(*holanda, S.CONC, 3.8),
        port(*salamanca, S.INK, 4.2),
        port(*madrid, S.INK, 4.2),
        port(*roma, S.CONC, 3.8),
        port(*lima, S.INK, 4.6),
        label(236, 22, "Grotius 1609", anchor="end", size=12.5, tone=S.CONC),
        label(172, 56, "Salamanca", anchor="end", size=12.5),
        label(224, 68, "Madri 1647", anchor="middle", size=12.5),
        label(340, 134, "Roma 1647", anchor="end", size=12.5, tone=S.CONC),
        label(144, 294, "Lima 1610", size=12.5),
        *_compass_west(175, 472, 17, label_size=12.5),
    ]

    out += _thread_group("carreira", "Carreira: Salamanca, Lima e Madri", [
        path(f"M{salamanca[0]},{salamanca[1]} Q116,154 {lima[0]},{lima[1]}", S.DIF, 2.2, class_="mj06-rhumb"),
        path(f"M{salamanca[0]},{salamanca[1]} Q116,154 {lima[0]},{lima[1]}", "transparent", 22),
        label(108, 146, "Oidor em Lima", kind="gloss", anchor="end", size=12.5, tone=S.DIF),
    ])

    out += _thread_group("metodo", "Política Indiana e 4 fontes", [
        path(f"M{lima[0]},{lima[1]} Q106,162 {madrid[0]},{madrid[1]}", S.DIF, 2.0, stroke_dasharray="6 4", class_="mj06-rhumb"),
        path(f"M{lima[0]},{lima[1]} Q106,162 {madrid[0]},{madrid[1]}", "transparent", 22),
        label(188, 204, "Política Indiana", kind="gloss", anchor="middle", size=12.5, tone=S.DIF),
    ])

    out += _thread_group("critica", "Críticas e censura", [
        path(f"M{holanda[0]},{holanda[1]} Q324,228 {lima[0]},{lima[1]} M{roma[0]},{roma[1]} L{madrid[0]},{madrid[1]}", S.CONC, 1.9, class_="mj06-rhumb"),
        path(f"M{holanda[0]},{holanda[1]} Q324,228 {lima[0]},{lima[1]}", "transparent", 22),
        label(334, 256, "Crítica externa", kind="gloss", anchor="end", size=12.5, tone=S.CONC),
    ])

    sx = 38
    stops = [
        (344, "1º Tempo e posse", S.DIF),
        (372, "2º Providência (dúbia)", S.CONC),
        (400, "3º Ocupação / guerra", S.DIF),
        (428, "4º Intenção pública", S.DIF),
    ]
    r_tit = [
        line(lima[0], lima[1], sx, 344, S.MUTED, 1.0, stroke_dasharray="3 3"),
        line(sx, 344, sx, 428, S.DIF, 2.2, class_="mj06-rhumb"),
        line(sx, 344, sx, 428, "transparent", 24),
    ]
    for sy, txt, tone in stops:
        r_tit.append(port(sx, sy, tone, 3.8))
        r_tit.append(label(sx + 10, sy + 4, txt, size=12.5, tone=tone))
    out += _thread_group("titulo", "Sonda do justo título", r_tit)

    return S.svg(w, h, "Carta portulana de Juan de Solórzano Pereira (telefone)", out).replace('role="img"', 'role="group"')


def build(params):
    if params.get("portrait", False):
        return _hero_portrait(), []
    return _hero_desktop(params.get("variant", "atlantica")), []
