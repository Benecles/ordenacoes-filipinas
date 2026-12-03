"""Planta arquitetônica em duas câmaras: forum externum e forum internum (Cap. 3).

Object: a two-chamber architectural plan beneath the vault of an objective divine order,
comparing canon law in the bishop's forum externum (compressed by state absorption and
Roman Curia centralization) with moral theology in the forum internum / forum conscientiae
(confessor as iudex animarum, Trento XIV actus iudicialis).
Under the reader's hand: hover/focus/click one of the 4 zones ([data-fmark="0..3"]) to
read its jurisdictional rule without moving page prose.
"""
from . import svg as S


def _fmark_group(idx, title, items):
    return [
        f'<g data-fmark="{idx}" tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(title)}">',
        *items,
        "</g>",
    ]


def _desktop():
    w, h = 820, 332
    out = []

    # 0: Upper vault — headers cleanly above the arch (y=24, 44 vs arch peak y=84)
    vault = [
        S.text(410, 24, "ORDEM DIVINA OBJETIVA · PATRONATO REAL", size=12.5, family=S.SANS, fill=S.INK, anchor="middle", weight="600"),
        S.text(410, 44, "direito canônico e secular subordinados ao mesmo fundamento", size=12, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        S.path("M76,104 Q410,64 744,104", fill="none", stroke=S.INK, stroke_width=2.0),
        S.line(76, 104, 744, 104, stroke=S.GRID, stroke_width=1.0),
        S.rect(76, 12, 668, 92, fill="transparent"),
    ]
    out += _fmark_group(0, "Ordem divina objetiva e patronato real", vault)

    # 1: Left chamber — Forum externum (x=76..388, center=232; all labels well inside)
    ext = [
        S.line(76, 104, 76, 266, stroke=S.MUTED, stroke_width=1.8),
        S.line(76, 266, 388, 266, stroke=S.MUTED, stroke_width=1.4),
        # Orange compression / restriction T-mark
        S.line(76, 138, 104, 138, stroke=S.CONC, stroke_width=2.0),
        S.line(104, 128, 104, 148, stroke=S.CONC, stroke_width=1.8),
        S.text(232, 132, "FORUM EXTERNUM", size=13, family=S.SANS, fill=S.INK, anchor="middle", weight="600"),
        S.text(232, 156, "bispo · tribunal · visitas · sínodos", size=12, family=S.SERIF, fill=S.INK2, anchor="middle"),
        S.text(232, 184, "pressão estatal e nuntii", size=12, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="middle"),
        S.text(232, 204, "proibição de comentar Trento", size=12, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="middle"),
        S.text(232, 238, "doutrina canonística recua", size=12, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        S.rect(76, 106, 312, 162, fill="transparent"),
    ]
    out += _fmark_group(1, "Forum externum e retração da doutrina canonística", ext)

    # 2: Right chamber — Forum internum / conscientiae (x=432..744, center=588)
    intr = [
        S.line(744, 104, 744, 266, stroke=S.DIF, stroke_width=2.4),
        S.line(432, 266, 744, 266, stroke=S.DIF, stroke_width=2.0),
        S.circle(744, 104, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
        S.circle(744, 266, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
        S.text(588, 132, "FORUM INTERNUM · CONSCIENTIAE", size=13, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
        S.text(588, 156, "teologia moral · iudex animarum", size=12, family=S.SERIF, font_style="italic", fill=S.INK, anchor="middle"),
        S.text(588, 184, "Trento · Sessão XIV (1551)", size=12, family=S.MONO, fill=S.DIF, anchor="middle"),
        S.text(588, 204, "absolvição = actus iudicialis", size=12, family=S.SERIF, fill=S.INK2, anchor="middle"),
        S.text(588, 238, "tão jurídico quanto o foro externo", size=12, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
        S.rect(432, 106, 312, 162, fill="transparent"),
    ]
    out += _fmark_group(2, "Forum internum e confessor como iudex animarum", intr)

    # 3: Central partition with architectural doorway threshold + shift arc below
    shift = [
        S.line(410, 104, 410, 164, stroke=S.INK2, stroke_width=1.3),
        S.line(410, 204, 410, 266, stroke=S.INK2, stroke_width=1.3),
        S.path("M410,164 A40,40 0 0 1 450,204", fill="none", stroke=S.GRID, stroke_width=1.0, stroke_dasharray="4 3"),
        S.path("M356,292 Q410,280 464,292", fill="none", stroke=S.DIF, stroke_width=2.4),
        S.path("M456,287 L468,293 L456,298 Z", fill=S.DIF),
        S.text(410, 314, "deslocamento do equilíbrio para a teologia moral · Escola de Salamanca", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
        S.rect(220, 274, 380, 50, fill="transparent"),
    ]
    out += _fmark_group(3, "Deslocamento do equilíbrio normativo para Salamanca", shift)

    return S.svg(w, h, "Planta em duas câmaras: forum externum e forum internum", out).replace('role="img"', 'role="group"')


def _portrait():
    w, h = 350, 425
    out = []
    # 0: Vault — text above arch
    out += _fmark_group(0, "Ordem divina objetiva", [
        S.text(175, 28, "ORDEM DIVINA · PATRONATO REAL", size=12, family=S.SANS, fill=S.INK, anchor="middle", weight="600"),
        S.path("M24,68 Q175,46 326,68", fill="none", stroke=S.INK, stroke_width=1.8),
        S.rect(20, 14, 310, 56, fill="transparent"),
    ])
    # 1: Forum externum (top band)
    out += _fmark_group(1, "Forum externum", [
        S.line(28, 84, 28, 190, stroke=S.CONC, stroke_width=2.0),
        S.text(42, 102, "FORUM EXTERNUM · DIREITO CANÔNICO", size=12, family=S.SANS, fill=S.INK, weight="600"),
        S.text(42, 124, "bispo, visitas e sínodos continuam ativos", size=12.5, family=S.SERIF, fill=S.INK2),
        S.text(42, 146, "Cúria proíbe comentários a Trento;", size=12.5, family=S.SERIF, font_style="italic", fill=S.CONC),
        S.text(42, 166, "doutrina canonística perde espaço", size=12.5, family=S.SERIF, font_style="italic", fill=S.CONC),
        S.rect(20, 78, 310, 114, fill="transparent"),
    ])
    # 2: Forum internum (lower band)
    out += _fmark_group(2, "Forum internum", [
        S.line(28, 208, 28, 340, stroke=S.DIF, stroke_width=2.4),
        S.text(42, 228, "FORUM INTERNUM · TEOLOGIA MORAL", size=12, family=S.SANS, fill=S.DIF, weight="600"),
        S.text(42, 250, "confessor = iudex animarum", size=12.5, family=S.SERIF, font_style="italic", fill=S.INK),
        S.text(42, 272, "Trento · Sessão XIV (1551):", size=12, family=S.MONO, fill=S.DIF),
        S.text(42, 292, "absolvição equiparada a actus iudicialis", size=12.5, family=S.SERIF, fill=S.INK2),
        S.text(42, 314, "não menos jurídico que o foro externo", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.rect(20, 204, 310, 138, fill="transparent"),
    ])
    # 3: Shift
    out += _fmark_group(3, "Deslocamento para Salamanca", [
        S.line(28, 366, 322, 366, stroke=S.DIF, stroke_width=2.0),
        S.text(175, 392, "Deslocamento → Escola de Salamanca", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
        S.rect(20, 352, 310, 60, fill="transparent"),
    ])
    return S.svg(w, h, "Planta em duas câmaras (telefone)", out).replace('role="img"', 'role="group"')


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
