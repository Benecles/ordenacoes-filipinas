"""Aula 06, chapter 2: the order of performance, an instrument.

A time axis with two prestações in the order the parties agreed (A performs first,
B last). The reader picks who refuses and why; the drawing answers with what the
refusal is worth. Facts: Venosa p.25 (só entre prestações simultaneamente exigíveis);
STJ REsp 981.750 (quem deve prestar primeiro não recusa por conjectura; quem presta
por último pode adiar enquanto o outro não cumpre; a exceção não cabe diante de
descumprimento parcial e mínimo). Params: none. Positions are ordinal, not a time scale.
"""
from . import svg as S
from . import tgc01_hand as H

W, H_ = 1080, 390
CHOICES = [
    ('a', 'A recusa antes de B vencer', 150),
    ('b', 'B recusa, e A ainda não cumpriu', 520),
    ('c', 'B recusa por falta mínima de A', 890),
]
ANS = {
    'a': ('não cabe', 'quem deve prestar primeiro não invoca a espera do cumprimento futuro de B', False),
    'b': ('cabe', 'quem presta por último pode adiar a sua prestação enquanto A não satisfizer a própria', True),
    'c': ('não cabe', 'a recusa guarda proporcionalidade: descumprimento parcial e mínimo não a sustenta', False),
}


def build(p):
    o = []
    T = S.text
    o.append(H.name(24, 30, 'Ordem ajustada das prestações · sem escala de tempo', anchor='start', size=14))
    y = 118
    o.append(H.cord(268, 792, y, amp=9, half=26))
    for x, lab, sub in [(260, 'A presta', 'vence primeiro'), (800, 'B presta', 'vence por último')]:
        o.append(H.mark(x, y, S.DIF, r=9))
        o.append(H.name(x, y - 28, lab, anchor='middle', size=14))
        o.append(H.gloss(x, y + 38, sub, S.INK2, anchor='middle', size=13))
    o.append(H.rule(f'M{810},{y} H1020 M1010,{y - 6} L1020,{y} L1010,{y + 6}', S.INK2, 1.0))
    for key, lab, cx in CHOICES:
        o.append(f'<g data-opt="{key}" tabindex="0" role="button" aria-label="{S.esc(lab)}">')
        o.append(H.hit(cx - 150, 160, 300, 56))
        o.append(H.mark(cx - 140, 190, S.INK, r=5.5))
        o.append(T(cx - 126, 195, lab, size=14, family=S.SANS, weight='600'))
        o.append(H.rule(f'M{cx - 146},206 H{cx + 146}', S.INK2, 1.0))
        o.append('</g>')
    for key, lab, cx in CHOICES:
        verdict, why, ok = ANS[key]
        col = S.DIF if ok else S.CONC
        disp = None if key == 'a' else 'none'
        o.append(f'<g data-ans="{key}"' + ('' if disp is None else ' display="none"') + '>')
        o.append(H.rule(f'M{cx},216 V250', col, 1.0))
        o.append(H.rule(f'M60,262 V372', col, 2.0))
        o.append(T(84, 292, 'A exceção ' + verdict, size=22, family=S.SANS, weight='650', fill=col))
        o.append(H.gloss(84, 330, why[0].upper() + why[1:] + '.', S.INK, size=17))
        o.append('</g>')
    return S.svg(W, H_, p.get('title', 'Ordem das prestações: quem pode recusar e quando'), o), []
