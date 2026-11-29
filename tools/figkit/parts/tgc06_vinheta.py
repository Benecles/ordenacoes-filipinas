"""Aula 06 chapter openers: the stretch of the cord each chapter is about, one mark naming its move.
params: mode = sinalagma | excecao | inseguridade | adesao | redes. Hand: tgc01_hand (o vinculo)."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 96, 46


def _fade(inner, op='0.4'):
    return f'<g opacity="{op}">{inner}</g>'


def build(p):
    m = p.get('mode', 'sinalagma')
    o = []
    if m == 'sinalagma':
        o += [H.cord(60, W - 60, Y, amp=7, taper=24), H.mark(60, Y), H.mark(W - 60, Y),
              S.circle(541, Y, 15, fill='none', stroke=S.INK, stroke_width=1.6),
              H.name(60, 82, 'Comprador', anchor='middle', size=14.5), H.name(W - 80, 82, 'Empreendedora', anchor='middle', size=14.5),
              H.name(566, 22, 'Sinalagma', size=14.5), H.gloss(566, 82, 'reciprocidade das prestações')]
        t = 'Sinalagma: o cordão do comprador à empreendedora passa por uma argola'
    elif m == 'excecao':
        o += [H.cord(0, 520, Y, taper=24), _fade(H.cord(520, W, Y, amp=7, taper=24), '0.35'),
              H.rule(f'M520,{Y - 20} V{Y + 20}', S.CONC, 2.0), H.rule(f'M514,{Y - 20} H526 M514,{Y + 20} H526', S.CONC, 1.0),
              H.art(536, 24, 'art. 476', S.INK, size=14.5), H.name(536, 82, 'Exceção de contrato não cumprido', size=14.5),
              H.gloss(930, 82, 'a dívida permanece', col=S.CONC)]
        t = 'Exceção de contrato não cumprido: a exigência para no corte e a dívida permanece'
    elif m == 'inseguridade':
        o += [H.cord(0, 380, Y, taper=24), H.mark(380, Y),
              H.rule(f'M392,{Y} H748', S.INK2, 1.0, dash='2 7'), H.mark(760, Y, solid=True),
              _fade(H.cord(772, W, Y, amp=7, taper=24), '0.8'),
              H.art(380, 24, 'art. 477', anchor='middle', size=14.5), H.name(380, 82, 'Suspensão', anchor='middle', size=14.5),
              H.gloss(570, 30, 'até cumprimento ou garantia suficiente', anchor='middle'),
              H.name(760, 82, 'Garantia', anchor='middle', col=S.DIF, size=14.5)]
        t = 'Exceção de inseguridade: a prestação fica suspensa até cumprimento ou garantia suficiente'
    elif m == 'adesao':
        for i, yy in enumerate((16, 31, 46, 61, 76)):
            o.append(H.rule(f'M0,{yy} H{150 - (i % 2) * 22}', S.INK, 1.0))
        o += [S.path(f'M170,16 C230,16 230,{Y} 300,{Y} M170,76 C230,76 230,{Y} 300,{Y}', fill='none', stroke=S.INK2, stroke_width=1.0),
              H.cord(300, W, Y, taper=24), H.mark(300, Y, solid=True),
              H.name(8, 94, 'Cláusulas pré-redigidas', col=S.INK2, size=14.5),
              H.name(320, 22, 'Adesão', size=14.5), H.gloss(320, 82, 'o aderente se limita a subscrever')]
        t = 'Contrato de adesão: cláusulas já redigidas convergem num só cordão que o aderente subscreve'
    else:
        for yy in (18, 46, 74):
            o.append(H.cord(0, 700, yy, amp=4, half=26, taper=24))
        o += [H.rule(f'M716,18 H728 V74 H716', S.INK2, 1.0), H.rule(f'M728,{Y} H760', S.INK2, 1.0), H.mark(766, Y, solid=True),
              H.name(786, 28, 'Contratos coligados', size=14.5), H.gloss(786, 82, 'vínculos distintos, uma só operação')]
        t = 'Contratos coligados: vínculos distintos reunidos numa só operação'
    return S.svg(W, HT, t, o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -12 {W} {HT + 24}"', 1), []
