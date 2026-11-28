"""Aula 10, chapter 4: what leaving unilaterally costs. An instrument on a time axis.

The reader picks how the denúncia was given; the axis answers where the effect lands against the clause's
minimum notice, and what it costs. Sources: REsp 1.112.796/PR (prazo respeitado: sem lucros cessantes);
TJSP Ap 1102157-74.2013.8.26.0100 (aviso desrespeitado: multa contratual); CC art. 473, parágrafo único
(investimentos consideráveis: efeito após prazo compatível); TJPR Ap 616.115-5 (investimentos nascidos da
demanda, sem exigência: parágrafo único afastado). Params: none. Positions ordinal, no time scale.
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, bracket
from .tgc10_arvore import strand
from .tgc10_hand import options

W, H = 1080, 440
CH = [
    ('a', 'respeita o prazo da cláusula', 155),
    ('b', 'rompe antes do prazo da cláusula', 417),
    ('c', 'investimentos consideráveis', 679),
    ('d', 'investimentos nascidos da demanda', 941),
]
X0, XM, XEND = 100, 560, 1010
# key: (effect x, bar colour, extension?, head, why, ok)
ANS = {
    'a': (560, 'dif', False, 'Sem indenização por lucros cessantes',
          'Respeitado o prazo convencionado para a denúncia, não há lucros cessantes nem despesas das rescisões de empregados da contratada (REsp 1.112.796/PR).', True),
    'b': (330, 'conc', False, 'A multa contratual é devida',
          'Quem resilir contrato de serviços sem respeitar o prazo de aviso da cláusula deve a multa prevista (TJSP, Ap 1102157-74).', False),
    'c': (820, 'dif', True, 'A denúncia só produz efeito depois',
          'O art. 473, parágrafo único, adia o efeito até prazo compatível com a natureza e o vulto dos investimentos feitos para executar o contrato.', True),
    'd': (560, 'dif', False, 'O parágrafo único não protege',
          'Investimentos nascidos do aumento da demanda, sem exigência do contratante, numa relação de sete anos resilida aos quatro: o TJPR afastou o art. 473, parágrafo único.', False),
}


def build(p):
    o = [S.text(24, 30, 'Denúncia · quando produz efeito e o que custa · sem escala de tempo', size=13, family=S.MONO)]
    o += options(CH)
    y = 200
    o.append(rule(f'M{X0},{y} H1020', S.MUTED, 1))
    o.append(mark(X0, y, S.INK, r=6))
    o.append(name(X0, y - 24, 'notificação', anchor='middle', size=12))
    o.append(rule(f'M{XM},{y - 20} V{y + 20}', S.CONC, 1.6))
    o.append(gloss(XM, y + 42, 'mínimo da cláusula', size=14, col=S.CONC, anchor='middle'))
    for k, lab, cx in CH:
        ex, col, ext, head, why, ok = ANS[k]
        c = S.DIF if col == 'dif' else S.CONC
        vc = S.DIF if ok else S.CONC
        o.append(f'<g data-ans="{k}"' + ('' if k == 'a' else ' display="none"') + '>')
        o.append(cord(X0 + 6, ex - 12, y, amp=7, half=22, taper=28, col=S.DIF))
        if k == 'b':
            o.append(rule(f'M{ex},{y} H{XM}', S.CONC, 1.6, '3 6'))
        if ext:
            o.append(bracket(XM, ex, y + 28, up=False, col=S.DIF))
            o.append(gloss((XM + ex) / 2, y + 62, 'prazo compatível com o vulto dos investimentos', size=14, col=S.DIF, anchor='middle'))
        o.append(strand(f'M{ex - 12},{y} C{ex - 4},{y} {ex + 2},{y - 8} {ex + 24},{y - 9}'))
        o.append(strand(f'M{ex - 12},{y} C{ex - 4},{y} {ex + 2},{y + 8} {ex + 18},{y + 10}', light=True))
        o.append(mark(ex + 28, y - 9, c, r=4)); o.append(mark(ex + 22, y + 10, c, r=4))
        o.append(name(ex + 8, y - 26, 'efeito', anchor='middle', size=12, col=c))
        o.append(name(60, 332, head, col=vc, size=14))
        for i, ln in enumerate(S.wrap(why, 100)):
            o.append(S.text(60, 366 + i * 24, ln, size=16, family=S.SERIF))
        o.append('</g>')
    return S.svg(W, H, 'Denúncia: o efeito e o custo conforme o aviso dado', o), []
