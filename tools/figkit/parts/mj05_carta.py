"""Carta portulana da Aula 05: a geografia imperial dos pequenos livros (Duve 2020).

Object: a portolan close-up linking Salamanca, Madrid, Seville and Trent across the Atlantic
to Santo Domingo, Mexico, Lima and the Reductions, and onward to Manila, with the compass
rose pointing west to CASO vs. SISTEMA.
Under the reader's hand: hover/focus/click one of the four routes (intertextualidade, traducao,
forum, gargalo) to highlight its rhumb line and the corresponding lesson chapter.
Variants: carta (default), roda, meridiano.
"""
import math
from . import svg as S
from .mj02_portulano import line, path, label, port

COAST_EUR_DESK = (
    "M860,20 L832,36 812,56 794,82 792,102 806,120 830,132 864,132 894,114 "
    "M914,114 L942,96 968,108 982,130"
)
COAST_AMER_DESK = (
    "M184,42 L214,62 240,86 262,102 292,102 "
    "M240,86 L232,124 246,158 230,196 246,236 274,274 300,318 "
    "M246,158 L298,162 354,184 394,222 388,268 368,308"
)
COAST_PAC_DESK = "M48,92 L64,124 58,160 76,192 68,224"

COAST_EUR_PORT = "M222,18 L194,34 180,58 172,82 184,102 214,106 242,92 272,94 298,110"
COAST_AMER_PORT = (
    "M62,174 L92,194 114,218 124,248 118,284 140,322 164,368 188,424 "
    "M114,218 L156,232 204,258 248,294 252,338 242,394"
)
COAST_PAC_PORT = "M22,226 L36,254 32,286 44,316"


def _rhumb_web(hubs, reach=430, n=12):
    out = []
    for hx, hy in hubs:
        for i in range(n):
            a = math.radians(i * 360 / n + 11)
            out.append(line(hx, hy, hx + reach * math.cos(a), hy + reach * math.sin(a), S.GRID, 0.55))
    return out


def _thread_group(key, title, items):
    return [
        f'<g data-thread="{key}" data-fio="{key}" data-lk="{key}" tabindex="0" '
        f'role="button" aria-pressed="false" aria-label="{S.esc(title)}">',
        *items,
        "</g>",
    ]


def _compass_west(x, y, r=19, label_size=12):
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
    trento = (942, 82)
    madrid = (836, 84)
    salamanca = (806, 72)
    sevilha = (812, 118)
    santo_domingo = (292, 102)
    mexico = (214, 96)
    lima = (242, 206)
    manila = (62, 152)

    out = _rhumb_web([(540, 178), (720, 232)], 440, 12) + [
        path(COAST_EUR_DESK, S.INK2, 1.15),
        path(COAST_AMER_DESK, S.INK2, 1.15),
        path(COAST_PAC_DESK, S.INK2, 1.15),
        port(*trento, S.INK, 4.0),
        port(*madrid, S.INK, 4.4),
        port(*salamanca, S.INK, 4.6),
        port(*sevilha, S.INK, 4.0),
        port(*santo_domingo, S.INK, 3.8),
        port(*mexico, S.INK, 4.4),
        port(*lima, S.INK, 4.8),
        port(*manila, S.INK, 4.2),
        line(trento[0], trento[1], 952, 42, S.MUTED, 0.8),
        line(madrid[0], madrid[1], 868, 52, S.MUTED, 0.8),
        line(salamanca[0], salamanca[1], 774, 42, S.MUTED, 0.8),
        line(sevilha[0], sevilha[1], 834, 152, S.MUTED, 0.8),
        line(santo_domingo[0], santo_domingo[1], 314, 80, S.MUTED, 0.8),
        line(mexico[0], mexico[1], 182, 60, S.MUTED, 0.8),
        line(lima[0], lima[1], 208, 226, S.MUTED, 0.8),
        line(manila[0], manila[1], 88, 186, S.MUTED, 0.8),
        label(962, 34, "Trento · 1551", anchor="end", size=12),
        label(874, 48, "Madrid · 1680", size=12, tone=S.CONC),
        label(768, 40, "Salamanca · 1556", anchor="end", size=12),
        label(840, 162, "Sevilha · 1569", size=12),
        label(320, 78, "S. Domingo", size=12),
        label(178, 54, "México · 1585", anchor="end", size=12),
        label(202, 232, "Lima · 1582–83", anchor="end", size=12),
        label(94, 190, "Manila · 1582", size=12),
        *_compass_west(636, 316, 18, label_size=12),
    ]

    # 1. Intertextualidade e regimes abertos (blue upper arc)
    d_int = f"M{salamanca[0]},{salamanca[1]} Q520,18 {mexico[0]},{mexico[1]} Q134,112 {manila[0]},{manila[1]}"
    out += _thread_group("intertextualidade", "Intertextualidade diacrônica e regimes abertos", [
        path(d_int, S.DIF, 2.2, class_="mj05-rhumb"),
        path(d_int, "transparent", 24),
        port(*mexico, S.DIF, 4.6),
        port(*manila, S.DIF, 4.2),
        label(490, 32, "Regimes abertos · concílios e leitura mútua", kind="gloss", anchor="middle", size=12, tone=S.DIF),
    ])

    # 2. Tradução de Salamanca e Sevilha às Índias (blue mid arc)
    d_trad = f"M{sevilha[0]},{sevilha[1]} Q550,152 {santo_domingo[0]},{santo_domingo[1]} Q260,154 {lima[0]},{lima[1]}"
    out += _thread_group("traducao", "Tradução em pequenos livros de Salamanca e Sevilha às Índias", [
        path(d_trad, S.DIF, 2.1, class_="mj05-rhumb"),
        path(d_trad, "transparent", 24),
        port(*salamanca, S.DIF, 4.6),
        port(*sevilha, S.DIF, 4.2),
        label(530, 148, "Tradução · Mercado e Azpilcueta", kind="gloss", anchor="middle", size=12, tone=S.DIF),
    ])

    # 3. Forum internum: Trento às reduções e missões (blue dashed)
    d_for = f"M{trento[0]},{trento[1]} Q630,270 {lima[0]},{lima[1]}"
    out += _thread_group("forum", "Forum internum e teologia moral nas missões", [
        path(d_for, S.DIF, 2.1, stroke_dasharray="6 4", class_="mj05-rhumb"),
        path(d_for, "transparent", 24),
        port(*trento, S.DIF, 4.2),
        port(*lima, S.DIF, 4.8),
        label(590, 240, "Forum internum · iudex animarum", kind="gloss", anchor="middle", size=12, tone=S.DIF),
    ])

    # 4. Saturação e gargalo imperial em Madrid (orange)
    d_gar = f"M{madrid[0]},{madrid[1]} Q600,296 {lima[0]},{lima[1]}"
    out += _thread_group("gargalo", "Saturação de informação e efeito gargalo (Madrid 1680)", [
        path(d_gar, S.CONC, 2.1, class_="mj05-rhumb"),
        path(d_gar, "transparent", 24),
        port(*madrid, S.CONC, 4.6),
        label(540, 286, "15.000 documentos · efeito gargalo", kind="gloss", anchor="middle", size=12, tone=S.CONC),
    ])

    return S.svg(w, h, "Carta portulana da literatura normativa pragmática nos impérios ibéricos", out).replace('role="img"', 'role="group"')


def _hero_roda():
    """Studio variant v2: concentric circuits around Salamanca and Madrid."""
    w, h = 1000, 355
    hub = (490, 174)
    out = _rhumb_web([hub], 420, 14) + [
        S.circle(*hub, 72, fill="none", stroke=S.GRID, stroke_width=1.0),
        S.circle(*hub, 148, fill="none", stroke=S.GRID, stroke_width=0.8, stroke_dasharray="4 4"),
        port(*hub, S.INK, 5.0),
        label(490, 206, "Pequenos livros · uso imediato", anchor="middle", size=12.5),
        *_compass_west(500, 320, 18, label_size=12),
    ]
    spokes = [
        ("intertextualidade", "Regimes abertos · concílios", (780, 82), "Lima · México · Manila", S.DIF, "start", None),
        ("traducao", "Duas traduções · ars inveniendi", (220, 82), "Salamanca · Sevilha", S.DIF, "end", None),
        ("forum", "Forum internum · confissão", (780, 246), "Trento · iudex animarum", S.DIF, "start", "6 4"),
        ("gargalo", "Saturação · 15.000 docs", (220, 246), "Madrid · Recopilación 1680", S.CONC, "end", None),
    ]
    for key, title, (px, py), sub, tone, anc, dash in spokes:
        dx = 14 if anc == "start" else -14
        out += _thread_group(key, title, [
            line(hub[0], hub[1], px, py, tone, 2.2, stroke_dasharray=dash, class_="mj05-rhumb"),
            line(hub[0], hub[1], px, py, "transparent", 24),
            port(px, py, tone, 4.6),
            label(px + dx, py - 6, title, kind="gloss", anchor=anc, size=12.5, tone=tone),
            label(px + dx, py + 14, sub, anchor=anc, size=12, tone=S.INK),
        ])
    return S.svg(w, h, "Circuitos concêntricos de tradução normativa (variante radial)", out).replace('role="img"', 'role="group"')


def _hero_meridiano():
    """Studio variant v3: four east-west meridian transects from Iberia to the Pacific."""
    w, h = 1000, 355
    sx = 300
    out = _rhumb_web([(740, 178)], 380, 12) + [
        line(sx, 44, sx, 286, S.INK2, 1.5),
        *_compass_west(780, 314, 18, label_size=12),
    ]
    rows = [
        ("intertextualidade", "Intertextualidade · séc. XI–XVI", 64, "Europa → Lima · México · Manila", S.DIF, None),
        ("traducao", "Tradução · Soto vs. Mercado", 132, "Salamanca · Sevilha (1556–69)", S.DIF, None),
        ("forum", "Forum internum · Trento (1551)", 200, "Confessor como iudex animarum", S.DIF, "6 4"),
        ("gargalo", "Saturação e gargalo · 1596–1680", 268, "15.000 cédulas → Recopilación", S.CONC, None),
    ]
    for key, title, yy, sub, tone, dash in rows:
        out += _thread_group(key, title, [
            line(sx, yy, 550, yy, tone, 2.2, stroke_dasharray=dash, class_="mj05-rhumb"),
            line(sx, yy, 550, yy, "transparent", 24),
            port(sx, yy, tone, 4.6),
            port(550, yy, tone, 4.2),
            label(sx - 16, yy + 4, title, anchor="end", size=12, tone=tone),
            label(566, yy + 4, sub, kind="gloss", size=12, tone=S.INK2),
        ])
    return S.svg(w, h, "Meridianos de conhecimento normativo (variante vertical)", out).replace('role="img"', 'role="group"')


def _hero_portrait():
    w, h = 350, 510
    salamanca = (212, 66)
    madrid = (242, 74)
    sevilha = (206, 98)
    trento = (292, 56)
    mexico = (92, 218)
    lima = (128, 288)
    manila = (32, 266)

    out = _rhumb_web([(175, 220)], 260, 10) + [
        path(COAST_EUR_PORT, S.INK2, 1.15),
        path(COAST_AMER_PORT, S.INK2, 1.15),
        path(COAST_PAC_PORT, S.INK2, 1.15),
        port(*salamanca, S.INK, 4.2),
        port(*madrid, S.INK, 4.0),
        port(*sevilha, S.INK, 4.0),
        port(*trento, S.INK, 4.0),
        port(*mexico, S.INK, 4.2),
        port(*lima, S.INK, 4.6),
        port(*manila, S.INK, 4.0),
        label(198, 46, "Salamanca · Sevilha", anchor="end", size=12.5),
        label(256, 78, "Madrid", size=12, tone=S.CONC),
        label(328, 42, "Trento", anchor="end", size=12.5),
        label(22, 206, "México", size=12.5),
        label(144, 294, "Lima", size=12.5),
        label(22, 336, "Manila", size=12.5),
        *_compass_west(175, 482, 17, label_size=12.5),
    ]
    routes = [
        ("intertextualidade", "Regimes abertos", f"M{salamanca[0]},{salamanca[1]} Q130,118 {mexico[0]},{mexico[1]} Q56,238 {manila[0]},{manila[1]}",
         mexico, (108, 134), "Regimes abertos", S.DIF, None),
        ("traducao", "Tradução em livros", f"M{sevilha[0]},{sevilha[1]} Q172,188 {lima[0]},{lima[1]}",
         sevilha, (184, 186), "Tradução · Mercado", S.DIF, None),
        ("forum", "Forum internum", f"M{trento[0]},{trento[1]} Q236,192 {lima[0]},{lima[1]}",
         lima, (192, 250), "Forum internum", S.DIF, "6 4"),
        ("gargalo", "Saturação e gargalo", f"M{madrid[0]},{madrid[1]} Q226,280 {lima[0]},{lima[1]}",
         madrid, (148, 386), "Madrid · gargalo 1680", S.CONC, None),
    ]
    for key, title, d, pt, lpt, txt, tone, dash in routes:
        out += _thread_group(key, title, [
            path(d, tone, 2.2, stroke_dasharray=dash, class_="mj05-rhumb"),
            path(d, "transparent", 24),
            port(*pt, tone, 4.2),
            label(lpt[0], lpt[1], txt, kind="gloss", size=12.5, tone=tone),
        ])
    return S.svg(w, h, "Carta portulana da literatura normativa pragmática (telefone)", out).replace('role="img"', 'role="group"')


def build(params):
    if params.get("portrait", False):
        return _hero_portrait(), []
    variant = params.get("variant", "carta")
    if variant == "roda":
        return _hero_roda(), []
    if variant == "meridiano":
        return _hero_meridiano(), []
    return _hero_desktop(), []
