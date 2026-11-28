"""Aula 09, ch.6: the common base under both parties, and what removes it (an instrument).
Sources: Luis Renato pp. 24, 29-30 (stable exchange rate as the shared circumstance; leasing, STJ split the loss);
CC art. 166, III (motive common to both and unlawful); frustração do fim and Enunciado 166 (coroação, art. 421);
CDC art. 6, V (supervening facts without the unforeseeability of art. 478). Categorical drawing. Params: none.
"""
from . import svg as S
from .tgc04_instr import W, dot, label, frame
from .tgc01_hand import cord, rule, mark, name, gloss, art

H = 452
CH = [('a', 'Câmbio estável (leasing)'), ('b', 'Motivo ilícito comum'), ('c', 'Cortejo cancelado'), ('d', 'Fato posterior no consumo')]
AN = {
    'a': ('A base comum desaparece para os dois', 'A circunstância compartilhada era um câmbio estável, sem expectativa de alteração extraordinária;', 'o STJ repartiu igualmente o prejuízo da desvalorização entre as partes.', True),
    'b': ('O negócio é nulo (art. 166, III)', 'O motivo comum a ambas as partes é ilícito: o imóvel locado para um cassino ilegal parece lícito,', 'mas a causa compartilhada o contamina. É construção interpretativa, distinta da regra expressa.', False),
    'c': ('Frustração do fim, fora dos arts. 478–480', 'A sacada ainda podia ser alugada, mas a finalidade comum se perdera;', 'o Enunciado 166 situa o caso no art. 421, sem desequilíbrio entre as prestações.', False),
    'd': ('Revisão sem imprevisibilidade (CDC, art. 6º, V)', 'O fato superveniente que torna a prestação excessivamente onerosa basta;', 'não se exige o acontecimento extraordinário e imprevisível nem a extrema vantagem do art. 478.', False),
}


def build(p):
    ax, bx = 150, 930
    dy, gy = 88, 186
    mid = (ax + bx) / 2
    base = [rule(f'M30,{gy} H1050', S.INK2, 1.0), *S.hatch(30, gy, 1020, 9, step=10, stroke=S.GRID, stroke_width=1),
            cord(ax, bx, dy, amp=6, half=24), mark(ax, dy, S.INK), mark(bx, dy, S.INK),
            name(ax - 18, dy + 4, 'uma parte', anchor='end', size=11.5), name(bx + 18, dy + 4, 'outra parte', size=11.5),
            gloss(mid + 34, 146, 'circunstância que ambas as partes tinham por assente', size=14, col=S.INK2),
            name(ax + 30, dy + 34, 'base comum da operação', size=11)]
    for x in (ax, bx):
        base.append(rule(f'M{x - 7},{dy + 8} V{gy} M{x + 7},{dy + 8} V{gy}', S.INK, 1.0))
    base.append(rule(f'M{mid - 12},{dy + 8} V{gy} M{mid + 12},{dy + 8} V{gy}', S.INK, 1.0))
    over = {
        'a': [rule(f'M{mid - 12},{dy + 8} V{gy} M{mid + 12},{dy + 8} V{gy}', S.DIF, 2.0, '4 4'),
              rule(f'M{ax + 30},{gy + 16} H{mid - 20} M{mid + 20},{gy + 16} H{bx - 30}', S.DIF, 2.2),
              gloss(ax + 100, gy + 30, 'metade do prejuízo', anchor='middle', size=14, col=S.DIF), gloss(bx - 100, gy + 30, 'metade do prejuízo', anchor='middle', size=14, col=S.DIF),
              gloss(mid, gy + 30, 'câmbio estável desaparece', anchor='middle', size=14, col=S.DIF)],
        'b': [rule(f'M{ax},{dy - 12} H{bx}', S.CONC, 2.0, '6 4'), rule(f'M{mid - 14},{dy - 26} L{mid + 14},{dy - 4} M{mid - 14},{dy - 4} L{mid + 14},{dy - 26}', S.CONC, 2.8),
              gloss(mid, gy + 28, 'motivo ilícito comum a ambas: nulidade', anchor='middle', size=14, col=S.CONC),
              gloss(mid, gy + 50, 'o aluguel do imóvel para o cassino parece lícito', anchor='middle', size=14, col=S.INK2)],
        'c': [mark(bx - 100, dy - 46, S.CONC, r=6), rule(f'M{bx - 108},{dy - 54} L{bx - 92},{dy - 38} M{bx - 108},{dy - 38} L{bx - 92},{dy - 54}', S.CONC, 2.0),
              gloss(bx - 86, dy - 42, 'finalidade comum', size=14, col=S.CONC),
              gloss(mid, gy + 28, 'a prestação segue possível; o fim comum, não', anchor='middle', size=14, col=S.CONC),
              gloss(mid, gy + 50, 'Enunciado 166: frustração do fim, art. 421', anchor='middle', size=14, col=S.INK2)],
        'd': [rule(f'M{bx},{dy - 8} V{dy - 50}', S.DIF, 2.4), rule(f'M{bx},{dy - 50} L{bx - 26},{dy - 42} L{bx},{dy - 34}', S.DIF, 2.0),
              gloss(bx - 34, dy - 40, 'fato superveniente', anchor='end', size=14, col=S.DIF),
              rule(f'M{bx - 330},{dy - 8} V{dy - 50} M{bx - 330},{dy - 50} L{bx - 304},{dy - 42} L{bx - 330},{dy - 34}', S.INK2, 1.0, '3 3'),
              gloss(bx - 338, dy - 40, 'extraordinário e imprevisível', anchor='end', size=13, col=S.INK2),
              gloss(mid, gy + 28, 'CDC, art. 6º, V: basta o fato superveniente', anchor='middle', size=14, col=S.DIF),
              gloss(mid, gy + 50, 'sem as exigências do art. 478 (extrema vantagem, imprevisibilidade)', anchor='middle', size=14, col=S.INK2)],
    }
    return S.svg(W, H, 'A base comum sob as duas partes e o que a retira',
                 frame('Base do negócio · o que a retira e qual o regime', CH, AN, base, over, 272, 328, H)), []
