"""As cinco noções barrocas em quatro estados (Tau 2024, §6).

Object: a Baroque instrument/harp sequence across four steps:
  state=1: Movimento e Tempo (Velázquez · As fiandeiras · Palomares 1645)
  state=2: Variedade e o Vestido (coro de Nájera · Palafox)
  state=3: Ocasião e Circunstâncias (Gracián · Ladrón de Guevara 1706)
  state=4: Hierarquia e Cordas Desiguais (harpa de Saavedra Fajardo / Valdecebro 1659)
"""
import re
from . import svg as S



def _fit(svg, m=14.6):
    """Phone floor: these figures are drawn on a 440 viewBox shown at ~0.78, so no label may be set below m."""
    return re.sub(r'font-size="([\d.]+)"', lambda g: 'font-size="%g"' % max(float(g.group(1)), m), svg)

def build(params):
    state = int(params["state"])
    w, h = 440, 274
    out = []

    if state == 1:
        cx, cy = 114, 132
        out += [
            S.text(24, 26, "MOVIMENTO E TEMPO · VELÁZQUEZ / PALOMARES", size=13, family=S.MONO, fill=S.INK2),
            S.circle(cx, cy, 52, fill="none", stroke=S.GRID, stroke_width=1.2),
            S.circle(cx, cy, 35, fill="none", stroke=S.DIF, stroke_width=1.8, stroke_dasharray="10 6"),
            S.circle(cx, cy, 17, fill="none", stroke=S.CONC, stroke_width=1.8, stroke_dasharray="6 4"),
            S.circle(cx, cy, 4, fill=S.INK, stroke=S.INK, stroke_width=1),
            S.path("M174,96 A70,70 0 0,1 174,168", fill="none", stroke=S.DIF, stroke_width=2.0),
            S.text(196, 108, "leis se fazem e desfazem", size=14, family=S.SERIF, font_style="italic", fill=S.DIF),
            S.text(196, 134, "contratos mudam no tempo", size=14, family=S.SERIF, font_style="italic", fill=S.INK2),
            S.text(196, 160, "Palomares · 1645", size=13.5, family=S.MONO, fill=S.INK2),
            S.text(220, 224, "limite na ordenação perene divina", size=14, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="middle"),
        ]
    elif state == 2:
        out += [
            S.text(24, 26, "VARIEDADE E O VESTIDO · NÁJERA / PALAFOX", size=13, family=S.MONO, fill=S.INK2),
            S.path("M66,144 Q112,86 168,128 T276,104 T374,142", fill="none", stroke=S.INK, stroke_width=2.2),
            S.path("M66,136 Q112,78 168,120 T276,96 T374,134", fill="none", stroke=S.DIF, stroke_width=1.8),
            S.line(66, 162, 374, 162, stroke=S.CONC, stroke_width=1.8, stroke_dasharray="5 4"),
            S.text(66, 72, "lei como vestido · segue a forma do corpo", size=14.5, family=S.SERIF, font_style="italic", fill=S.DIF),
            S.text(374, 186, "molde uniforme violenta as províncias", size=14, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="end"),
            S.text(220, 222, "mar inquieto · diversidade é formosura", size=14, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        ]
    elif state == 3:
        cx, cy = 220, 128
        out += [
            S.text(24, 26, "OCASIÃO E CIRCUNSTÂNCIAS · GRACIÁN / GUEVARA", size=13, family=S.MONO, fill=S.INK2),
            S.path("M124,166 Q220,122 316,88", fill="none", stroke=S.CONC, stroke_width=2.2),
            S.circle(cx, cy, 5.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.6),
            S.line(124, 88, cx - 10, cy - 4, stroke=S.INK2, stroke_width=1.3),
            S.line(316, 174, cx + 10, cy + 4, stroke=S.INK2, stroke_width=1.3),
            S.line(124, 174, cx - 8, cy + 4, stroke=S.INK2, stroke_width=1.3),
            S.line(316, 88, cx + 10, cy - 4, stroke=S.INK2, stroke_width=1.3),
            S.text(114, 92, "tempo", size=14, family=S.SERIF, font_style="italic", fill=S.INK, anchor="end"),
            S.text(326, 92, "lugar", size=14, family=S.SERIF, font_style="italic", fill=S.INK),
            S.text(114, 180, "pessoa", size=14, family=S.SERIF, font_style="italic", fill=S.INK, anchor="end"),
            S.text(326, 180, "modo", size=14, family=S.SERIF, font_style="italic", fill=S.INK),
            S.text(316, 70, "ocasião fugaz", size=14, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="end"),
            S.text(220, 224, "mudam as circunstâncias, muda o parecer", size=14, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
        ]
    else:
        out += [
            S.text(24, 26, "HARPA DESIGUAL · VALDECEBRO / PALATA", size=13, family=S.MONO, fill=S.INK2),
            S.path("M54,196 L54,68 Q154,66 266,120 L266,196 Z", fill="none", stroke=S.INK2, stroke_width=1.6),
        ]
        xs = [78, 106, 134, 162, 190, 218, 246]
        tops = [72, 75, 80, 86, 95, 105, 115]
        for xx, tt in zip(xs, tops):
            out.append(S.line(xx, tt, xx, 196, stroke=S.DIF, stroke_width=1.8))
        out += [
            S.line(54, 144, 286, 144, stroke=S.CONC, stroke_width=1.8, stroke_dasharray="5 4"),
            S.text(64, 54, "baixo · médio · alto = harmonia", size=14, family=S.SERIF, font_style="italic", fill=S.DIF),
            S.text(296, 138, "igualar =", size=14, family=S.SERIF, font_style="italic", fill=S.CONC),
            S.text(296, 158, "dissonância", size=14, family=S.SERIF, font_style="italic", fill=S.CONC),
            S.text(220, 218, "séc. XVI (abertura) →", size=13.5, family=S.MONO, fill=S.INK2, anchor="middle"),
            S.text(220, 238, "séc. XVII (hierarquia e foros)", size=13.5, family=S.MONO, fill=S.INK2, anchor="middle"),
        ]

    out.append(S.text(220, 260, f"noção barroca {state} de 4", size=13.5, family=S.MONO, fill=S.MUTED, anchor="middle"))
    return _fit(S.svg(w, h, f"Noções barrocas em apoio do casuísmo — passo {state}", out)), []
