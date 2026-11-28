"""Aula 09, ch.1: what becomes of the contract once an abusive clause is struck, an instrument.
Sources: CDC art. 51, IV and §§1-2; art. 39, IV; CC art. 184 (utile per inutile non vitiatur); Venosa p. 58;
Luis Renato p. 13 (abuse: a lawful act that turns unlawful in its concrete circumstances); cláusula mandato
(Venosa/Luis Renato: indispensable to a sequence of deals or powers unrelated to the contracted purpose).
Params: none.
"""
from . import svg as S
from .tgc04_instr import W, label, frame
from .tgc01_hand import cord, rule, mark, name, gloss, art, bracket

H = 470
CH = [('a', 'Retirada sem ônus excessivo'), ('b', 'Retirada deixa ônus excessivo'),
      ('c', 'Cláusula mandato'), ('d', 'Exploração da fraqueza')]
AN = {
    'a': ('A cláusula cai e o contrato permanece', 'A nulidade não invalida o contrato (CDC, art. 51, §2º); a lacuna é integrada pelos arts. 112, 113 e 422,', 'e a parte separável sobrevive (CC, art. 184; utile per inutile non vitiatur).', True),
    'b': ('O contrato inteiro pode ser invalidado', 'Se, apesar dos esforços de integração, a ausência da cláusula impuser ônus excessivo a qualquer das partes,', 'o art. 51, §2º, do CDC admite a invalidação do contrato.', False),
    'c': ('Examina-se a relação com a finalidade contratada', 'A cláusula pode ser indispensável a uma sequência de negócios ou impor poderes sem relação com a finalidade;', 'a ausência de rol civil de cláusulas abusivas não impede esse controle.', False),
    'd': ('É o aspecto subjetivo da lesão no consumo', 'O art. 39, IV, descreve a exploração da fraqueza ou da ignorância do consumidor, segundo idade e saúde;', 'o aspecto objetivo está no art. 51, §1º, sem tarifamento de sobrepreço (Venosa).', False),
}


def _bond(x0, x1, y, col=None, clause=None):
    """The contract as a cord; the abusive clause is a hollow orange mark tied on it."""
    o = [cord(x0, x1, y, amp=6, half=24)]
    if clause is not None:
        o += [rule(f'M{clause},{y - 20} V{y + 20}', S.CONC, 2.0)]
    return o


def build(p):
    y = 130
    base = [name(40, 70, 'contrato', size=11.5), cord(40, 400, y, amp=6, half=24), mark(40, y, S.INK),
            rule(f'M220,{y - 22} V{y + 22}', S.CONC, 2.0), gloss(220, y - 34, 'cláusula abusiva', anchor='middle', size=14, col=S.CONC)]
    R = 500
    over = {}
    # a: the clause is lifted out, the gap is closed by integration, the cord stays whole
    over['a'] = [cord(R, 1040, y, amp=6, half=24), mark(R, y, S.INK),
                 rule(f'M{R + 120},{y - 22} V{y + 22} M{R + 140},{y - 22} V{y + 22}', S.CONC, 1.0, '3 3'),
                 gloss(R + 130, y - 34, 'retirada', anchor='middle', size=14, col=S.CONC),
                 art(R + 130, y + 52, 'arts. 112, 113 e 422', anchor='middle', size=12.5), gloss(R + 130, y + 72, 'integram a lacuna', anchor='middle', size=14),
                 gloss(R, y + 112, 'art. 184: o útil não se vicia pelo inútil', size=14, col=S.INK2)]
    # b: the cord is cut; the weight of what remains falls on one side
    over['b'] = [cord(R, R + 250, y, amp=6, half=24), cord(R + 330, 1040, y, amp=6, half=24), mark(R, y, S.INK),
                 rule(f'M{R + 270},{y - 22} L{R + 310},{y + 22} M{R + 270},{y + 22} L{R + 310},{y - 22}', S.CONC, 2.5),
                 name(R + 290, y - 36, 'invalidação', anchor='middle', size=11.5, col=S.CONC),
                 rule(f'M{R + 60},{y + 80} L{R + 400},{y + 98}', S.INK, 1.0), mark(R + 60, y + 80, S.INK, r=11, solid=True),
                 mark(R + 400, y + 98, S.INK, r=4),
                 gloss(R + 60, y + 124, 'uma parte: ônus excessivo', size=14, col=S.CONC), gloss(R + 400, y + 124, 'a outra', anchor='end', size=14)]
    # c: the clause threads out to other deals and powers; the contracted purpose stays apart
    over['c'] = [name(R - 8, y - 30, 'cláusula mandato', anchor='end', size=11.5, col=S.CONC), mark(R, y, S.CONC),
                 rule(f'M{R + 6},{y - 3} C{R + 90},{y - 3} {R + 100},{y - 70} {R + 200},{y - 70} H{R + 330} M{R + 6},{y} H{R + 330} '
                      f'M{R + 6},{y + 3} C{R + 90},{y + 3} {R + 100},{y + 70} {R + 200},{y + 70} H{R + 330}', S.INK, 1.5)]
    for yy, lab in [(y - 70, 'negócio 2'), (y, 'negócio 3'), (y + 70, 'poderes do mandato')]:
        over['c'] += [mark(R + 340, yy, S.INK, r=5), name(R + 356, yy + 4, lab, size=11)]
    over['c'] += [rule(f'M{R},{y + 18} V{y + 100}', S.CONC, 1.5, '4 4'), mark(R, y + 110, S.INK, r=7),
                  gloss(R + 20, y + 115, 'finalidade contratada', size=14)]
    # d: consumer weakness; the subjective aspect (art. 39) and the objective one (art. 51 par. 1)
    cx = R
    rows = [('idade', 40), ('saúde', 70), ('conhecimento', 30)]
    over['d'] = [name(cx, y - 52, 'consumidor', size=11.5)]
    for i, (lab, pos) in enumerate(rows):
        yy = y - 22 + i * 40
        over['d'] += [gloss(cx, yy - 8, lab, size=13.5), rule(f'M{cx},{yy} H{cx + 190}', S.GRID, 2.0),
                      rule(f'M{cx},{yy - 6} V{yy + 6} M{cx + 190},{yy - 6} V{yy + 6}', S.INK2, 1.0), mark(cx + pos * 1.8, yy, S.DIF, r=6)]
    over['d'] += [rule(f'M{cx + 215},{y - 50} V{y + 8}', S.DIF, 2.0), name(cx + 232, y - 36, 'subjetivo · art. 39, IV', size=11.5, col=S.DIF),
                  gloss(cx + 232, y - 14, 'exploração da fraqueza', size=14),
                  rule(f'M{cx + 215},{y + 36} V{y + 94}', S.INK, 1.0, '4 3'), name(cx + 232, y + 50, 'objetivo · art. 51, §1º', size=11.5),
                  gloss(cx + 232, y + 72, 'sem tarifa de sobrepreço', size=14, col=S.INK2)]
    return S.svg(W, H, 'Cláusula abusiva: o que ocorre com o contrato conforme a retirada e a conduta',
                 frame('Cláusula abusiva · o que acontece com o contrato', CH, AN, base, over, 292, 346, H)), []
