"""Aula 10 portrait hero (MOBILE.md §3): The fringe (replacing the old tree!) — vertical cord forking into all ways a contract ends."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 470
CX = 52


def build(p):
    ends = [
        ('#c2', 'Distrato', 'acordo extintivo · art. 472'),
        ('#c3', 'Denúncia', 'resilição unilateral · art. 473'),
        ('#c3', 'Revogação', 'retirada prevista em lei'),
        ('#c4', 'Resolução', 'inadimplemento · arts. 474–475'),
        ('#c4', 'Onerosidade', 'desequilíbrio superveniente'),
        ('#c5', 'Nulidade / Anulação', 'defeito na formação'),
    ]
    o = [
        H.name(16, 18, 'Extinção · fim do vínculo', col=S.INK, portrait=True),
        H.cord(46, 412, CX, amp=6.0, half=22, taper=20, portrait=True),
        H.mark(CX, 46, S.INK, portrait=True),
    ]
    for i, (href, label, sub) in enumerate(ends):
        y = 92 + i * 50
        o.append(
            f'<a href="{href}">'
            + H.rule(f'M{CX},{y} H106', S.CONC, 1.6)
            + H.mark(106, y, S.CONC, r=4.5)
            + H.name(118, y - 2, label, col=S.CONC, portrait=True)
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
