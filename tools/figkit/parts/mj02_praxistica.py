"""Crise da opinio communis, praxística, estante de géneros e fontes plurais (§§17–18).

mode:
  crise (state=1..3): mutação da opinio communis -> três saídas -> nacionalização no foro.
  estante: prancha dos 5 géneros literários dos sécs. XVII–XVIII diante da síntese sistemática.
  fontes: prancha final do rei árbitro e da pluralidade resistente.
"""
from . import svg as S


def line(x1, y1, x2, y2, tone=S.INK, weight=1, **kw):
    return S.line(x1, y1, x2, y2, stroke=tone, stroke_width=weight, **kw)


def path(d, tone=S.INK, weight=1, **kw):
    return S.path(d, fill="none", stroke=tone, stroke_width=weight, **kw)


def label(x, y, value, *, kind="place", tone=S.INK, anchor=None, size=14.6):
    family = {"place": S.SANS, "gloss": S.SERIF, "date": S.MONO}[kind]
    return S.text(
        x, y, value, size=size, family=family, fill=tone, anchor=anchor,
        font_style="italic" if kind == "gloss" else None,
        weight="600" if kind == "place" and size >= 15 else None,
    )


def port(x, y, tone=S.INK, radius=4.5, filled=False):
    return S.circle(x, y, radius, fill=tone if filled else S.PAPER, stroke=tone, stroke_width=1.6)


def crise(state):
    """3-step sequence for §17.2–17.4."""
    w, h = 400, 250
    out = []
    if state == 1:
        # Quantitative Aristotle vs Qualitative Cefalo
        out += [
            label(24, 17, "Opinio communis · Aristóteles → Cêfalo", kind="gloss", size=14.6),
            line(24, 72, 165, 72, S.DIF, 1.8),
            *[port(36 + i * 24, 72, S.DIF, 4, filled=True) for i in range(6)],
            label(24, 98, "maioria contada (id quod plerumque)", kind="gloss", size=14.6, tone=S.INK2),
            # Qualitative split
            line(220, 72, 242, 72, S.MUTED, 1.2),
            path("M242,72 Q278,48 372,48", S.CONC, 2),
            path("M242,72 Q278,142 372,142", S.CONC, 2),
            port(372, 48, S.CONC, 5),
            port(372, 142, S.CONC, 5),
            label(372, 38, "graviores auctores", kind="gloss", anchor="end", size=14.6, tone=S.CONC),
            label(372, 164, "comuns contra comuns", kind="gloss", anchor="end", size=14.6, tone=S.CONC),
            label(200, 212, "Cortes de 1619 · Cevallos · arbítrio", kind="date", anchor="middle", size=14.6, tone=S.INK2),
        ]
    elif state == 2:
        # Three responses to insecurity
        out += [
            label(24, 32, "Três respostas pela segurança", size=15),
            # 1. Authentic interpretation + Assentos
            line(24, 76, 360, 76, S.DIF, 2),
            port(36, 76, S.DIF, 4.5),
            port(360, 76, S.DIF, 4.5, filled=True),
            label(48, 66, "Interpretação autêntica · Assentos (V,58,1)", size=14.6, tone=S.DIF),
            # 2. Teaching reform (insufficient)
            line(24, 130, 258, 130, S.CONC, 2),
            line(258, 118, 258, 142, S.CONC, 2.4),
            port(36, 130, S.CONC, 4.5),
            label(48, 120, "Reforma de D. João III (2–3 doutores)", size=14.6, tone=S.CONC),
            label(270, 134, "sem dialética", kind="gloss", size=14.6, tone=S.CONC),
            # 3. Praxistica
            line(24, 184, 360, 184, S.DIF, 2.4),
            port(36, 184, S.DIF, 4.5),
            port(360, 184, S.DIF, 5, filled=True),
            label(48, 174, "Praxística · precedentes dos tribunais", size=14.6, tone=S.DIF),
            label(200, 224, "Coing · Mendes de Castro (1619)", kind="date", anchor="middle", size=14.6, tone=S.INK2),
        ]
    else:
        # Daily nationalization in the forum
        out += [
            label(24, 34, "Nacionalização prática no foro", size=15),
            path("M32,88 Q135,54 238,96 T368,96", S.DIF, 2.2),
            path("M32,146 Q135,180 238,138 T368,138", S.INK2, 1.8),
            port(32, 88, S.DIF, 4.5),
            port(32, 146, S.INK2, 4.5),
            port(368, 117, S.DIF, 5.5, filled=True),
            line(238, 96, 368, 117, S.DIF, 2),
            line(238, 138, 368, 117, S.DIF, 2),
            label(32, 70, "Ordenações", size=14.6, tone=S.DIF),
            label(32, 170, "Direito romano", size=14.6, tone=S.INK2),
            label(368, 88, "ius quasi moribus", kind="gloss", anchor="end", size=14.6, tone=S.DIF),
            label(368, 158, "constitutum", kind="gloss", anchor="end", size=14.6, tone=S.DIF),
            label(200, 222, "António da Gama · séc. XVII–XIX", kind="date", anchor="middle", size=14.6, tone=S.INK2),
        ]
    return S.svg(w, h, f"Crise e praxística — passo {state}", out)


def estante(portrait=False):
    """Scholar's shelf of the 5 genres of 17th-18th c. literature vs 19th-c. system (§17.5)."""
    genres = [
        ("Comentários", "Pegas (14 t.)", 122, S.INK2),
        ("Decisiones", "Cabedo · Castro", 98, S.DIF),
        ("Práticas", "Mendes de Castro", 88, S.DIF),
        ("Tratados", "Antunes Portugal", 82, S.INK),
        ("Repertórios", "A–Z · Nunes de Leão", 106, S.CONC),
    ]
    if portrait:
        w, h = 350, 395
        out = [
            line(26, 44, 26, 350, S.INK, 1.6),
            label(36, 26, "ESTANTE PRAXÍSTICA · SÉCS. XVII–XVIII", kind="date", size=14.6, tone=S.INK2),
        ]
        for idx, (name, auth, length, tone) in enumerate(genres):
            y = 68 + idx * 44
            out += [
                line(26, y, 26 + length * 1.4, y, tone, 2.8),
                port(26 + length * 1.4, y, tone, 4),
                label(40, y - 10, f"{name} · {auth}", size=14.6, tone=tone),
            ]
        out += [
            line(20, 298, 330, 298, S.MUTED, 1, stroke_dasharray="4 4"),
            label(26, 320, "séc. XIX · síntese sistemática", kind="gloss", size=14.6, tone=S.DIF),
            line(26, 340, 290, 340, S.DIF, 2.4),
            port(290, 340, S.DIF, 5, filled=True),
            label(26, 366, "tudo no seu lugar (axiomas e regime)", kind="gloss", size=14.6, tone=S.INK2),
        ]
        return S.svg(w, h, "Géneros da literatura jurídica seiscentista e setecentista", out)

    w, h = 820, 268
    shelf_y = 194
    out = [
        line(24, shelf_y, 796, shelf_y, S.INK, 1.5),
        label(24, 28, "PRÁTICA JURÍDICA ANALÍTICA · SÉCS. XVII–XVIII", kind="date", size=14.6, tone=S.INK2),
        label(796, 28, "SÉC. XIX · SÍNTESE", kind="date", anchor="end", size=14.6, tone=S.DIF),
    ]
    xs = [64, 178, 294, 410, 526]
    for x, (name, auth, height_v, tone) in zip(xs, genres):
        top_y = shelf_y - height_v
        # Open engraved volume silhouettes (hairline spines + bands, never filled boxes)
        out += [
            line(x, shelf_y, x, top_y, tone, 2.3),
            line(x + 16, shelf_y, x + 16, top_y + 7, S.MUTED, 1),
            line(x, top_y, x + 16, top_y + 7, tone, 1.1),
            port(x, top_y, tone, 4),
            label(x + 4, shelf_y + 22, name, anchor="middle", size=14.6, tone=tone),
            label(x + 4, shelf_y + 44, auth, kind="gloss", anchor="middle", size=14.6, tone=S.INK2),
        ]
        if name == "Comentários":
            # 14 tomes of Pegas shown as fine spine cluster
            for dx in (5, 10, 21, 26):
                out.append(line(x + dx, shelf_y, x + dx, top_y + 10, S.GRID, 1))
        elif name == "Repertórios":
            # A-Z index ticks on the open spine
            for ty in range(top_y + 20, shelf_y - 12, 18):
                out.append(line(x, ty, x + 9, ty, tone, 1))
    # Vertical historical threshold before 19th-c. systematic work
    out += [
        line(616, 44, 616, 228, S.MUTED, 1.1, stroke_dasharray="4 4"),
        line(654, shelf_y, 654, 64, S.DIF, 2.5),
        port(654, 64, S.DIF, 5, filled=True),
        line(654, 96, 774, 96, S.DIF, 1.2),
        line(654, 128, 756, 128, S.DIF, 1.2),
        line(654, 160, 740, 160, S.DIF, 1.2),
        label(718, shelf_y + 22, "Obra sistemática", anchor="middle", size=14.6, tone=S.DIF),
        label(718, shelf_y + 44, "tudo no seu lugar", kind="gloss", anchor="middle", size=14.6, tone=S.INK2),
    ]
    return S.svg(w, h, "Estante dos cinco géneros literários e a viragem sistemática", out)


def fontes(portrait=False):
    """Closing plate (§18): Rei árbitro and Ordenações vs 3 enduring plural sources."""
    if portrait:
        w, h = 350, 390
        out = [
            line(175, 42, 175, 220, S.DIF, 2.4),
            port(175, 42, S.DIF, 5, filled=True),
            label(175, 26, "Rei árbitro · Ordenações (Livs. I–V)", anchor="middle", size=14.6, tone=S.DIF),
            label(175, 240, "Forais (1497–1520) · Regimento (1502)", kind="date", anchor="middle", size=14.6, tone=S.INK2),
            line(26, 258, 324, 258, S.GRID, 1),
        ]
        spheres = [
            (288, "Costumes", "consentimento · prescrição · racionalidade", S.INK),
            (330, "Direito comum", "defesa contra o imperialismo doutrinal", S.CONC),
            (372, "Direito da Igreja", "foro eclesiástico · concordatas", S.DIF),
        ]
        for y, nm, sub, tone in spheres:
            out += [port(32, y, tone, 4.5), label(46, y - 4, nm, size=14.6, tone=tone),
                    label(46, y + 14, sub, kind="gloss", size=14.6, tone=S.INK2)]
        return S.svg(w, h, "O rei árbitro e as fontes que resistem", out)

    w, h = 820, 268
    cx = 410
    out = [
        # Center vertical spine: Rei árbitro & 5 books of the Ordenações
        line(cx, 54, cx, 210, S.DIF, 2.5),
        port(cx, 54, S.DIF, 5.5, filled=True),
        label(cx, 34, "Rei árbitro · Ordenações (Afonsinas → Manuelinas → Filipinas)", anchor="middle", size=15, tone=S.DIF),
        label(cx, 238, "Liv. I Administração · II Privilegiados · III Processo · IV Civil · V Penal", kind="date", anchor="middle", size=14.6, tone=S.INK2),
    ]
    books_y = [82, 112, 142, 172, 202]
    for idx, y in enumerate(books_y, 1):
        out.append(line(cx - 8, y, cx + 8, y, S.DIF, 1.4))
    # Left enduring sphere: Costumes
    out += [
        path(f"M{cx-16},112 Q240,94 64,94", S.INK, 1.8),
        port(64, 94, S.INK, 5),
        label(40, 74, "Costumes", size=15.5, tone=S.INK),
        label(40, 122, "consentimento · prescrição · racionalidade", kind="gloss", size=14.6, tone=S.INK2),
        # Lower-left: Direito comum
        path(f"M{cx-16},172 Q240,188 64,188", S.CONC, 1.8),
        port(64, 188, S.CONC, 5),
        label(40, 172, "Direito comum", size=15.5, tone=S.CONC),
        label(40, 212, "contra o «imperialismo» romanístico", kind="gloss", size=14.6, tone=S.INK2),
    ]
    # Right enduring sphere: Direito da Igreja + Forais
    out += [
        path(f"M{cx+16},112 Q580,94 756,94", S.DIF, 1.8),
        port(756, 94, S.DIF, 5),
        label(780, 74, "Direito da Igreja", anchor="end", size=15.5, tone=S.DIF),
        label(780, 122, "cânones · foro eclesiástico · concordatas", kind="gloss", anchor="end", size=14.6, tone=S.INK2),
        path(f"M{cx+16},172 Q580,188 756,188", S.INK2, 1.6, stroke_dasharray="4 3"),
        port(756, 188, S.INK2, 4.5),
        label(780, 172, "Direito local", anchor="end", size=15.5, tone=S.INK2),
        label(780, 212, "Regimento 1502 · reforma dos forais (1520)", kind="gloss", anchor="end", size=14.6, tone=S.INK2),
    ]
    return S.svg(w, h, "O rei árbitro e a pluralidade das fontes", out)


def build(params):
    mode = params["mode"]
    if mode == "crise":
        return crise(params["state"]), []
    if mode == "estante":
        return estante(params.get("portrait", False)), []
    if mode == "fontes":
        return fontes(params.get("portrait", False)), []
    raise ValueError(f"unknown mj02_praxistica mode {mode!r}")
