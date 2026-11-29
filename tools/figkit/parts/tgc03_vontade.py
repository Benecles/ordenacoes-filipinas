"""Aula 03 c5, a passage turned into a ledger: how the will to accept is shown (expressa, tácita, silêncio)."""
from . import svg as S
from . import tgc01_hand as H
from . import tgc03_mao as M

W, HT = 1083, 300


def build(p):
    rows = [(78, 'Expressa', 'palavras ou gestos inteligíveis', 'o lance gestual em leilão', ''),
            (168, 'Tácita', 'conduta inequívoca', 'enviar a mercadoria pedida · iniciar a execução compatível com a oferta', ''),
            (258, 'Silêncio', 'em regra não aceita', 'convenção anterior · relações sucessivas · proposta solicitada · benefício exclusivo', 'art. 111')]
    o = [H.name(0, 26, 'Sinal', col=S.INK2, size=14.5), H.name(250, 26, 'A vontade no cordão', col=S.INK2, size=14.5),
         H.name(470, 26, 'O que a identifica', col=S.INK2, size=14.5), H.rule(f'M0,36 H{W}', S.INK, 1.0)]
    for i, (y, n, a, b, art) in enumerate(rows):
        o += [H.name(0, y + 4, n, size=13)]
        # a drawn sign: the strand of the proposta (2px) and the acceptance
        if i == 0:
            o += [H.rule(f'M250,{y} H430', S.DIF, 2.0), H.mark(430, y, solid=True)]
        elif i == 1:
            o += [H.rule(f'M250,{y} H430', S.DIF, 2.0), H.rule(f'M340,{y - 10} V{y + 10}', S.DIF, 1.0), H.mark(430, y, solid=True)]
        else:
            o += [H.rule(f'M250,{y} H340', S.DIF, 2.0), H.rule(f'M346,{y} H410', S.INK2, 1.0, '2 5')] + M.cut(372, y, h=26)[:1] + [H.mark(430, y, r=6.5)]
        o += [H.gloss(470, y - 4, a, size=14), H.gloss(470, y + 16, b, col=S.INK2, size=13)]
        if art:
            o += [H.art(1083, y - 4, art, anchor='end', size=14.5)]
        o += [H.rule(f'M0,{y + 38} H{W}', S.INK2, 0.6)]
    return S.svg(W, HT, 'Expressa, tácita e silêncio: três formas de a vontade de aceitar aparecer', o).replace(
        f'viewBox="0 0 {W} {HT}"', f'viewBox="-12 -4 {W + 24} {HT + 8}"', 1), []
