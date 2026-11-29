"""Aula 02 hero (CEO pick 28/11, variant 2): SMALL MULTIPLES. One frame, the bond between Nova Schin and Zeca, repeated
five times; each frame changes one thing to show one force. Frames are traceable (data-thread) and select the answer below,
as the earlier rose did. Hand: tgc01_hand. Facts only from the hero's FORCES and the case (Nova Schin, Zeca, África)."""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss
from .tgc02_planta import FORCES

T = S.text


def frame(i, x, y, fw, k, narrow=False):
    """One frame with origin x (left) and y (the cord's centre line); k scales heights."""
    key, label, note = FORCES[i][0], FORCES[i][1], FORCES[i][2]
    a, b = (x + 46, x + fw - 34) if i == 0 else (x + 30, x + fw - 30)
    o = []
    hy = y - 86 * k
    o += [name(x + fw / 2, hy, label, anchor='middle', size=12), rule(f'M{x},{hy + 10} H{x + fw}', S.INK, 1.0),
          gloss(x + fw / 2, y + 96 * k, note, anchor='middle', size=13.5)]
    if i == 0:      # liberdade: hollow marks, the cord chosen; the case is named here once, at reference weight
        o += [cord(a + 8, b - 8, y, amp=8 * k, half=18, taper=18), mark(a, y, S.INK, r=6.5), mark(b, y, S.INK, r=6.5),
              T(a, y + 28 * k, 'NOVA SCHIN', size=13.5, family=S.SANS, weight=500, fill=S.INK2, anchor='middle', letter_spacing='0.08em'),
              T(b, y + 28 * k, 'ZECA', size=13.5, family=S.SANS, weight=500, fill=S.INK2, anchor='middle', letter_spacing='0.08em')]
    elif i == 1:    # força obrigatória: taut, pulled
        o += [cord(a + 8, b - 8, y, amp=5 * k, half=15, taper=18), mark(a, y, S.INK, solid=True), mark(b, y, S.INK, solid=True),
              rule(f'M{b + 12},{y - 13 * k} l13,{13 * k} l-13,{13 * k}', S.INK2, 1.0), rule(f'M{a - 12},{y - 13 * k} l-13,{13 * k} l13,{13 * k}', S.INK2, 1.0)]
    elif i == 2:    # relatividade: África outside, dotted, does not tie
        cy = y - 22 * k
        o += [cord(a + 8, b - 8, cy, amp=7 * k, half=15, taper=18), mark(a, cy, S.INK, solid=True), mark(b, cy, S.INK, solid=True),
              mark(x + fw / 2, y + 44 * k, S.CONC, r=6), rule(f'M{x + fw / 2},{y + 36 * k} V{cy + 12 * k}', S.CONC, 1.5, dash='2 5'),
              name(x + fw / 2 + 14, y + 49 * k, 'África', col=S.CONC, size=13.5)]
    elif i == 3:    # função social: between limits, orange stop
        o += [rule(f'M{x},{y - 34 * k} H{x + fw}', S.INK2, 0.6), rule(f'M{x},{y + 34 * k} H{x + fw}', S.INK2, 0.6),
              cord(x + 10, b - 8, y, amp=8 * k, half=17, taper=18), mark(b, y, S.INK, solid=True),
              rule(f'M{x + fw - 70},{y - 34 * k} V{y + 34 * k}', S.CONC, 2.0)]
    else:           # boa-fé objetiva: a strand cut off
        o += [cord(a + 8, x + fw * 0.52, y, amp=7 * k, half=15, taper=18), mark(a, y, S.INK, solid=True),
              S.path(f'M{x + fw * 0.52},{y} C{x + fw * 0.66},{y} {x + fw * 0.7},{y - 28 * k} {x + fw - 14},{y - 28 * k}', fill='none',
                     stroke=S.CONC, stroke_width=2, stroke_linecap='round'),
              rule(f'M{x + fw * 0.64},{y + 16 * k} l13,{-26 * k}', S.CONC, 1.8)]
    hit = S.rect(x - 4, hy - 20, fw + 8, 96 * k + 86 * k + 50, fill='none', stroke='none', pointer_events='all')
    return f'<g data-thread="{key}" tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(label)}">' + hit + ''.join(o) + '</g>'


def desktop():
    W, FW, GAP, k, Y = 1100, 205, 18, 1.3, 168
    o = [frame(i, i * (FW + GAP) + 1, Y, FW, k) for i in range(5)]
    return S.svg(W, 310, 'As cinco forças sobre o vínculo de Zeca com a Nova Schin, em cinco quadros', o).replace('viewBox="0 0 1100 310"', 'viewBox="0 36 1100 274"', 1)


def narrow():
    o = [frame(i, 20, 112 + i * 168, 300, 0.95, True) for i in range(5)]
    return S.svg(340, 5 * 168 + 20, 'As cinco forças sobre o vínculo de Zeca com a Nova Schin', o)


def build(p):
    answers = ''.join(f'<p data-answer="{k}"' + ('' if i == 0 else ' hidden') + '>' + S.esc(a) + '</p>' for i, (k, l, n, g, a) in enumerate(FORCES))
    return ('<div class="force-rose"><div class="rose-desktop">' + desktop() + '</div><div class="rose-mobile">' + narrow()
            + '</div><div class="force-readout">' + answers + '</div></div>'), []
