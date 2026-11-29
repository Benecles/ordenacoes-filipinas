"""Aula 06 hero variant 3: two lanes on a time ruler. Comprador and empreendedora each run a cord lane from the conclusion of the contract;
476 cuts both lanes where one prestação is not yet performed; 477 is a later mark, after conclusion. Craft items: 1, 2, 3, 6 (hatch = the zone where demand is blocked), 8, 9 (ghost lane)."""
from . import svg as S
from . import tgc01_hand as H


def build(p):
    y1, y2, x0, x1 = 120, 220, 150, 1030
    o = []
    o += [H.wire('preco', 'Rastrear o dever do comprador', [
        H.name(0, y1 + 4, 'Comprador', size=11.5), H.cord(x0, 520, y1, amp=7, half=26), H.mark(x0, y1),
        H.gloss(x0 + 6, y1 - 24, 'deve pagar pela loja prometida')])]
    o += [H.wire('loja', 'Rastrear o dever da empreendedora', [
        H.name(0, y2 + 4, 'Empreendedora', size=11.5), H.cord(x0, 520, y2, amp=7, half=26), H.mark(x0, y2),
        H.gloss(x0 + 6, y2 + 38, 'deve entregar nas condições prometidas')])]
    # 476: the lanes are cut together; beyond the cut a hatched zone: exigência blocked, cord ghosted
    o += [H.wire('476', 'Rastrear o art. 476', [
        H.rule(f'M520,{y1 - 34} V{y2 + 34}', S.CONC, 2.0),
        '<g opacity="0.3">' + H.cord(526, 760, y1, amp=7, half=26) + H.cord(526, 760, y2, amp=7, half=26) + '</g>',
        '<g opacity="0.45">' + ''.join(H.rule(f'M{x},{y1 - 20} l-10,{y2 - y1 + 40}', S.CONC, 0.5) for x in range(556, 760, 52)) + '</g>',
        H.art(520, y1 - 52, 'art. 476', S.INK, anchor='middle'),
        H.gloss(536, y2 + 62, 'antes de cumprida a sua obrigação, nenhum pode exigir a do outro', S.CONC)])]
    o += [H.wire('477', 'Rastrear o art. 477', [
        H.rule(f'M840,{y1 - 34} V{y2 + 34}', S.INK, 1.0), H.mark(840, (y1 + y2) // 2),
        H.art(852, y1 - 18, 'art. 477', S.INK),
        H.gloss(852, y1 + 2, 'depois de concluído o contrato,'), H.gloss(852, y1 + 22, 'o risco superveniente'),
        H.gloss(852, y1 + 42, 'permite suspender')])]
    o += [H.wire('sinalagma', 'Rastrear a reciprocidade das prestações', [
        H.rule(f'M{x0},{y1 - 34} V{y2 + 34}', S.INK2, 0.5), H.name(x0, 46, 'Sinalagma'),
        H.gloss(x0 + 118, 46, 'reciprocidade das prestações')])]
    o += [H.rule(f'M{x0},{y2 + 100} H{x1}', S.INK2, 0.5), H.rule(f'M{x1 - 8},{y2 + 95} L{x1},{y2 + 100} L{x1 - 8},{y2 + 105}', S.INK2, 0.5),
          H.gloss(x1, y2 + 118, 'sem escala de tempo', anchor='end', col=S.MUTED)]
    o = ['<g transform="translate(34 0)">' + ''.join(o) + '</g>']   # clear of the page spine in the left margin
    return S.svg(1080, 340, 'Sinalagma em duas faixas: comprador e empreendedora; o art. 476 corta as duas, o art. 477 vem depois de concluído o contrato', o), []
