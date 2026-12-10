"""Estrelas singulares vs constelações (Simón Abril, 1587) e Lei viva vs lei escrita (Frei Luis de León, 1583).

Object: a two-part geometric plate built strictly from Tau 2024 pp. 13–16:
  Top: Pedro Simón Abril's real singular stars (este homem, esta égua, esta brancura) vs faint
  dashed human constellations (gêneros e espécies forged by intellectual weakness).
  Bottom: Frei Luis de León's Good Shepherd / lei viva curving through each singular need vs
  the rigid written law ("homem cabeçudo, sem admitir argumentos, poderoso").
"""
import re
from . import svg as S



def _fit(svg, m=14.6):
    """Phone floor: these figures are drawn on a 440 viewBox shown at ~0.78, so no label may be set below m."""
    return re.sub(r'font-size="([\d.]+)"', lambda g: 'font-size="%g"' % max(float(g.group(1)), m), svg)

def build(params):
    w, h = 440, 290
    stars = [
        (54, 62, 4.2), (108, 44, 3.6), (144, 78, 4.8), (206, 50, 3.8),
        (258, 86, 4.5), (318, 46, 4.0), (376, 74, 4.6),
    ]
    out = [
        S.text(24, 24, "SIMÓN ABRIL · 1587", size=13, family=S.MONO, fill=S.INK2),
        # Faint dashed human constellation lines connecting real singular stars
        S.path("M54,62 L108,44 L144,78 L206,50 L258,86 M318,46 L376,74",
               fill="none", stroke=S.CONC, stroke_width=1.2, stroke_dasharray="4 4"),
    ]
    for sx, sy, r in stars:
        out.append(S.circle(sx, sy, r, fill=S.DIF, stroke=S.DIF, stroke_width=1))
    out += [
        S.text(24, 110, "coisas singulares reais", size=14, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.text(414, 110, "gêneros = constelações", size=14, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="end"),
        S.line(24, 130, 414, 130, stroke=S.GRID, stroke_width=1),
        S.text(24, 154, "FREI LUIS DE LEÓN · 1583", size=13, family=S.MONO, fill=S.INK2),
    ]
    # Singular sheep/needs at varying heights
    needs = [(56, 212), (118, 184), (186, 230), (254, 192), (322, 224), (388, 188)]
    # Rigid horizontal written law cutting blindly across
    out.append(S.line(34, 206, 410, 206, stroke=S.CONC, stroke_width=2.6))
    # Living law (Bom Pastor) curve visiting each singular height
    out.append(S.path("M36,214 Q56,212 86,196 T152,212 T220,210 T288,208 T356,204 T406,186",
                      fill="none", stroke=S.DIF, stroke_width=2.2))
    for nx, ny in needs:
        out.append(S.circle(nx, ny, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8))
    out += [
        S.text(24, 256, "lei viva · o Bom Pastor conhece cada ovelha", size=14, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.text(414, 276, "lei escrita · fixa e cabeçuda", size=14, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="end"),
    ]
    return _fit(S.svg(w, h, "Constelações de Simón Abril e lei viva de Frei Luis de León", out)), []
