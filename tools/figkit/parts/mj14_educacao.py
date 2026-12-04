"""Aula 14's chart, graduate's destinations, reform documents, atlas and curriculum loom.

The chart traces institutional descent, with a broken branch for the Rio course
that never opened. The atlas keeps the places fixed as the proposal changes.
The loom holds curricular years fixed and picks out strands by subject.

Parameters: mode = hero | careers | reform | atlas | loom; state = 1–3 for
atlas and loom; portrait = true for the recomposed hero and loom.
"""
from __future__ import annotations

from functools import lru_cache
import json
from pathlib import Path
import re

from . import svg as S


def label(x, y, name, *, size=15, anchor=None, fill=S.INK):
    return S.text(x, y, name, size=size, family=S.SANS, weight=600, anchor=anchor, fill=fill,
                  paint_order="stroke", stroke=S.PAPER, stroke_width=3, stroke_linejoin="round")


def mark(x, y, color, filled=False):
    return S.circle(x, y, 5.5, fill=color if filled else S.PAPER, stroke=color, stroke_width=2)


def chart(portrait):
    if portrait:
        width, height = 350, 268
        origin, source, fork = (253, 32), (154, 82), (145, 141)
        olinda, saopaulo, rio = (270, 172), (81, 213), (226, 225)
        rose = (50, 65)
    else:
        width, height = 880, 270
        origin, source, fork = (772, 54), (607, 108), (471, 139)
        olinda, saopaulo, rio = (218, 85), (121, 203), (324, 212)
        rose = (717, 208)
    ox, oy = origin
    sx, sy = source
    fx, fy = fork
    rx, ry = rose
    body = []
    for fraction in (.16, .33, .5, .67, .84):
        x, y = round(width * fraction), round(height * fraction)
        body.extend((S.line(x, 10, x, height - 10, stroke=S.GRID, stroke_width=.55),
                     S.line(12, y, width - 12, y, stroke=S.GRID, stroke_width=.55)))
    for dx, dy in ((0, 24), (24, 0), (17, 17), (17, -17)):
        body.append(S.line(rx - dx, ry - dy, rx + dx, ry + dy, stroke=S.MUTED, stroke_width=.7))
    body.append(S.path(f"M{rx},{ry - 20} l4,16 16,4 -16,4 -4,16 -4,-16 -16,-4 16,-4Z",
                       stroke=S.INK, stroke_width=1, fill=S.PAPER))
    body.append(S.text(rx, ry - 29, "CASO", size=12, fill=S.INK2, anchor="middle"))
    body.append(S.text(rx, ry + 37, "SISTEMA", size=12, fill=S.INK2, anchor="middle"))
    body.append(S.text(fx + (54 if portrait else -70), fy - 14, "Atlântico", size=16,
                       family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"))
    body.append(S.path(f"M{ox},{oy} Q{ox},{sy} {sx},{sy} T{fx},{fy}", data_route="matriz",
                       fill="none", stroke=S.INK, stroke_width=2.3))
    for tx, ty in (olinda, saopaulo):
        body.append(S.path(f"M{fx},{fy} Q{tx},{fy} {tx},{ty}", data_route="cursos",
                           fill="none", stroke=S.DIF, stroke_width=2.3))
    qx, qy = rio
    body.append(S.path(f"M{fx},{fy} Q{qx},{fy + 12} {qx},{qy}", data_route="corte",
                       fill="none", stroke=S.CONC, stroke_width=2, stroke_dasharray="3 5"))
    for x, y, name, tone, note in (
        (*origin, "Bolonha", S.INK, ""), (*source, "Coimbra", S.INK, "Estatutos de 1772"),
        (*olinda, "Olinda", S.DIF, "1827"), (*saopaulo, "São Paulo", S.DIF, "1827"),
        (*rio, "Rio de Janeiro", S.CONC, "1825 · sem curso"),
    ):
        body.append(mark(x, y, tone, tone == S.DIF))
        body.append(label(x, y - 12, name, size=16, anchor="middle"))
        if note:
            body.append(S.text(x, y + 21, note, size=13, anchor="middle", fill=S.INK2,
                               paint_order="stroke", stroke=S.PAPER, stroke_width=4))
    return S.svg(width, height, "De Bolonha e Coimbra às academias do Império", body)


def careers():
    body = [label(25, 35, "Academia de Direito", size=17),
            S.line(32, 88, 120, 88, stroke=S.INK, stroke_width=2),
            mark(32, 88, S.INK),
            S.text(21, 116, "Bacharel", family=S.SERIF, font_style="italic", size=17)]
    for y, institution, occupation in (
        (58, "Judiciário", "juízes e magistratura"),
        (113, "Executivo", "delegados, ministros, conselheiros"),
        (168, "Legislativo", "deputados e senadores"),
        (223, "Diplomacia", "cargos diplomáticos"),
    ):
        body.append(S.path(f"M120,88 C156,88 143,{y} 203,{y}", fill="none", stroke=S.INK, stroke_width=1.5))
        body.extend((mark(203, y, S.INK), label(220, y - 2, institution, size=17),
                     S.text(220, y + 17, occupation, size=15, family=S.SERIF, fill=S.INK2)))
    return S.svg(485, 258, "Destinos profissionais dos bacharéis", body)


def reform():
    body = []
    for x, y, year, heading, lines in (
        (25, 15, "1759", "Aulas Régias", ("Estudos menores", "Tutela do Estado")),
        (84, 79, "1771", "Compêndio Histórico", ("Diagnóstico da Universidade",)),
        (150, 148, "1772", "Estatutos de Coimbra", ("I · Teologia", "II · Curso Jurídico", "III · Medicina")),
    ):
        body.append(S.path(f"M{x},{y + 108} V{y} h237 v108", fill=S.PAPER2,
                           stroke=S.INK2, stroke_width=1.1))
        body.append(S.text(x + 14, y + 24, year, size=14, fill=S.INK2))
        body.append(label(x + 14, y + 46, heading, size=17))
        for index, line in enumerate(lines):
            body.append(S.text(x + 14, y + 66 + index * 17, line, size=15, family=S.SERIF))
    return S.svg(412, 260, "Aulas Régias, Compêndio Histórico e Estatutos de Coimbra", body)


@lru_cache(maxsize=1)
def coast():
    # The course front uses the same projected coastline. Reframe its Brazil
    # sector so the legal states can change while the geographic pins stay put.
    data = Path(__file__).resolve().parents[2] / "fronts/data/metodologia-juridica.json"
    source = json.loads(data.read_text(encoding="utf-8"))["drawing"]["html"]
    return re.search(r'<path class="coast" d="([^"]+)"', source)[1]


def atlas(state):
    body = ['<svg x="9" y="9" width="372" height="263" viewBox="377 376 227 160" aria-hidden="true">',
            S.path(coast(), stroke=S.INK2, stroke_width=.9, fill=S.PAPER2),
            "</svg>"]
    for x in (32, 112, 192, 272, 352):
        body.append(S.line(x, 12, x, 265, stroke=S.GRID, stroke_width=.65))
    for y in (42, 100, 158, 216):
        body.append(S.line(12, y, 376, y, stroke=S.GRID, stroke_width=.65))
    status = {
        1: ("Constituinte · 1823", ("curso provisório", "universidade prevista", "alternativa de Cairu")),
        2: ("Decreto · 1825", ("", "", "curso sem instalação")),
        3: ("Lei · 1827", ("curso criado", "curso criado", "sem curso")),
    }
    title, subtitles = status[state]
    body.append(label(21, 36, title, size=16))
    for i, (x, y, dx, dy, city) in enumerate((
        (103, 237, -13, -21, "São Paulo"),
        (237, 57, 16, 5, "Olinda"),
        (139, 226, 20, 2, "Rio de Janeiro"),
    )):
        decided = (state in (1, 3) and i == 0) or (state == 3 and i == 1)
        limit = i == 2
        tone = S.DIF if decided else S.CONC if limit else S.INK2
        body.append(mark(x, y, tone, decided))
        anchor = "end" if dx < 0 else "start"
        body.append(label(x + dx, y + dy, city, size=15, anchor=anchor))
        body.append(S.text(x + dx, y + dy + 16, subtitles[i], size=14, family=S.SERIF, anchor=anchor,
                           fill=S.INK2, paint_order="stroke", stroke=S.PAPER, stroke_width=4))
    body.append(S.text(284, 144, "Atlântico", size=16, family=S.SERIF, fill=S.INK2, font_style="italic"))
    body.append(S.text(22, 286, "Litoral atual para orientação", size=13, family=S.SERIF, fill=S.INK2))
    return S.svg(390, 300, title, body)


STRANDS = (
    (
        (("Natural", 1, 1), ("Romano", 1, 1), ("Romano", 3, 4), ("Canônico", 2, 2)),
        (("Natural", 1, 1), ("Romano", 1, 1), ("Das Gentes", 2, 2)),
        (("Natural", 1, 2), ("Das Gentes", 1, 2), ("Eclesiástico", 2, 2)),
    ),
    (
        (("Direito pátrio", 5, 5),),
        (("Direito pátrio", 3, 3), ("Obrigações", 4, 4), ("Criminal", 3, 4)),
        (("Civil", 3, 4), ("Criminal", 3, 3), ("Eclesiástico", 2, 2)),
    ),
    (
        (("Aplicação", 5, 5),),
        (("Comércio e mar", 2, 2), ("Economia", 4, 4), ("Foro", 3, 5)),
        (("Comércio e mar", 4, 4), ("Economia", 5, 5), ("Processo", 5, 5)),
    ),
)


def loom(state, portrait):
    width, height = (350, 305) if portrait else (750, 292)
    left, right = (42, 310) if portrait else (178, 680)
    y0 = 48 if portrait else 37
    x = {n: left + (right - left) * (n - 1) / 4 for n in range(1, 6)}
    body = []
    for n, xx in x.items():
        body.append(S.line(xx, y0, xx, height - 12, stroke=S.GRID, stroke_width=1))
        body.append(S.text(xx, y0 - 9, f"{n}º", size=14, anchor="middle"))
    for i, (name, spans) in enumerate(zip(("Coimbra · 1772", "Cachoeira · 1825", "Lei de 1827"), STRANDS[state - 1])):
        y = y0 + 34 + i * 78
        body.append(label(10 if not portrait else 16, y if not portrait else y - 18, name, size=15))
        body.append(S.line(left, y, right, y, stroke=S.INK2, stroke_width=.8))
        for n, xx in x.items():
            body.append(S.circle(xx, y, 2.4, fill=S.INK2))
        for j, (subject, start, end) in enumerate(spans):
            yy = y + 13 + 13 * (j // 2)
            offset = -7 if j % 2 == 0 else 7
            a, b = x[start] + offset, x[end] + offset
            tone = S.DIF if i == 2 else S.INK
            body.append(S.line(x[start], y, a, yy, stroke=tone, stroke_width=1.2))
            if start != end:
                body.append(S.line(a, yy, b, yy, stroke=tone, stroke_width=2))
                body.append(S.line(x[end], y, b, yy, stroke=tone, stroke_width=1.2))
            body.append(S.circle(a, yy, 2.8, fill=tone))
            # Adjacent knots can share a year. Their names fall to opposite
            # sides in one row, except at the outside edges.
            direction = -1 if end == 5 or (start > 1 and j % 2 == 0) else 1
            tx = (a if direction < 0 else b) + direction * 4
            label_y = yy + (9 if direction > 0 and j % 2 == 1 else 5)
            body.append(S.text(tx, label_y, subject, size=14, family=S.SERIF, fill=tone,
                               anchor="end" if direction < 0 else "start", paint_order="stroke",
                               stroke=S.PAPER, stroke_width=3))
    return S.svg(width, height, "Matérias distribuídas pelos cinco anos de cada currículo", body)


def build(params):
    mode = params["mode"]
    if mode == "hero":
        drawing = chart(params.get("portrait", False))
    elif mode == "careers":
        drawing = careers()
    elif mode == "reform":
        drawing = reform()
    elif mode == "atlas":
        drawing = atlas(params["state"])
    elif mode == "loom":
        drawing = loom(params["state"], params.get("portrait", False))
    else:
        raise ValueError(f"Unknown education figure: {mode}")
    return drawing, []
