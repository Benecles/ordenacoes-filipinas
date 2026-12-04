"""Fólio glosado de Bermúdez de Pedraza (1612) e eixos finais de caso, lugar e tempo.

mode:
  folio -> Instrumento interativo (Arte legal, pp. 134–135): 4 glosas marginais clicáveis.
  eixos -> Prancha de fechamento: a regra rígida desviada por Caso, Lugar e Tempo.
portrait: recompõe ambos os desenhos para telefone em retrato (350px).
"""
from . import svg as S

BMARKS = [
    ("1ª razão · consulta", "cada um pede conselho no próprio caso"),
    ("2ª razão · fato varia", "pequena mudança varia o Direito"),
    ("Perigo das regras", "basta uma instância para viciar a regra"),
    ("Obscuridade geral", "mais útil aplicar uma lei a cada causa"),
]


def _folio_desktop():
    w, h = 820, 304
    out = [
        # Printed 1612 book sheet outline (square corners, no backstage dog-ear)
        S.path("M28,22 H360 V276 H28 Z", fill="none", stroke=S.INK2, stroke_width=1.4),
        S.text(44, 52, "ARTE LEGAL · SALAMANCA · 1612", size=13, family=S.MONO, fill=S.INK2),
        S.text(344, 52, "f. 134", size=12.5, family=S.MONO, fill=S.MUTED, anchor="end"),
        S.text(44, 76, "Por que proceder por fatos", size=14.5, family=S.SERIF, font_style="italic", fill=S.INK),
    ]
    line_ys = [104, 122, 146, 164, 190, 208, 232, 250]
    for idx, ly in enumerate(line_ys):
        end_x = 312 if idx % 2 == 0 else 264
        out.append(S.line(44, ly, end_x, ly, stroke=S.GRID, stroke_width=1.2))

    groups = [(104, 122, 108, S.DIF), (146, 164, 154, S.DIF), (190, 208, 200, S.CONC), (232, 250, 246, S.CONC)]
    for idx, ((y1, y2, gy, tone), (title, sub)) in enumerate(zip(groups, BMARKS)):
        out.append(f'<g data-bmark="{idx}" tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(title)}">')
        out += [
            S.line(326, y1, 334, y1, stroke=tone, stroke_width=1.5),
            S.line(334, y1, 334, y2, stroke=tone, stroke_width=1.5),
            S.line(326, y2, 334, y2, stroke=tone, stroke_width=1.5),
            S.line(334, (y1 + y2) / 2, 396, gy, stroke=tone, stroke_width=1.4, stroke_dasharray="3 3"),
            S.circle(402, gy, 4.5, fill=S.PAPER, stroke=tone, stroke_width=1.7),
            S.text(418, gy - 4, title, size=14.5, family=S.SANS, fill=tone),
            S.text(418, gy + 16, sub, size=14, family=S.SERIF, font_style="italic", fill=S.INK),
            S.rect(322, gy - 22, 472, 48, fill=S.PAPER, opacity=0),
            "</g>",
        ]
    return S.svg(w, h, "Fólio glosado de Bermúdez de Pedraza (1612)", out).replace('role="img"', 'role="group"')


def _folio_portrait():
    w, h = 350, 396
    short = [
        ("1ª razão · consulta", "conselho no próprio caso"),
        ("2ª razão · fato varia", "pequena mudança varia o Direito"),
        ("Perigo das regras", "uma instância vicia a regra"),
        ("Obscuridade geral", "aplicar lei a cada causa"),
    ]
    out = [
        S.path("M18,16 H330 V96 H18 Z", fill="none", stroke=S.INK2, stroke_width=1.3),
        S.text(30, 44, "ARTE LEGAL · SALAMANCA · 1612", size=13, family=S.MONO, fill=S.INK2),
        S.text(30, 68, "Por que proceder por fatos", size=14, family=S.SERIF, font_style="italic", fill=S.INK),
    ]
    for idx, (title, sub) in enumerate(short):
        gy = 136 + idx * 62
        tone = S.DIF if idx < 2 else S.CONC
        out.append(f'<g data-bmark="{idx}" tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(title)}">')
        out += [
            S.line(34, 96, 34, gy, stroke=S.GRID, stroke_width=1.1),
            S.circle(34, gy, 4.5, fill=S.PAPER, stroke=tone, stroke_width=1.7),
            S.text(48, gy - 3, title, size=14.5, family=S.SANS, fill=tone),
            S.text(48, gy + 17, sub, size=13.5, family=S.SERIF, font_style="italic", fill=S.INK),
            S.rect(20, gy - 22, 314, 52, fill=S.PAPER, opacity=0),
            "</g>",
        ]
    return S.svg(w, h, "Fólio glosado de Bermúdez de Pedraza (telefone)", out).replace('role="img"', 'role="group"')


def _eixos_desktop():
    w, h = 820, 296
    origin = (122, 148)
    target = (552, 148)
    mid_x = 337
    out = [
        # Rigid general uniform line (orange dashed)
        S.line(origin[0], 148, 796, 148, stroke=S.CONC, stroke_width=1.8, stroke_dasharray="5 4"),
        S.text(798, 128, "regra geral · uniforme · invariável", size=13.5, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="end"),
        S.circle(*origin, 5, fill=S.INK, stroke=S.INK, stroke_width=1.5),
        S.text(108, 153, "Fato inicial", size=14, family=S.SANS, fill=S.INK, anchor="end"),
        # CASO (top arch using clean line segments, peak y=86)
        S.line(origin[0], 148, 224, 98, stroke=S.DIF, stroke_width=2.1),
        S.line(224, 98, mid_x, 86, stroke=S.DIF, stroke_width=2.1),
        S.line(mid_x, 86, 450, 98, stroke=S.DIF, stroke_width=2.1),
        S.line(450, 98, target[0], 148, stroke=S.DIF, stroke_width=2.1),
        # LUGAR (bottom arch using clean line segments, trough y=210)
        S.line(origin[0], 148, 224, 198, stroke=S.DIF, stroke_width=2.1),
        S.line(224, 198, mid_x, 210, stroke=S.DIF, stroke_width=2.1),
        S.line(mid_x, 210, 450, 198, stroke=S.DIF, stroke_width=2.1),
        S.line(450, 198, target[0], 148, stroke=S.DIF, stroke_width=2.1),
        # TEMPO (mid arch below dashed axis)
        S.line(origin[0], 148, mid_x, 168, stroke=S.INK, stroke_width=1.8),
        S.line(mid_x, 168, target[0], 148, stroke=S.INK, stroke_width=1.8),
        S.circle(mid_x, 86, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.7),
        S.circle(mid_x, 210, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.7),
        S.circle(mid_x, 168, 4.5, fill=S.PAPER, stroke=S.INK, stroke_width=1.7),
        S.text(mid_x, 38, "CASO · Bermúdez · Solórzano (V, XI, 5)", size=14, family=S.SANS, fill=S.DIF, anchor="middle"),
        S.text(mid_x, 60, "exceções formam quase outra regra", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        S.text(mid_x, 130, "TEMPO · Bobadilla: lei de cera e Proteo", size=13.5, family=S.SANS, fill=S.INK, anchor="middle"),
        S.text(mid_x, 240, "LUGAR · Cuzco 1582 · Solórzano (polvo)", size=14, family=S.SANS, fill=S.DIF, anchor="middle"),
        S.text(mid_x, 262, "Matienzo · Mendoza · ajuste provincial", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        S.circle(*target, 6, fill=S.DIF, stroke=S.DIF, stroke_width=1.6),
        S.text(568, 174, "Criação renovada", size=14.5, family=S.SANS, fill=S.DIF),
        S.text(568, 194, "do Direito", size=14.5, family=S.SERIF, font_style="italic", fill=S.DIF),
    ]
    return S.svg(w, h, "Três eixos do direito casuísta: caso, lugar e tempo", out)


def _eixos_portrait():
    w, h = 350, 340
    out = [
        S.line(30, 62, 320, 62, stroke=S.CONC, stroke_width=1.8, stroke_dasharray="5 4"),
        S.text(30, 44, "regra geral · uniforme · invariável", size=13.5, family=S.SERIF, font_style="italic", fill=S.CONC),
        S.line(46, 98, 46, 294, stroke=S.DIF, stroke_width=2.2),
    ]
    rows = [
        (114, "CASO", "Bermúdez · Solórzano (V, XI, 5)", S.DIF),
        (174, "LUGAR", "Cuzco 1582 · Solórzano (polvo)", S.DIF),
        (234, "TEMPO", "Bobadilla · lei de cera e Proteo", S.INK),
    ]
    for ry, title, sub, tone in rows:
        out += [
            S.circle(46, ry, 4.5, fill=S.PAPER, stroke=tone, stroke_width=1.8),
            S.text(62, ry - 4, title, size=14.5, family=S.SANS, fill=tone),
            S.text(62, ry + 16, sub, size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2),
        ]
    out += [
        S.circle(46, 294, 5.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.6),
        S.text(62, 298, "Criação renovada do Direito", size=14.5, family=S.SANS, fill=S.DIF),
    ]
    return S.svg(w, h, "Três eixos do direito casuísta (telefone)", out)


def build(params):
    mode = params["mode"]
    portrait = params.get("portrait", False)
    if mode == "folio":
        return (_folio_portrait() if portrait else _folio_desktop()), []
    if mode == "eixos":
        return (_eixos_portrait() if portrait else _eixos_desktop()), []
    raise ValueError(f"unknown mj03_bermudez mode {mode!r}")
