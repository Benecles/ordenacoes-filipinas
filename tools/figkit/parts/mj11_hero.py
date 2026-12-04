"""Hero of Aula 11: a close-up of the portolan chart at the Portuguese coast after 1769.
Object drawn: the coast with a breach. Chosen of three drawn variants (renders in the run's hero-variants/).
Under the reader's hand: a rhumb (a source of law) is selected and lights; its gloss appears in place.
Forms: solid ink = coast and strata that stand; blue 2px = law that travels in; orange dashed = old law
that gives way (desuso, erro de direito).
"""
from . import svg as S

SANS, SERIF, MONO = S.SANS, S.SERIF, S.MONO


def cap(x, y, s, anchor=None, fill=S.INK, size=11.5):
    return S.text(x, y, s.upper(), family=SANS, size=size, weight=600, anchor=anchor, fill=fill, letter_spacing=".07em")


def it(x, y, s, anchor=None, fill=S.INK2, size=12.5, cls=None):
    return S.text(x, y, s, family=SERIF, size=size, anchor=anchor, fill=fill, font_style="italic", class_=cls)


def mono(x, y, s, anchor=None, size=11):
    return S.text(x, y, s, family=MONO, size=size, anchor=anchor, fill=S.INK2)


def rhumb(key, label, d, origin, port, caps, gloss, *, broken=False, gloss_at, anchor=None, cap_at):
    tone = S.CONC if broken else S.DIF
    gx, gy = gloss_at
    cx, cy = cap_at
    return (
        f'<g data-thread="{key}" role="button" tabindex="0" aria-pressed="false" aria-label="{S.esc(label)}">'
        + S.path(d, fill="none", stroke="transparent", stroke_width=40)
        + S.path(d, fill="none", stroke=tone, stroke_width=2, stroke_dasharray="6 5" if broken else None, class_="rhumb")
        + S.circle(*origin, 4.5, fill=S.PAPER, stroke=tone, stroke_width=1.5)
        + (S.circle(*port, 3.5, fill=tone) if port else "")
        + cap(cx, cy, caps, anchor=anchor)
        + it(gx, gy, gloss, anchor=anchor, cls="gl")
        + "</g>"
    )


def breach():
    coast_up = "M648 14 Q624 50 626 86 Q628 120 602 150"
    coast_dn = "M602 208 Q606 236 584 266 Q572 292 556 326"
    m = [
        S.path(coast_up, fill="none", stroke=S.INK, stroke_width=1.2),
        S.path(coast_dn, fill="none", stroke=S.INK, stroke_width=1.2),
        # soundings: faint depth lines off the coast
        S.path("M612 14 Q590 50 592 86 Q594 124 568 156", fill="none", stroke=S.GRID),
        S.path("M576 14 Q556 50 558 86 Q560 128 534 164", fill="none", stroke=S.GRID),
        S.path("M570 218 Q574 244 552 272 Q540 296 524 326", fill="none", stroke=S.GRID),
        S.path("M538 226 Q542 250 520 278 Q508 300 492 326", fill="none", stroke=S.GRID),
        # the old line that closed the shore (gives way)
        S.path("M602 150 Q700 179 602 208", fill="none", stroke=S.CONC, stroke_width=1.2, stroke_dasharray="6 5"),
        S.line(594, 150, 610, 150, stroke=S.INK), S.line(594, 208, 610, 208, stroke=S.INK),
        # ports
        S.circle(626, 86, 7, fill=S.PAPER, stroke=S.INK, stroke_width=1.3), cap(642, 90, "Coimbra"),
        S.circle(584, 266, 7, fill=S.PAPER, stroke=S.INK, stroke_width=1.3), cap(600, 270, "Lisboa"),
        S.line(610, 208, 650, 226, stroke=S.GRID),
        mono(654, 236, "18·08·1769"),
        it(654, 254, "Lei da Boa Razão", cls=None, fill=S.INK),
        # the case, inland
        S.circle(800, 179, 6, fill=S.PAPER, stroke=S.INK, stroke_width=1.4),
        S.circle(800, 179, 2, fill=S.INK),
        cap(814, 183, "Caso sem lei pátria"),
        # Coimbra teaches, on land
        S.path("M633 84 Q760 70 800 173", fill="none", stroke=S.DIF, stroke_width=1, stroke_dasharray="2 4"),
        it(740, 100, "Estatutos de 1772 · ordenar por princípios"),
    ]
    m.append(rhumb("doutrina", "Direito natural · Heinécio", "M96 60 C320 34 470 190 794 179",
                   (96, 60), None, "Direito natural", "Heinécio · uso moderno", gloss_at=(96, 94), cap_at=(96, 76)))
    m.append(rhumb("codigos", "Códigos · Prússia e França", "M112 226 C330 240 480 190 794 179",
                   (112, 226), None, "Códigos europeus", "Prússia · França · Code Napoléon", gloss_at=(112, 260), cap_at=(112, 244)))
    m.append(rhumb("antigo", "Desuso · erro de direito", "M584 266 C480 292 360 316 250 316",
                   (250, 316), (584, 266), "Direito comum", "desuso · erro de direito", broken=True, gloss_at=(240, 324), cap_at=(240, 308), anchor="end"))
    return 1000, 340, m


def breach_m():
    m = [
        S.path("M16 214 Q60 196 100 206 Q124 212 138 210", fill="none", stroke=S.INK, stroke_width=1.2),
        S.path("M202 210 Q240 202 262 188 Q296 170 326 176", fill="none", stroke=S.INK, stroke_width=1.2),
        S.path("M14 232 Q60 214 100 224 Q124 230 140 228", fill="none", stroke=S.GRID),
        S.path("M204 228 Q240 220 262 206 Q296 188 326 194", fill="none", stroke=S.GRID),
        S.path("M138 210 Q170 280 202 210", fill="none", stroke=S.CONC, stroke_width=1.2, stroke_dasharray="6 5"),
        S.line(138, 202, 138, 218, stroke=S.INK), S.line(202, 202, 202, 218, stroke=S.INK),
        S.circle(60, 202, 7, fill=S.PAPER, stroke=S.INK, stroke_width=1.3), cap(22, 186, "Lisboa"),
        S.circle(262, 188, 7, fill=S.PAPER, stroke=S.INK, stroke_width=1.3), cap(300, 160, "Coimbra", anchor="end"),
        mono(206, 266, "18·08·1769"), it(206, 282, "Lei da Boa Razão", fill=S.INK),
        S.circle(172, 400, 6, fill=S.PAPER, stroke=S.INK, stroke_width=1.4), S.circle(172, 400, 2, fill=S.INK),
        cap(172, 426, "Caso sem lei pátria", anchor="middle"),
        S.path("M262 195 Q376 340 178 396", fill="none", stroke=S.DIF, stroke_width=1, stroke_dasharray="2 4"),
        it(324, 452, "Coimbra · Estatutos de 1772", anchor="end"),
    ]
    m.append(rhumb("doutrina", "Direito natural · Heinécio", "M50 74 C110 120 170 170 168 394",
                   (50, 74), None, "Direito natural", "Heinécio · uso moderno", gloss_at=(16, 56), cap_at=(16, 40)))
    m.append(rhumb("codigos", "Códigos · Prússia e França", "M290 74 C230 120 176 170 176 394",
                   (290, 74), None, "Códigos europeus", "Prússia · França", gloss_at=(324, 56), cap_at=(324, 40), anchor="end"))
    m.append(rhumb("antigo", "Desuso · erro de direito", "M60 202 C20 250 20 300 44 330",
                   (44, 330), (60, 202), "Direito comum", "desuso · erro de direito", broken=True, gloss_at=(16, 372), cap_at=(16, 356)))
    return 340, 470, m


def build(params):
    w, h, marks = (breach_m if params.get("portrait") else breach)()
    return S.svg(w, h, "Carta das fontes do direito português depois de 1769", marks).replace('role="img"', 'role="group"', 1), []
