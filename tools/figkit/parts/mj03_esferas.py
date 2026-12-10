"""Três instrumentos do juízo prático (Tau 2024, §§4–5, pp. 17–24).

mode:
  moral   -> espectro de dúvida, opinião provável e certeza (pp. 17–20)
  arsenal -> medidas do arsenal público de Palafox: Saul vs David (p. 22)
  indias  -> experiência ocular vs ciência livresca (Robles 1570 · León Pinelo 1624, pp. 23–24)
"""
import re
from . import svg as S



def _fit(svg, m=14.6):
    """Phone floor: these figures are drawn on a 440 viewBox shown at ~0.78, so no label may be set below m."""
    return re.sub(r'font-size="([\d.]+)"', lambda g: 'font-size="%g"' % max(float(g.group(1)), m), svg)

def _moral():
    w, h = 440, 250
    out = [
        S.text(24, 26, "PROBABILISMO MORAL · SÉC. XVI–XVIII", size=13, family=S.MONO, fill=S.INK2),
        S.line(36, 98, 404, 98, stroke=S.INK2, stroke_width=1.6),
        S.circle(36, 98, 4.5, fill=S.PAPER, stroke=S.MUTED, stroke_width=1.6),
        S.circle(204, 98, 5.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
        S.circle(272, 98, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.6),
        S.circle(404, 98, 4.5, fill=S.PAPER, stroke=S.INK, stroke_width=1.6),
        S.text(36, 78, "Dúvida", size=14, family=S.SANS, fill=S.MUTED),
        S.text(204, 68, "Opinião provável", size=14.5, family=S.SANS, fill=S.DIF, anchor="middle"),
        S.text(276, 82, "+ provável", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2),
        S.text(404, 78, "Certeza", size=14, family=S.SANS, fill=S.INK, anchor="end"),
        # Arcs from probable opinion to two opposite consultors (Torrecillas)
        S.path("M204,104 Q152,150 112,158", fill="none", stroke=S.DIF, stroke_width=1.9),
        S.path("M204,104 Q256,150 308,158", fill="none", stroke=S.DIF, stroke_width=1.9),
        S.circle(112, 158, 4, fill=S.PAPER, stroke=S.DIF, stroke_width=1.6),
        S.circle(308, 158, 4, fill=S.PAPER, stroke=S.DIF, stroke_width=1.6),
        S.text(112, 182, "affirmativè · caso A", size=14, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
        S.text(308, 182, "negativè · caso B", size=14, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
        S.line(36, 210, 404, 210, stroke=S.CONC, stroke_width=1.6, stroke_dasharray="4 3"),
        S.text(220, 232, "1767–1772 · declínio sob crítica racionalista", size=13.5, family=S.MONO, fill=S.CONC, anchor="middle"),
    ]
    return _fit(S.svg(w, h, "Espectro probabilista entre dúvida e certeza", out))


def _arsenal():
    w, h = 440, 250
    out = [
        S.text(24, 26, "PALAFOX · ARSENAL PÚBLICO · 1643", size=13, family=S.MONO, fill=S.INK2),
        # Large ill-fitting armor silhouette (Saul / universal maxim)
        S.path("M68,78 L112,64 L164,64 L208,78 L194,166 L82,166 Z",
               fill="none", stroke=S.CONC, stroke_width=1.8, stroke_dasharray="5 4"),
        # Smaller fitted silhouette inside (David / particular case)
        S.path("M106,92 L124,84 L152,84 L170,92 L160,152 L116,152 Z",
               fill="none", stroke=S.DIF, stroke_width=2.2),
        S.text(138, 188, "arnês de Saul não serve a David", size=14, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="middle"),
        # Plumb gauge at right comparing rule vs case measure
        S.line(238, 72, 238, 174, stroke=S.INK2, stroke_width=1.3),
        S.line(228, 72, 248, 72, stroke=S.CONC, stroke_width=2.0),
        S.line(228, 134, 248, 134, stroke=S.DIF, stroke_width=2.0),
        S.text(258, 78, "máxima geral", size=14, family=S.SANS, fill=S.CONC),
        S.text(258, 138, "medida do caso", size=14, family=S.SANS, fill=S.DIF),
        S.text(258, 162, "qualquer fato altera", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2),
        S.text(220, 228, "as armas só cabem se a matéria for a mesma", size=14, family=S.SERIF, font_style="italic", fill=S.INK, anchor="middle"),
    ]
    return _fit(S.svg(w, h, "O arsenal público de Palafox: medida das máximas no caso", out))


def _indias():
    w, h = 440, 250
    out = [
        S.text(24, 26, "SABER EMPÍRICO NAS ÍNDIAS · 1570–1630", size=13, family=S.MONO, fill=S.INK2),
        # Sighting rays from two observers converging onto problematic decision
        S.circle(48, 86, 5, fill=S.PAPER, stroke=S.CONC, stroke_width=1.8),
        S.text(62, 82, "Conselho distante", size=14, family=S.SANS, fill=S.CONC),
        S.text(62, 102, "preceitos rígidos", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2),
        S.line(54, 86, 304, 132, stroke=S.CONC, stroke_width=1.5, stroke_dasharray="5 4"),

        S.circle(48, 174, 5.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.6),
        S.text(62, 168, "Robles 1570 · León Pinelo", size=14, family=S.SANS, fill=S.DIF),
        S.text(62, 188, "experiência ocular e escritório", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK),
        S.line(54, 174, 304, 132, stroke=S.DIF, stroke_width=2.3),

        S.circle(308, 132, 6, fill=S.PAPER, stroke=S.DIF, stroke_width=2.2),
        S.text(320, 126, "saber duvidar", size=14.5, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.text(320, 146, "saber dispor", size=14.5, family=S.SERIF, font_style="italic", fill=S.INK),
        S.text(220, 228, "experiência nutre decisão ajustada ao problema", size=14, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
    ]
    return _fit(S.svg(w, h, "Experiência ocular e saber problemático nas Índias", out))


def build(params):
    sphere = params["sphere"]
    if sphere == "moral":
        return _moral(), []
    if sphere == "arsenal":
        return _arsenal(), []
    if sphere == "indias":
        return _indias(), []
    raise ValueError(f"unknown mj03_esferas sphere {sphere!r}")
