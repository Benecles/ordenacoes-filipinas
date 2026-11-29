"""Aula 04 hero variant 2: five small multiples of one frame. The same two parties and the same cord; each frame
displaces one element of the formed agreement. Language: small multiples (craft 5)."""
from . import svg as S
from . import tgc01_hand as H

W, HT, FW = 1084, 280, 208


def build(p):
    o = []
    names = [('estipulação em favor de terceiro', 'direito próprio à prestação'),
             ('fato de terceiro', 'recusa: responde quem prometeu'),
             ('pessoa a declarar', 'assume desde a celebração'),
             ('preliminar', 'dever de celebrar o definitivo'),
             ('arras', 'entrega do sinal')]
    for i, (nm, gl) in enumerate(names):
        x0 = 8 + i * (FW + 8)
        a, b, y = x0 + 22, x0 + FW - 22, 120
        if i:
            o.append(H.rule(f'M{x0 - 4},40 V250', S.INK2, 0.5))
        o += [H.cord(a, b, y, amp=6, half=18, taper=20, w=1.0) if False else '', H.cord(a, b, y, amp=6, half=18, taper=20),
              H.mark(a, y, S.DIF), H.mark(b, y, S.DIF)]
        if i == 0:
            o += [H.rule(f'M{(a + b) // 2},{y - 8} V56', S.DIF, 2.0), H.mark((a + b) // 2, 50, S.DIF)]
        elif i == 1:
            o += [H.rule(f'M{b},{y} V190', S.INK, 1.4, '3 5'), H.mark(b, 196), H.rule(f'M{b - 12},150 h24', S.CONC, 2.4)]
        elif i == 2:
            o += [H.rule(f'M{b - 30 + k * 7},{y - 26} q-6,9 0,17 t0,17 t0,17 t0,17', S.INK2, 1.0) for k in range(2)]
            o.append(H.mark(b, y, S.DIF, solid=True))
        elif i == 3:
            o += [H.rule(f'M{b},{y} H{b + 0}', S.INK, 1.4), H.rule(f'M{b - 36},{y - 14} V{y + 14}', S.INK, 1.4)]
            o.append(H.rule(f'M{b - 36},{y + 40} H{b}', S.INK, 1.4, '3 5'))
            o.append(H.mark(b, y + 40))
        else:
            m = (a + b) // 2
            o += [H.rule(f'M{m},{y + 6} V{y + 20}', S.INK, 2.0), H.rule(f'M{m - 5},{y + 20} H{m - 28} V{y + 42} H{m - 5}', S.INK, 1.2),
                  H.rule(f'M{m + 5},{y + 20} H{m + 28} V{y + 42} H{m + 5}', S.INK, 1.2)]
        o += [H.name(x0 + 6, 232, nm if i != 0 else 'em favor de terceiro', size=11.5),
              H.gloss(x0 + 6, 252, gl, size=12.5)]
    return S.svg(W, HT, 'Cinco molduras do mesmo acordo, cada uma com um elemento deslocado', o), []
