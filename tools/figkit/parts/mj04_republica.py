"""Árvore semântica em passos: de Peramàs à república de índios e à mestiçagem (Cap. 2).

Object: a branching semantic tree evolving over four scroll-driven states:
  state=1: Peramàs (Faenza, 1793) and Plato vs. pragmatic daily history (Melià)
  state=2: Classical república (Vitoria 1539, Las Casas, Levaggi)
  state=3: República perfeita -> república de índios vs. república de espanhóis
  state=4: Mestizaje limit (Matienzo, Santa Fe 1573) under Padroado / Consejo de Indias
"""
from . import svg as S


def build(params):
    state = int(params["state"])
    w, h = 400, 310
    out = []

    if state == 1:
        out += [
            # Retroactive utopian arc (orange dashed)
            S.path("M42,186 Q200,72 358,118", fill="none", stroke=S.CONC, stroke_width=2.0, stroke_dasharray="6 4"),
            S.circle(42, 186, 4.5, fill=S.INK, stroke=S.INK, stroke_width=1.5),
            S.circle(358, 118, 4.5, fill=S.CONC, stroke=S.CONC, stroke_width=1.5),
            S.text(200, 62, "releitura utópica pós-1756", size=13.8, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
            S.text(358, 96, "Peramàs · Faenza 1793", size=13.8, family=S.MONO, fill=S.CONC, anchor="end"),
            S.text(42, 208, "Platão · República", size=14.2, family=S.SERIF, font_style="italic", fill=S.CONC),
            # Real pragmatic line below (blue)
            S.line(42, 232, 358, 232, stroke=S.DIF, stroke_width=2.3),
            S.circle(146, 232, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
            S.circle(262, 232, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
            S.text(42, 254, "História pragmática dia a dia (Melià)", size=14.2, family=S.SANS, fill=S.DIF),
            S.text(42, 274, "inculturação · sem Morus nem Campanella", size=13.8, family=S.SERIF, font_style="italic", fill=S.INK2),
        ]
    elif state == 2:
        out += [
            # Root trunk -> classical república
            S.line(28, 214, 114, 214, stroke=S.DIF, stroke_width=2.2),
            S.line(114, 214, 114, 84, stroke=S.DIF, stroke_width=2.4),
            S.circle(28, 214, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
            S.circle(114, 148, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
            S.circle(114, 84, 5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
            S.text(28, 238, "Vitoria 1539 · Las Casas", size=13.8, family=S.MONO, fill=S.INK2),
            S.text(28, 258, "uso da razão · lei da natureza", size=13.8, family=S.SERIF, font_style="italic", fill=S.INK),
            S.text(130, 88, "REPÚBLICA (Levaggi)", size=14.2, family=S.SANS, fill=S.DIF, weight="600"),
            S.text(130, 110, "acepção clássica: sociedade política", size=13.8, family=S.SERIF, font_style="italic", fill=S.INK),
            S.line(114, 148, 356, 148, stroke=S.INK2, stroke_width=1.6),
            S.circle(356, 148, 4, fill=S.PAPER, stroke=S.INK2, stroke_width=1.6),
            S.text(130, 172, "regime municipal hispânico", size=13.8, family=S.SERIF, font_style="italic", fill=S.INK2),
        ]
    elif state == 3:
        out += [
            # Common arch overhead: Direito indiano / Coroa de Castela
            S.path("M36,64 Q200,24 364,64", fill="none", stroke=S.DIF, stroke_width=2.2),
            S.text(200, 32, "Direito indiano · Coroa de Castela", size=14.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            # Trunk descending cleanly before forking below labels
            S.line(200, 64, 200, 128, stroke=S.INK2, stroke_width=1.8),
            S.path("M200,128 Q148,138 112,170", fill="none", stroke=S.DIF, stroke_width=2.2),
            S.path("M200,128 Q256,138 302,170", fill="none", stroke=S.INK2, stroke_width=2.0),
            # Labels in open paper between arch (y<=64) and fork curves (y>=128), clear of x=200
            S.text(104, 108, "República de índios", size=13.8, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            S.text(302, 108, "República de espanhóis", size=13.8, family=S.SANS, fill=S.INK, anchor="middle"),
            # Heterogeneous twigs under república de índios vs single stem under espanhóis
            S.line(112, 170, 64, 214, stroke=S.DIF, stroke_width=1.6),
            S.line(112, 170, 112, 218, stroke=S.DIF, stroke_width=1.6),
            S.line(112, 170, 160, 214, stroke=S.DIF, stroke_width=1.6),
            S.circle(112, 170, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
            S.circle(302, 170, 4.5, fill=S.PAPER, stroke=S.INK2, stroke_width=1.8),
            S.line(302, 170, 302, 214, stroke=S.INK2, stroke_width=1.8),
            S.text(112, 238, "várias etnias · caciques", size=13.8, family=S.SERIF, font_style="italic", fill=S.INK, anchor="middle"),
            S.text(112, 256, "cabildos e costumes locais", size=13.8, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
            S.text(302, 238, "em subsídio: Castela", size=13.8, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        ]
    else:
        out += [
            # Top frame: Padroado / Consejo de Indias
            S.line(32, 62, 368, 62, stroke=S.DIF, stroke_width=2.2),
            S.text(32, 44, "Padroado · Conselho das Índias (1524)", size=14.2, family=S.SANS, fill=S.DIF, weight="600"),
            S.line(106, 62, 106, 124, stroke=S.DIF, stroke_width=1.6),
            S.line(294, 62, 294, 124, stroke=S.DIF, stroke_width=1.6),
            S.text(106, 144, "República de índios", size=13.8, family=S.SANS, fill=S.INK, anchor="middle"),
            S.text(294, 144, "República de espanhóis", size=13.8, family=S.SANS, fill=S.INK, anchor="middle"),
            # Orange cross-cut: Mestiçagem
            S.line(32, 186, 368, 186, stroke=S.CONC, stroke_width=2.2, stroke_dasharray="6 4"),
            S.circle(138, 186, 4.5, fill=S.CONC, stroke=S.CONC, stroke_width=1.5),
            S.circle(264, 186, 4.5, fill=S.PAPER, stroke=S.CONC, stroke_width=1.8),
            S.text(32, 214, "Mestiçagem rompe o binômio", size=14.2, family=S.SANS, fill=S.CONC, weight="600"),
            S.text(32, 236, "Matienzo (Charcas 1561–79) · Santa Fe 1573", size=13.8, family=S.MONO, fill=S.INK2),
            S.text(32, 256, "Duve: concílio como espaço de representação", size=13.8, family=S.SERIF, font_style="italic", fill=S.INK),
        ]

    out.append(S.text(200, 294, f"etapa {state} de 4", size=13.8, family=S.MONO, fill=S.MUTED, anchor="middle"))
    return S.svg(w, h, f"Árvore semântica de república — etapa {state}", out), []
