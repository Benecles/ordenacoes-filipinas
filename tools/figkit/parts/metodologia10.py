"""Draw the harbour's streets, comparative publication dates and the cuts through kinds of order.

Parameters: mode selects harbour, soundings, tide, perspective or mirror.
Harbour accepts portrait (bool) and variant (harbour, overlay or inset).
Soundings, perspective and mirror accept state (1–3); the paper stays fixed as
lines join, align or split. Focus on any harbour road traces it to the plaza.
"""
from . import svg as S


ROADS = (
    ("direito", "Direito", "direito"), ("razao", "Razão", "racionalismo"),
    ("deus", "Deus-razão", "providencia"), ("moeda", "Moeda", "riqueza"),
    ("artes", "Arte e ciência", "arte"), ("valores", "Valores sociais", "valores"),
    ("estado", "Estado", "estado"),
)


def pen(d, colour=S.INK, weight=1, **attrs):
    return S.path(d, fill="none", stroke=colour, stroke_width=weight,
                  stroke_linecap="round", stroke_linejoin="round", **attrs)


def label(x, y, word, **attrs):
    return S.text(x, y, word, family=S.SANS, **attrs)


def street_net(x, y, scale=1):
    branches = (
        "M0 14 Q39 25 59 60 T131 115 L171 133",
        "M0 91 Q42 68 77 74 T118 46 L166 29",
        "M20 0 Q34 39 25 57 T46 99 L78 139",
        "M98 0 Q87 48 116 73 T145 141",
        "M9 125 Q39 107 70 110 T107 91 L161 83",
        "M73 8 Q56 29 60 53 L77 74 M131 115 Q144 98 156 111 L173 107",
        "M173 52 Q146 52 132 65 T118 92 M85 121 Q91 94 78 79",
    )
    return f'<g transform="translate({x} {y}) scale({scale})">' + "".join(
        pen(street, S.INK2, 1.5) for street in branches
    ) + "</g>"


def harbour(p):
    portrait = p.get("portrait", False)
    variant = p.get("variant", "harbour")
    w, h = (330, 312) if portrait else (860, 262)
    cx, cy = (165, 228) if portrait else (553, 134)
    if variant == "overlay" and not portrait:
        old_x, old_y, scale = 458, 64, 1.1
    elif variant == "inset" and not portrait:
        old_x, old_y, scale = 300, 100, .62
    else:
        old_x, old_y, scale = (107, 40, .65) if portrait else (78, 61, 1.2)
    coast = ("M87 18 Q57 51 66 83 T76 121 Q60 142 80 156 Q98 164 125 154"
             if portrait else "M65 32 Q33 80 46 130 T48 185 Q33 219 75 240 Q161 260 271 219")
    out = [pen(coast, S.INK2, 1.25)]
    out.append(street_net(old_x, old_y, scale))
    old_label = (17, 23) if portrait else (77, 34)
    out.append(label(*old_label, "Crescimento medieval", size=14, weight=600))
    out.append(label(cx, 140 if portrait else 29, "Grade das Índias · 1573",
                     size=14, anchor="middle", weight=600))

    half_x, half_y = (54, 48) if portrait else (104, 62)
    step_x, step_y = half_x / 3, half_y / 3
    for i in (-3, -2, -1, 1, 2, 3):
        x, y = cx + step_x * i, cy + step_y * i
        out.append(S.line(x, cy-half_y, x, cy+half_y, stroke=S.INK2, stroke_width=1))
        out.append(S.line(cx-half_x, y, cx+half_x, y, stroke=S.INK2, stroke_width=1))

    if portrait:
        routes = (
            (16, 164, "start", -3, -1), (16, 206, "start", -3, 0),
            (16, 248, "start", -3, 1), (16, 290, "start", -3, 2),
            (314, 164, "end", 3, -1), (314, 206, "end", 3, 0),
            (314, 248, "end", 3, 1),
        )
    else:
        routes = (
            (331, 68, "start", -3, -2), (331, 109, "start", -3, -1),
            (331, 150, "start", -3, 0), (331, 191, "start", -3, 1),
            (815, 68, "end", 3, -2), (815, 116, "end", 3, -1),
            (815, 165, "end", 3, 1),
        )
    for (key, name, target), (x, y, anchor, i, j) in zip(ROADS, routes):
        ax = x + (1 if i < 0 else -1) * (7 if portrait else 8) * len(name)
        bx, by = cx + i * step_x, cy + j * step_y
        edge = cx - step_x if i < 0 else cx + step_x
        line = f"M{ax} {y+5} H{(ax+bx)/2} L{bx} {by} H{edge}"
        out.append(f'<g data-fio="{key}">')
        out.append(pen(line, S.INK2, 1.05, class_="mj10-road"))
        out.append(f'<a href="#{target}" tabindex="0" data-lk="{key}" aria-label="{S.esc(name)}">')
        out.append(S.rect(min(x, ax), y-23, max(44, abs(ax-x)), 44,
                          fill=S.PAPER, fill_opacity=0))
        out.append(label(x, y, name, size=14, anchor=anchor))
        out.append("</a></g>")
    out.append(label(cx, cy+5, "Praça", size=13, anchor="middle"))
    if not portrait:
        x, y = 730, 225
        out.append(pen(f"M{x-46} {y} H{x+46} M{x} {y-18} V{y+18}", S.MUTED, .8))
        out.append(pen(f"M{x-24} {y} L{x} {y-7} L{x+24} {y} L{x} {y+7} Z", S.INK, 1))
        out.append(label(x-50, y+4, "Caso", size=12, anchor="end"))
        out.append(label(x+50, y+4, "Sistema", size=12))
    return S.svg(w, h, "Traçado medieval e cidade em grade com os caminhos até a praça", out)


def soundings(state):
    out = [pen("M30 63 H370", S.MUTED, 1)]
    names = ("Partidas", "Domat", "Código projetado")
    x_values = (78, 200, 322)
    for n, (x, name) in enumerate(zip(x_values, names), 1):
        active = n == state
        tone = S.INK if active else S.MUTED
        weight = 2.2 if active else .9
        out.append(S.circle(x, 63, 5, fill=S.PAPER, stroke=tone, stroke_width=weight))
        out.append(label(x, 36, name, size=16, anchor="middle", weight=600 if active else None))
        if n > 1:
            out.append(pen(f"M{x} 68 V103 M{x} 103 L{x-34} 145 M{x} 103 L{x+34} 145",
                           tone, weight))
        if n == 3:
            out.append(pen(f"M{x-34} 145 L{x-47} 178 M{x-34} 145 L{x-18} 178 M{x+34} 145 L{x+18} 178 M{x+34} 145 L{x+47} 178",
                           tone, weight))
        elif n == 2:
            out.append(pen(f"M{x-34} 145 V178 M{x+34} 145 Q{x+48} 160 {x+48} 178",
                           S.CONC if active else tone, weight, stroke_dasharray="4 4"))
        else:
            for offset in (-32, 0, 32):
                out.append(pen(f"M{x+offset} 101 V178", tone, weight))
        for offset in (-34, 0, 34):
            out.append(pen(f"M{x+offset-10} 180 h20", tone, weight))
    legends = ("Matérias reunidas", "Princípios e equidade", "Regras derivadas")
    out.append(label(200, 219, legends[state-1], size=17, anchor="middle"))
    return S.svg(400, 236, f"Sondagem: {legends[state-1]}", out)


def tide():
    dates = (
        (1563, "Cano", "Hispânica"),
        (1597, "Suárez", "Hispânica"),
        (1628, "Descartes escreve as Regras", "Continental"),
        (1659, "Izquierdo", "Hispânica"),
        (1701, "Publicação das Regras", "Continental"),
    )
    x = {"Continental": 99, "Hispânica": 265}
    y = lambda d: 66 + (d - 1563) * 1.47
    out = [label(v, 31, k, size=18, weight=600, anchor="middle") for k, v in x.items()]
    for v in x.values():
        out.append(S.line(v, 45, v, 281, stroke=S.INK2, stroke_width=1))
    for year, author, lane in dates:
        at = y(year)
        west = lane == "Continental"
        anchor = "start" if west else "end"
        text_x = x[lane] + (12 if west else -12)
        out.append(S.circle(x[lane], at, 4, fill=S.PAPER, stroke=S.INK, stroke_width=1.5))
        out.append(S.text(20 if west else 279, at + 5, year, size=15))
        for row, line in enumerate(S.wrap(author, 17)):
            out.append(label(text_x, at + 5 + row * 20, line, size=16, anchor=anchor))
    return S.svg(365, 304, "Datas de obras hispânicas e das Regras de Descartes", out)


def perspective(state):
    out = []
    if state == 1:
        out.append(S.line(28, 66, 360, 66, stroke=S.MUTED, stroke_width=1))
        for x in range(30, 371, 48):
            out.append(pen(f"M{x} 223 L198 66", S.INK2, 1.2))
        for y in (86, 103, 127, 165, 218):
            part = (y-66)/157
            out.append(S.line(198-168*part, y, 198+168*part, y, stroke=S.INK2))
        out.append(S.circle(198, 66, 5, fill=S.PAPER, stroke=S.INK, stroke_width=2))
        out.append(label(198, 47, "Ponto de fuga", size=17, anchor="middle"))
    else:
        for i in range(7):
            x, y = 81 + i*39, 63 + i*26
            if state == 3 and i >= 4:
                out.append(pen(f"M{x} 63 V124 Q{x-6} 150 {x-30} 171 L{x-47} 219", S.INK2, 1.2))
            elif i in (2, 3):
                out.append(pen(f"M{x} 63 V115 M{x} 141 V219", S.INK2, 1.2))
            else:
                out.append(pen(f"M{x} 63 V219", S.INK2, 1.2))
            if state == 3 and i >= 3:
                out.append(pen(f"M81 {y} H205 Q270 {y-14} 315 {y-45}", S.INK2, 1.2))
            else:
                out.append(pen(f"M81 {y} H315", S.INK2, 1.2))
        if state == 3:
            out.append(pen("M365 82 Q333 122 304 158 T283 239 M381 101 Q347 138 328 173 T313 240",
                           S.CONC, 1.4))
        out.append(label(198, 39, "Grade prescrita" if state == 2 else "Traçado condicionado pelo relevo",
                         size=17, anchor="middle"))
    return S.svg(396, 248, "Perspectiva, regra da grade e adaptação de um traçado", out)


def mirror(state):
    out = [
        label(89, 53, "Ofícios", size=18, anchor="middle", weight=600),
        label(308, 53, "Oficinas", size=18, anchor="middle", weight=600),
        pen("M199 66 V222", S.MUTED, .8),
    ]
    left = (S.INK, 2.0) if state in (1, 3) else (S.MUTED, 1.0)
    right = (S.INK, 2.0) if state in (2, 3) else (S.MUTED, 1.0)
    lpath = ("M88 84 Q51 103 41 152 T65 202 M88 84 Q140 100 150 156 L134 202 "
             "M41 152 Q90 138 150 156 M65 202 Q104 172 150 156 M88 84 L97 125 L65 202")
    rpath = "M308 84 V124 H257 V164 M308 124 H359 V164 M308 124 V164 M257 164 V202 M308 164 V202 M359 164 V202"
    out.extend((pen(lpath, *left), pen(rpath, *right)))
    for x, y in ((88, 84), (41, 152), (97, 125), (150, 156), (65, 202), (134, 202)):
        out.append(S.circle(x, y, 4, fill=S.PAPER, stroke=left[0], stroke_width=left[1]))
    for x, y in ((308, 84), (257, 164), (308, 164), (359, 164), (257, 202), (308, 202), (359, 202)):
        out.append(S.circle(x, y, 4, fill=S.PAPER, stroke=right[0], stroke_width=right[1]))
    if state == 3:
        out.append(label(89, 236, "Sistema de Porlier", size=16, anchor="middle"))
        out.append(label(308, 236, "Sistema das", size=16, anchor="middle"))
        out.append(label(308, 255, "Intendências", size=16, anchor="middle"))
    return S.svg(400, 274, "Competências de ofícios e subordinação das oficinas", out)


def build(p):
    mode = p["mode"]
    if mode == "harbour":
        drawing = harbour(p)
    elif mode == "tide":
        drawing = tide()
    else:
        drawing = {"soundings": soundings, "perspective": perspective, "mirror": mirror}[mode](p["state"])
    return drawing, []
