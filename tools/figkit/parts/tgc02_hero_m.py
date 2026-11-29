"""Aula 02 portrait hero (MOBILE.md §3): Five small multiples of the Nova Schin — Zeca bond stacked vertically at 350px."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 520


def build(p):
    items = [
        ('1 · Liberdade', 'escolher com quem e como contratar', 'free'),
        ('2 · Força obrigatória', 'pacta sunt servanda · vínculo firme', 'firm'),
        ('3 · Relatividade', 'terceiro (África) fora do vínculo', 'third'),
        ('4 · Função social', 'o contrato corre entre limites', 'limit'),
        ('5 · Boa-fé objetiva', 'lealdade e confiança exigem condutas', 'faith'),
    ]
    o = []
    for i, (title, sub, kind) in enumerate(items):
        y = 48 + i * 96
        if i > 0:
            o.append(H.rule(f'M16,{y - 36} H{W - 16}', S.GRID, 1.0))
        o += [
            H.name(16, y - 16, title, col=S.CONC if kind == 'limit' else S.INK, portrait=True),
            H.gloss(16, y + 38, sub, portrait=True),
            H.cord(28, 290, y + 10, amp=5.0, half=20, taper=20),
            H.mark(28, y + 10, S.INK, r=5.5),
            H.mark(290, y + 10, S.DIF, r=5.5, solid=(kind == 'firm')),
        ]
        if kind == 'third':
            o += [H.rule(f'M290,{y + 10} H328', S.CONC, 1.3, dash='3 3'), H.mark(328, y + 10, S.CONC, r=5.0)]
        elif kind == 'limit':
            o += [H.rule(f'M16,{y - 2} H304', S.CONC, 1.0), H.rule(f'M16,{y + 22} H304', S.CONC, 1.0)]
        elif kind == 'faith':
            o += [H.rule(f'M158,{y - 4} V{y + 24}', S.DIF, 1.5)]
    return S.svg(W, HT, 'As cinco forças sobre o vínculo Nova Schin — Zeca (versão vertical)', o), []
