"""Network of contracts cited in REsp764901/RJ pp.6-9, in the course hand.

Three contracts (hollow dots) run into the empreendedor, who is joined to the âncora by the cord: one operation of
commercial finality, contracts kept distinct (the second and third, from the precedent, are dashed). The promised
exclusivity runs from the purchase straight to the anchor and is cut in orange (exclusividade violada). Facts:
REsp 764.901/RJ pp.6-9. Params: mobile (bool, default False). Geometry is schematic, not a statement that the two
cases are the same.
"""
from . import svg as S
from . import tgc01_hand as H


def build(p):
    mobile = p.get('mobile', False)
    w, h = (340, 330) if mobile else (880, 330)
    bx = 215 if mobile else 420
    ax = 312 if mobile else 720
    ys = (80, 160, 240)
    o = []
    o.append(H.rule(f'M{bx},{ys[0]} V{ys[2]}', S.INK, 1.0))
    for i, (y, t) in enumerate(zip(ys, ['Compra · Graciela', 'Reserva · precedente', 'Locação · precedente'])):
        o.append(H.rule(f'M54,{y} H{bx}', S.INK, 1.4 if not i else 1.0, None if not i else '5 4'))
        o.append(H.mark(44, y, S.INK, r=6.5))
        o.append(H.gloss(34, y + 28, t, S.INK))
    o.append(H.mark(bx, ys[1], S.DIF, r=11))
    o.append(H.name(bx + 18, ys[1] + 46, 'Empreendedor', anchor='start', size=12))
    o.append(H.cord(bx + 12, ax - 8, ys[1], amp=6 if mobile else 8, half=22))
    o.append(H.mark(ax, ys[1], S.DIF, r=7))
    o.append(H.name(ax, ys[1] + 34, 'Âncora', anchor='middle', size=12))
    ty = 34
    mx = (ax + 44) // 2
    for d in (f'M44,{ys[0] - 10} V{ty}', f'M44,{ty} H{mx - 12}', f'M{mx + 12},{ty} H{ax}', f'M{ax},{ty} V{ys[1] - 12}'):
        o.append(H.rule(d, S.CONC, 1.5))
    o.append(H.rule(f'M{mx - 8},{ty - 8} l16,16 m-16,0 l16,-16', S.CONC, 1.8))
    o.append(H.gloss(mx, ty - 14, 'exclusividade violada', S.CONC, anchor='middle'))
    o.append(H.gloss(w / 2 if mobile else bx, h - 14, 'Contratos distintos · finalidade comercial articulada', S.INK,
                     anchor='middle', size=14 if mobile else 15))
    return S.svg(w, h, 'Contratos em torno do shopping nos dois processos citados', o), []
