"""Espinha temporal do léxico (Tau 2024, §2).

Object: a ruled historical spine from 1500 to 1911 tracking the four terms in order:
  state=1: Caso (Covarrubias 1611 · Solórzano ~200x: lei + pleito)
  state=2: Fato e Ocasião (Horozco · Setanti 1614 · Castro 1723)
  state=3: Casuísta (Terreros y Pando 1786 -> Pascal -> Segovia 1911)
  state=4: Casuísmo (séc. XIX, termo anacrônico ausente do séc. XVI–XVIII)
"""
import re
from . import svg as S



def _fit(svg, m=14.6):
    """Phone floor: these figures are drawn on a 440 viewBox shown at ~0.78, so no label may be set below m."""
    return re.sub(r'font-size="([\d.]+)"', lambda g: 'font-size="%g"' % max(float(g.group(1)), m), svg)

def _x(year):
    return round(36 + (year - 1500) * 368 / 420, 1)


def build(params):
    state = int(params["state"])
    w, h = 440, 274
    y_axis = 48
    out = [
        S.line(_x(1500), y_axis, _x(1920), y_axis, stroke=S.MUTED, stroke_width=1.2),
    ]
    for yr in (1550, 1611, 1786, 1911):
        xx = _x(yr)
        out.append(S.line(xx, y_axis - 6, xx, y_axis + 6, stroke=S.MUTED, stroke_width=1.1))
        out.append(S.text(xx, y_axis - 14, str(yr), size=13.5, family=S.MONO, fill=S.INK2, anchor="middle"))

    if state == 1:
        x1 = _x(1611)
        out += [
            S.line(x1, y_axis, x1, 122, stroke=S.DIF, stroke_width=2.2),
            S.circle(x1, y_axis, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
            S.path(f"M{x1},122 Q160,96 194,96", fill="none", stroke=S.DIF, stroke_width=2.0),
            S.path(f"M{x1},122 Q160,148 194,148", fill="none", stroke=S.DIF, stroke_width=2.0),
            S.circle(194, 96, 4, fill=S.PAPER, stroke=S.DIF, stroke_width=1.6),
            S.circle(194, 148, 4, fill=S.PAPER, stroke=S.DIF, stroke_width=1.6),
            S.text(118, 126, "CASO", size=15, family=S.SANS, fill=S.DIF, anchor="end"),
            S.text(206, 100, "base da lei e decreto", size=14.5, family=S.SERIF, font_style="italic", fill=S.DIF),
            S.text(206, 152, "sustentáculo do pleito", size=14.5, family=S.SERIF, font_style="italic", fill=S.DIF),
            S.text(36, 184, "Covarrubias · 1611 · RAE · 1726", size=13.5, family=S.MONO, fill=S.INK2),
            S.text(36, 208, "Solórzano: ~200 usos em Política indiana", size=14, family=S.SERIF, font_style="italic", fill=S.INK),
            S.text(36, 230, "em caso novo, conselho novo", size=14, family=S.SERIF, font_style="italic", fill=S.INK2),
        ]
    elif state == 2:
        xf, xo = _x(1614), _x(1723)
        out += [
            S.line(_x(1580), 116, xo, 116, stroke=S.DIF, stroke_width=2.2),
            S.circle(_x(1580), 116, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
            S.circle(xf, 116, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
            S.circle(xo, 116, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
            S.line(xf, y_axis, xf, 112, stroke=S.MUTED, stroke_width=1, stroke_dasharray="3 3"),
            S.line(xo, y_axis, xo, 112, stroke=S.MUTED, stroke_width=1, stroke_dasharray="3 3"),
            S.text(xf - 8, 96, "FATO · Horozco", size=14.5, family=S.SANS, fill=S.DIF, anchor="end"),
            S.text(xf - 10, 144, "Setanti · 1614", size=13.5, family=S.MONO, fill=S.INK2, anchor="end"),
            S.text(xo + 10, 144, "Castro · 1723", size=13.5, family=S.MONO, fill=S.INK2, anchor="start"),
            S.text(36, 186, "do fato nasce o direito · fato e direito", size=14.5, family=S.SERIF, font_style="italic", fill=S.INK),
            S.text(36, 212, "ater-se à ocasião · modo fugaz do real", size=14.5, family=S.SERIF, font_style="italic", fill=S.DIF),
        ]
    elif state == 3:
        x1, x2 = _x(1786), _x(1911)
        out += [
            S.line(x1, y_axis, x1, 96, stroke=S.DIF, stroke_width=1.4),
            S.line(x2, y_axis, x2, 180, stroke=S.CONC, stroke_width=1.4),
            S.path(f"M{x1},96 Q356,112 {x2},180", fill="none", stroke=S.CONC, stroke_width=2.4),
            S.circle(x1, 96, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
            S.circle(x2, 180, 4.5, fill=S.CONC, stroke=S.CONC, stroke_width=1.5),
            S.line(276, 96, x1 - 6, 96, stroke=S.GRID, stroke_width=1),
            S.line(276, 138, 356, 132, stroke=S.GRID, stroke_width=1),
            S.line(276, 180, x2 - 6, 180, stroke=S.GRID, stroke_width=1),
            S.text(270, 100, "Terreros (1786) · ciência", size=14, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="end"),
            S.text(270, 142, "crítica de Pascal · probabilistas", size=13.5, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="end"),
            S.text(270, 184, "Segovia (1911) · desprezo", size=14, family=S.SANS, fill=S.CONC, anchor="end"),
            S.text(36, 230, "CASUÍSTA · declínio do sentido moral", size=13.5, family=S.MONO, fill=S.INK2),
        ]
    else:
        x19 = _x(1860)
        out += [
            S.line(_x(1500), 114, _x(1760), 114, stroke=S.DIF, stroke_width=2.0),
            S.text(_x(1630), 96, "séc. XVI–XVIII · crença sem nome", size=14, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
            S.line(x19, y_axis, x19, 152, stroke=S.CONC, stroke_width=2.0),
            S.circle(x19, 152, 5, fill=S.CONC, stroke=S.CONC, stroke_width=1.5),
            S.path(f"M{x19},152 Q240,174 128,128", fill="none", stroke=S.CONC, stroke_width=1.8, stroke_dasharray="5 4"),
            S.text(x19, 198, "CASUÍSMO · séc. XIX", size=14.5, family=S.SANS, fill=S.CONC, anchor="end"),
            S.text(36, 226, "voz anacrônica: o jurista colonial não a usou", size=14, family=S.SERIF, font_style="italic", fill=S.CONC),
        ]

    out.append(S.text(220, 260, f"vocábulo {state} de 4", size=13.5, family=S.MONO, fill=S.MUTED, anchor="middle"))
    return _fit(S.svg(w, h, f"Espinha temporal do léxico casuísta — passo {state}", out)), []
