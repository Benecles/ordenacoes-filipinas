"""Prancha de reconstrução arquitetônica: tutela sacramental e sustentáculo material (Cap. 1).

Object: a two-tier elevation without boxes — upper vault of sacramental care
(Cap. XIX viático; Cap. XXII Eucaristia aos condenados) resting on load-bearing
piers of municipal and communal order (sustentáculo material), flanked by two
orange historiographical extremes Flores rejects.
"""
from . import svg as S


def _desktop():
    w, h = 820, 310
    out = [
        # Baseline of the ground / material support
        S.line(174, 236, 646, 236, stroke=S.INK, stroke_width=2.0),
        *S.hatch(174, 236, 472, 12, step=10, stroke=S.GRID, stroke_width=1.0),
        S.text(410, 270, "SUSTENTÁCULO MATERIAL · REGIME MUNICIPAL E POLÍTICO", size=12.5, family=S.SANS, fill=S.INK, anchor="middle", weight="600"),
        S.text(410, 290, "pueblos de indios · línguas gerais · doctrinas e reduções", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        # Widened load-bearing piers giving two open 214px bays (196..410 and 410..624)
        S.line(196, 114, 196, 236, stroke=S.DIF, stroke_width=2.2),
        S.line(410, 114, 410, 236, stroke=S.INK2, stroke_width=1.6, stroke_dasharray="4 3"),
        S.line(624, 114, 624, 236, stroke=S.DIF, stroke_width=2.2),
        S.circle(196, 236, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
        S.circle(624, 236, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
        # Upper arch / sacramental span (blue)
        S.path("M176,114 Q410,56 644,114", fill="none", stroke=S.DIF, stroke_width=2.4),
        S.line(176, 114, 644, 114, stroke=S.DIF, stroke_width=1.4),
        S.circle(196, 114, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
        S.circle(624, 114, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
        S.text(410, 40, "TUTELA SACRAMENTAL · SALVAÇÃO DAS ALMAS (1582–1583)", size=13, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
        # Centered bay labels strictly clear of every pier and of each other
        S.text(303, 148, "Cap. XIX · Viático", size=13, family=S.MONO, fill=S.DIF, anchor="middle"),
        S.text(303, 170, "fé e arrependimento", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK, anchor="middle"),
        S.text(303, 190, "“a seu modo”", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        S.text(517, 148, "Cap. XXII · Patíbulo", size=13, family=S.MONO, fill=S.DIF, anchor="middle"),
        S.text(517, 170, "Eucaristia aos", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK, anchor="middle"),
        S.text(517, 190, "condenados à morte", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        # Left & right orange limits (polar readings rejected)
        S.line(152, 78, 152, 214, stroke=S.CONC, stroke_width=2.0),
        S.line(142, 78, 162, 78, stroke=S.CONC, stroke_width=1.8),
        S.line(142, 214, 162, 214, stroke=S.CONC, stroke_width=1.8),
        S.text(136, 136, "Tutela opressora", size=13.5, family=S.SANS, fill=S.CONC, anchor="end"),
        S.text(136, 156, "genocídio / Lisi", size=13, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="end"),
        S.line(668, 78, 668, 214, stroke=S.CONC, stroke_width=2.0),
        S.line(658, 78, 678, 78, stroke=S.CONC, stroke_width=1.8),
        S.line(658, 214, 678, 214, stroke=S.CONC, stroke_width=1.8),
        S.text(684, 136, "Plano só ideal", size=13.5, family=S.SANS, fill=S.CONC, anchor="start"),
        S.text(684, 156, "sem base política", size=13, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="start"),
    ]
    return S.svg(w, h, "Tutela sacramental apoiada sobre sustentáculo material municipal", out)


def _portrait():
    w, h = 350, 390
    out = [
        S.text(175, 34, "TUTELA SACRAMENTAL · 1582–1583", size=13, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
        S.path("M28,78 Q175,44 322,78", fill="none", stroke=S.DIF, stroke_width=2.2),
        S.line(28, 78, 322, 78, stroke=S.DIF, stroke_width=1.3),
        S.line(36, 78, 36, 224, stroke=S.DIF, stroke_width=2.2),
        S.line(314, 78, 314, 224, stroke=S.DIF, stroke_width=2.2),
        S.text(56, 108, "Cap. XIX · Viático aos moribundos", size=12.5, family=S.MONO, fill=S.DIF),
        S.text(56, 128, "arrependimento “a seu modo”", size=13, family=S.SERIF, font_style="italic", fill=S.INK),
        S.text(56, 162, "Cap. XXII · Condenados à morte", size=12.5, family=S.MONO, fill=S.DIF),
        S.text(56, 182, "Eucaristia na véspera do patíbulo", size=13, family=S.SERIF, font_style="italic", fill=S.INK),
        S.line(28, 224, 322, 224, stroke=S.INK, stroke_width=2.0),
        *S.hatch(28, 224, 294, 10, step=9, stroke=S.GRID, stroke_width=1.0),
        S.text(175, 256, "SUSTENTÁCULO MATERIAL MUNICIPAL", size=12.5, family=S.SANS, fill=S.INK, anchor="middle", weight="600"),
        S.text(175, 276, "pueblos · línguas · doctrinas · reduções", size=13, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        S.line(28, 314, 322, 314, stroke=S.CONC, stroke_width=1.6, stroke_dasharray="4 4"),
        S.text(28, 338, "Extremos rejeitados:", size=12.5, family=S.SANS, fill=S.CONC),
        S.text(28, 358, "tutela opressora (Lisi) vs. plano só ideal", size=12.5, family=S.SERIF, font_style="italic", fill=S.INK2),
    ]
    return S.svg(w, h, "Tutela sacramental e sustentáculo material (telefone)", out)


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
