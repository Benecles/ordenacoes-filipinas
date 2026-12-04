"""Espinha temporal e contagem por pontos: saturação de ~15.000 documentos (Cap. 1).

Object: upper historical timeline spine from early medieval living texts ("monstros mutantes")
through the 11th-century distinction turn, pecia/ius novum, print/Trent/councils, to Encinas
(1596) and Pinelo (1636); lower dot tally of 150 uniform dots (1 dot = 100 documents = ~15,000
royal/canonical pieces facing the Consejo de Indias) narrowed by an orange saturation barrier
into pragmatic coping responses.
"""
from . import svg as S


def _desktop():
    w, h = 820, 330
    y_ax = 68
    out = [
        S.line(54, y_ax, 766, y_ax, stroke=S.INK2, stroke_width=1.4),
        S.text(54, 24, "INTERTEXTUALIDADE DIACRÔNICA E SATURAÇÃO INFORMACIONAL", size=12, family=S.SANS, fill=S.INK, weight="600"),
    ]
    milestones = [
        (78, "séc. IX–X", "textos vivos", "monstros mutantes", S.INK2, False),
        (228, "séc. XI", "distinção e busca", "paratextos e índices", S.DIF, True),
        (388, "séc. XIII–XV", "pecia e ius novum", "memória → escrita", S.DIF, True),
        (556, "1563–1585", "imprensa e concílios", "Trento · Lima · México", S.DIF, True),
        (726, "1596 · 1636", "Encinas e Pinelo", "~15.000 documentos", S.CONC, True),
    ]
    for xx, dt, top_lbl, sub_lbl, tone, filled in milestones:
        out += [
            S.line(xx, y_ax - 6, xx, y_ax + 6, stroke=tone, stroke_width=1.3),
            S.circle(xx, y_ax, 4.2, fill=tone if filled else S.PAPER, stroke=tone, stroke_width=1.5),
            S.text(xx, y_ax - 14, dt, size=12, family=S.MONO, fill=tone, anchor="middle"),
            S.text(xx, y_ax + 24, top_lbl, size=12, family=S.SANS, fill=S.INK, anchor="middle"),
            S.text(xx, y_ax + 41, sub_lbl, size=12, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        ]

    # Lower band: 150-dot uniform tally (30 cols x 5 rows; each dot = 100 docs -> ~15,000 docs)
    x0, y0 = 56, 154
    cols, rows, step, r = 30, 5, 13.5, 3.5
    for row in range(rows):
        for col in range(cols):
            cx = x0 + col * step
            cy = y0 + row * step
            out.append(S.circle(
                cx, cy, r,
                fill=S.PAPER,
                stroke=S.INK2,
                stroke_width=1.1,
            ))

    # Orange T-mark marking saturation at right edge (x=464) + blue funnel to responses (x=504)
    bar_x = 464
    out += [
        S.line(bar_x, 142, bar_x, 218, stroke=S.CONC, stroke_width=2.0),
        S.line(bar_x - 8, 142, bar_x + 8, 142, stroke=S.CONC, stroke_width=1.8),
        S.line(bar_x, 162, 502, 176, stroke=S.DIF, stroke_width=1.3),
        S.line(bar_x, 200, 502, 188, stroke=S.DIF, stroke_width=1.3),
        S.text(x0, 244, "1 ponto = 100 docs · ~15.000 peças", size=12, family=S.MONO, fill=S.INK2),
        S.text(x0, 266, "Consejo de Indias (anos 1570): «muito por saber»", size=12, family=S.SERIF, font_style="italic", fill=S.CONC),
        S.text(x0, 292, "seleção por Encinas (1596) e Pinelo (1636) → gêneros pragmáticos", size=12, family=S.SERIF, fill=S.INK2),
    ]

    # Right coping column (open hairline list, well clear of left labels)
    rx = 504
    out += [
        S.line(rx, 148, rx, 264, stroke=S.DIF, stroke_width=2.0),
        S.text(rx + 14, 160, "RESPOSTAS À SATURAÇÃO", size=12, family=S.SANS, fill=S.DIF, weight="600"),
        S.text(rx + 14, 182, "methodus e mecanismos de busca", size=12, family=S.SERIF, fill=S.INK),
        S.text(rx + 14, 202, "probabilismo ante a incerteza", size=12, family=S.SERIF, fill=S.INK),
        S.text(rx + 14, 222, "differentiae, compendia, summae", size=12, family=S.SERIF, font_style="italic", fill=S.INK2),
        S.text(rx + 14, 244, "Manual de Azpilcueta · livros práticos", size=12, family=S.SERIF, fill=S.DIF),
    ]
    return S.svg(w, h, "Linha do tempo da intertextualidade e contagem de ~15.000 documentos", out)


def _portrait():
    w, h = 350, 415
    out = [
        S.text(20, 26, "INTERTEXTUALIDADE E SATURAÇÃO", size=12.5, family=S.SANS, fill=S.INK, weight="600"),
        S.line(34, 48, 34, 206, stroke=S.INK2, stroke_width=1.4),
    ]
    pts = [
        (56, "séc. IX–X", "textos vivos · monstros", S.INK2),
        (94, "séc. XI", "distinção e paratextos", S.DIF),
        (132, "séc. XIII–XV", "pecia · memória → escrita", S.DIF),
        (170, "1563–1585", "imprensa · Lima e México", S.DIF),
        (206, "1596–1636", "~15.000 peças (Encinas)", S.CONC),
    ]
    for yy, dt, lbl, tone in pts:
        out += [
            S.circle(34, yy, 4.2, fill=tone, stroke=tone, stroke_width=1.3),
            S.text(48, yy + 4, f"{dt} · {lbl}", size=12.5, family=S.SERIF, fill=tone if tone == S.CONC else S.INK),
        ]

    # 15 cols x 10 rows (= 150 uniform dots, 1 dot = 100 documents)
    x0, y0 = 24, 240
    cols, rows, step, r = 15, 10, 13.5, 3.5
    for row in range(rows):
        for col in range(cols):
            cx = x0 + col * step
            cy = y0 + row * step
            out.append(S.circle(
                cx, cy, r,
                fill=S.PAPER,
                stroke=S.INK2,
                stroke_width=1.1,
            ))
    bar_x = x0 + cols * step + 4
    out += [
        S.line(bar_x, y0 - 4, bar_x, y0 + (rows - 1) * step + 4, stroke=S.CONC, stroke_width=2.0),
        S.text(242, 260, "~15.000", size=14, family=S.MONO, fill=S.CONC),
        S.text(242, 278, "documentos", size=12.5, family=S.SERIF, fill=S.INK),
        S.text(242, 308, "→ seleção", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.text(242, 326, "pragmática", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.text(20, 398, "1 ponto = 100 docs · «muito por saber»", size=12, family=S.MONO, fill=S.INK2),
    ]
    return S.svg(w, h, "Saturação de informação e respostas pragmáticas (telefone)", out)


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
