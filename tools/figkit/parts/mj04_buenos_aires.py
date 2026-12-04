"""Rota epistolar e jurisdicional: Lima (1582–83) vs. Sínodo de Buenos Aires (1655).

Object: a jurisdictional route from the III Council of Lima across the continent to
the 1655 Synod of Buenos Aires (Bishop Frei Cristóbal de Mancha y Velasco), with four
interactive constitution seals (`data-bmark="0..3"`) showing how Lima's canonical
language was reversed in jurisdictional conflict against the Jesuits.
"""
from . import svg as S


CONSTS = [
    ("Const. 2ª · Lima", "manda seguir os Concílios de Lima (Mogrovejo)", S.DIF),
    ("Const. 8ª · Língua", "impõe espanhol contra quechua e guarani", S.CONC),
    ("Const. 14ª · Pueblos", "missões jesuíticas passam a paróquias (1648)", S.CONC),
    ("Const. 15ª · Posse", "17 paróquias tridentinas; nega posse jesuítica", S.CONC),
]


def _desktop():
    w, h = 820, 304
    lima = (96, 84)
    visita = (175, 171)
    ba = (272, 232)
    out = [
        # Canonical meridian & Lima -> Buenos Aires route
        S.path(f"M{lima[0]},{lima[1]} Q166,184 {ba[0]},{ba[1]}", fill="none", stroke=S.INK2, stroke_width=1.8),
        S.line(96, 84, 96, 260, stroke=S.GRID, stroke_width=1.0, stroke_dasharray="3 3"),
        S.circle(*lima, 5.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
        S.circle(*visita, 4.0, fill=S.PAPER, stroke=S.CONC, stroke_width=1.6),
        S.circle(*ba, 5.5, fill=S.CONC, stroke=S.CONC, stroke_width=1.5),
        S.text(96, 50, "LIMA · 1582–1583", size=13, family=S.MONO, fill=S.DIF, anchor="middle"),
        S.text(96, 68, "Mogrovejo", size=14, family=S.SERIF, font_style="italic", fill=S.INK, anchor="middle"),
        S.line(175, 171, 194, 146, stroke=S.CONC, stroke_width=0.9, stroke_dasharray="2 2"),
        S.text(264, 136, "visita · 1648", size=12, family=S.MONO, fill=S.CONC, anchor="end"),
        S.text(272, 262, "BUENOS AIRES · 1648–1655", size=13, family=S.MONO, fill=S.CONC, anchor="middle"),
        S.text(272, 282, "Frei Cristóbal de Mancha y Velasco", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
    ]

    ys = [64, 124, 184, 244]
    for idx, (gy, (title, sub, tone)) in enumerate(zip(ys, CONSTS)):
        out.append(f'<g data-bmark="{idx}" tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(title)}">')
        out += [
            S.line(ba[0], ba[1], 366, gy, stroke=tone, stroke_width=1.4, stroke_dasharray="3 3" if idx > 0 else None),
            S.circle(374, gy, 4.8, fill=S.PAPER, stroke=tone, stroke_width=1.8),
            S.text(392, gy - 4, title, size=14, family=S.SANS, fill=tone, weight="600"),
            S.text(392, gy + 16, sub, size=13.5, family=S.SERIF, font_style="italic", fill=S.INK),
            S.rect(356, gy - 22, 434, 48, fill=S.PAPER, opacity=0),
            "</g>",
        ]

    return S.svg(w, h, "Rota jurisdicional de Lima ao Sínodo de Buenos Aires de 1655", out).replace('role="img"', 'role="group"')


def _portrait():
    w, h = 350, 396
    out = [
        S.circle(46, 46, 5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
        S.text(62, 42, "LIMA · 1582–1583", size=13, family=S.MONO, fill=S.DIF),
        S.text(62, 62, "III Concílio · Mogrovejo", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK),
        S.line(46, 51, 46, 338, stroke=S.INK2, stroke_width=1.5),
        S.circle(46, 114, 5, fill=S.CONC, stroke=S.CONC, stroke_width=1.5),
        S.text(62, 108, "BUENOS AIRES · 1648–1655", size=13, family=S.MONO, fill=S.CONC),
        S.text(62, 128, "Sínodo de Mancha y Velasco", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2),
    ]
    short = [
        ("Const. 2ª · Lima", "seguir III Concílio de Lima", S.DIF),
        ("Const. 8ª · Língua", "espanhol contra quechua e guarani", S.CONC),
        ("Const. 14ª · Pueblos", "missões passam a paróquias", S.CONC),
        ("Const. 15ª · Posse", "17 paróquias; nega posse jesuítica", S.CONC),
    ]
    for idx, (title, sub, tone) in enumerate(short):
        gy = 176 + idx * 54
        out.append(f'<g data-bmark="{idx}" tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(title)}">')
        out += [
            S.line(46, gy, 72, gy, stroke=tone, stroke_width=1.5),
            S.circle(76, gy, 4.5, fill=S.PAPER, stroke=tone, stroke_width=1.8),
            S.text(90, gy - 4, title, size=14, family=S.SANS, fill=tone, weight="600"),
            S.text(90, gy + 15, sub, size=13, family=S.SERIF, font_style="italic", fill=S.INK),
            S.rect(36, gy - 20, 300, 46, fill=S.PAPER, opacity=0),
            "</g>",
        ]
    return S.svg(w, h, "Sínodo de Buenos Aires de 1655 (telefone)", out).replace('role="img"', 'role="group"')


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
