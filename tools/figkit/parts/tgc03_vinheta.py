"""Aula 03 chapter openers: the stretch of the cord this chapter is about, one mark naming its move (o vinculo).
params: mode = confianca | historia | tratativas | proposta | aceitacao | tempo. Hand: tgc01_hand, tgc03_mao."""
from . import svg as S
from . import tgc01_hand as H
from . import tgc03_mao as M

W, HT, Y = 1083, 96, 46


def build(p):
    m = p.get('mode', 'confianca')
    o = []
    if m == 'confianca':
        o += [H.rule(f'M0,{Y - 28} H{W}', S.INK2, 0.6), H.rule(f'M0,{Y + 28} H{W}', S.INK2, 0.6),
              H.cord(0, W, Y, taper=24), H.mark(660, Y), H.art(672, Y - 33, 'art. 422', size=14.5),
              H.name(0, Y + 46, 'Boa-fé objetiva', size=14.5), H.gloss(168, Y + 46, 'um padrão de conduta ajustado à relação', size=15)]
        t = 'Boa-fé objetiva: uma faixa de conduta acompanha o vínculo'
    elif m == 'historia':
        yrs = [(1850, 'Código Comercial'), (1916, 'Código Civil'), (1964, 'Couto e Silva'), (1990, 'CDC'), (2002, 'art. 422')]
        x0, x1 = 70, 1010
        px = lambda y: x0 + (y - 1850) * (x1 - x0) / (2002 - 1850)
        o += [H.cord(0, W, Y, taper=24)]
        for y, n in yrs:
            x = px(y)
            o += [H.mark(x, Y, r=4.5, solid=(y == 2002)), H.art(x, Y - 17, str(y), anchor='middle', size=14.5),
                  H.name(x, Y + 36, n, anchor='middle', size=14.5, col=S.DIF if y == 2002 else S.INK)]
        o += [H.gloss(px(1916) + 14, Y + 62, 'sem cláusula geral equivalente', size=15)]
        t = 'De 1850 a 2002: a boa-fé objetiva chega ao art. 422'
    elif m == 'tratativas':
        o += M.strands(0, 520, Y, gap=30) + M.cut(560, Y)
        o += [H.name(0, Y - 28, 'Asti', size=14.5), H.name(0, Y + 42, 'CBD', size=14.5),
              H.name(596, Y + 4, 'Tratativas', size=14.5), H.gloss(596, Y + 28, 'a ruptura frustra a expectativa de contratar', size=15)]
        t = 'Tratativas: duas fitas que se aproximam e são cortadas'
    elif m == 'proposta':
        o += [H.cord(8, 560, Y, taper=24), H.mark(8, Y), M.cut(560, Y)[0], M.cut(560, Y)[1],
              H.bracket(8, 540, Y - 28, up=True), H.name(8, Y - 40, 'Proponente', size=14.5),
              H.rule(f'M566,{Y} H880', S.INK2, 1.0, '2 5'), H.mark(880, Y), H.name(880, Y - 22, 'Oblato', anchor='middle', size=14.5),
              H.gloss(10, Y + 42, 'art. 427 · a proposta obriga o proponente', size=15),
              H.art(566, Y + 42, 'art. 428 · deixa de ser obrigatória', col=S.CONC, size=14.5)]
        t = 'Proposta: o vínculo obriga o proponente até o corte do art. 428'
    elif m == 'aceitacao':
        o += [H.rule(f'M0,{Y} H420', S.DIF, 2.0),
              S.path(f'M0,{Y + 38} C200,{Y + 38} 260,{Y} 420,{Y}', fill='none', stroke=S.DIF, stroke_width=2, opacity='0.5', stroke_linecap='round'),
              H.cord(420, W, Y, taper=24), H.mark(420, Y, solid=True),
              H.name(0, Y - 16, 'Proposta', size=14.5), H.name(0, Y + 60, 'Aceitação', size=14.5),
              H.gloss(440, Y - 18, 'a aceitação adere à proposta vigente', size=15)]
        t = 'Aceitação: a resposta se junta à proposta e o cordão se forma'
    else:
        xs = [(150, 'Declaração'), (390, 'Expedição'), (630, 'Recepção'), (870, 'Informação')]
        o += [H.cord(0, W, Y, taper=24)]
        for x, n in xs:
            on = n == 'Expedição'
            o += [H.mark(x, Y, r=5.5, solid=on), H.name(x, Y + 30, n, anchor='middle', size=14.5, col=S.DIF if on else S.INK)]
        o += [H.art(390, Y - 18, 'art. 434', anchor='middle', size=14.5), H.gloss(W, 6, 'o lugar segue a proposta · art. 435', anchor='end', size=15)]
        t = 'Tempo: quatro momentos possíveis, com o art. 434 na expedição'
    return S.svg(W, HT, t, o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="-40 -14 {W + 68} {HT + 38}"', 1), []
