"""Aula 07 hero, variant 3 (CEO pick, 29/11): one cord, one strand let go (the letter); the cord's twist carries on
through the four acts of André to the solution. Room is left top-left for the spliced clause. No params."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 336, 214


def build(p):
    letra = [H.cord(10, 420, Y, taper=24), H.mark(10, Y),
             H.bracket(10, 420, Y - 46, up=True, col=S.INK2), H.name(10, Y - 56, 'Art. 112', col=S.INK2),
             H.gloss(86, Y - 56, 'intenção declarada, sentido comum das partes'),
             H.name(10, Y + 96, 'Letra da cláusula'), H.gloss(10, Y + 116, 'preço ligado à renovação'),
             H.hit(0, Y - 80, 440, 230)]
    conduta = [H.mark(430, Y), H.cord(440, 1056, Y, amp=7, taper=24), H.mark(1066, Y, solid=True)]
    for x, t in [(720, 'gestão'), (820, 'passivo'), (920, 'parcela'), (1010, 'receitas')]:
        conduta += [H.rule(f'M{x},{Y - 12} V{Y - 26}', S.INK2, 1.0), H.gloss(x, Y - 34, t, anchor='middle', size=12.5)]
    conduta += [H.bracket(440, 1060, Y + 40, up=False, col=S.INK2), H.name(440, Y + 66, 'Art. 113', col=S.INK2),
                H.gloss(520, Y + 66, 'conjunto e execução, boa-fé e usos do tráfego'),
                H.name(430, Y + 96, 'Atos de André', anchor='middle'), H.gloss(430, Y + 116, 'gestão, passivo, parcela e receitas', anchor='middle'),
                H.name(1070, Y + 96, 'Solução · TJSP', col=S.DIF, anchor='end'), H.gloss(1070, Y + 116, 'efeito imediato', anchor='end'),
                H.hit(430, Y - 70, 650, 230)]
    solta = ['<g opacity="0.45">' + S.path(f'M436,{Y} C500,{Y} 540,{Y - 52} 640,{Y - 62}', fill='none', stroke=S.DIF, stroke_width=1.0, stroke_linecap='round') + '</g>',
             H.rule(f'M644,{Y - 74} L650,{Y - 50}', S.CONC, 2.0),
             H.gloss(560, Y - 88, 'a letra solta: renovação não condiciona', anchor='middle', col=S.CONC)]
    o = [H.wire('letra', 'A letra da cláusula', letra), H.wire('conduta', 'A conduta de André até a solução', conduta)] + solta
    return S.svg(W, HT, 'A letra da cláusula solta-se; o vínculo segue pela conduta de André até a solução do TJSP', o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="-4 0 {W + 12} {HT}"', 1), []
