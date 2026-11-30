"""Aula 10 portrait hero (MOBILE.md §3): The fringe (replacing the old tree!) — vertical cord forking into all ways a contract ends."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 470
CX = 52


def build(p):
    # the desktop fringe's six endings, same words and links (tgc10_arvore.LEAVES); orange only on the two cuts
    from .tgc10_arvore import LEAVES
    ends = [(href, nm, gl, k in ('impossibilidade', 'resolucao')) for k, nm, gl, href in LEAVES]
    o = [
        H.name(16, 18, 'Extinção · fim do vínculo', col=S.INK, portrait=True),
        H.cord(46, 412, CX, amp=6.0, half=22, taper=20, portrait=True),
        H.mark(CX, 46, S.INK, portrait=True),
    ]
    for i, (href, label, sub, cut) in enumerate(ends):
        col = S.CONC if cut else S.INK
        y = 92 + i * 50
        o.append(
            f'<a href="{href}">'
            + H.rule(f'M{CX},{y} H106', col, 1.6 if cut else 1.0)
            + H.mark(106, y, col, r=4.5)
            + H.name(118, y - 2, label, col=col, portrait=True)
            + H.gloss(118, y + 16, sub, portrait=True)
            + '</a>'
        )
    o += [
        '<a href="#c1">'
        + H.mark(CX, 412, S.DIF, solid=True, portrait=True)
        + H.name(CX + 22, 410, 'Satisfativa · cumprimento', col=S.DIF, portrait=True)
        + H.gloss(CX + 22, 428, 'execução regular do programa contratual', portrait=True)
        + '</a>'
    ]
    return S.svg(W, HT, 'A franja da extinção contratual (versão vertical)', o), []
