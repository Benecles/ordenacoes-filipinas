"""Aula 02 hero variant 1: TIMELINE. The case as one long cord read left to right: Nova Schin's exclusivity ties Zeca,
Africa's strand reaches and does not tie, then three decisions stand along the line. Hand: tgc01_hand. Facts: hero part."""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, art

W, H, Y = 1000, 330, 150


def build(p):
    o = [cord(60, 430, Y, amp=7, half=22, taper=26), mark(60, Y, S.DIF), mark(430, Y, S.DIF),
         name(60, Y - 22, 'Nova Schin', anchor='middle', size=12), name(430, Y - 22, 'Zeca', anchor='middle', size=12),
         gloss(245, Y - 28, 'exclusividade', anchor='middle', size=13),
         rule(f'M470,{Y} H560', S.CONC, 1.8, dash='2 6'), rule(f'M552,{Y - 6} L561,{Y} L552,{Y + 6}', S.CONC, 1.8),
         mark(600, Y, S.CONC), name(600, Y + 34, 'África', col=S.CONC, anchor='middle', size=12),
         gloss(560, Y + 52, 'aliciamento · anuncia a Brahma', col=S.CONC, anchor='middle', size=13),
         rule(f'M660,{Y} H940', S.INK2, 0.6)]
    for i, (x, a, b, col) in enumerate(((690, '9ª Vara Cível · SP', 'morais de R$ 500 mil e R$ 100 mil', S.INK),
                                        (800, 'TJSP · 3ª Câmara', 'cerca de R$ 20 milhões', S.INK),
                                        (910, 'STJ · 03/06/2014', 'Andrighi prevalece', S.DIF))):
        up = i % 2 == 0
        yy = Y - 70 if up else Y + 40
        o += [rule(f'M{x},{Y} V{yy + (6 if up else -4)}', S.INK2, 0.6), mark(x, Y, col, 4.5, solid=True),
              name(x, yy - 2 if up else yy + 10, a, col=col, anchor='middle', size=11.5),
              gloss(x, yy + 14 if up else yy + 26, b, anchor='middle', size=12.5)]
    o += [art(940, 262, 'REsp 1.316.149/SP', anchor='end', size=12.5), rule(f'M60,284 H940', S.INK2, 0.6),
          gloss(60, 308, 'cinco forças atuam sobre este fio: liberdade · força obrigatória · relatividade · função social · boa-fé objetiva', size=12.5)]
    return S.svg(W, H, 'O caso de Zeca como uma linha do tempo', o), []
