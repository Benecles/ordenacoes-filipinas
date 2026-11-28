"""Aula 08, chapter 2: what travels when the vendedor of a compra e venda transfers something. In the course hand.
Params: none. A clickable instrument (data-opt / data-ans, wired by casa.js; selection styled by the page).
The comprador is a spine; each right the comprador holds is a rail from it and ends at whoever holds it.
Choices: cedo as promissórias (only the crédito moves, the vendedor keeps the duties), cedo a posição
(every row moves to the cessionário), cedo a posição sem a anuência do cedido (the ajuste waits, rows stay).
Sources: Luis Renato Ferreira da Silva pp. 3-7 (cessão de crédito x cessão da posição, anuência do cedido).
"""
from . import svg as S
from . import tgc01_hand as H
from .tgc04_instr import frame

W, HH = 1080, 520
XV, XC, XT = 150, 540, 930
ROWS = (('crédito pelo preço', 150), ('vício redibitório', 215), ('evicção', 280))
CHOICES = (('cred', 'Cedo as promissórias'), ('pos', 'Cedo a posição de vendedor'), ('sem', 'Cedo a posição sem o comprador'))
HOLD = {'cred': 'TVV', 'pos': 'TTT', 'sem': 'VVV'}
ANS = {
    'cred': ('Só o crédito circula', 'O vendedor continua vinculado ao contrato e responde por vício redibitório e evicção.',
             'O comprador mantém contra ele pretensão e ação; transferir créditos não transfere a posição.', True),
    'pos': ('A posição inteira passa', 'O cessionário assume a participação completa do vendedor, com direitos e deveres.',
            'As demandas por vício redibitório ou evicção passam a ser dirigidas a ele.', True),
    'sem': ('O ajuste aguarda o comprador', 'A cessão da posição exige as três vontades: cedente, cessionário e cedido.',
            'Até a anuência do comprador o vendedor segue vinculado e as pretensões ficam com ele.', False),
}


def _ghost(x, y):
    return S.circle(x, y, 6.5, fill=S.PAPER, stroke=S.CONC, stroke_width=1.8, stroke_dasharray='3 3')


def build(p):
    base = [H.mark(XC, 84, S.INK), H.name(XC, 62, 'Comprador', S.INK, anchor='middle', size=15),
            H.rule(f'M{XC},98 V{ROWS[-1][1] + 12}', S.MUTED, 1.2, '2 5')]
    for name, y in ROWS:
        base.append(H.gloss(XC + 14, y - 9, name, S.INK, size=16))
        base.append(S.circle(XC, y, 4, fill=S.INK, stroke=S.INK, stroke_width=1))
    over = {}
    for k, _ in CHOICES:
        o = []
        v_out, t_wait = k == 'pos', k == 'sem'
        if v_out:
            o += [_ghost(XV, 84), H.name(XV, 62, 'Vendedor', S.CONC, anchor='middle', size=15),
                  H.gloss(XV, 112, 'sai do contrato', S.CONC, anchor='middle', size=15)]
        else:
            o += [H.mark(XV, 84, S.INK), H.name(XV, 62, 'Vendedor', S.INK, anchor='middle', size=15)]
        if t_wait:
            o += [_ghost(XT, 84), H.name(XT, 62, 'Terceiro', S.CONC, anchor='middle', size=15),
                  H.gloss(XT, 112, 'aguarda a anuência', S.CONC, anchor='middle', size=15)]
        else:
            o += [H.mark(XT, 84, S.DIF), H.name(XT, 62, 'Terceiro', S.DIF, anchor='middle', size=15)]
        for (name, y), h in zip(ROWS, HOLD[k]):
            if h == 'T':
                o += [H.rule(f'M{XC + 6},{y} H{XT - 8}', S.DIF, 2.0), S.circle(XT, y, 6.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.8)]
            else:
                o += [H.rule(f'M{XC - 6},{y} H{XV + 8}', S.INK, 2.0), S.circle(XV, y, 6.5, fill=S.INK, stroke=S.INK, stroke_width=1.8)]
        if k == 'cred':
            o.append(H.gloss(XT, ROWS[0][1] + 28, 'recebe só as parcelas', S.DIF, anchor='middle', size=15))
        over[k] = o
    o = frame('o que acompanha a transferência do vendedor', CHOICES, ANS, base, over, 350, 430, HH)
    o[0] = o[0].replace('font-size="12"', 'font-size="13"', 1)  # title renders at 10 px on the page
    return S.svg(W, HH, 'Alcance da transferência: o crédito, a posição e a posição sem anuência', o), []
