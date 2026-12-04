"""Escala graduada de registro institucional (Cap. 3, switcher).

Object: a dual graduated scale (civil/municipal emphasis vs. pastoral/conciliar emphasis)
showing how the four colonial terms shift along the same institutional reality without
using card boxes.
"""
from . import svg as S


SPECS = {
    "pueblo": {
        "title": "PUEBLO DE INDIOS",
        "sub": "contra a condição ferina e dispersa",
        "pos": 0.18,
        "tone": S.DIF,
        "facts": [
            "Lima 1583, cap. XI: pároco p/ 200–300 índios",
            "I Concílio do México (1555): vida política",
        ],
    },
    "paroquia": {
        "title": "PARÓQUIA",
        "sub": "forma canônica ordinária tridentina",
        "pos": 0.45,
        "tone": S.CONC,
        "facts": [
            "Lima 1583, cap. XL: paróquias providas",
            "Buenos Aires 1655: título contra jesuítas",
        ],
    },
    "doctrina": {
        "title": "DOCTRINA",
        "sub": "paróquia indígena com pároco amovível",
        "pos": 0.72,
        "tone": S.DIF,
        "facts": [
            "Echánove & Bunge: tributo e erário régio",
            "Huarochirí: oito doctrinas aos jesuítas",
        ],
    },
    "reduccion": {
        "title": "REDUCCIÓN",
        "sub": "estrutura pastoral que agrega índios",
        "pos": 0.90,
        "tone": S.DIF,
        "facts": [
            "Efeito político ao reunir comunidades",
            "Desdobra-se do Peru para o Paraguai",
        ],
    },
}


def build(params):
    mode = params["mode"]
    sp = SPECS[mode]
    w, h = 400, 260
    x0, x1 = 28, 372
    px = round(x0 + (x1 - x0) * sp["pos"], 1)
    tone = sp["tone"]

    out = [
        S.text(x0, 36, sp["title"], size=15, family=S.SANS, fill=tone, weight="600"),
        S.text(x0, 58, sp["sub"], size=14, family=S.SERIF, font_style="italic", fill=S.INK),
        # Top scale: civil / municipal
        S.line(x0, 100, x1, 100, stroke=S.INK2, stroke_width=1.4),
        S.text(x0, 84, "âmbito civil · municipal", size=13.5, family=S.MONO, fill=S.INK2),
        # Bottom scale: pastoral / conciliar
        S.line(x0, 148, x1, 148, stroke=S.INK2, stroke_width=1.4),
        S.text(x1, 170, "âmbito pastoral · conciliar", size=13.5, family=S.MONO, fill=S.INK2, anchor="end"),
        # Graduated ticks
        *[S.line(round(x0 + (x1 - x0) * k / 4, 1), 95, round(x0 + (x1 - x0) * k / 4, 1), 105, stroke=S.MUTED, stroke_width=1) for k in range(5)],
        *[S.line(round(x0 + (x1 - x0) * k / 4, 1), 143, round(x0 + (x1 - x0) * k / 4, 1), 153, stroke=S.MUTED, stroke_width=1) for k in range(5)],
        # Plumb indicator linking both scales at the term's position
        S.line(px, 90, px, 158, stroke=tone, stroke_width=2.2),
        S.circle(px, 100, 4.5, fill=S.PAPER, stroke=tone, stroke_width=1.8),
        S.circle(px, 148, 4.5, fill=tone, stroke=tone, stroke_width=1.5),
        # Two concise facts below (>= 13.5px so >= 11px on 360px phone)
        S.line(x0, 190, x1, 190, stroke=S.GRID, stroke_width=1.0),
        S.text(x0, 214, sp["facts"][0], size=13.5, family=S.SERIF, fill=S.INK),
        S.text(x0, 238, sp["facts"][1], size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2),
    ]
    return S.svg(w, h, f"Escala institucional para {sp['title']}", out), []
