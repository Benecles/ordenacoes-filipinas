"""Shared shell for fronts built around one drawn object (after the rope of Contratos).

The object itself lives in its own file; this one supplies organic limbs, leaves and the page parts.
"""
from __future__ import annotations

import json
import math
import random
import re

from contratos_front import CSS as ROPE_CSS, SCRIPT, Line, cap, esc, num, path, t  # noqa: F401


def poly(points, close=True):
    return 'M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in points) + ('Z' if close else '')


class Limb:
    """A tapering woody limb along a smooth line. Drawn in two passes so that limbs fuse where they meet."""

    def __init__(self, points, r0, r1, seed=1, flare=0.0, rough=.06, blunt=False):
        self.blunt = blunt
        self.line, self.r0, self.r1, self.flare = Line(points), r0, r1, flare
        self.rng = random.Random(seed)
        self.ph = [self.rng.uniform(0, 6.28) for _ in range(4)]
        self.rough = rough

    def r(self, s):
        u = s / self.line.length
        r = (self.r0 + (self.r1 - self.r0) * u ** .8) + self.flare * math.exp(-u * 9)
        return r if self.blunt else r * min(1, max(0, 1 - u) / .14) ** .6

    def off(self, s, k):
        (x, y), (nx, ny) = self.line.at(s)
        side = 0 if k > 0 else 2
        w = 1 + self.rough * (math.sin(s * .11 + self.ph[side]) + .6 * math.sin(s * .27 + self.ph[side + 1]))
        d = self.r(s) * k * w
        return x + nx * d, y + ny * d

    def outline(self, tip=True):
        n = max(6, int(self.line.length / 5))
        ss = [self.line.length * i / n for i in range(n + 1)]
        return [self.off(s, 1) for s in ss] + [self.off(s, -1) for s in reversed(ss)]

    def bark(self, dens=1.0):
        """Broken lengthwise strokes, closer together on the shaded side."""
        d, L = '', self.line.length
        rng = self.rng
        r_mid = self.r(L * .3)
        rows = max(1, int(r_mid * .62 * dens))
        for i in range(rows):
            k = -.86 + 1.72 * ((i + .5) / rows) ** 1.25
            s = rng.uniform(0, 14)
            while s < L * .97:
                run = rng.uniform(9, 34) * (1.5 if self.shade(k, s) else .75)
                e = min(L * .985, s + run)
                if self.r(s) * (1 - abs(k)) > .5:
                    pts = [self.off(s + (e - s) * j / 5, k + .05 * math.sin(s * .2 + j)) for j in range(6)]
                    d += poly(pts, False)
                s = e + rng.uniform(3, 12) * (.7 if self.shade(k, s) else 2.2)
        return f'<path d="{d}" class="o-bark"/>'

    def shade(self, k, s):
        """True on the lower/right side, whichever way the limb runs."""
        _, (nx, ny) = self.line.at(s)
        return (nx * .7 + ny * .7) * k > 0

    def hatch(self):
        d, s = '', 3.0
        while s < self.line.length * .96:
            r = self.r(s)
            if r > 3:
                k = 1 if self.shade(1, s) else -1
                d += poly([self.off(s, k * .97), self.off(s + 1.5, k * (.97 - min(.5, 3.2 / r) - .12 * math.sin(s)))], False)
            s += 2.5
        return f'<path d="{d}" class="o-hatch"/>'


def fused(groups, dens=1.0):
    """[(part name, limbs)]: one tree whose parts can still be dimmed separately."""
    shape = lambda ls, c: ''.join(f'<path d="{poly(l.outline())}" class="{c}"/>' for l in ls)
    skin = lambda ls: ''.join(l.bark(dens) + (l.hatch() if l.r0 > 4 else '') for l in ls)
    return (''.join(f'<g data-g="{n}">{shape(ls, "o-edge")}</g>' for n, ls in groups)
            + ''.join(f'<g data-g="{n}">{shape(ls, "o-fill")}</g>' for n, ls in groups)
            + ''.join(f'<g data-g="{n}">{skin(ls)}</g>' for n, ls in groups))


def wood(limbs, cls='', dens=1.0):
    """Fuse several limbs into one body: all outlines, then all fills, then the bark."""
    shapes = ''.join(poly(l.outline()) for l in limbs)
    one = lambda c: ''.join(f'<path d="{poly(l.outline())}" class="{c}"/>' for l in limbs)
    return (f'<g class="o-wood {cls}">' + one('o-edge') + one('o-fill')
            + ''.join(l.bark(dens) + (l.hatch() if l.r0 > 4 else '') for l in limbs) + '</g>')


def leaf(x, y, a, size, rng, cls=''):
    """One pointed leaf with its midrib and a few hatch strokes on the lower half."""
    w = size * rng.uniform(.3, .4)
    c, s = math.cos(a), math.sin(a)
    P = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    p0, tip = P(0, 0), P(size, 0)
    c1, c2, c3, c4 = P(size * .25, -w * 1.25), P(size * .7, -w), P(size * .7, w), P(size * .25, w * 1.25)
    f = lambda p: f'{num(p[0])} {num(p[1])}'
    body = f'M{f(p0)}C{f(c1)} {f(c2)} {f(tip)}C{f(c3)} {f(c4)} {f(p0)}'
    low = 1 if c >= 0 else -1
    rib = f'M{f(p0)}L{f(P(size * .86, 0))}'
    for u in (.3, .45, .6):
        rib += f'M{f(P(size * u, 0))}L{f(P(size * (u + .1), low * w * .62))}'
    return f'<path d="{body}" class="o-leaf {cls}"/><path d="{rib}" class="o-rib {cls}"/>'


def spray(points, r0, n, seed, size=13, twigs=3, cls='', reach=30):
    """A leafy branch end: the limb's own twigs, each with paired leaves."""
    rng = random.Random(seed)
    line = Line(points)
    out_t, out_l = '', []
    for i in range(twigs + 1):
        s = line.length * (1 if i == twigs else .3 + .6 * i / max(1, twigs))
        (x, y), (nx, ny) = line.at(s)
        base = math.atan2(-nx, ny)
        (x2, y2), _ = line.at(max(0, s - 3))
        base = math.atan2(y - y2, x - x2)
        a = base + (0 if i == twigs else (1 if i % 2 else -1) * rng.uniform(.5, .95))
        ln = reach * rng.uniform(.75, 1.15)
        bend = rng.uniform(-.35, .35)
        pts = [(x, y)]
        for k in range(1, 5):
            aa = a + bend * k / 4
            pts.append((pts[-1][0] + math.cos(aa) * ln / 4, pts[-1][1] + math.sin(aa) * ln / 4))
        out_t += poly(pts, False)
        for k in range(1, 5):
            px, py = pts[k]
            for side in (-1, 1):
                out_l.append((px, py, a + bend * k / 4 + side * rng.uniform(.6, 1.05), size * rng.uniform(.75, 1.1)))
        out_l.append((*pts[-1], a + bend, size * 1.15))
    rng.shuffle(out_l)
    return (f'<path d="{out_t}" class="o-twig {cls}"/>' + ''.join(leaf(x, y, a, z, rng, cls) for x, y, a, z in out_l[:n]))


WOOD_CSS = """
.vin-svg .o-edge { fill: var(--ink); stroke: var(--ink); stroke-width: 2.3; stroke-linejoin: round; }
.vin-svg .o-fill { fill: var(--paper); stroke: none; }
.vin-svg .o-bark { fill: none; stroke: var(--ink); stroke-width: .6; stroke-linecap: round; }
.vin-svg .o-hatch { fill: none; stroke: var(--ink); stroke-width: .5; }
.vin-svg .o-twig { fill: none; stroke: var(--ink); stroke-width: 1.1; stroke-linecap: round; }
.vin-svg .o-leaf { fill: var(--paper); stroke: var(--ink); stroke-width: .8; stroke-linejoin: round; }
.vin-svg .o-rib { fill: none; stroke: var(--ink); stroke-width: .45; }
.vin-svg .dif > .o-edge { fill: var(--dif); stroke: var(--dif); }
.vin-svg .dif > .o-bark, .vin-svg .dif > .o-hatch, .vin-svg .o-twig.dif, .vin-svg .o-leaf.dif, .vin-svg .o-rib.dif { stroke: var(--dif); }
.vin-svg .conc > .o-edge { fill: var(--conc); stroke: var(--conc); }
.vin-svg .conc > .o-bark, .vin-svg .conc > .o-hatch, .vin-svg .o-twig.conc { stroke: var(--conc); }
.vin-svg .o-line { fill: none; stroke: var(--ink); stroke-width: 1.1; stroke-linecap: round; stroke-linejoin: round; }
.vin-svg .o-thin { fill: none; stroke: var(--ink); stroke-width: .6; stroke-linecap: round; }
.vin-svg .o-face { fill: var(--paper); stroke: var(--ink); stroke-width: 1.2; stroke-linejoin: round; }
.vin-svg .o-line.dif, .vin-svg .o-thin.dif, .vin-svg .o-face.dif { stroke: var(--dif); }
.vin-svg .o-line.conc, .vin-svg .o-thin.conc, .vin-svg .o-face.conc { stroke: var(--conc); }
.vin-svg .o-move { fill: none; stroke: var(--dif); stroke-width: 1; stroke-dasharray: 2 4; stroke-linecap: round; }
"""


def rope_css():
    """The rope page's layout without its own dimming rules, which name the rope's parts."""
    a = ROPE_CSS.index('.vin[data-view="acordo"]')
    b = ROPE_CSS.index('.vin-view h2')
    return ROPE_CSS[:a] + ROPE_CSS[b:] + '.vin-phone .hot { cursor: default; pointer-events: none; }\n'


def dim(views):
    """{view: parts that stay lit}"""
    return ''.join(f'.vin[data-view="{v}"] .vin-art g[data-g]' + ''.join(f':not([data-g~="{p}"])' for p in parts) + ' { opacity: .15; }\n'
                   for v, parts in views.items())


def page(titles, views, phone, svg, vignette, tablabel='Partes do desenho', hrefs=None):
    """titles {n: (title, question, does)}; views as in contratos_front; phone (name, head, box, lessons).

    hrefs {n: file}: needed where a lesson's number is not its file name."""
    hrefs = hrefs or {n: f'aula-{n:02d}.html' for n in titles}
    info = {f'{n:02d}': [v[0], v[1], hrefs[n]] for n, v in titles.items()}
    first = views[0][0]
    find = """document.querySelector('a.reg-row[href="aula-' + n + '.html"]')"""
    assert SCRIPT.count(find) == 1
    script = SCRIPT.replace(find, """document.querySelector('a.reg-row[href="' + info[n][2] + '"]')""")
    tabs = ''.join(f'<button type="button" role="tab" data-pick="{i}" aria-selected="{str(i == first).lower()}" '
                   f'tabindex="{0 if i == first else -1}">{esc(name)}</button>' for i, name, *_ in views)
    body = ''
    for i, _n, head, text, lessons in views:
        rows = ''.join(f'<li><a href="{hrefs[n]}"><b>{n:02d}</b><span>{esc(titles[n][0])}</span></a></li>' for n in lessons)
        body += (f'<div class="vin-view" data-view="{i}"{"" if i == first else " hidden"}><h2>{esc(head)}</h2>'
                 f'<p>{esc(text)}</p><ol>{rows}</ol></div>')
    small = ''
    for name, head, box, lessons in phone:
        links = ''.join(f'<a href="{hrefs[n]}" aria-label="Aula {n:02d}: {esc(titles[n][0])}"><i>{n:02d}</i></a>' for n in lessons)
        vig = re.sub(
            r'<g class="hot"[^>]*>',
            lambda m: re.sub(r'\s+(?:role="link"|tabindex="0"|aria-label="[^"]*")', '', m.group(0)),
            vignette(name, box),
        )
        small += f'<li><h2>{esc(head)}</h2>{vig}<p><span>Aulas</span>{links}</p></li>'
    return (f'<div class="vin" data-view="{first}" data-lessons="{esc(json.dumps(info, ensure_ascii=False))}">'
            f'<div class="vin-tabs" role="tablist" aria-label="{tablabel}">{tabs}</div>'
            f'<div class="vin-stage"><div class="vin-art">{svg}</div>'
            f'<div class="vin-read" aria-live="polite">{body}<div class="vin-one" hidden><span class="k"></span><h2></h2><p></p></div></div></div>'
            f'<ol class="vin-phone">{small}</ol>{script}</div>')
