"""Prancha de reconstrução escolar e disputa de competências em Salamanca (Cap. 4).

Object: a scholar's reconstruction plate comparing the physical scale and immediate
pragmatic reach of Domingo de Soto's Latin multi-volume De iustitia et iure (1556),
Tomás de Mercado's Castilian Tratos y contratos (1569) alongside Azpilcueta's Manual,
and the competence arcs of Vitoria, Cano (1563) and Azpilcueta (1569).
"""
from . import svg as S


def _soto_shapes(xe=494):
    out = [S.line(26, 250, xe, 250, stroke=S.GRID, stroke_width=1.0)]
    # Draw 3 tall stacked folio volumes standing upright on the shelf line (x=76..196)
    for idx, x0 in enumerate((76, 118, 160)):
        out += [
            S.path(f"M{x0},68 L{x0+34},68 L{x0+34},250 L{x0},250 Z", fill=S.PAPER, stroke=S.INK, stroke_width=1.5),
            S.path(f"M{x0},68 L{x0+14},54 L{x0+48},54 L{x0+34},68 Z", fill=S.PAPER2, stroke=S.INK2, stroke_width=1.1),
            S.path(f"M{x0+34},68 L{x0+48},54 L{x0+48},236 L{x0+34},250 Z", fill=S.PAPER2, stroke=S.INK2, stroke_width=1.1),
            *S.hatch(x0 + 4, 88, 26, 146, step=12, stroke=S.GRID, stroke_width=0.8),
        ]
    # Orange T-mark indicating barrier to immediate merchant use
    out += [
        S.line(232, 92, 232, 232, stroke=S.CONC, stroke_width=2.0),
        S.line(222, 92, 242, 92, stroke=S.CONC, stroke_width=1.8),
        S.line(222, 232, 242, 232, stroke=S.CONC, stroke_width=1.8),
    ]
    return out


def _soto():
    w, h = 520, 310
    out = [S.text(26, 30, "DOMINGO DE SOTO · DE IUSTITIA ET IURE (1556)", size=12, family=S.SANS, fill=S.INK, weight="600")]
    out += _soto_shapes()
    out += [
        S.text(248, 102, "Tratado latino em vários volumes", size=12.5, family=S.SERIF, fill=S.INK),
        S.text(248, 124, "usura, contratos, câmbios e simonia", size=12, family=S.SERIF, font_style="italic", fill=S.INK2),
        S.text(248, 156, "móvel prático na origem,", size=12.5, family=S.SERIF, fill=S.CONC),
        S.text(248, 176, "mas erudição cara e mediada", size=12.5, family=S.SERIF, font_style="italic", fill=S.CONC),
        S.text(248, 212, "inadequado ao uso direto mercantil", size=12, family=S.SERIF, fill=S.INK),
        S.text(26, 282, "Salamanca · Andrés Portonaris · 1556 · in-fólio", size=12, family=S.MONO, fill=S.MUTED),
    ]
    return S.svg(w, h, "Volumes in-fólio de Domingo de Soto (1556)", out)


def _mercado_shapes(xe=494, label=False):
    # Two small pocket-scale volumes side by side on the shelf line (compact vs tall folio ghost)
    out = [
        S.line(26, 250, xe, 250, stroke=S.GRID, stroke_width=1.0),
        # Ghost outline of Soto's tall folio for scale comparison
        S.path("M54,68 L112,68 L112,250 L54,250 Z", fill="none", stroke=S.MUTED, stroke_width=1.0, stroke_dasharray="4 3"),
        # Mercado compact octavo/quarto book in blue
        S.path("M134,152 L176,152 L176,250 L134,250 Z", fill=S.PAPER, stroke=S.DIF, stroke_width=2.0),
        S.path("M134,152 L146,140 L188,140 L176,152 Z", fill=S.PAPER2, stroke=S.DIF, stroke_width=1.2),
        S.path("M176,152 L188,140 L188,238 L176,250 Z", fill=S.PAPER2, stroke=S.DIF, stroke_width=1.2),
        # Azpilcueta Manual beside it
        S.path("M196,164 L230,164 L230,250 L196,250 Z", fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
        S.path("M196,164 L206,154 L240,154 L230,164 Z", fill=S.PAPER2, stroke=S.DIF, stroke_width=1.1),
    ]
    return out


def _mercado():
    w, h = 520, 310
    out = [S.text(26, 30, "TOMÁS DE MERCADO (1569) · MARTÍN DE AZPILCUETA", size=12, family=S.SANS, fill=S.DIF, weight="600"),
           S.text(83, 58, "Soto (fólio)", size=12, family=S.MONO, fill=S.MUTED, anchor="middle")]
    out += _mercado_shapes()
    out += [
        # Direct pragmatic lines to user
        S.text(252, 102, "Tratos y contratos de mercaderes", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.text(252, 122, "castelhano · pedido de Sevilha", size=12, family=S.SERIF, fill=S.INK),
        S.text(252, 156, "Manual de confessores (Azpilcueta)", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.text(252, 176, "acesso imediato · várias edições", size=12, family=S.SERIF, fill=S.INK2),
        S.text(252, 212, "ferramenta direta para o caso", size=12, family=S.SERIF, fill=S.DIF),
        S.text(26, 282, "Impresso em Salamanca (1569) · formato portátil e vernacular", size=12, family=S.MONO, fill=S.DIF),
    ]
    return S.svg(w, h, "Guias portáteis de Tomás de Mercado e Martín de Azpilcueta", out)


def _disputa_shapes(cx, cy, x0=26, xe=None):
    # Concentric competence arcs: Vitoria wide, Cano 3 tiers, Azpilcueta orange counter-limit
    xe = xe or (334 if cx < 200 else 494)
    out = [
        S.line(x0, cy, xe, cy, stroke=S.GRID, stroke_width=1.0),
        # Vitoria's sweeping theological arc (blue outer arc)
        S.path(f"M{cx-114},{cy} A114,114 0 0 1 {cx+114},{cy}", fill="none", stroke=S.DIF, stroke_width=2.2),
        S.circle(cx, cy - 114, 4.2, fill=S.DIF, stroke=S.DIF, stroke_width=1.4),
        # Cano's middle arc (1563)
        S.path(f"M{cx-80},{cy} A80,80 0 0 1 {cx+80},{cy}", fill="none", stroke=S.INK2, stroke_width=1.5),
        S.circle(cx, cy - 80, 3.8, fill=S.PAPER, stroke=S.INK2, stroke_width=1.4),
        # Azpilcueta's orange limit arc (1569): canon/civil law boundary
        S.path(f"M{cx-46},{cy} A46,46 0 0 1 {cx+46},{cy}", fill="none", stroke=S.CONC, stroke_width=2.2),
        S.circle(cx, cy - 46, 4.0, fill=S.CONC, stroke=S.CONC, stroke_width=1.4),
    ]
    return out


def _disputa():
    w, h = 520, 310
    cx, cy = 148, 232
    out = [S.text(26, 30, "BATALHA DAS DISCIPLINAS · QUEM DECIDE O CERTO?", size=12, family=S.SANS, fill=S.INK, weight="600")]
    out += _disputa_shapes(cx, cy, xe=494)
    out += [
        # Direct labels on the right
        S.line(cx, cy - 114, 274, 102, stroke=S.MUTED, stroke_width=0.9),
        S.text(282, 98, "Vitoria · Soto · Suárez", size=12, family=S.SANS, fill=S.DIF, weight="600"),
        S.text(282, 116, "ofício teológico abrangente", size=12, family=S.SERIF, font_style="italic", fill=S.INK2),
        S.line(cx, cy - 80, 274, 146, stroke=S.MUTED, stroke_width=0.9),
        S.text(282, 144, "Melchior Cano (1563)", size=12, family=S.SANS, fill=S.INK),
        S.text(282, 162, "juristas só em moribus ecclesiae", size=12, family=S.SERIF, font_style="italic", fill=S.INK2),
        S.line(cx, cy - 46, 274, 186, stroke=S.CONC, stroke_width=0.9),
        S.text(282, 192, "Azpilcueta (1569) · limite", size=12, family=S.SANS, fill=S.CONC, weight="600"),
        S.text(282, 210, "contratos exigem saber as leis", size=12, family=S.SERIF, font_style="italic", fill=S.CONC),
        S.text(26, 282, "Relectio (1539) · De locis theologicis (1563) · Commentarii (1569)", size=12, family=S.MONO, fill=S.MUTED),
    ]
    return S.svg(w, h, "Disputa de competências entre teólogos e canonistas em Salamanca", out)


def _g(dy, shapes):
    return [f'<g transform="translate(0,{dy})">'] + shapes + ['</g>']


def _portrait(mode):
    """Layout vertical para celular (viewBox 350): a ilustração da prancha em cima, os rótulos empilhados
    embaixo em corpo >= 12 (o rótulo único do desktop, a 520 de largura, caía a ~8 px no celular)."""
    w = 350
    hd = lambda y, v, c: S.text(16, y, v, size=13, family=S.SANS, fill=c, weight="600")
    sr = lambda y, v, c=S.INK, it=False: S.text(16, y, v, size=13.5, family=S.SERIF, fill=c, **({"font_style": "italic"} if it else {}))
    mo = lambda y, v, c: S.text(16, y, v, size=12, family=S.MONO, fill=c)
    if mode == "mercado":
        out = [hd(26, "TOMÁS DE MERCADO (1569)", S.DIF), hd(44, "MARTÍN DE AZPILCUETA", S.DIF)]
        out += _g(22, _mercado_shapes(334))
        out += [S.text(83, 80, "Soto (fólio)", size=12, family=S.MONO, fill=S.MUTED, anchor="middle"),
                sr(306, "Tratos y contratos de mercaderes", S.DIF, True), sr(328, "castelhano · pedido de Sevilha"),
                sr(358, "Manual de confessores (Azpilcueta)", S.DIF, True), sr(380, "acesso imediato · várias edições", S.INK2),
                sr(410, "ferramenta direta para o caso", S.DIF),
                mo(446, "Impresso em Salamanca (1569)", S.DIF), mo(464, "formato portátil e vernacular", S.DIF)]
        return S.svg(w, 480, "Guias portáteis de Tomás de Mercado e Martín de Azpilcueta", out)
    if mode == "disputa":
        cx, cy = 175, 214
        out = [hd(26, "BATALHA DAS DISCIPLINAS", S.INK), hd(44, "QUEM DECIDE O CERTO?", S.INK)]
        out += _disputa_shapes(cx, cy)
        for y, col, a, b, ia in ((256, S.DIF, "Vitoria · Soto · Suárez", "ofício teológico abrangente", S.INK2),
                                 (308, S.INK2, "Melchior Cano (1563)", "juristas só em moribus ecclesiae", S.INK2),
                                 (360, S.CONC, "Azpilcueta (1569) · limite", "contratos exigem saber as leis", S.CONC)):
            out += [S.line(16, y - 5, 32, y - 5, stroke=col, stroke_width=2.2),
                    S.text(42, y, a, size=13, family=S.SANS, fill=col if col != S.INK2 else S.INK, weight="600"),
                    S.text(42, y + 20, b, size=13, family=S.SERIF, font_style="italic", fill=ia)]
        out += [mo(414, "Relectio (1539) · De locis theologicis", S.MUTED), mo(432, "(1563) · Commentarii (1569)", S.MUTED)]
        return S.svg(w, 448, "Disputa de competências entre teólogos e canonistas em Salamanca", out)
    out = [hd(26, "DOMINGO DE SOTO", S.INK), hd(44, "DE IUSTITIA ET IURE (1556)", S.INK)]
    out += _g(22, _soto_shapes(334))
    out += [sr(306, "Tratado latino em vários volumes"), sr(328, "usura, contratos, câmbios e simonia", S.INK2, True),
            sr(358, "móvel prático na origem,", S.CONC), sr(380, "mas erudição cara e mediada", S.CONC, True),
            sr(410, "inadequado ao uso direto mercantil"),
            mo(446, "Salamanca · Andrés Portonaris", S.MUTED), mo(464, "1556 · in-fólio", S.MUTED)]
    return S.svg(w, 480, "Volumes in-fólio de Domingo de Soto (1556)", out)


def build(params):
    mode = params.get("mode", "soto")
    if params.get("portrait"):
        return _portrait(mode), []
    if mode == "mercado":
        return _mercado(), []
    if mode == "disputa":
        return _disputa(), []
    return _soto(), []
