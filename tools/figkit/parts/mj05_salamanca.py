"""Prancha de reconstrução escolar e disputa de competências em Salamanca (Cap. 4).

Object: a scholar's reconstruction plate comparing the physical scale and immediate
pragmatic reach of Domingo de Soto's Latin multi-volume De iustitia et iure (1556),
Tomás de Mercado's Castilian Tratos y contratos (1569) alongside Azpilcueta's Manual,
and the competence arcs of Vitoria, Cano (1563) and Azpilcueta (1569).
"""
from . import svg as S


def _soto():
    w, h = 520, 310
    # Tall axonometric folio stack (3 thick in-folio volumes)
    out = [
        S.text(26, 30, "DOMINGO DE SOTO · DE IUSTITIA ET IURE (1556)", size=12, family=S.SANS, fill=S.INK, weight="600"),
        S.line(26, 250, 494, 250, stroke=S.GRID, stroke_width=1.0),
    ]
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
        S.text(248, 102, "Tratado latino em vários volumes", size=12.5, family=S.SERIF, fill=S.INK),
        S.text(248, 124, "usura, contratos, câmbios e simonia", size=12, family=S.SERIF, font_style="italic", fill=S.INK2),
        S.text(248, 156, "móvel prático na origem,", size=12.5, family=S.SERIF, fill=S.CONC),
        S.text(248, 176, "mas erudição cara e mediada", size=12.5, family=S.SERIF, font_style="italic", fill=S.CONC),
        S.text(248, 212, "inadequado ao uso direto mercantil", size=12, family=S.SERIF, fill=S.INK),
        S.text(26, 282, "Salamanca · Andrés Portonaris · 1556 · in-fólio", size=12, family=S.MONO, fill=S.MUTED),
    ]
    return S.svg(w, h, "Volumes in-fólio de Domingo de Soto (1556)", out)


def _mercado():
    w, h = 520, 310
    # Two small pocket-scale volumes side by side on the shelf line (compact vs tall folio ghost)
    out = [
        S.text(26, 30, "TOMÁS DE MERCADO (1569) · MARTÍN DE AZPILCUETA", size=12, family=S.SANS, fill=S.DIF, weight="600"),
        S.line(26, 250, 494, 250, stroke=S.GRID, stroke_width=1.0),
        # Ghost outline of Soto's tall folio for scale comparison
        S.path("M54,68 L112,68 L112,250 L54,250 Z", fill="none", stroke=S.MUTED, stroke_width=1.0, stroke_dasharray="4 3"),
        S.text(83, 58, "Soto (fólio)", size=12, family=S.MONO, fill=S.MUTED, anchor="middle"),
        # Mercado compact octavo/quarto book in blue
        S.path("M134,152 L176,152 L176,250 L134,250 Z", fill=S.PAPER, stroke=S.DIF, stroke_width=2.0),
        S.path("M134,152 L146,140 L188,140 L176,152 Z", fill=S.PAPER2, stroke=S.DIF, stroke_width=1.2),
        S.path("M176,152 L188,140 L188,238 L176,250 Z", fill=S.PAPER2, stroke=S.DIF, stroke_width=1.2),
        # Azpilcueta Manual beside it
        S.path("M196,164 L230,164 L230,250 L196,250 Z", fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
        S.path("M196,164 L206,154 L240,154 L230,164 Z", fill=S.PAPER2, stroke=S.DIF, stroke_width=1.1),
        # Direct pragmatic lines to user
        S.text(252, 102, "Tratos y contratos de mercaderes", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.text(252, 122, "castelhano · pedido de Sevilha", size=12, family=S.SERIF, fill=S.INK),
        S.text(252, 156, "Manual de confessores (Azpilcueta)", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.text(252, 176, "acesso imediato · várias edições", size=12, family=S.SERIF, fill=S.INK2),
        S.text(252, 212, "ferramenta direta para o caso", size=12, family=S.SERIF, fill=S.DIF),
        S.text(26, 282, "Impresso em Salamanca (1569) · formato portátil e vernacular", size=12, family=S.MONO, fill=S.DIF),
    ]
    return S.svg(w, h, "Guias portáteis de Tomás de Mercado e Martín de Azpilcueta", out)


def _disputa():
    w, h = 520, 310
    # Concentric competence arcs: Vitoria wide, Cano 3 tiers, Azpilcueta orange counter-limit
    cx, cy = 148, 232
    out = [
        S.text(26, 30, "BATALHA DAS DISCIPLINAS · QUEM DECIDE O CERTO?", size=12, family=S.SANS, fill=S.INK, weight="600"),
        S.line(26, cy, 494, cy, stroke=S.GRID, stroke_width=1.0),
        # Vitoria's sweeping theological arc (blue outer arc)
        S.path(f"M{cx-114},{cy} A114,114 0 0 1 {cx+114},{cy}", fill="none", stroke=S.DIF, stroke_width=2.2),
        S.circle(cx, cy - 114, 4.2, fill=S.DIF, stroke=S.DIF, stroke_width=1.4),
        # Cano's middle arc (1563)
        S.path(f"M{cx-80},{cy} A80,80 0 0 1 {cx+80},{cy}", fill="none", stroke=S.INK2, stroke_width=1.5),
        S.circle(cx, cy - 80, 3.8, fill=S.PAPER, stroke=S.INK2, stroke_width=1.4),
        # Azpilcueta's orange limit arc (1569): canon/civil law boundary
        S.path(f"M{cx-46},{cy} A46,46 0 0 1 {cx+46},{cy}", fill="none", stroke=S.CONC, stroke_width=2.2),
        S.circle(cx, cy - 46, 4.0, fill=S.CONC, stroke=S.CONC, stroke_width=1.4),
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


def build(params):
    mode = params.get("mode", "soto")
    if mode == "mercado":
        return _mercado(), []
    if mode == "disputa":
        return _disputa(), []
    return _soto(), []
