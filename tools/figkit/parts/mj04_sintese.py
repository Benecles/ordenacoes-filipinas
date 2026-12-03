"""Campo de síntese em dois eixos (Cap. 5): norma universal vs. adaptação e tutela vs. autonomia.

Object: an axis plot locating the lesson's institutions across two real questions:
  vertical:   Norma universal tridentina <-> Adaptação regional indiana
  horizontal: Tutela régia (Padroado)    <-> Autonomia pastoral / modus vivendi
A subtle region wash marks the negotiated 'espaços cotutelados' quadrant without card boxes.
"""
from . import svg as S


def _desktop():
    w, h = 820, 380
    cx, cy = 410, 190
    out = [
        # Light wash for the bottom-right negotiated 'espaço cotutelado' quadrant
        S.rect(cx, cy, 374, 152, fill="var(--dif-wash)", opacity="0.55"),
        # Two crossed axes
        S.line(36, cy, 784, cy, stroke=S.INK2, stroke_width=1.4),
        S.line(cx, 42, cx, 342, stroke=S.INK2, stroke_width=1.4),
        # Axis titles strictly inside viewBox & clear of all points
        S.text(cx, 26, "NORMA UNIVERSAL TRIDENTINA", size=12.5, family=S.SANS, fill=S.INK2, anchor="middle", weight="600"),
        S.text(cx, 366, "ADAPTAÇÃO REGIONAL INDIANA", size=12.5, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
        S.text(40, cy - 10, "← Tutela régia · Padroado", size=12.5, family=S.SERIF, font_style="italic", fill=S.INK, anchor="start"),
        S.text(780, cy - 10, "Autonomia · modus vivendi →", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="end"),
        S.text(770, 210, "espaços cotutelados", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="end"),
    ]
    pts = [
        # (x, y, fill, stroke, label_dx, label_dy, anchor, title, sub)
        (340, 62, S.INK, S.INK, -16, -4, "end", "Trento (1545–63)", "bispos indianos barrados"),
        (96, 98, S.INK2, S.INK2, 16, -4, "start", "Conselho das Índias (1524)", "política sob Padroado"),
        (378, 142, S.CONC, S.CONC, -16, -4, "end", "Buenos Aires (1655)", "17 paróquias contra jesuítas"),
        (130, 268, S.CONC, S.CONC, 16, -4, "start", "Encomiendas · Peña Montenegro", "queima de casas dispersas"),
        (446, 238, S.DIF, S.DIF, 16, -4, "start", "III Concílio de Lima (1582–83)", "catecismos · regime municipal"),
        (508, 282, S.PAPER, S.DIF, 16, -4, "start", "Huarochirí · Doctrinas (1576)", "Toledo · Borja · Acosta"),
        (694, 324, S.DIF, S.DIF, -16, -4, "end", "Reduções do Paraguai", "espaço vital · súdito do Rei"),
    ]
    for px, py, fill, stroke, dx, dy, anc, title, sub in pts:
        out += [
            S.circle(px, py, 5, fill=fill, stroke=stroke, stroke_width=1.8),
            S.text(px + dx, py + dy, title, size=13, family=S.SANS, fill=stroke, anchor=anc, weight="600"),
            S.text(px + dx, py + dy + 16, sub, size=12.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor=anc),
        ]
    return S.svg(w, h, "Campo bidimensional das experiências indianas", out)


def _portrait():
    w, h = 350, 390
    cx, cy = 175, 195
    out = [
        S.rect(cx, cy, 155, 150, fill="var(--dif-wash)", opacity="0.55"),
        S.line(18, cy, 332, cy, stroke=S.INK2, stroke_width=1.3),
        S.line(cx, 38, cx, 352, stroke=S.INK2, stroke_width=1.3),
        S.text(cx, 24, "NORMA UNIVERSAL", size=12, family=S.SANS, fill=S.INK2, anchor="middle", weight="600"),
        S.text(cx, 374, "ADAPTAÇÃO REGIONAL", size=12, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
        S.text(20, cy - 8, "Padroado", size=12, family=S.SERIF, font_style="italic", fill=S.INK),
        S.text(330, cy - 8, "Modus vivendi", size=12, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="end"),
    ]
    pts = [
        (140, 70, S.INK, S.INK, "Trento 1545–63", "end", -10, 4),
        (56, 114, S.INK2, S.INK2, "Conselho Índias", "start", 10, 4),
        (146, 154, S.CONC, S.CONC, "Buenos Aires 1655", "end", -10, 4),
        (56, 266, S.CONC, S.CONC, "Encomiendas", "start", 10, 4),
        (206, 232, S.DIF, S.DIF, "Lima 1582–83", "start", 10, 4),
        (224, 274, S.PAPER, S.DIF, "Huarochirí", "start", 10, 4),
        (294, 318, S.DIF, S.DIF, "Paraguai", "end", -10, 4),
    ]
    for px, py, fill, stroke, lbl, anc, dx, dy in pts:
        out += [
            S.circle(px, py, 4.5, fill=fill, stroke=stroke, stroke_width=1.8),
            S.text(px + dx, py + dy, lbl, size=12.5, family=S.SANS, fill=stroke, anchor=anc, weight="600"),
        ]
    return S.svg(w, h, "Campo bidimensional das experiências indianas (telefone)", out)


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
