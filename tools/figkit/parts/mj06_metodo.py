"""Prancha de reconstrução escolar em passos: auctoritas, quæstio, ratio e quatro fontes (Cap. 2).

Object: a 4-state axonometric scholar's bench (400x320) showing how Solórzano constructs a practical
solution from a concrete quæstio without separating theory from practice:
  state=1: Quæstio aberta e seleção de auctoritates (antecessores, clássicos e contemporâneos)
  state=2: Quatro fontes normativas e dupla formação em Leyes e Cánones ("par de luvas")
  state=3: Ratio humanística compondo o ramillete oloroso sobre os costumes
  state=4: Política Indiana como livro pragmático (escrever, julgar e legislar são prática)
"""
from . import svg as S


def build(params):
    state = int(params["state"])
    w, h = 400, 320
    cx = 200
    out = []

    titles = {
        1: "1 · QUAESTIO E AUCTORITATES",
        2: "2 · QUATRO FONTES · PAR DE LUVAS",
        3: "3 · RATIO HUMANÍSTICA E RAMILLETE",
        4: "4 · LIVRO PRAGMÁTICO EM AÇÃO",
    }
    out.append(S.text(cx, 28, titles[state], size=14, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"))

    # Desk shelf line (y=208)
    out.append(S.line(30, 208, 370, 208, stroke=S.GRID, stroke_width=1.0))

    if state == 1:
        out += [
            S.path("M126,118 L200,124 L274,118 L274,206 L200,212 L126,206 Z", fill=S.PAPER, stroke=S.INK, stroke_width=1.5),
            S.line(200, 124, 200, 212, stroke=S.INK2, stroke_width=1.1),
            S.line(142, 142, 188, 144, stroke=S.DIF, stroke_width=2.0),
            S.line(142, 158, 186, 160, stroke=S.MUTED, stroke_width=1.0),
            S.line(142, 172, 184, 174, stroke=S.MUTED, stroke_width=1.0),
            S.line(212, 144, 258, 142, stroke=S.INK2, stroke_width=1.2),
            S.line(212, 160, 258, 158, stroke=S.INK2, stroke_width=1.2),
            S.line(212, 174, 256, 172, stroke=S.MUTED, stroke_width=1.0),
            S.path("M94,76 Q142,92 162,120", fill="none", stroke=S.DIF, stroke_width=1.8),
            S.path("M200,66 L200,120", fill="none", stroke=S.DIF, stroke_width=1.8),
            S.path("M306,76 Q258,92 238,120", fill="none", stroke=S.DIF, stroke_width=1.8),
            S.circle(94, 76, 3.8, fill=S.PAPER, stroke=S.DIF, stroke_width=1.5),
            S.circle(200, 66, 3.8, fill=S.PAPER, stroke=S.DIF, stroke_width=1.5),
            S.circle(306, 76, 3.8, fill=S.PAPER, stroke=S.DIF, stroke_width=1.5),
            S.text(94, 62, "Clássicos", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
            S.text(200, 52, "Teólogos", size=13.5, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
            S.text(306, 62, "Juristas", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
            S.text(cx, 244, "amparo nos antecessores antes da originalidade", size=13.5, family=S.SERIF, fill=S.INK, anchor="middle"),
            S.text(cx, 268, "Virgílio · Aristóteles · Vitória · Suárez", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        ]
    elif state == 2:
        vols = [
            (58, "Ius Commune", S.DIF),
            (132, "Romano", S.INK),
            (204, "Cédulas", S.DIF),
            (276, "Canônico", S.INK),
        ]
        for vx, lbl, tone in vols:
            out += [
                S.path(f"M{vx},92 L{vx+38},92 L{vx+38},208 L{vx},208 Z", fill=S.PAPER, stroke=tone, stroke_width=1.6),
                S.path(f"M{vx},92 L{vx+12},80 L{vx+50},80 L{vx+38},92 Z", fill=S.PAPER2, stroke=tone, stroke_width=1.1),
                S.path(f"M{vx+38},92 L{vx+50},80 L{vx+50},196 L{vx+38},208 Z", fill=S.PAPER2, stroke=tone, stroke_width=1.1),
                S.text(vx + 19, 230, lbl, size=13.5, family=S.SANS, fill=tone, anchor="middle"),
            ]
        out += [
            S.path("M151,76 Q223,46 295,76", fill="none", stroke=S.DIF, stroke_width=2.0),
            S.text(cx, 54, "Leyes + Cánones · um par de luvas", size=13.5, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
            S.text(cx, 264, "leis sem cânones valem pouco; o inverso, nada", size=13.5, family=S.SERIF, fill=S.INK2, anchor="middle"),
        ]
    elif state == 3:
        targets = [(72, 184, 134, S.INK2), (146, 192, 128, S.DIF), (254, 208, 128, S.INK2), (328, 216, 134, S.DIF)]
        for x_src, tx, ty, tone in targets:
            out.append(S.path(f"M{x_src},64 Q{x_src},104 {tx},{ty}", fill="none", stroke=tone, stroke_width=1.5))
            out.append(S.circle(x_src, 64, 3.5, fill=S.PAPER, stroke=tone, stroke_width=1.4))
        out += [
            S.circle(cx, 146, 20, fill=S.PAPER, stroke=S.DIF, stroke_width=2.2),
            S.text(cx, 151, "ratio", size=14, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
            S.line(cx, 166, cx, 202, stroke=S.DIF, stroke_width=2.4),
            S.circle(cx, 202, 4.2, fill=S.DIF, stroke=S.DIF, stroke_width=1.2),
            S.path("M52,224 Q126,216 200,224 T348,224", fill="none", stroke=S.MUTED, stroke_width=1.1, stroke_dasharray="4 3"),
            S.text(cx, 248, "ramillete oloroso sem dar força indevida", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK, anchor="middle"),
            S.text(cx, 272, "fontes ligadas aos costumes e ao caso", size=13.5, family=S.SERIF, fill=S.INK2, anchor="middle"),
        ]
    else:
        out += [
            S.path("M158,104 L228,104 L228,192 L158,192 Z", fill=S.PAPER, stroke=S.DIF, stroke_width=2.0),
            S.path("M158,104 L170,92 L240,92 L228,104 Z", fill=S.PAPER2, stroke=S.DIF, stroke_width=1.2),
            S.path("M228,104 L240,92 L240,180 L228,192 Z", fill=S.PAPER2, stroke=S.DIF, stroke_width=1.2),
            S.text(193, 142, "Política", size=13.5, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
            S.text(193, 162, "Indiana", size=13.5, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
            S.path("M66,144 Q110,120 152,144", fill="none", stroke=S.INK2, stroke_width=1.6),
            S.path("M244,144 Q290,120 334,144", fill="none", stroke=S.DIF, stroke_width=2.0),
            S.circle(66, 144, 4.0, fill=S.PAPER, stroke=S.INK2, stroke_width=1.4),
            S.circle(334, 144, 4.0, fill=S.DIF, stroke=S.DIF, stroke_width=1.4),
            S.text(66, 174, "Livro", size=13.5, family=S.SANS, fill=S.INK, anchor="middle"),
            S.text(334, 174, "Julgado", size=13.5, family=S.SANS, fill=S.DIF, anchor="middle"),
            S.text(cx, 246, "escrever tratado é prática como julgar", size=13.5, family=S.SERIF, fill=S.INK, anchor="middle"),
            S.text(cx, 270, "erudição humanística ao serviço dos práticos", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        ]

    out.append(S.text(cx, 304, f"etapa {state} de 4", size=14, family=S.MONO, fill=S.MUTED, anchor="middle"))
    return S.svg(w, h, f"Método jurídico de Solórzano Pereira — etapa {state}", out), []
