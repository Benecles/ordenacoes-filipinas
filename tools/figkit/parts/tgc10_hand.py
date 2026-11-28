"""Aula 10 helpers (no build): option words for the instruments, set like the course front's labels."""
from . import svg as S
from .tgc01_hand import gloss, rule


def options(ch, y=76):
    o = []
    for k, lab, cx in ch:
        o.append(f'<g data-opt="{k}" tabindex="0" role="button" aria-label="{S.esc(lab)}">')
        o.append(S.rect(cx - 126, y - 26, 252, 44, fill='none', stroke='none', pointer_events='all'))
        o.append(gloss(cx, y, lab, size=15, anchor='middle', col=S.INK))
        o.append(f'<path data-ul d="M{cx - 120},{y + 10} H{cx + 120}" fill="none" stroke="var(--muted)" stroke-width="1"/>')
        o.append('</g>')
    return o
