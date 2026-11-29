"""Aula 02 hero variant 3: CROSS-SECTION. The bond seen end-on, a pair of strands in the centre; the forces are rings and
a hatched zone around it (inner: partes; next: terceiros; outer: função social). Africa's wedge breaks the outer rings.
Hand: tgc01_hand. Hatching only where it means interference."""
from . import svg as S
from .tgc01_hand import rule, mark, name, gloss, art

W, H, CX, CY = 1000, 340, 330, 170


def ring(r, w, col, op=None, dash=None):
    return S.circle(CX, CY, r, fill='none', stroke=col, stroke_width=w, stroke_dasharray=dash, opacity=op)


def build(p):
    o = [ring(150, 0.6, S.INK2), ring(100, 1.0, S.INK), ring(52, 2.0, S.DIF),
         S.circle(CX - 10, CY, 17, fill='none', stroke=S.DIF, stroke_width=2), S.circle(CX + 10, CY, 17, fill='none', stroke=S.DIF, stroke_width=2, opacity='0.5')]
    # Africa: a hatched wedge cutting in from the right through the outer ring up to the terceiros ring
    o += S.hatch(CX + 105, CY - 20, 60, 40, step=6, stroke=S.CONC, stroke_width=0.8)
    o += [rule(f'M{CX + 150},{CY} H{CX + 235}', S.CONC, 1.6, dash='2 5'), mark(CX + 250, CY, S.CONC)]
    # leaders
    def lead(y, x, lab, note, col=S.INK, ax=640):
        return [rule(f'M{x},{y} H{ax - 8}', S.INK2, 0.6), name(ax, y + 4, lab, col=col, size=12), gloss(ax + 190, y + 4, note, size=13)]
    o += lead(CY - 110, CX + 10, 'Liberdade contratual', 'escolher e autovincular-se')
    o += lead(CY - 66, CX + 30, 'Força obrigatória', 'exigir o compromisso')
    o += lead(CY - 22, CX + 52, 'Relatividade', 'a prestação cabe às partes')
    o += lead(CY + 22, CX + 100, 'Boa-fé objetiva', 'agir com lealdade')
    o += lead(CY + 66, CX + 150, 'Função social', 'respeitar o vínculo alheio')
    o += [name(CX + 266, CY + 4, 'África', col=S.CONC, size=12), name(CX, CY + 4, 'Zeca', anchor='middle', size=11.5),
          art(640, 308, 'REsp 1.316.149/SP', size=12.5)]
    return S.svg(W, H, 'O vínculo de Zeca em corte, cercado pelas forças', o), []
