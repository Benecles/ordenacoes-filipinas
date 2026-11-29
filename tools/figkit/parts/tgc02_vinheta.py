"""Aula 02 chapter openers: the stretch of the cord this chapter is about, one mark naming its move.
params: mode = liberdade | forca | relatividade | social | conduta. Hand: tgc01_hand (o vinculo)."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 96, 46


def build(p):
    m = p.get('mode', 'liberdade')
    o = []
    if m == 'liberdade':
        a = f'M0,18 C150,18 150,{Y} 300,{Y}'
        b = f'M0,74 C150,74 150,{Y} 300,{Y}'
        o += [S.path(a, fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
              S.path(b, fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round', opacity='0.5'),
              H.cord(300, W, Y, taper=24), H.mark(300, Y),
              H.name(314, 24, 'Autodeterminação'), H.gloss(314, 82, 'cada parte escolhe vincular-se')]
        t = 'Autodeterminação: duas vontades escolhem formar o vínculo'
    elif m == 'forca':
        o += [H.cord(8, 700, Y, amp=5, taper=24), H.mark(8, Y, solid=True), H.mark(700, Y, solid=True),
              H.rule(f'M24,{Y - 22} H676', S.INK2, 1.0), H.rule(f'M24,{Y - 27} V{Y - 17} M676,{Y - 27} V{Y - 17}', S.INK2, 1.0),
              H.name(350, 12, 'Força obrigatória', anchor='middle'),
              H.gloss(730, Y + 4, 'o credor pode contar com a prestação')]
        t = 'Força obrigatória: o vínculo esticado entre devedor e credor'
    elif m == 'relatividade':
        o += [H.cord(60, 560, Y, taper=24), H.mark(60, Y, solid=True), H.mark(560, Y, solid=True),
              H.name(60, 82, 'Partes', anchor='middle'),
              H.rule(f'M650,{Y} H800', S.CONC, 1.6, dash='2 6'), H.mark(820, Y, S.CONC),
              H.rule(f'M610,{Y - 12} V{Y + 12}', S.CONC, 2.0),
              H.name(820, 82, 'Terceiro', col=S.CONC, anchor='middle'),
              H.gloss(850, Y - 14, 'não deve, mas respeita')]
        t = 'Partes ligadas e terceiro que respeita sem dever a prestação'
    elif m == 'social':
        o += [H.rule(f'M0,16 H{W}', S.INK2, 1.0), H.rule(f'M0,{HT - 14} H{W}', S.INK2, 1.0),
              H.cord(0, 620, Y, amp=7, taper=24), H.mark(620, Y, solid=True),
              H.rule(f'M470,{Y - 17} V{Y + 17}', S.CONC, 2.0),
              H.name(470, 82, 'Função social', col=S.CONC, anchor='middle'),
              H.gloss(650, Y + 4, 'a liberdade exercida dentro dos limites'), H.art(650, Y - 14, 'art. 421')]
        t = 'Função social: o vínculo corre entre limites'
    else:
        o += [H.cord(0, 520, Y, taper=24), H.mark(520, Y, solid=True),
              S.path(f'M520,{Y} C600,{Y} 640,{Y - 24} 760,{Y - 24}', fill='none', stroke=S.CONC, stroke_width=1.8, stroke_linecap='round'),
              H.rule(f'M770,{Y - 36} l-10,24 M762,{Y - 36} l-10,24', S.CONC, 1.4),
              H.name(520, 82, 'Terceiro ofensor', col=S.CONC, anchor='middle'),
              H.gloss(800, Y - 20, 'rompe o vínculo alheio e repara')]
        t = 'Terceiro ofensor: o fio rompido pede reparação'
    return S.svg(W, HT, t, o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -12 {W} {HT + 24}"', 1), []
