"""Aula09 ch.4 instrument: four decided cases walked through the requisitos of CC 478, in the course's hand.
Each case is a focusable thread that runs until the requisito the court found missing.
Facts only from the page's own cases: STJ REsp 860.277/2010 (soja futura), TJSP Ap 0022991 (bingo),
TJSP Ap 0067544 (maquinario), Venosa p.74-76 (swap). No quantities; the stop position is categorical.
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss

T = S.text


def build(p):
    o = []
    gx = [520, 710, 900]
    heads = [('execução continuada', 'ou diferida'), ('acontecimento', 'extraordinário e imprevisível'), ('fora da álea', 'do contrato')]
    for x, (a, b) in zip(gx, heads):
        o += [name(x, 32, a, anchor='middle', size=11), gloss(x, 52, b, anchor='middle', size=13.5), rule(f'M{x},70 V300', S.GRID, 1.0, '2 5')]
    cases = [('Soja de safra futura', 'cotação em bolsa: a oscilação diária é inerente', 1),
             ('Bingo mantido por liminar', 'a cassação das liminares era conhecida das duas partes', 2),
             ('Compra de maquinário', 'preço e pagamento prefixados, sem menção ao câmbio', 1),
             ('Swap', 'a oscilação prevista é o risco do negócio', 2)]
    for i, (nm, why, stop) in enumerate(cases):
        y = 108 + i * 62
        o.append(f'<g data-case="{i}" tabindex="0" role="link" aria-label="{S.esc(nm)}">')
        o.append(S.rect(0, y - 28, 1000, 56, fill='none', stroke='none', pointer_events='all'))
        o += [name(20, y - 4, nm, size=11.5), gloss(20, y + 17, why, size=13.5)]
        sx = gx[stop]
        o += [mark(340, y, r=5.5), cord(346, sx - 12, y, amp=5, half=24)]
        for k in range(stop):
            o.append(mark(gx[k], y, r=5.5))
        o += [rule(f'M{sx - 7},{y - 7} L{sx + 7},{y + 7} M{sx - 7},{y + 7} L{sx + 7},{y - 7}', S.CONC, 2.0)]
        o.append('</g>')
    return S.svg(1000, 334, 'Quatro decisões percorrem os requisitos do art. 478; cada uma cai no que o tribunal não viu preenchido', o), []
