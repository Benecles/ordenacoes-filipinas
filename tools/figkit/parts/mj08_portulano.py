"""Carta, perfil de eclusa e pauta de Casuísmo e sistema II."""
from . import svg as S
from .mj08_carta import compass, label, line, path, port


ATLANTIC = (
    "M0,58 L45,76 58,94 89,96 103,111 83,121 70,120 54,136 69,159 "
    "79,165 109,160 119,176 140,180 162,175 183,186 197,178 228,180 "
    "255,173 284,189 318,189 373,214 387,228 361,251 336,251 289,281 280,305 "
    "M222,305 L223,280 205,258 201,237 177,223 171,205 179,190 "
    "M136,129 l29,-3 37,10 10,6 M221,141 l17,2 9,-5",
    "M680,0 L654,14 668,28 645,45 646,61 636,69 641,89 658,99 "
    "678,95 692,80 720,78 749,45 755,37 779,30 790,19",
)
PORTRAIT = (
    "M0,127 L17,133 30,134 42,149 27,159 12,156 M0,163 L15,172 "
    "25,189 38,199 61,201 76,215 94,221 131,228 165,249 147,282 123,295 "
    "94,321 87,347 75,370 59,367 58,337 49,310 50,277 32,252 32,232 47,213 "
    "M53,155 l29,3 13,5 M102,165 l21,2 13,-4",
    "M336,5 L315,23 323,47 302,53 310,80 331,91 350,78",
)


def rhumb(key, title, segments, points, legend, tone):
    x, y = legend
    out = [
        f'<g data-thread="{key}" data-fio="{key}" data-lk="{key}" tabindex="0" '
        f'role="button" aria-pressed="false" aria-label="{title}">',
    ]
    for segment in segments:
        out.extend([path(segment, tone, 2, class_="mj08-rhumb"), path(segment, "transparent", 21)])
    out.extend(port(px, py, tone) for px, py in points)
    out.extend([label(x, y, title, kind="gloss"), S.rect(x-4, y-20, 114, 26, fill="transparent"), "</g>"])
    return out


def chart(portrait, variant):
    if portrait:
        width, height = 350, 385
        coast = PORTRAIT
        madrid, mexico, domingo, lima = (310, 60), (36, 172), (126, 168), (52, 277)
        names = [(299, 44, "Madrid", "end"), (9, 122, "Nova Espanha", None),
                 (95, 192, "Santo Domingo", None), (20, 297, "Lima", None)]
        labels = [(161, 96), (45, 87), (184, 264)]
        courses = [
            ("M310,60 L211,100 126,168",),
            ("M310,60 L213,70 36,172",),
            ("M52,277 L244,196 310,60", "M310,60 L272,216 79,286"),
        ]
        dates = [(9, 140, "1524", None), (9, 157, "1535", None)]
        rose = (218, 337)
    else:
        width, height = 790, 305
        coast = ATLANTIC
        madrid, mexico, domingo, lima = (666, 72), (67, 143), (237, 142), (207, 245)
        names = [(677, 57, "Madrid", None), (18, 84, "Nova Espanha", None),
                 (234, 163, "Santo Domingo", None), (193, 246, "Lima", "end")]
        labels = [(390, 98), (260, 44), (432, 208)]
        courses = [
            ("M666,72 L483,103 237,142",),
            ("M666,72 L399,60 67,143",),
            ("M207,245 L500,151 666,72", "M666,72 L558,167 228,261"),
        ]
        if variant == "retorno":
            courses[2] = ("M207,245 Q410,128 666,72", "M666,72 Q516,251 228,261")
            labels[2] = (442, 239)
        elif variant == "leque":
            courses[0] = ("M666,72 L237,142 L67,143",)
            courses[1] = ("M666,72 L457,28 67,143",)
            courses[2] = ("M207,245 L666,72", "M666,72 L560,192 228,261")
            labels = [(364, 112), (325, 40), (453, 216)]
        dates = [(20, 105, "1524", None), (20, 125, "1535", None)]
        rose = (678, 242)
    out = [path(d, S.MUTED) for d in coast]
    out.extend(compass(*rose))
    for x, y, name, align in names:
        out.append(label(x, y, name, anchor=align, size=16))
    for x, y, date, align in dates:
        out.append(label(x, y, date, kind="date", anchor=align, size=14))
    mx, my = mexico
    out += [line(mx-8, my-6, mx-4, my+2, S.CONC), line(mx+8, my-7, mx+12, my+1, S.CONC)]
    reply = (79, 286) if portrait else (228, 261)
    for key, title, segments, pins, pos, tone in zip(
        ("div", "mut", "dis"),
        ("Diversidade", "Mutabilidade", "Distância"),
        courses, ((domingo,), (mexico,), (lima, reply)), labels, (S.DIF, S.CONC, S.CONC),
    ):
        out.extend(rhumb(key, title, segments, pins, pos, tone))
    out.append(port(*madrid))
    return S.svg(width, height, "Carta atlântica do Direito indiano", out).replace('role="img"', 'role="group"')


def lock(state):
    left, right = 65, 128
    chamber = (92, 65, 128)[state - 1]
    out = [
        path("M20,122 H99 L114,165 H253 L268,179 H360", S.INK),
        label(20, 37, "Lei peninsular"),
        label(360, 107, "Fato indiano", anchor="end"),
    ]
    for start, end, top, bottom in ((20, 103, left, 120), (106, 258, chamber, 163), (261, 360, right, 177)):
        out.append(line(start, top, end, top, S.DIF, 2))
        for x in range(start + 13, end - 8, 16):
            out.append(line(x, top + 7, x, bottom - 4, S.MUTED, .5))
    out += [
        line(104, 148 if state == 2 else 165, 104, 74 if state == 2 else 52, S.INK, 2),
        line(260, 158 if state == 3 else 176, 260, 156 if state == 3 else 99, S.INK, 2),
    ]
    note = ("O desnível", "Ordem retida", "Decisão no lugar")[state - 1]
    if state == 2:
        out += [line(247, 65, 247, 128, S.CONC), line(241, 65, 253, 65, S.CONC),
                line(241, 128, 253, 128, S.CONC)]
    out.append(label(190, 208, note, kind="gloss", anchor="middle"))
    return S.svg(380, 224, note, out)


def phases():
    width, height = 390, 223

    def at(year):
        return 25 + (year - 1500) * 1.13

    out = [line(at(1500), 57, at(1800), 57, S.MUTED)]
    for year in range(1500, 1801, 10):
        x = at(year)
        out.append(line(x, 54, x, 62 if year % 50 else 67, S.MUTED))
    for year in (1500, 1570, 1614, 1750, 1800):
        x = at(year)
        out.append(label(x, 41, str(year), kind="date", size=14, anchor="middle"))

    # 1570 is Góngora's endpoint. The other strokes show directions and
    # approximate periods, with unstopped ends where Tau gives no cutoff.
    for start, stop, y, word, color in (
        (1500, 1570, 95, "Fundação", S.INK),
        (1560, 1700, 143, "Consolidação", S.DIF),
        (1750, 1800, 191, "Pressão uniformizadora", S.CONC),
    ):
        x0, x1 = at(start), at(stop)
        out.append(line(x0, y, x1, y, color, 2))
        if stop == 1570:
            out += [line(x1, 67, x1, y, S.MUTED, .5), port(x1, y, color)]
            out.append(label(x0, y+21, word, kind="gloss"))
        elif start == 1560:
            x = at(1614)
            out += [line(x, 65, x, y, S.MUTED, .5), port(x, y, color)]
            out.append(label(x0, y+21, word, kind="gloss"))
        else:
            out.append(label(x1, y+21, word, kind="gloss", anchor="end"))
    return S.svg(width, height, "Pauta dos três momentos do casuísmo indiano", out)


def ordinances():
    out = [line(29, 47, 311, 47, S.DIF, 2),
           label(170, 31, "Lei comum aos reinos", kind="gloss", anchor="middle")]
    for center, name in ((63, "Sevilha"), (170, "Vizcaya"), (277, "Galícia")):
        out += [line(center, 50, center, 76, S.MUTED),
                port(center, 47, S.DIF, 3),
                line(center-33, 76, center+33, 76),
                label(center, 101, name, anchor="middle")]
    return S.svg(340, 112, "Uma lei de alcance geral e três âmbitos locais", out)


def changes():
    out = [line(31, 44, 309, 44, S.MUTED),
           line(31, 38, 31, 50, S.MUTED), line(309, 38, 309, 50, S.MUTED),
           label(170, 29, "15 anos na Nova Espanha", kind="gloss", anchor="middle")]
    for x, direction in ((139, 1), (170, -1), (201, 1)):
        out += [line(x, 70, x, 94, S.CONC, 2),
                path(f"M{x-4},{82+direction*7} L{x},{82+direction*12} l4,{-direction*5}", S.CONC, 1.5)]
    out.append(label(170, 119, "3 mudanças de governo", kind="gloss", anchor="middle"))
    return S.svg(340, 132, "Contagem das mudanças descritas por Mendoza, sem datas individuais", out)


def viewpoints():
    out = [
        port(34, 71), port(205, 124),
        line(34, 71, 302, 87, S.MUTED),
        line(205, 124, 302, 87, S.DIF, 2),
        path("M250,106 l16,-8 11,3 25,-14 13,9 20,1", S.INK),
        label(30, 52, "Gabinete", kind="gloss"),
        label(201, 148, "Visita", kind="gloss", anchor="middle"),
        label(309, 69, "A terra", kind="gloss", anchor="middle"),
    ]
    return S.svg(350, 159, "A mesma terra vista de perto e de longe", out)


def build(params):
    mode = params["mode"]
    if mode == "hero":
        return chart(params.get("portrait", False), params.get("variant", "travessia")), []
    if mode == "eclusa":
        return lock(params["state"]), []
    if mode == "pauta":
        return phases(), []
    return {"ordenancas": ordinances, "mudancas": changes, "vista": viewpoints}[mode](), []
