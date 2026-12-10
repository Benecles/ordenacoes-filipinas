"""Crivo diagnóstico funcional e espécime tipográfico da literatura pragmática (Cap. 5).

Object: a 4-step diagnostic sieve for Duve's functional definition:
  state=1: texto escrito (impressos + manuscritos) vs. mídias audiovisuais e sermonários
  state=2: normatividade em duplo sentido (instrução vs. afirmação normativa)
  state=3: direção social (eruditos → práticos) vs. rótulo pejorativo pragmatici e literatura prática
  state=4: semântica da pragmatização nos títulos, índices e ciclo de reepitomização
"""
from . import svg as S


def build(params):
    state = int(params["state"])
    w, h = 400, 320
    cx = 200
    out = []

    if state == 1:
        out += [
            S.text(cx, 30, "CRITÉRIO DE MEIO · TEXTO ESCRITO", size=13.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            S.line(34, 92, 366, 92, stroke=S.DIF, stroke_width=2.4),
            S.circle(64, 92, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.4),
            S.circle(210, 92, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
            S.text(64, 72, "Impressos", size=13.2, family=S.SANS, fill=S.DIF),
            S.text(64, 114, "manuais, sumas, cartillas", size=13.2, family=S.SERIF, font_style="italic", fill=S.INK2),
            S.text(210, 72, "Manuscritos", size=13.2, family=S.SANS, fill=S.DIF),
            S.text(210, 114, "cópias, excertos, resumos", size=13.2, family=S.SERIF, font_style="italic", fill=S.INK2),
            S.line(34, 152, 366, 152, stroke=S.GRID, stroke_width=1.0),
            S.line(34, 212, 366, 212, stroke=S.CONC, stroke_width=1.6, stroke_dasharray="4 3"),
            S.circle(64, 212, 4.0, fill=S.PAPER, stroke=S.CONC, stroke_width=1.5),
            S.text(80, 196, "Retábulos, lienzos, procissões", size=13.2, family=S.SERIF, fill=S.CONC),
            S.text(80, 232, "fins catequéticos gerais (fora da definição)", size=13.2, family=S.SERIF, font_style="italic", fill=S.INK2),
            S.text(cx, 268, "sermonarios fazem ponte escrita com a oralidade", size=13.2, family=S.SERIF, fill=S.INK, anchor="middle"),
        ]
    elif state == 2:
        cy, r_out, r_in = 168, 74, 46
        out += [
            S.text(cx, 28, "NORMATIVIDADE EM DUPLO SENTIDO", size=13.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            S.text(cx, 58, "1º sentido · instruções de ação correta", size=13.2, family=S.SERIF, fill=S.INK2, anchor="middle"),
            S.line(cx, 66, cx, cy - r_out, stroke=S.MUTED, stroke_width=0.9),
            S.circle(cx, cy, r_out, fill="none", stroke=S.MUTED, stroke_width=1.4, stroke_dasharray="5 4"),
            S.circle(cx, cy, r_in, fill="none", stroke=S.DIF, stroke_width=2.4),
            S.text(cx, cy - 6, "2º sentido", size=13.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            S.text(cx, cy + 12, "legitimidade", size=13.2, family=S.SERIF, font_style="italic", fill=S.INK, anchor="middle"),
            S.text(cx, 260, "navegação · ofício de notário · receitas", size=13.2, family=S.SERIF, font_style="italic", fill=S.MUTED, anchor="middle"),
            S.text(cx, 280, "direito + teologia moral (Möllers)", size=13.2, family=S.SERIF, fill=S.DIF, anchor="middle"),
        ]
    elif state == 3:
        out += [
            S.text(cx, 30, "DIREÇÃO SOCIAL · PRAGMÁTICA VS. PRÁTICA", size=13.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            S.text(44, 96, "Autores eruditos", size=13.2, family=S.SANS, fill=S.DIF, weight="600"),
            S.text(356, 96, "Práticos", size=13.2, family=S.SANS, fill=S.DIF, anchor="end", weight="600"),
            S.path("M158,92 Q200,70 282,92", fill="none", stroke=S.DIF, stroke_width=2.4),
            S.path("M274,87 L286,93 L274,97 Z", fill=S.DIF),
            S.text(cx, 122, "Azpilcueta adapta de Portugal ao Brasil", size=13.2, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
            S.line(44, 160, 356, 160, stroke=S.CONC, stroke_width=1.8),
            S.text(cx, 180, "«pragmatici» · «semi-eruditos» (Stintzing 1867)", size=13.2, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="middle"),
            S.text(44, 240, "Práticos", size=13.2, family=S.SANS, fill=S.INK2),
            S.text(356, 240, "Ciência erudita", size=13.2, family=S.SANS, fill=S.INK2, anchor="end"),
            S.path("M112,236 Q200,216 250,236", fill="none", stroke=S.MUTED, stroke_width=1.6, stroke_dasharray="4 3"),
            S.text(cx, 266, "inversa à «literatura prática» (história da ciência)", size=13.2, family=S.SERIF, fill=S.INK2, anchor="middle"),
        ]
    else:
        out += [
            S.text(cx, 30, "SEMÂNTICA DA PRAGMATIZAÇÃO", size=13.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            # Engraved open folio rules (top & bottom double rules with central gutter ticks, no box)
            S.line(58, 56, 342, 56, stroke=S.INK, stroke_width=1.4),
            S.line(58, 60, 342, 60, stroke=S.GRID, stroke_width=0.8),
            S.line(cx, 52, cx, 64, stroke=S.INK2, stroke_width=1.0),
            S.line(58, 230, 342, 230, stroke=S.GRID, stroke_width=0.8),
            S.line(58, 234, 342, 234, stroke=S.INK, stroke_width=1.4),
            S.line(cx, 226, cx, 238, stroke=S.INK2, stroke_width=1.0),
            S.text(cx, 84, "MANUAL · PRÁCTICA · ENCHIRIDION", size=13.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            S.text(cx, 108, "Memorial · Arte · Norte · Cartillas", size=13.2, family=S.SERIF, font_style="italic", fill=S.INK, anchor="middle"),
            S.line(110, 124, 290, 124, stroke=S.GRID, stroke_width=1.0),
            S.text(cx, 148, "breviter · summa brevedad", size=13.2, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
            S.text(cx, 168, "breve y llana · breves y claras", size=13.2, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
            S.text(cx, 196, "compendium · breviarium · summarium", size=13.2, family=S.MONO, fill=S.INK2, anchor="middle"),
            S.text(cx, 218, "índices e formato pequeno", size=13.2, family=S.SERIF, fill=S.INK, anchor="middle"),
            S.text(cx, 266, "adições fazem crescer → nova epitomização", size=13.2, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="middle"),
        ]

    out.append(S.text(cx, 304, f"etapa {state} de 4", size=13.2, family=S.MONO, fill=S.MUTED, anchor="middle"))
    return S.svg(w, h, f"Definição funcional da literatura pragmática — etapa {state}", out), []
