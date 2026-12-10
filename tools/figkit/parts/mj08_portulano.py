"""Carta, perfil de eclusa e pauta de Casuísmo e sistema II."""
from . import svg as S
from .mj08_carta import compass, label as _label, line, path, port
from .mj05_circuito import Map


def label(x, y, value, *, kind="place", tone=S.INK, anchor=None, size=16):
    """Rótulo com halo de papel, legível sobre a terra."""
    family = {"place": S.SANS, "gloss": S.SERIF, "date": S.MONO}[kind]
    return S.text(x, y, value, size=size, family=family, fill=tone, anchor=anchor,
                  font_style="italic" if kind == "gloss" else None,
                  paint_order="stroke", stroke=S.PAPER, stroke_width=4, stroke_linejoin="round")


ATLANTIC = (
    "M0,58 L45,76 58,94 89,96 103,111 83,121 70,120 54,136 69,159 "
    "79,165 109,160 119,176 140,180 162,175 183,186 197,178 228,180 "
    "255,173 284,189 318,189 373,214 387,228 361,251 336,251 289,281 280,305 "
    "M222,305 L223,280 205,258 201,237 177,223 171,205 179,190 "
    "M136,129 l29,-3 37,10 10,6 M221,141 l17,2 9,-5",
    "M680,0 L654,14 668,28 645,45 646,61 636,69 641,89 658,99 "
    "678,95 692,80 720,78 749,45 755,37 779,30 790,19",
)
PORTRAIT = (
    "M0,127 L17,133 30,134 42,149 27,159 12,156 M0,163 L15,172 "
    "25,189 38,199 61,201 76,215 94,221 131,228 165,249 147,282 123,295 "
    "94,321 87,347 75,370 59,367 58,337 49,310 50,277 32,252 32,232 47,213 "
    "M53,155 l29,3 13,5 M102,165 l21,2 13,-4",
    "M336,5 L315,23 323,47 302,53 310,80 331,91 350,78",
)


def _q(p0, p1, bow):
    """Arco quadrático de p0 a p1 abaulado para norte (bow em pixels); devolve (d, controlo, tangente final)."""
    cx, cy = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - bow
    d = f"M{p0[0]:.1f},{p0[1]:.1f} Q{cx:.1f},{cy:.1f} {p1[0]:.1f},{p1[1]:.1f}"
    return d, (cx, cy)


def _at(p0, c, p1, t):
    u = 1 - t
    return (u*u*p0[0] + 2*u*t*c[0] + t*t*p1[0], u*u*p0[1] + 2*u*t*c[1] + t*t*p1[1])


def _head(c, p1, tone, size=10):
    import math
    ang = math.atan2(p1[1] - c[1], p1[0] - c[0])
    p1 = (p1[0] - 5*math.cos(ang), p1[1] - 5*math.sin(ang))
    pts = [(p1[0] - size*math.cos(ang + s*.5), p1[1] - size*math.sin(ang + s*.5)) for s in (-1, 1)]
    return path(f"M{pts[0][0]:.1f},{pts[0][1]:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{pts[1][0]:.1f},{pts[1][1]:.1f}", tone, 2)


def route(key, title, arcs, pin, lab, tone, lit, interactive):
    """arcs: lista de (p0, p1, bow, seta, tracejado). lit: None (todas), ou chave da rota acesa."""
    dim = lit is not None and lit != key
    attrs = (f' data-thread="{key}" data-fio="{key}" data-lk="{key}" tabindex="0" role="button" '
             f'aria-pressed="false" aria-label="{title}"') if interactive else ""
    out = [f'<g{attrs} class="mj08-route{" mj08-dim" if dim else ""}{" mj08-lit" if lit == key else ""}">']
    for p0, p1, bow, arrow, dash in arcs:
        d, c = _q(p0, p1, bow)
        kw = {"stroke_dasharray": "5 4"} if dash else {}
        out.append(S.path(d, fill="none", stroke=tone, stroke_width=2, class_="mj08-rhumb", **kw))
        if interactive:
            out.append(S.path(d, fill="none", stroke="transparent", stroke_width=21))
        if arrow:
            out.append(_head(c, p1, tone))
    out.append(port(*pin, tone))
    t, dx, dy, anchor = lab
    a0, a1, bow = arcs[0][0], arcs[0][1], arcs[0][2]
    c = ((a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2 - bow)
    lx, ly = _at(a0, c, a1, t)
    out.append(label(lx + dx, ly + dy, title, kind="gloss", tone=tone, anchor=anchor))
    out.append("</g>")
    return out


def chart(portrait, variant, lit=None, interactive=True):
    """Carta atlântica sobre a costa Natural Earth (mj05_circuito.Map). Só aparecem lugares que a aula nomeia:
    Castela, Santo Domingo, Nova Espanha (região, sombreada), Peru/Lima. As rotas são arcos esquemáticos
    abaulados para norte; a de Lima atravessa o istmo a tracejado, não por terra."""
    if portrait:
        width, height = 350, 385
        M = Map(width, height, [(-122, 0), (-99, 28), (-70, 128), (-5, 308), (15, 350)], [(48, 52), (-20, 368)], 1)
        rose = (262, 352)
    else:
        width, height = 790, 305
        M = Map(width, height, [(-120, 0), (-99, 67), (-70, 237), (-5, 640), (15, 790)], [(50, 14), (-20, 300)], 1)
        rose = (700, 250)
    madrid, mexico = M.xy(-4, 40), M.xy(-102, 23)
    domingo, lima = M.xy(-69.9, 18.5), M.xy(-77.0, -12.0)
    isth = M.xy(-80.5, 8.5)
    land = M.land(tol=.6, amin=10)
    out = [S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7),
           S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round"),
           S.path(M.land(only=("MEX",), tol=.4, amin=4), fill="var(--conc-wash)", stroke=S.CONC,
                  stroke_width=1.1, stroke_linejoin="round")]
    out.extend(compass(*rose))
    if portrait:
        bows = (50, 92, 26)
        out.append(label(madrid[0] - 8, madrid[1] - 24, "Castela", anchor="end"))
        out.append(label(4, 26, "Nova Espanha", tone=S.CONC))
        out.append(label(4, 44, "1524 · 1535", kind="date", size=15, tone=S.CONC))
        out.append(label(domingo[0] + 14, domingo[1] + 30, "Santo Domingo"))
        out.append(label(lima[0] + 12, lima[1] + 4, "Lima"))
        labs = ((.5, 0, -9, "middle"), (.58, 0, -9, "middle"), (.62, 6, 24, "middle"))
    else:
        bows = (46, 88, 22)
        out.append(label(640, 28, "Castela", anchor="end"))
        out.append(label(10, 34, "Nova Espanha", tone=S.CONC))
        out.append(label(10, 54, "1524 · 1535", kind="date", size=14, tone=S.CONC))
        out.append(label(domingo[0] - 12, domingo[1] + 5, "Santo Domingo", anchor="end"))
        out.append(label(lima[0] - 12, lima[1] + 4, "Lima", anchor="end"))
        labs = ((.5, 0, -9, "middle"), (.5, 0, -9, "middle"), (.6, 0, 26, "middle"))
    specs = (
        ("div", "Diversidade", [(madrid, domingo, bows[0], True, False)], domingo, labs[0], S.DIF),
        ("mut", "Mutabilidade", [(madrid, mexico, bows[1], True, False)], mexico, labs[1], S.CONC),
        ("dis", "Distância", [(madrid, isth, bows[2], False, False), (isth, lima, -14, True, True)],
         lima, labs[2], S.CONC),
    )
    for key, title, arcs, pin, lab, tone in specs:
        out.extend(route(key, title, arcs, pin, lab, tone, lit, interactive))
    out.append(port(*madrid))
    return S.svg(width, height, "Carta atlântica do Direito indiano", out).replace('role="img"', 'role="group"').replace('">', '"><desc>Madrid, ponto de partida das três rotas (Diversidade, Mutabilidade, Distância).</desc>', 1)


def lock(state):
    left, right = 65, 128
    chamber = (92, 65, 128)[state - 1]
    out = [
        path("M20,122 H99 L114,165 H253 L268,179 H360", S.INK),
        label(20, 37, "Lei peninsular"),
        label(360, 107, "Fato indiano", anchor="end"),
    ]
    for start, end, top, bottom in ((20, 103, left, 120), (106, 258, chamber, 163), (261, 360, right, 177)):
        out.append(line(start, top, end, top, S.DIF, 2))
        for x in range(start + 13, end - 8, 16):
            out.append(line(x, top + 7, x, bottom - 4, S.MUTED, .5))
    out += [
        line(104, 148 if state == 2 else 165, 104, 74 if state == 2 else 52, S.INK, 2),
        line(260, 158 if state == 3 else 176, 260, 156 if state == 3 else 99, S.INK, 2),
    ]
    note = ("O desnível", "Ordem retida", "Decisão no lugar")[state - 1]
    if state == 2:
        out += [line(247, 65, 247, 128, S.CONC), line(241, 65, 253, 65, S.CONC),
                line(241, 128, 253, 128, S.CONC)]
    out.append(label(190, 208, note, kind="gloss", anchor="middle"))
    return S.svg(380, 224, note, out)


def phases():
    width, height = 390, 223

    def at(year):
        return 25 + (year - 1500) * 1.13

    out = [line(at(1500), 57, at(1800), 57, S.MUTED)]
    for year in range(1500, 1801, 10):
        x = at(year)
        out.append(line(x, 54, x, 62 if year % 50 else 67, S.MUTED))
    for year in (1500, 1570, 1614, 1750, 1800):
        x = at(year)
        out.append(label(x, 41, str(year), kind="date", size=14, anchor="middle"))

    # 1570 is Góngora's endpoint. The other strokes show directions and
    # approximate periods, with unstopped ends where Tau gives no cutoff.
    for start, stop, y, word, color in (
        (1500, 1570, 95, "Fundação", S.INK),
        (1560, 1700, 143, "Consolidação", S.DIF),
        (1750, 1800, 191, "Pressão uniformizadora", S.CONC),
    ):
        x0, x1 = at(start), at(stop)
        out.append(line(x0, y, x1, y, color, 2))
        if stop == 1570:
            out += [line(x1, 67, x1, y, S.MUTED, .5), port(x1, y, color)]
            out.append(label(x0, y+21, word, kind="gloss"))
        elif start == 1560:
            x = at(1614)
            out += [line(x, 65, x, y, S.MUTED, .5), port(x, y, color)]
            out.append(label(x0, y+21, word, kind="gloss"))
        else:
            out.append(label(x1, y+21, word, kind="gloss", anchor="end"))
    return S.svg(width, height, "Pauta dos três momentos do casuísmo indiano", out)


def ordinances():
    out = [line(29, 47, 311, 47, S.DIF, 2),
           label(170, 31, "Lei comum aos reinos", kind="gloss", anchor="middle")]
    for center, name in ((63, "Sevilha"), (170, "Vizcaya"), (277, "Galícia")):
        out += [line(center, 50, center, 76, S.MUTED),
                port(center, 47, S.DIF, 3),
                line(center-33, 76, center+33, 76),
                label(center, 101, name, anchor="middle")]
    return S.svg(340, 112, "Uma lei de alcance geral e três âmbitos locais", out)


def changes():
    out = [line(31, 44, 309, 44, S.MUTED),
           line(31, 38, 31, 50, S.MUTED), line(309, 38, 309, 50, S.MUTED),
           label(170, 29, "15 anos na Nova Espanha", kind="gloss", anchor="middle")]
    for x, direction in ((139, 1), (170, -1), (201, 1)):
        out += [line(x, 70, x, 94, S.CONC, 2),
                path(f"M{x-4},{82+direction*7} L{x},{82+direction*12} l4,{-direction*5}", S.CONC, 1.5)]
    out.append(label(170, 119, "3 mudanças de governo", kind="gloss", anchor="middle"))
    return S.svg(340, 132, "Contagem das mudanças descritas por Mendoza, sem datas individuais", out)


def viewpoints():
    out = [
        port(34, 71), port(205, 124),
        line(34, 71, 302, 87, S.MUTED),
        line(205, 124, 302, 87, S.DIF, 2),
        path("M250,106 l16,-8 11,3 25,-14 13,9 20,1", S.INK),
        label(30, 52, "Gabinete", kind="gloss"),
        label(201, 148, "Visita", kind="gloss", anchor="middle"),
        label(309, 69, "A terra", kind="gloss", anchor="middle"),
    ]
    return S.svg(350, 159, "A mesma terra vista de perto e de longe", out)


def build(params):
    mode = params["mode"]
    if mode == "hero":
        return chart(params.get("portrait", False), params.get("variant", "travessia")), []
    if mode == "rumo":
        return chart(params.get("portrait", False), "travessia", lit=params["route"], interactive=False), []
    if mode == "eclusa":
        return lock(params["state"]), []
    if mode == "pauta":
        return phases(), []
    return {"ordenancas": ordinances, "mudancas": changes, "vista": viewpoints}[mode](), []
