"""Carta portulana da Aula 04: o Magistério conciliar limense e a América colonial.

Object: a portolan close-up linking Trent and Castile (Council of the Indies) across
the Atlantic to Lima (III Council, 1582-83), Huarochiri, Paraguay and Buenos Aires
(1655), with a compass rose pointing west to CASO vs. SISTEMA.
Under the reader's hand: hover/focus/click one of the four routes (magisterio,
padroado, missoes, conflito) to thicken its rhumb line and highlight the matching
lesson section. Variants: carta (winner, default), provincia, sonda.
"""
import math
from . import svg as S
from .mj02_portulano import line, path, label, port

COAST_EUR_DESK = (
    "M828,16 L802,38 788,62 776,86 782,110 802,124 834,126 856,106 "
    "M886,110 L918,92 946,108 968,142 982,164"
)
COAST_SA_DESK = (
    "M126,38 L160,58 188,84 198,120 188,178 210,226 226,276 238,322 "
    "M188,84 L236,94 290,116 342,148 380,188 376,236 368,284 352,304 378,322"
)

COAST_EUR_PORT = (
    "M218,16 L194,32 182,54 174,78 186,98 214,102 238,88 264,90 288,108 312,96"
)
COAST_SA_PORT = (
    "M54,202 L82,222 102,248 106,274 102,306 124,344 152,396 174,458 "
    "M102,248 L142,262 186,288 232,326 236,368 232,428 258,452"
)


def _rhumb_web(hubs, reach=420, n=12):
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


def _compass_west(x, y, r=19, label_size=12.5):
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
    trento = (928, 76)
    castela = (812, 92)
    lima = (188, 178)
    huarochiri = (218, 200)
    paraguai = (304, 250)
    buenos_aires = (352, 304)

    out = _rhumb_web([(520, 178), (760, 232)], 440, 12)
    out += [
        path(COAST_EUR_DESK, S.INK2, 1.15),
        path(COAST_SA_DESK, S.INK2, 1.15),
        port(*trento, S.INK, 4.2),
        port(*castela, S.INK, 4.4),
        port(*lima, S.INK, 5.0),
        port(*huarochiri, S.INK, 3.8),
        port(*paraguai, S.INK, 4.2),
        port(*buenos_aires, S.INK, 4.2),
        # Hairline leaders into clean paper / open sea
        line(trento[0], trento[1], 928, 36, S.MUTED, 0.8),
        line(castela[0], castela[1], 776, 56, S.MUTED, 0.8),
        line(lima[0], lima[1], 154, 150, S.MUTED, 0.8),
        line(paraguai[0], paraguai[1], 386, 232, S.MUTED, 0.8),
        line(buenos_aires[0], buenos_aires[1], 420, 304, S.MUTED, 0.8),
        label(928, 28, "Trento · 1545–63", anchor="end", size=12.5),
        label(770, 54, "Castela · Índias", anchor="end", size=12.5),
        label(148, 148, "Lima · 1582–83", anchor="end", size=12.5),
        label(392, 236, "Paraguai · Reduções", size=12.5),
        label(426, 308, "Buenos Aires · 1655", size=12.5),
        *_compass_west(636, 316, 19, label_size=12.5),
    ]

    # 1. Magistério conciliar regional (blue high Atlantic arc)
    d_mag = f"M{trento[0]},{trento[1]} Q540,26 {lima[0]},{lima[1]}"
    r_mag = [
        path(d_mag, S.DIF, 2.2, class_="mj04-rhumb"),
        path(d_mag, "transparent", 24),
        port(*trento, S.DIF, 4.5),
        port(*lima, S.DIF, 5.0),
        label(440, 38, "Magistério conciliar regional · Mogrovejo", kind="gloss", anchor="middle", size=12.5, tone=S.DIF),
    ]
    out += _thread_group("magisterio", "Magistério conciliar regional: Trento a Lima", r_mag)

    # 2. Padroado Real e Vice-rei (blue lower Atlantic arc; label strictly clear of both curves)
    d_pad = f"M{castela[0]},{castela[1]} Q520,176 {lima[0]},{lima[1]}"
    r_pad = [
        path(d_pad, S.DIF, 2.1, class_="mj04-rhumb"),
        path(d_pad, "transparent", 24),
        port(*castela, S.DIF, 4.5),
        label(520, 120, "Padroado · Conselho das Índias · Toledo", kind="gloss", anchor="middle", size=12.5, tone=S.DIF),
    ]
    out += _thread_group("padroado", "Padroado Real e Conselho das Índias", r_pad)

    # 3. Missões, línguas gerais e reduções (blue dashed; leader out to open Pacific)
    d_mis = f"M{lima[0]},{lima[1]} Q236,204 {huarochiri[0]},{huarochiri[1]} Q262,228 {paraguai[0]},{paraguai[1]}"
    r_mis = [
        path(d_mis, S.DIF, 2.1, stroke_dasharray="6 4", class_="mj04-rhumb"),
        path(d_mis, "transparent", 24),
        port(*huarochiri, S.DIF, 4.0),
        port(*paraguai, S.DIF, 4.5),
        line(huarochiri[0], huarochiri[1], 180, 218, S.MUTED, 0.8),
        label(174, 222, "Doctrinas · Huarochirí", kind="gloss", anchor="end", size=12.5, tone=S.DIF),
    ]
    out += _thread_group("missoes", "Doctrinas, línguas gerais e reduções do Paraguai", r_mis)

    # 4. Disputa jurisdicional em Buenos Aires (orange)
    d_con = f"M{lima[0]},{lima[1]} Q240,282 {buenos_aires[0]},{buenos_aires[1]}"
    r_con = [
        path(d_con, S.CONC, 2.1, class_="mj04-rhumb"),
        path(d_con, "transparent", 24),
        port(*buenos_aires, S.CONC, 4.5),
        label(256, 336, "Sínodo de 1655 · disputa", kind="gloss", anchor="middle", size=12.5, tone=S.CONC),
    ]
    out += _thread_group("conflito", "Conflito jurisdicional no Sínodo de Buenos Aires", r_con)

    return S.svg(w, h, "Carta portulana da prática jurídica na América colonial", out).replace('role="img"', 'role="group"')


def _hero_provincia():
    """Studio variant v2: radial metropolitan map centred on Lima (1582-83)."""
    w, h = 1000, 355
    hub = (490, 178)
    out = _rhumb_web([hub], 440, 14) + [
        S.circle(*hub, 74, fill="none", stroke=S.GRID, stroke_width=1.0),
        S.circle(*hub, 152, fill="none", stroke=S.GRID, stroke_width=0.8, stroke_dasharray="4 4"),
        port(*hub, S.INK, 5.2),
        label(490, 208, "Lima · 1582–83", anchor="middle", size=13),
        *_compass_west(500, 322, 18, label_size=12),
    ]
    spokes = [
        ("magisterio", "Magistério conciliar regional", (792, 86), "Trento · 1545–63", S.DIF, "start", None),
        ("padroado", "Padroado Real", (216, 86), "Castela · Conselho das Índias", S.DIF, "end", None),
        ("missoes", "Doctrinas e reduções", (792, 248), "Huarochirí · Paraguai", S.DIF, "start", "6 4"),
        ("conflito", "Sínodo de 1655", (216, 248), "Buenos Aires · 17 paróquias", S.CONC, "end", None),
    ]
    for key, title, (px, py), sub, tone, anc, dash in spokes:
        dx = 14 if anc == "start" else -14
        grp = [
            line(hub[0], hub[1], px, py, tone, 2.2, stroke_dasharray=dash, class_="mj04-rhumb"),
            line(hub[0], hub[1], px, py, "transparent", 24),
            port(px, py, tone, 4.8),
            label(px + dx, py - 6, title, kind="gloss", anchor=anc, size=12.5, tone=tone),
            label(px + dx, py + 14, sub, anchor=anc, size=12, tone=S.INK),
        ]
        out += _thread_group(key, title, grp)
    return S.svg(w, h, "Província eclesiástica limense (variante radial)", out).replace('role="img"', 'role="group"')


def _hero_sonda():
    """Studio variant v3: jurisdictional sounding line from Trent to Paraguayan reductions."""
    w, h = 1000, 355
    sx = 310
    out = _rhumb_web([(720, 178)], 380, 12) + [
        line(sx, 48, sx, 292, S.INK2, 1.5),
        *_compass_west(780, 314, 18, label_size=12),
    ]
    levels = [
        ("magisterio", "Magistério conciliar regional", 64, "Trento (1545–63) → Lima (1582–83)", "adaptação sacramental e municipal", S.DIF, None),
        ("padroado", "Padroado e Conselho das Índias", 132, "Padroado Real (1524)", "representação simbólica e intercâmbio", S.DIF, None),
        ("missoes", "Doctrinas e reduções", 200, "Huarochirí · Paraguai", "espaço cotutelado e modus vivendi", S.DIF, "6 4"),
        ("conflito", "Sínodo de Buenos Aires", 268, "Buenos Aires (1655)", "disputa sobre 17 paróquias", S.CONC, None),
    ]
    for key, title, yy, main_lbl, gloss_lbl, tone, dash in levels:
        grp = [
            line(sx, yy, 540, yy, tone, 2.2, stroke_dasharray=dash, class_="mj04-rhumb"),
            line(sx, yy, 540, yy, "transparent", 24),
            port(sx, yy, tone, 4.6),
            port(540, yy, tone, 4.2),
            label(sx - 16, yy + 4, main_lbl, anchor="end", size=12.5, tone=tone),
            label(556, yy + 4, gloss_lbl, kind="gloss", size=12.5, tone=S.INK2),
        ]
        out += _thread_group(key, title, grp)
    return S.svg(w, h, "Sonda jurisdicional americana (variante vertical)", out).replace('role="img"', 'role="group"')


def _hero_portrait():
    w, h = 350, 510
    trento = (292, 68)
    castela = (206, 78)
    lima = (102, 274)
    huarochiri = (132, 306)
    paraguai = (196, 366)
    buenos_aires = (232, 428)

    out = _rhumb_web([(175, 220)], 260, 10)
    out += [
        path(COAST_EUR_PORT, S.INK2, 1.15),
        path(COAST_SA_PORT, S.INK2, 1.15),
        port(*trento, S.INK, 4),
        port(*castela, S.INK, 4.2),
        port(*lima, S.INK, 4.5),
        port(*huarochiri, S.INK, 3.8),
        port(*paraguai, S.INK, 4.2),
        port(*buenos_aires, S.INK, 4.2),
        label(326, 42, "Trento · 1545", anchor="end", size=12.5),
        label(166, 54, "Castela", anchor="end", size=12.5),
        label(20, 260, "Lima · 1582", size=13),
        label(210, 364, "Paraguai", size=12.5),
        label(246, 434, "Buenos Aires", size=12.5),
        *_compass_west(175, 482, 17, label_size=12.5),
    ]

    routes = [
        ("magisterio", "Magistério conciliar regional", f"M{trento[0]},{trento[1]} Q160,120 {lima[0]},{lima[1]}",
         trento, (148, 128), "Magistério · 1582", S.DIF, None),
        ("padroado", "Padroado Real", f"M{castela[0]},{castela[1]} Q176,184 {lima[0]},{lima[1]}",
         castela, (216, 186), "Padroado · Toledo", S.DIF, None),
        ("missoes", "Doctrinas e reduções", f"M{lima[0]},{lima[1]} Q148,320 {paraguai[0]},{paraguai[1]}",
         paraguai, (206, 336), "Reduções", S.DIF, "6 4"),
        ("conflito", "Sínodo de 1655", f"M{lima[0]},{lima[1]} Q138,382 {buenos_aires[0]},{buenos_aires[1]}",
         buenos_aires, (132, 418), "Sínodo · 1655", S.CONC, None),
    ]
    for key, title, d, pt, lpt, txt, tone, dash in routes:
        grp = [
            path(d, tone, 2.2, stroke_dasharray=dash, class_="mj04-rhumb"),
            path(d, "transparent", 24),
            port(*pt, tone, 4.2),
            label(lpt[0], lpt[1], txt, kind="gloss", size=12.5, tone=tone),
        ]
        out += _thread_group(key, title, grp)

    return S.svg(w, h, "Carta portulana da América colonial (telefone)", out).replace('role="img"', 'role="group"')


def build(params):
    if params.get("portrait", False):
        return _hero_portrait(), []
    variant = params.get("variant", "carta")
    if variant == "provincia":
        return _hero_provincia(), []
    if variant == "sonda":
        return _hero_sonda(), []
    return _hero_desktop(), []
