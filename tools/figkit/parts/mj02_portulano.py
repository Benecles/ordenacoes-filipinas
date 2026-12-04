"""Carta portuária da recepção em Portugal e desenho das duas fases (§15).

mode: hero (carta ibero-atlântica: canais de recepção + sonda das Ordenações),
fases (contraste entre a 1ª fase hispanizada e a 2ª fase direta após 1361).
variant: porto (padrão), sonda, estuario.
portrait: recompõe o mapa em formato vertical para telefone.
"""
from . import svg as S


def line(x1, y1, x2, y2, tone=S.INK, weight=1, **kw):
    return S.line(x1, y1, x2, y2, stroke=tone, stroke_width=weight, **kw)


def path(d, tone=S.INK, weight=1, **kw):
    return S.path(d, fill="none", stroke=tone, stroke_width=weight, **kw)


def label(x, y, value, *, kind="place", tone=S.INK, anchor=None, size=15):
    family = {"place": S.SANS, "gloss": S.SERIF, "date": S.MONO}[kind]
    return S.text(
        x, y, value, size=size, family=family, fill=tone, anchor=anchor,
        font_style="italic" if kind == "gloss" else None,
        weight="600" if kind == "place" and size >= 15 else None,
    )


def port(x, y, tone=S.INK, radius=4.5):
    return S.circle(x, y, radius, fill=S.PAPER, stroke=tone, stroke_width=1.6)


def compass(x, y):
    # 8-point portolan compass rose with Caso <-> Sistema argument poles
    return [
        line(x - 20, y, x + 20, y, S.MUTED, 0.9),
        line(x, y - 16, x, y + 16, S.MUTED, 0.9),
        line(x - 11, y - 11, x + 11, y + 11, S.GRID, 0.7),
        line(x - 11, y + 11, x + 11, y - 11, S.GRID, 0.7),
        S.circle(x, y, 4.5, fill=S.PAPER, stroke=S.INK2, stroke_width=0.9),
        S.path(f"M{x-23},{y} L{x-3},{y-3.5} L{x-3},{y+3.5} Z", fill=S.INK),
        label(x - 28, y + 5, "Caso", kind="gloss", anchor="end", size=14),
        label(x + 26, y + 5, "Sistema", kind="gloss", size=14),
    ]


def thread_group(key, title, items, hit_rect):
    x, y, w, h = hit_rect
    return [
        f'<g data-thread="{key}" data-fio="{key}" data-lk="{key}" tabindex="0" '
        f'role="button" aria-pressed="false" aria-label="{S.esc(title)}">',
        *items,
        S.rect(x, y, w, h, fill=S.PAPER, opacity=0),
        "</g>",
    ]


# Schematic Iberian Atlantic coast (desktop 840x315; open Atlantic ocean on the left)
COAST_DESK = (
    "M494,12 L464,28 446,45 432,68 426,90 429,110 412,134 398,158 "
    "384,186 380,198 370,214 396,216 408,238 424,266 470,286 526,298"
)
# Schematic Iberian Atlantic coast (portrait 350x395)
COAST_PORT = (
    "M210,14 L182,30 166,48 152,72 138,104 144,122 124,142 114,170 "
    "104,198 90,218 98,236 118,232 130,254 146,280 190,302 246,315"
)


def _porto_desktop():
    w, h = 840, 315
    lisboa = (380, 198)
    coimbra = (412, 134)
    porto_pt = (426, 90)
    roma = (796, 56)
    bolonha = (748, 118)
    castela = (772, 192)
    rose = (128, 268)

    out = [
        # faint portolan rhumb web radiating across the open Atlantic sea
        line(36, 198, 362, 198, S.GRID, 0.6),
        line(rose[0], rose[1], 372, 198, S.GRID, 0.6),
        line(rose[0], rose[1], 406, 136, S.GRID, 0.6),
        line(rose[0], rose[1], 244, 54, S.GRID, 0.6),
        line(110, 38, 380, 198, S.GRID, 0.6),
        path(COAST_DESK, S.INK2, 1.2),
        # inland frontier hint (Portugal / Castela)
        path("M526,38 Q536,122 520,196 T540,286", S.MUTED, 0.9, stroke_dasharray="4 4"),
        port(*porto_pt, S.INK, 3.8),
        port(*coimbra, S.INK, 4.5),
        port(*lisboa, S.INK, 5),
        label(440, 84, "Porto", size=14, tone=S.INK2),
        label(428, 152, "Coimbra", size=15),
        label(362, 194, "Lisboa", anchor="end", size=16),
        *compass(*rose),
    ]

    # Route 1: Canon law (blue, 1211)
    r_canon = [
        path("M796,56 Q610,34 426,90", S.DIF, 2, class_="mj02-rhumb"),
        path("M426,90 Q402,140 380,198", S.DIF, 2, class_="mj02-rhumb"),
        path("M796,56 Q610,34 426,90", "transparent", 18),
        port(*roma, S.DIF),
        label(796, 38, "Direito canônico", anchor="end", size=15, tone=S.DIF),
        label(582, 40, "1211", kind="date", anchor="middle", size=13.5, tone=S.INK2),
    ]
    out.extend(thread_group("canonico", "Canal canônico (1211)", r_canon, (540, 20, 270, 56)))

    # Route 3: University (blue, 1290 · 1309) — date clearly below curve
    r_univ = [
        path("M748,118 Q585,104 412,134", S.DIF, 2, class_="mj02-rhumb"),
        path("M748,118 Q585,104 412,134", "transparent", 18),
        port(*bolonha, S.DIF),
        label(748, 100, "Universidade · Bolonha", anchor="end", size=15, tone=S.DIF),
        label(576, 136, "1290 · 1309", kind="date", anchor="middle", size=13.5, tone=S.INK2),
    ]
    out.extend(thread_group("universidade", "Estudo universitário (1290 · 1309)", r_univ, (515, 82, 250, 62)))

    # Route 2: Castile / Siete Partidas (orange, 1348 · 1361) — date well left of place label
    r_cast = [
        path("M772,192 Q598,208 412,134", S.CONC, 2, class_="mj02-rhumb"),
        path("M772,192 Q598,208 412,134", "transparent", 18),
        port(*castela, S.CONC),
        label(772, 218, "Castela · Partidas", anchor="end", size=15, tone=S.CONC),
        label(584, 218, "1348 · 1361", kind="date", anchor="end", size=13.5, tone=S.CONC),
    ]
    out.extend(thread_group("castela", "Via hispanizada · Siete Partidas (1348–1361)", r_cast, (490, 166, 295, 64)))

    # Route 4: Vertical sounding line off Lisboa (Ordenações 1446–1603)
    sx = 244
    stops = [
        (54, "1º Direito pátrio", S.DIF),
        (90, "2º Romano / Canônico", S.INK),
        (126, "3º Acúrsio · Bártolo", S.INK),
        (162, "4º Opinio communis", S.CONC),
        (198, "5º Rei (lacuna)", S.INK2),
    ]
    r_sonda = [
        line(380, 198, sx, 54, S.MUTED, 1, stroke_dasharray="3 3"),
        line(sx, 54, sx, 198, S.DIF, 2.2, class_="mj02-rhumb"),
        line(sx, 54, sx, 198, "transparent", 24),
        label(sx - 12, 30, "Sonda das Ordenações", kind="gloss", anchor="end", size=15, tone=S.INK),
    ]
    for sy, txt, tone in stops:
        r_sonda.append(port(sx, sy, tone, 4))
        r_sonda.append(label(sx - 12, sy + 5, txt, kind="gloss" if "Opinio" in txt else "place", anchor="end", size=13.5, tone=tone))
    out.extend(thread_group("sonda", "Ordem subsidiária das Ordenações", r_sonda, (30, 16, 230, 196)))

    return S.svg(w, h, "Carta portuária da recepção do direito comum em Portugal", out).replace('role="img"', 'role="group"')


def _sonda_desktop():
    w, h = 840, 310
    out = [
        path(COAST_DESK, S.MUTED, 1.1),
        line(180, 36, 180, 260, S.DIF, 2.2),
        label(166, 36, "Sonda das Ordenações", kind="gloss", anchor="end", size=15),
    ]
    depths = [
        (60, "1º Pátrio", S.DIF, "canonico", "Direito canônico (1211)"),
        (108, "2º Romano / Canônico", S.INK, "castela", "Partidas (1348 · 1361)"),
        (156, "3º Acúrsio · Bártolo", S.INK, "universidade", "Universidade (1290 · 1309)"),
        (204, "4º Opinio communis", S.CONC, "sonda", "Ordem das Ordenações"),
        (252, "5º Rei", S.INK2, None, None),
    ]
    for y, txt, tone, key, rtxt in depths:
        out += [port(180, y, tone, 4.5), label(166, y + 5, txt, anchor="end", size=14, tone=tone)]
        if key:
            grp = [
                path(f"M740,{y} H185", S.DIF if key != "castela" else S.CONC, 1.8, class_="mj02-rhumb"),
                port(740, y, S.DIF if key != "castela" else S.CONC, 4),
                label(740, y - 12, rtxt, anchor="end", size=14),
            ]
            out.extend(thread_group(key, rtxt, grp, (180, y - 24, 570, 40)))
    out.extend(compass(720, 266))
    return S.svg(w, h, "Sonda das Ordenações e canais de recepção", out).replace('role="img"', 'role="group"')


def _estuario_desktop():
    w, h = 840, 310
    lisboa = (310, 190)
    coimbra = (348, 122)
    out = [
        path("M420,16 L390,46 376,78 348,122 332,160 310,190 330,234 385,268 440,285", S.INK2, 1.3),
        port(*coimbra, S.INK, 4.5),
        port(*lisboa, S.INK, 5),
        label(294, 188, "Lisboa", anchor="end", size=16),
        label(334, 118, "Coimbra", anchor="end", size=15),
        *compass(145, 255),
    ]
    arcs = [
        ("canonico", "Canal canônico (1211)", "M780,54 Q550,24 348,122", (780, 54), "Direito canônico · 1211", S.DIF),
        ("universidade", "Estudo universitário (1290–1309)", "M760,126 Q545,104 348,122", (760, 126), "Bolonha / Coimbra · 1309", S.DIF),
        ("castela", "Via hispanizada (1348–1361)", "M745,208 Q520,218 310,190", (745, 208), "Castela · Partidas · 1361", S.CONC),
        ("sonda", "Ordem subsidiária (1446–1603)", "M310,190 L195,190 V75", (195, 75), "Ordenações · 5 degraus", S.DIF),
    ]
    for key, title, d, (px, py), lbl, tone in arcs:
        items = [
            path(d, tone, 2, class_="mj02-rhumb"),
            path(d, "transparent", 18),
            port(px, py, tone, 4.5),
            label(px, py - 12, lbl, anchor="end" if px > 400 else "middle", size=14, tone=tone),
        ]
        out.extend(thread_group(key, title, items, (min(px, 320) - 60, max(20, py - 30), 260, 60)))
    return S.svg(w, h, "Estuário e rotas de recepção", out).replace('role="img"', 'role="group"')


def _porto_portrait():
    w, h = 350, 390
    coimbra = (138, 124)
    lisboa = (106, 212)
    out = [
        path(COAST_PORT, S.INK2, 1.3),
        port(*coimbra, S.INK, 4.5),
        port(*lisboa, S.INK, 5),
        label(92, 208, "Lisboa", anchor="end", size=14.5),
        label(126, 118, "Coimbra", anchor="end", size=14.5),
        *compass(245, 355),
    ]
    # Three incoming channels from right coast
    routes = [
        ("canonico", "Canal canônico (1211)", "M325,52 Q232,54 138,124", (325, 52), "Canônico · 1211", S.DIF, 325, 38),
        ("universidade", "Estudo universitário (1290–1309)", "M325,112 Q230,114 138,124", (325, 112), "Universidade · 1309", S.DIF, 325, 98),
        ("castela", "Via hispanizada (1348–1361)", "M325,176 Q225,194 106,212", (325, 176), "Castela · Partidas", S.CONC, 325, 162),
    ]
    for key, title, d, (px, py), lbl, tone, lx, ly in routes:
        items = [
            path(d, tone, 2, class_="mj02-rhumb"),
            path(d, "transparent", 18),
            port(px, py, tone, 4),
            label(lx, ly, lbl, anchor="end", size=13.5, tone=tone),
        ]
        out.extend(thread_group(key, title, items, (150, ly - 16, 190, 44)))

    # Sonda along bottom left
    sx = 34
    s_stops = [(256, "1º Pátrio", S.DIF), (284, "2º Romano / Canônico", S.INK),
               (312, "3º Acúrsio · Bártolo", S.INK), (340, "4º Opinio communis", S.CONC),
               (368, "5º Rei", S.INK2)]
    r_sonda = [
        line(106, 212, sx, 256, S.MUTED, 1, stroke_dasharray="3 3"),
        line(sx, 256, sx, 368, S.DIF, 2, class_="mj02-rhumb"),
        line(sx, 256, sx, 368, "transparent", 22),
    ]
    for sy, txt, tone in s_stops:
        r_sonda.append(port(sx, sy, tone, 3.8))
        r_sonda.append(label(sx + 10, sy + 4, txt, size=13, tone=tone))
    out.extend(thread_group("sonda", "Ordem das Ordenações", r_sonda, (18, 244, 180, 134)))
    return S.svg(w, h, "Carta portuária da recepção do direito comum", out).replace('role="img"', 'role="group"')


def fases():
    """As duas fases da recepção (pp. 492–495) e o fosso entre corte e concelhos."""
    w, h = 400, 262
    out = [
        # Phase 1: Hispanized mediation (left -> 1361 meridian)
        label(16, 36, "1ª fase · versão hispanizada", kind="gloss", size=14.5, tone=S.CONC),
        line(16, 58, 218, 58, S.CONC, 2),
        port(48, 58, S.CONC, 4),
        port(120, 58, S.CONC, 4),
        port(188, 58, S.CONC, 4),
        label(48, 82, "Jácome Ruiz", anchor="middle", size=13.5, tone=S.INK2),
        label(122, 82, "Fuero Real", anchor="middle", size=13.5, tone=S.INK2),
        label(188, 82, "Partidas", anchor="middle", size=13.5, tone=S.CONC),
        # 1361 vertical meridian
        line(232, 24, 232, 172, S.INK, 1.3, stroke_dasharray="4 3"),
        label(232, 18, "1361", kind="date", anchor="middle", size=14, tone=S.INK),
        # Phase 2: Direct texts
        label(384, 36, "2ª fase · textos diretos", kind="gloss", anchor="end", size=14.5, tone=S.DIF),
        line(232, 118, 384, 118, S.DIF, 2.2),
        port(232, 118, S.DIF, 4.5),
        port(308, 118, S.DIF, 4.5),
        port(378, 118, S.DIF, 4.5),
        label(308, 144, "Coimbra · Salamanca", anchor="middle", size=13.5, tone=S.DIF),
        label(232, 192, "D. Pedro e Cortes de Elvas", kind="gloss", anchor="middle", size=14, tone=S.INK2),
        # Bottom institutional divide: Corte vs Local
        line(16, 218, 384, 218, S.MUTED, 1),
        line(16, 218, 206, 218, S.DIF, 2),
        label(16, 242, "Tribunal da Corte (letrados)", size=13.5, tone=S.DIF),
        label(384, 242, "Foros locais (costume)", anchor="end", size=13.5, tone=S.INK2),
    ]
    return S.svg(w, h, "Duas fases da recepção e o limite institucional nos concelhos", out)


def build(params):
    mode = params["mode"]
    if mode == "hero":
        if params.get("portrait", False):
            return _porto_portrait(), []
        variant = params.get("variant", "porto")
        fn = {"porto": _porto_desktop, "sonda": _sonda_desktop, "estuario": _estuario_desktop}[variant]
        return fn(), []
    if mode == "fases":
        return fases(), []
    raise ValueError(f"unknown mj02_portulano mode {mode!r}")
