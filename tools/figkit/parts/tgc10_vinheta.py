"""Aula 10 chapter openers: the stretch of the cord this chapter is about, with one mark naming its move.
params: mode = cumprimento | impossibilidade | distrato | denuncia | resolucao | liquidacao. Hand: tgc01_hand (o vinculo)."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 96, 46


def build(p):
    m = p.get('mode', 'cumprimento')
    o = []
    if m == 'cumprimento':
        o += [H.cord(60, 700, Y, taper=24), H.mark(60, Y), H.mark(700, Y, solid=True),
              H.bracket(60, 700, 16, up=True),
              H.name(380, 10, 'Cumprimento', col=S.DIF, anchor='middle'),
              H.name(60, 86, 'Nasce'), H.name(700, 86, 'Termina', anchor='end'),
              H.gloss(724, Y + 4, 'o contrato nasce para terminar')]
        t = 'Cumprimento: o vínculo nasce e termina quando o programa se realiza'
    elif m == 'impossibilidade':
        o += [H.cord(0, 560, Y, taper=24), H.rule(f'M566,{Y} H632', S.INK2, 1.0, '3 5'),
              H.rule(f'M640,{Y - 20} V{Y + 20}', S.CONC, 2.0),
              H.name(664, Y - 8, 'Impossibilidade', col=S.CONC),
              H.gloss(664, Y + 14, 'sem culpa do devedor, resolve-se a obrigação'), H.art(664, Y + 34, 'art. 248')]
        t = 'Impossibilidade: o cordão para diante de um obstáculo'
    elif m == 'distrato':
        o += [H.cord(0, 430, Y, taper=24),
              S.path(f'M430,{Y} C520,{Y} 600,{Y - 22} 760,{Y - 22}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
              S.path(f'M430,{Y} C520,{Y} 600,{Y + 22} 760,{Y + 22}', fill='none', stroke=S.DIF, stroke_width=2,
                     stroke_linecap='round', opacity='0.5'),
              H.mark(766, Y - 22, S.DIF, r=4.5), H.mark(766, Y + 22, S.DIF, r=4.5),
              H.name(792, Y - 4, 'Distrato'), H.gloss(792, Y + 16, 'a harmonia de vontades que desfaz o vínculo'),
              H.art(400, 86, 'art. 472')]
        t = 'Distrato: as duas vontades desatam o vínculo'
    elif m == 'denuncia':
        o += [H.cord(0, 520, Y, taper=24), H.bracket(300, 520, 16, up=True),
              H.name(410, 10, 'Aviso prévio', col=S.INK2, anchor='middle'),
              S.path(f'M520,{Y} H700', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'), H.mark(700, Y, S.DIF, solid=True),
              S.path(f'M520,{Y} C570,{Y} 600,{Y + 4} 620,{Y + 22}', fill='none', stroke=S.DIF, stroke_width=2,
                     stroke_linecap='round', opacity='0.5'),
              H.mark(624, Y + 26, S.DIF, r=4.5),
              H.name(724, Y - 6, 'Denúncia'), H.gloss(724, Y + 16, 'produz efeito depois do aviso')]
        t = 'Denúncia: uma ponta se solta depois do aviso'
    elif m == 'resolucao':
        o += [H.cord(0, 494, Y, taper=24), H.rule(f'M494,{Y - 16} L506,{Y + 16}', S.CONC, 2.4),
              H.cord(530, 740, Y, taper=24), H.mark(530, Y, S.DIF), H.mark(740, Y, S.DIF, solid=True),
              H.name(764, Y - 4, 'Resolução', col=S.CONC), H.gloss(764, Y + 16, 'libera o prejudicado da contraprestação')]
        t = 'Resolução: um corte limpo no cordão'
    else:
        o += [H.cord(0, 600, Y - 8, taper=24), H.mark(600, Y - 8, solid=True),
              H.rule(f'M600,{Y - 2} C560,{HT + 4} 220,{HT + 4} 180,{Y - 2}', S.INK2, 1.0),
              H.rule(f'M193,{Y + 14} l-9,-8 M193,{Y + 14} l-1,-11', S.INK2, 1.0),
              H.name(640, Y - 14, 'Restituição'), H.gloss(640, Y + 6, 'devolve o que se recebeu em razão do vínculo desfeito')]
        t = 'Liquidação: o vínculo termina e a restituição volta pelo caminho'
    return S.svg(W, HT, t, o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -12 {W} {HT + 24}"', 1), []
