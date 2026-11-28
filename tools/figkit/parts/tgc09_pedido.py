"""Aula 09, ch.5: which power answers which request, laid on the line of instalments (an instrument).
Sources: CC arts. 478-480, 317; Pereira III p. 150 (instalments paid before suit are not revisable; those given or
received pending the suit are subject to modification at execution of the sentence); Luis Renato p. 27 (offer must
be determinate); Venosa p. 71. Categorical positions, no scale. Params: none.
"""
from . import svg as S
from .tgc04_instr import W, label, frame
from .tgc01_hand import cord, rule, mark, name, gloss, art, bracket

H = 476
CH = [('a', 'Devedor pede resolução'), ('b', 'Réu oferece modificação'), ('c', 'Só uma parte deve'),
      ('d', 'Parcelas na pendência da lide'), ('e', 'Valor defasado (art. 317)')]
AN = {
    'a': ('Resolução do contrato, com efeitos desde a citação', 'O devedor da prestação onerada pede, no art. 478, a resolução; a sentença retroage à data da citação.', 'A modificação das bases não é conferida ao devedor nem, de ofício, ao juiz (Marino).', True),
    'b': ('A resolução pode ser evitada', 'O art. 479 atribui ao réu oferecer a modificação equitativa; a oferta determinada permite aferir o conteúdo,', 'e a genérica remete ao juiz as condições. Vontade de conversar não define o novo contrato.', False),
    'c': ('Redução ou novo modo de execução', 'O art. 480 autoriza, quando as obrigações couberem a apenas uma das partes,', 'que ela peça a redução da prestação ou a alteração do modo de executá-la.', False),
    'd': ('Só as parcelas da lide ficam sujeitas à modificação', 'As pagas antes do ingresso em juízo não se revêem; as dadas ou recebidas na pendência da lide', 'podem ser modificadas na execução da sentença. O devedor não suspende pagamentos por conta própria.', False),
    'e': ('O juiz corrige o valor, a pedido da parte', 'Por motivos imprevisíveis, a desproporção manifesta entre o valor devido e o do momento da execução', 'autoriza corrigir a prestação (art. 317), de modo a assegurar o valor real.', False),
}


def build(p):
    y = 120
    xs = [90 + i * 128 for i in range(8)]
    cut = (xs[3] + xs[4]) / 2
    base = [name(30, 78, 'carnê de parcelas', size=11.5), cord(60, 1030, y, amp=6, half=24)]
    for i, x in enumerate(xs):
        base += [mark(x, y, S.INK, r=7.5, solid=i < 4), art(x, y - 20, str(i + 1), anchor='middle', size=12)]
    base += [rule(f'M{cut},{y - 38} V{y + 24}', S.INK, 2.5), name(cut, y - 46, 'ingresso em juízo', anchor='middle', size=11),
             bracket(xs[0], xs[3], y + 44, up=True), gloss((xs[0] + xs[3]) / 2, y + 70, 'pagas antes da ação', anchor='middle', size=14, col=S.INK2),
             bracket(xs[4], xs[7], y + 44, up=True), gloss((xs[4] + xs[7]) / 2, y + 70, 'na pendência da lide', anchor='middle', size=14, col=S.INK2)]
    by = y + 96
    end = xs[7]
    def cross(x):
        return rule(f'M{x - 9},{y - 9} L{x + 9},{y + 9} M{x - 9},{y + 9} L{x + 9},{y - 9}', S.DIF, 2.2)
    over = {
        'a': [S.path(f'M{end},{by} H{cut + 4}', fill='none', stroke=S.DIF, stroke_width=2.2),
              rule(f'M{cut + 12},{by - 6} L{cut + 4},{by} L{cut + 12},{by + 6}', S.DIF, 2.2),
              *[cross(x) for x in xs[4:]],
              gloss(cut + 14, by + 22, 'retroage à citação', size=14, col=S.DIF), gloss(end, by + 22, 'o vínculo se extingue', anchor='end', size=14, col=S.DIF)],
        'b': [*[mark(x, by, S.DIF, r=6) for x in xs[4:]], *[rule(f'M{x},{y + 82} V{by - 8}', S.DIF, 1.0) for x in xs[4:]],
              rule(f'M{xs[4]},{by} H{end}', S.DIF, 1.0, '5 4'),
              gloss(xs[4], by + 28, 'oferta do réu: nova condição para as parcelas abertas', size=14, col=S.DIF)],
        'c': [S.circle(xs[6], y, 13, fill='none', stroke=S.DIF, stroke_width=2.2), rule(f'M{xs[6]},{y + 16} V{by - 8}', S.DIF, 1.0),
              mark(xs[6], by, S.DIF, r=4),
              gloss(xs[6] + 14, by + 4, 'redução da prestação', size=14, col=S.DIF),
              rule(f'M{xs[4]},{by + 30} H{xs[5] + 40}', S.DIF, 2.2, '2 5'), rule(f'M{xs[5] + 30},{by + 24} L{xs[5] + 40},{by + 30} L{xs[5] + 30},{by + 36}', S.DIF, 2.2),
              gloss(xs[4], by + 54, 'ou novo modo de execução', size=14, col=S.DIF)],
        'd': [rule(f'M{xs[0]},{y + 44} H{xs[3]}', S.CONC, 2.2), gloss(xs[0], by, 'parcelas já pagas: fora do alcance', size=14, col=S.CONC),
              rule(f'M{xs[4]},{y + 44} H{xs[7]}', S.DIF, 2.2), gloss(xs[4], by, 'modificáveis na execução da sentença', size=14, col=S.DIF)],
        'e': [rule(f'M{xs[6] - 24},{y - 4} H{xs[6] + 24}', S.INK, 1.0, '4 3'),
              rule(f'M{xs[6]},{y - 16} V{y - 56} M{xs[6] - 6},{y - 50} L{xs[6]},{y - 56} L{xs[6] + 6},{y - 50}', S.DIF, 2.2),
              gloss(xs[6] + 18, y - 38, 'valor real da prestação', size=14, col=S.DIF),
              gloss(xs[4], by, 'por motivos imprevisíveis, a desproporção manifesta é corrigida', size=14, col=S.DIF)],
    }
    return S.svg(W, H, 'Pedidos do art. 478 ao art. 480 e ao art. 317 sobre o carnê de parcelas',
                 frame('Revisão e resolução · o que cada pedido alcança', CH, AN, base, over, 296, 352, H)), []
