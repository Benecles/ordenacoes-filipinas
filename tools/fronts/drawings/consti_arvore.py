#!/usr/bin/env python3
"""The front of Direito Constitucional I: a living tree.

Roots are the experiences constitutions grew from; the root collar is the constituent power; the heartwood
cannot be cut; amendments, treaties and received law are grafts; the sawn branch is the unconstitutional law.

    python3 tools/fronts/drawings/consti_arvore.py            # writes the data JSON, then renders the front
"""
from __future__ import annotations

import json
import math
import random
import subprocess
import sys

from contratos_front import ROOT, Line, esc, label, num, strip, t, whipping  # noqa: F401
from objeto import WOOD_CSS, Limb, dim, fused, leaf, page, poly, rope_css, spray, wood

DATA = ROOT / 'tools/fronts/data/direito-constitucional-i.json'
GROUND = 334

# centre lines
TRUNK = [(404, 352), (400, 318), (397, 280), (401, 240), (404, 196)]
LIMBS = {
    'a': ([(401, 236), (372, 204), (326, 186), (276, 182), (222, 164)], 14, 3.4, 3),
    'b': ([(403, 212), (382, 166), (344, 126), (306, 100), (286, 72)], 14, 3, 5),
    'c': ([(404, 204), (414, 158), (410, 112), (424, 72), (420, 42)], 14, 3, 8),
    'd': ([(404, 214), (440, 166), (488, 134), (528, 112), (566, 78)], 14, 3, 13),
    'e': ([(402, 240), (440, 206), (478, 206), (512, 226), (548, 224), (580, 196), (604, 158)], 13, 3, 21),
}
SIDE = {  # smaller branches: start on a limb, leafy end
    'a1': [(326, 186), (296, 160), (262, 138), (236, 118)], 'a2': [(276, 182), (240, 184), (204, 190)], 'a3': [(372, 204), (340, 160), (322, 146)],
    'b1': [(344, 126), (338, 90), (350, 58)], 'b2': [(324, 112), (284, 112), (250, 92)],
    'c1': [(410, 112), (386, 84), (380, 52)], 'c2': [(418, 92), (448, 66), (464, 38)],
    'd3': [(440, 166), (452, 118), (446, 88)], 'd1': [(488, 134), (500, 96), (496, 62)], 'd2': [(528, 112), (566, 116), (602, 104)],
    'e1': [(548, 224), (582, 230), (616, 220)], 'e2': [(580, 196), (612, 196), (640, 184)],
}
ROOTS = {
    'r1': ([(396, 340), (352, 358), (292, 366), (232, 388), (176, 394)], 13, 1.2, 31),
    'r2': ([(400, 344), (372, 378), (334, 402), (306, 428)], 11, 1.2, 32),
    'r3': ([(410, 344), (434, 380), (474, 402), (502, 430)], 11, 1.2, 33),
    'r4': ([(412, 340), (458, 358), (520, 364), (580, 386), (634, 392)], 13, 1.2, 34),
}
ROOTLETS = [[(292, 366), (262, 356), (228, 360)], [(334, 402), (300, 404), (270, 418)], [(352, 358), (330, 380), (290, 394)],
            [(372, 378), (378, 404), (368, 432)], [(434, 380), (428, 408), (440, 436)], [(474, 402), (512, 404), (544, 420)],
            [(520, 364), (556, 356), (592, 362)], [(458, 358), (488, 380), (528, 390)], [(232, 388), (206, 404), (176, 412)],
            [(580, 386), (604, 404), (640, 412)]]


def g(name, body):
    return f'<g data-g="{name}">{body}</g>'


def crown_limbs():
    return ([Limb(p, 4.6, 1.1, 40 + i) for i, p in enumerate(SIDE.values())]
            + [Limb(p, r0, r1, seed) for p, r0, r1, seed in LIMBS.values()])


def foliage():
    out = ''
    for i, (p, *_r) in enumerate(LIMBS.values()):
        out += spray(p[-3:], 3, 34, 100 + i, size=13.5, twigs=4, reach=32)
    for i, p in enumerate(SIDE.values()):
        out += spray(p[-2:], 2, 27, 200 + i, size=12.5, twigs=3, reach=28)
    return out


def root_limbs():
    return ([Limb(p, 3.6, .8, 60 + i, rough=.12) for i, p in enumerate(ROOTLETS)]
            + [Limb(p, r0, r1, s, rough=.1) for p, r0, r1, s in ROOTS.values()])


def trunk_limbs():
    return [Limb(TRUNK, 31, 17, 2, flare=13, blunt=True)]


def part_cerne():
    """A window in the bark: the heartwood that no cut may reach."""
    cx, cy, w, h = 399, 282, 11.5, 31
    lens = lambda k: (f'M{num(cx)} {num(cy - h * k)}C{num(cx + w * 1.5 * k)} {num(cy - h * .45 * k)} {num(cx + w * 1.5 * k)} {num(cy + h * .45 * k)} '
                      f'{num(cx)} {num(cy + h * k)}C{num(cx - w * 1.5 * k)} {num(cy + h * .45 * k)} {num(cx - w * 1.5 * k)} {num(cy - h * .45 * k)} {num(cx)} {num(cy - h * k)}Z')
    return (f'<path d="{lens(1.16)}" class="o-face"/><path d="{lens(1)}" class="o-face dif"/>'
            + ''.join(f'<path d="{lens(k)}" class="o-thin dif"/>' for k in (.82, .64, .46, .28)) + f'<path d="{lens(.12)}" class="tie-knot"/>')


def graft(points, r0, seed, n=17):
    """A scion set into the wood and bound with twine: law that came from outside and now lives here."""
    limb = Limb(points, r0, 1.4, seed)
    return (spray(points[-2:], 2, n, seed, size=12.5, twigs=2, cls='dif', reach=24) + wood([limb], 'dif')
            + whipping(limb.line, 3, 15, r0 * .95, 'dif'))


def cut_face(x, y, rx, ry, a, cls=''):
    return f'<g transform="rotate({a} {x} {y})">' + ''.join(
        f'<ellipse cx="{num(x)}" cy="{num(y)}" rx="{num(rx * k)}" ry="{num(ry * k)}" class="{"o-face" if k == 1 else "o-thin"} {cls}"/>' for k in (1, .68, .38)) + '</g>'


def part_enxertos():
    return graft([(378, 310), (350, 304), (318, 292), (294, 272)], 7, 71) + graft([(470, 146), (492, 168), (528, 168), (556, 150)], 5.5, 73, 15)


def part_emenda():
    return graft([(424, 266), (452, 254), (480, 252), (508, 262)], 7, 72)


def part_corte():
    stub = Limb([(414, 300), (434, 294), (452, 291)], 8.5, 7.4, 81, blunt=True)
    fallen = Limb([(486, 326), (520, 321), (556, 324), (592, 318)], 7, 2, 82)
    f = Limb([(540, 322), (560, 308), (580, 302)], 2.6, .8, 83)
    f2 = Limb([(566, 323), (590, 328), (612, 324)], 2.2, .7, 84)
    saw = '<path d="M459 268L462 314" class="cut"/>'
    return wood([stub]) + cut_face(453, 291, 3.4, 7.6, -6, 'conc') + wood([f, f2, fallen], 'conc') + cut_face(485, 326, 3, 7, -8, 'conc') + saw


def part_toco():
    """The previous order: a felled trunk; what fits is carried over as a graft, the rest stays there."""
    body = Limb([(128, 346), (127, 318), (126, 292)], 24, 21, 91, flare=12, blunt=True)
    dead = Limb([(146, 318), (168, 306), (182, 286)], 4, 1, 92)
    dead2 = Limb([(168, 306), (184, 304), (196, 296)], 2, .6, 93)
    return (wood([dead2, dead], 'conc') + wood([body], dens=1.1) + cut_face(126, 291, 21, 6.4, 0)
            + '<path d="M134 284C156 250 230 246 280 274" class="o-move"/><path class="fix-head" d="M288 280L277.5 278L282 270Z"/>')


def soil():
    rng = random.Random(7)
    top, d = [], ''
    x = 56
    while x <= 700:
        top.append((x, GROUND + 1.6 * math.sin(x * .05) + rng.uniform(-.7, .7)))
        x += 9
    gaps = lambda x: 364 < x < 446 or 90 < x < 166
    line = ''
    for a, b in zip(top, top[1:]):
        if not gaps(a[0]):
            line += poly([a, b], False)
    for _ in range(250):
        x = rng.uniform(58, 694)
        y = GROUND + 4 + 30 * rng.random() ** 2.1
        if gaps(x):
            continue
        d += f'M{num(x)} {num(y)}l{num(rng.uniform(4, 13))} {num(rng.uniform(-.8, .8))}'
    grass = ''
    for _ in range(46):
        x = rng.uniform(60, 690)
        if gaps(x):
            continue
        for k in (-2.4, 0, 2.2):
            grass += f'M{num(x + k * .6)} {GROUND}q{num(k * .4)} -4 {num(k * 1.5)} -{num(rng.uniform(5, 9))}'
    return f'<path d="{line}" class="o-line"/><path d="{d}" class="o-thin"/><path d="{grass}" class="o-thin"/>'


def fruit(x, y, r, kind):
    """Three states of one promise: ripe, ripe but bound by a cord, and still in bud."""
    stem = f'<path d="M{num(x - 46)} {num(y - 20)}Q{num(x - 16)} {num(y - 30)} {num(x)} {num(y - r - 3)}" class="o-twig"/>'
    rng = random.Random(int(x + y))
    lv = leaf(x - 30, y - 25, -2.3, 17, rng) + leaf(x - 22, y - 27, .35, 16, rng) + leaf(x - 40, y - 22, 1.5, 14, rng)
    if kind == 'limitada':
        bud = (f'<path d="M{num(x)} {num(y - r - 4)}C{num(x + 9)} {num(y - 9)} {num(x + 7)} {num(y + 6)} {num(x)} {num(y + 13)}C{num(x - 7)} {num(y + 6)} {num(x - 9)} {num(y - 9)} {num(x)} {num(y - r - 4)}Z" class="o-face conc"/>'
               f'<path d="M{num(x)} {num(y - r - 4)}C{num(x - 3)} {num(y)} {num(x + 2)} {num(y + 4)} {num(x)} {num(y + 13)}M{num(x - 5.5)} {num(y - 8)}C{num(x - 2)} {num(y - 2)} {num(x - 2)} {num(y + 4)} {num(x - 2)} {num(y + 9)}M{num(x + 5.5)} {num(y - 8)}C{num(x + 3)} {num(y - 2)} {num(x + 3)} {num(y + 4)} {num(x + 2)} {num(y + 9)}" class="o-thin conc"/>')
        return stem + lv + bud
    c = 'dif'
    ball = f'<circle cx="{x}" cy="{y}" r="{r}" class="o-face {c}"/>'
    hat = ''
    for k in range(1, 9):
        q = r * (1 - k * .085)
        a0, a1 = math.radians(-28 + k * 4), math.radians(118 - k * 4)
        hat += f'M{num(x + q * math.cos(a0))} {num(y + q * math.sin(a0))}A{num(q)} {num(q)} 0 0 1 {num(x + q * math.cos(a1))} {num(y + q * math.sin(a1))}'
    ball += f'<path d="{hat}" class="o-thin {c}"/><path d="M{x - 3} {y - r + 1}q3 3 6 0" class="o-thin {c}"/>'
    if kind == 'contida':
        ball += (f'<path d="M{num(x - r - 1)} {num(y - 2)}Q{x} {num(y + 9)} {num(x + r + 1)} {num(y - 2)}M{num(x - r)} {num(y + 4)}Q{x} {num(y + 15)} {num(x + r)} {num(y + 4)}" class="cord-halo"/>'
                 f'<path d="M{num(x - r - 1)} {num(y - 2)}Q{x} {num(y + 9)} {num(x + r + 1)} {num(y - 2)}M{num(x - r)} {num(y + 4)}Q{x} {num(y + 15)} {num(x + r)} {num(y + 4)}" class="cord"/>')
    return stem + lv + ball


FR = (92, 204, 316)


def part_frutos():
    x = 812
    fan = ''.join(f'<path class="fan" d="M672 160C712 160 716 {y - 20} 758 {y - 20}"/>' for y in FR)
    return (fan + fruit(x, FR[0], 15, 'plena') + fruit(x, FR[1], 15, 'contida') + fruit(x, FR[2], 11, 'limitada')
            + label(x - 8, FR[0] + 37, 'eficácia plena', '14', 'dif') + label(x - 8, FR[1] + 37, 'contida', '14')
            + label(x - 8, FR[2] + 35, 'limitada', '14', 'conc'))


def words_raizes():
    return (label(150, 424, 'Inglaterra', '04') + label(282, 446, 'França', '05') + label(520, 446, 'Estados Unidos', '06')
            + label(664, 424, 'América Latina', '08'))


def words_tronco():
    return (label(236, 240, 'cláusulas pétreas', '12', 'dif', leader=(302, 237, 388, 268))
            + label(318, 352, 'poder constituinte', '11', 'strong', anchor='end', leader=(322, 347, 366, 344)))


def words_muda():
    return (label(262, 322, 'recepção', '16', 'dif') + label(112, 376, 'ordem anterior', '16') + label(560, 284, 'emenda', '12', 'dif', anchor='start')
            + label(626, 314, 'lei inconstitucional', '10', 'conc', anchor='start') + label(512, 190, 'tratados', '17', 'dif')
            + label(566, 254, 'mutação', '13', leader=(540, 249, 514, 234)))


def words_copa():
    return (label(136, 168, 'liberdades', '20') + label(208, 50, 'igualdade', '22') + label(422, -2, 'direitos sociais', '23')
            + label(604, 46, 'propriedade e moradia', '24', anchor='start') + label(648, 246, 'ambiente', '25', anchor='start'))


def art(only=None, speak=None, leaves=True):
    w = lambda f: f() if not speak or f is speak else ''
    has = lambda n: not only or n in only
    tree = [(n, f()) for n, f in (('direitos', crown_limbs), ('raizes', root_limbs), ('tronco', trunk_limbs)) if has(n)]
    before = [('raizes', soil()), ('muda', part_toco())]
    after = [('tronco', part_cerne()), ('direitos', foliage() if leaves else ''), ('muda', part_enxertos() + part_emenda() + part_corte()),
             ('raizes', w(words_raizes)), ('direitos', w(words_copa)), ('tronco', w(words_tronco)), ('muda', w(words_muda)), ('direitos', part_frutos())]
    put = lambda layers: ''.join(g(n, b) for n, b in layers if b and has(n))
    return put(before) + fused(tree, 1.1) + put(after)


def desktop_svg():
    return ('<svg class="vin-svg" viewBox="0 -14 900 466" role="group" aria-label="Uma árvore conta a vida da Constituição: as raízes são as '
            'experiências históricas, o cerne não pode ser cortado, os enxertos trazem direito novo, um galho serrado é a lei inconstitucional e a copa são os direitos.">'
            + art() + '</svg>')


def vignette(name, box):
    """The phone gets four close views of the same tree, each with its own words only."""
    only, speak, leaves = {'raizes': (('raizes', 'tronco'), words_raizes, False), 'tronco': (('tronco', 'raizes', 'direitos'), words_tronco, False),
                           'muda': (('tronco', 'muda', 'raizes', 'direitos'), words_muda, False),
                           'direitos': (('direitos', 'tronco'), words_copa, True)}[name]
    body = art(only, speak, leaves).replace(part_frutos(), '')
    return f'<svg class="vin-svg vin-{name}" viewBox="{box}" aria-hidden="true">{body}</svg>'


TITLES = {
    1: ('Da limitação do governante à Constituição moderna', 'O que mudou quando o poder passou a depender de uma Constituição feita para limitar quem governa?', 'Distinguir a Constituição antiga da moderna'),
    2: ('O que torna uma norma constitucional', 'Uma norma é constitucional pelo conteúdo, pela forma ou pelo lugar que ocupa?', 'Identificar uma norma constitucional'),
    3: ('Classificar Constituições e verificar como o poder as utiliza', 'O que se descobre ao classificar uma Constituição?', 'Classificar uma Constituição e medir sua relação com a realidade'),
    4: ('A soberania parlamentar britânica', 'Como se limita o poder onde o Parlamento pode mudar por lei as regras constitucionais?', 'Explicar a limitação do poder sem Constituição escrita'),
    5: ('A Revolução Francesa e a universalidade dos direitos', 'Por que a França declarou direitos antes de concluir a Constituição?', 'Situar a Declaração de 1789 e sua pretensão universal'),
    6: ('Quem constituiu os Estados Unidos', 'Como falar em nome do povo se a ratificação foi estado por estado?', 'Discutir a autoridade da Constituição de 1787'),
    7: ('Federação, representação e eleição nos Estados Unidos', 'Como dividir o poder entre União e estados mudou a representação?', 'Explicar a federação e a escolha do presidente'),
    8: ('A formação constitucional latino-americana e o caso brasileiro', 'Que escolhas constitucionais vieram da formação dos Estados latino-americanos?', 'Relacionar a formação do Brasil à sua Constituição'),
    9: ('Supremacia constitucional e força normativa', 'Se o poder de fato pesa tanto, em que sentido a Constituição ainda dirige a política?', 'Confrontar Lassalle e Hesse em um caso'),
    10: ('Quem guarda a Constituição', 'Por que a defesa da Constituição coube a órgãos diferentes, e como o Brasil combinou os modelos?', 'Distinguir os modelos de controle'),
    11: ('Poder constituinte originário, soberania e crise', 'De onde vem a autoridade para criar uma Constituição?', 'Separar poder constituinte e poderes constituídos'),
    12: ('Reforma constitucional e cláusulas pétreas', 'Até onde o Congresso pode mudar a Constituição?', 'Verificar os limites de uma emenda'),
    13: ('Autonomia estadual e mudança constitucional sem emenda', 'Como a Constituição muda de sentido sem mudar de texto?', 'Reconhecer a mutação e os limites da Constituição estadual'),
    14: ('Eficácia, aplicabilidade e função das normas constitucionais', 'O que já se pode exigir de uma norma constitucional?', 'Classificar a eficácia de uma norma'),
    15: ('Regras, princípios e limites da ponderação no caso Ellwanger', 'Como ponderar sem transformar a decisão em escolha pessoal?', 'Controlar as razões de uma ponderação'),
    16: ('A Constituição nova e o direito anterior', 'O que acontece com a lei antiga quando chega uma Constituição nova?', 'Decidir se uma lei anterior foi recepcionada'),
    17: ('A Constituição no espaço e os tratados de direitos humanos', 'Que posição os tratados ocupam diante da Constituição e das leis?', 'Situar um tratado na ordem brasileira'),
    18: ('Fundamentalidade, titularidade e funções dos direitos', 'Quem pode invocar um direito fundamental, e o que ele exige do Estado?', 'Reconhecer um direito fundamental e seu titular'),
    19: ('Dimensões dos direitos, cidadania brasileira e garantias', 'A história brasileira cabe na sequência das dimensões de direitos?', 'Relacionar direitos, história e garantias'),
    20: ('Liberdade religiosa, objeção de consciência e eficácia horizontal', 'Como proteger a consciência diante do Estado, de uma associação ou de um empregador?', 'Resolver um conflito de consciência'),
    21: ('Liberdade de expressão e comunicação social', 'Como proteger a circulação de ideias e a pessoa atingida por uma publicação?', 'Decidir um conflito entre expressão e personalidade'),
    22: ('Liberdade sexual, identidade e igualdade', 'Como a Constituição protege escolhas sobre sexualidade, identidade e família?', 'Aplicar liberdade e igualdade contra a discriminação'),
    23: ('Exigibilidade dos direitos sociais e judicialização', 'Quando se pode exigir em juízo uma prestação social?', 'Avaliar um pedido judicial de prestação social'),
    24: ('Propriedade, função social e moradia', 'Como decidir entre a propriedade e o direito de morar?', 'Resolver um conflito entre propriedade e moradia'),
    25: ('Meio ambiente e identidade cultural indígena', 'Como proteger o ambiente e os modos de vida indígenas no mesmo território?', 'Articular proteção ambiental e direitos indígenas'),
}

UNITS = (('O que é uma Constituição', (1, 2, 3)), ('As experiências históricas', (4, 5, 6, 7, 8)), ('Supremacia e guarda', (9, 10)),
         ('Criar, reformar e mudar', (11, 12, 13)), ('A norma constitucional em ação', (14, 15, 16, 17)),
         ('Teoria dos direitos fundamentais', (18, 19)), ('Os direitos em conflito', (20, 21, 22, 23, 24, 25)))

VIEWS = (
    ('tudo', 'A Constituição inteira', 'Como ela permanece e muda?',
     'A Constituição nasce de experiências históricas, sustenta os direitos e muda sem deixar de ser a mesma. A árvore mostra o que a alimenta, o que nela não se corta e o que se pode enxertar.', (1, 2, 3, 9)),
    ('raizes', 'As raízes', 'De que experiências ela vem?',
     'Inglaterra, França e Estados Unidos limitaram o poder por caminhos diferentes. A América Latina recebeu esses modelos e fez com eles outras escolhas.', (1, 4, 5, 6, 7, 8)),
    ('tronco', 'O tronco', 'O que sustenta todo o resto?',
     'O poder constituinte cria a Constituição, e dela dependem as outras normas. No centro ficam as cláusulas pétreas, que nenhuma emenda pode abolir.', (2, 3, 9, 11, 12)),
    ('muda', 'O que muda', 'O que entra, o que sai?',
     'A emenda e os tratados trazem normas novas. A recepção aproveita a lei anterior compatível. A mutação altera o sentido sem tocar o texto. A lei inconstitucional é afastada pelo controle.', (10, 12, 13, 16, 17)),
    ('direitos', 'Os direitos', 'O que já se pode exigir?',
     'Os direitos crescem do mesmo tronco e às vezes disputam o mesmo espaço. Cada norma produz efeitos em grau próprio: plena, contida ou limitada.', (14, 15, 18, 19, 20, 21, 22, 23, 24, 25)),
)

PHONE = (('direitos', 'Os direitos', '76 -28 750 306', (14, 15, 18, 19, 20, 21, 22, 23, 24, 25)),
         ('muda', 'O que muda', '28 100 800 300', (10, 12, 13, 16, 17)),
         ('tronco', 'O tronco', '168 150 400 250', (2, 3, 9, 11, 12)),
         ('raizes', 'As raízes', '96 300 640 156', (1, 4, 5, 6, 7, 8)))

CSS = rope_css() + WOOD_CSS + dim({'raizes': ('raizes',), 'tronco': ('tronco',), 'muda': ('muda', 'tronco'), 'direitos': ('direitos',)}) + """
.vin-svg .cord-halo { fill: none; stroke: var(--paper); stroke-width: 4; }
.vin-svg .cord { fill: none; stroke: var(--ink); stroke-width: 2; stroke-linecap: round; }
@media (max-width: 959px) and (orientation:portrait) {
  .vin-phone .vin-muda, .vin-phone .vin-tronco, .vin-phone .vin-raizes, .vin-phone .vin-direitos { max-width: 560px; }
  .vin-phone .lb { font-size: 23px; stroke-width: 5px; }
  .vin-phone .vin-tronco .lb { font-size: 15px; }
}
"""

EXAM = """<h2>Para as provas</h2>
<div class="vida-review">
  <a class="front-review" href="revisao-p1.html"><span>Revisão da P1</span><span aria-hidden="true">→</span></a>
  <a class="front-review" href="cartoes.html"><span>Cartões de estudo</span><span aria-hidden="true">→</span></a>
  <a class="front-review" href="atlas-constitucional.html"><span>Atlas constitucional</span><span aria-hidden="true">→</span></a>
</div>
<h3>Casos do STF</h3>
<div class="vida-review">
  <a class="front-review" href="aula-04-casos.html"><span>ADI 3.345</span><span aria-hidden="true">→</span></a>
  <a class="front-review" href="aula-06-casos.html"><span>ADI 2.096 e ADI 5.316</span><span aria-hidden="true">→</span></a>
  <a class="front-review" href="aula-06-casos-precatorios.html"><span>ADIs 2.356 e 2.362</span><span aria-hidden="true">→</span></a>
  <a class="front-review" href="aula-16-casos.html"><span>RE 778.889</span><span aria-hidden="true">→</span></a>
</div>"""


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    data.update({
        'n_aulas': 25, 'deck': 'De onde vem a Constituição, o que nela não se corta e o que dela se pode exigir?',
        'drawing': {'html': page(TITLES, VIEWS, PHONE, desktop_svg(), vignette), 'css': CSS, 'map': True},
        'exam_html': EXAM, 'min_placeholder': True, 'lessons': [],
        'units': [{'label': f'Unidade {u:02d}', 'title': title, 'desc': '', 'lessons': [
            {'href': f'aula-{n:02d}.html', 'label': f'Aula {n:02d}', 'title': TITLES[n][0], 'complementary': False,
             'desc': TITLES[n][1], 'reg': {'does': TITLES[n][2], 'ask': TITLES[n][1]}} for n in lessons]}
            for u, (title, lessons) in enumerate(UNITS, 1)],
        'reg': {'rich': True, 'show_duration': True, 'note': 'Estimativa de 200 palavras por minuto, arredondada por aula.', 'exams': [{'label': 'Prova', 'date': '05/10', 'covers': [f'aula-{n:02d}.html' for n in range(1, 11)]}]},
    })
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    subprocess.run([sys.executable, str(ROOT / 'tools/fronts/front.py'), 'direito-constitucional-i'], check=True, cwd=ROOT)


if __name__ == '__main__':
    if sys.argv[1:2] == ['svg']:
        v = ':root{--paper:#f2ede2;--paper-2:#e9e2d2;--ink:#1e2733;--ink-2:#5b6068;--rule:#d5cdb9;--dif:#24509c;--conc:#b83a26;--serif:"Spectral",Georgia,serif;--sans:Archivo,Arial;--mono:"IBM Plex Mono",monospace}body{margin:0;background:var(--paper)}'
        open(sys.argv[2], 'w').write(f'<meta charset="utf-8"><style>{v}{CSS}svg.vin-svg{{width:1500px;height:777px;display:block;overflow:visible;margin:20px}}</style>{desktop_svg()}')
    else:
        main()
