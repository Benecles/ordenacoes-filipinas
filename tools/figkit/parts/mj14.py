"""Carta e programas do ensino jurídico no Império.

Parâmetros: mode escolhe carta, insignias, coimbra, sedes, programa ou tear.
portrait recompõe a carta no telefone. state, de 1 a 3, seleciona o momento
da reforma, a situação das sedes ou o currículo, conforme o modo.

A carta recebe o foco sobre um rumo que se torna mais espesso. A prancha de
Coimbra põe em tinta o fólio que se abre a cada passo. No atlas, bandeira
vazada indica projeto, traço interrompido indica curso por instalar, ponto
cheio indica curso criado pela lei. No tear, o fio muda de altura com o ano
da matéria, e o contorno indica a cadeira que perdeu lugar próprio.
"""
from . import svg as S


def caption(x, y, words, *, anchor=None, size=15, fill=S.INK):
    return S.text(x, y, words, size, S.SANS, fill, weight="550", anchor=anchor)


def italic(x, y, words, *, anchor=None, size=15, fill=S.INK2):
    return S.text(x, y, words, size, S.SERIF, fill, anchor=anchor, font_style="italic")


def paper_path(d, *, color=S.INK, weight=1, **attrs):
    return S.path(d, fill="none", stroke=color, stroke_width=weight, **attrs)


def port(x, y, color=S.INK, solid=False):
    return S.circle(x, y, 5, fill=color if solid else S.PAPER, stroke=color, stroke_width=1.5)


def route(key, name, note, d, color, dashed=None):
    return (
        f'<g role="button" tabindex="0" data-thread="{key}" data-fio="{key}" '
        f'aria-pressed="false" aria-label="{S.esc(name)}" data-note="{S.esc(note)}">'
        + paper_path(d, color="transparent", weight=48, pointer_events="stroke")
        + paper_path(d, color=color, weight=2.1, class_="rhumb", opacity=.78, stroke_dasharray=dashed)
        + '</g>'
    )


def carta(portrait):
    if portrait:
        width, height = 320, 390
        bologna, coimbra, fork = (246, 48), (152, 103), (153, 221)
        paulo, olinda, rio = (58, 328), (112, 279), (233, 291)
        charts = [
            'M280 18l-21 13-29 7-20 16-31 3-15 13-30 11-6 23 14 23 22 11',
            'M22 344l16-27 36-19 14-22 5-23 27-23 6-17-16-10-30 7-24 24-21 20-12 24',
        ]
        bridge = 'M246 48Q221 88 152 103C118 150 114 180 153 221'
        settled = 'M153 221Q136 254 112 279M153 221C102 233 72 285 58 328'
        deferred = 'M153 221Q217 232 233 291'
        labels = [
            (246, 33, 'Bolonha', 'middle'), (171, 107, 'Coimbra', 'start'),
            (43, 353, 'São Paulo', 'start'), (125, 281, 'Olinda', 'start'),
            (302, 313, 'Rio de Janeiro', 'end'),
        ]
        extra = [(113, 374, 'cursos de 1827', S.DIF), (304, 336, 'curso sem instalação', S.CONC)]
        rhumbs = [(110, 174, 62, 250), (151, 221, 256, 151), (150, 221, 270, 222), (151, 221, 90, 120)]
    else:
        width, height = 900, 290
        bologna, coimbra, fork = (806, 56), (656, 83), (406, 154)
        paulo, olinda, rio = (105, 212), (186, 116), (259, 194)
        charts = [
            'M889 22l-27 8-28-6-21 6-24 1-13 12-17 1-11-9-11 7-8 13-19 2-5 11-19-2-14 11-21-8-13 12-7 25 10 9 22 1 10-6 16 10 20 4',
            'M15 88l33-13 24 8 25-5 20 11 14-5 22 15 19 4 14 16 8 21-8 19-24 22-30 10-21 18-9 28-18 18-6 23',
        ]
        bridge = 'M806 56Q745 73 656 83C541 88 497 133 406 154'
        settled = 'M406 154C341 109 267 102 186 116M406 154C319 151 204 175 105 212'
        deferred = 'M406 154Q319 161 259 194'
        labels = [
            (806, 36, 'Bolonha', 'middle'), (656, 61, 'Coimbra', 'middle'),
            (105, 237, 'São Paulo', 'middle'), (186, 95, 'Olinda', 'middle'),
            (259, 219, 'Rio de Janeiro', 'middle'),
        ]
        extra = [(167, 258, 'cursos de 1827', S.DIF), (319, 242, 'curso sem instalação', S.CONC)]
        rhumbs = [(406, 154, 555, 236), (406, 154, 604, 154), (406, 154, 544, 64),
                  (406, 154, 341, 48), (406, 154, 381, 260), (406, 154, 226, 56)]
    out = [paper_path(d, color=S.GRID, weight=1.25) for d in charts]
    out.extend(S.line(*ends, stroke=S.GRID, stroke_width=.65, stroke_dasharray="2 4") for ends in rhumbs)
    out.extend([
        route('formacao', 'Traçar a formação universitária',
              'Coimbra recebeu uma tradição de Bolonha e formou os juristas que organizaram o ensino no Império.',
              bridge, S.INK),
        route('cursos', 'Traçar os cursos criados em 1827',
              'A Lei de 1827 criou os cursos jurídicos de São Paulo e Olinda, com o mesmo plano de cadeiras.',
              settled, S.DIF),
        route('rio', 'Traçar o curso decretado para o Rio',
              'O curso do Rio não abriu. Os Estatutos escritos para ele foram aproveitados em São Paulo e Olinda.',
              deferred, S.CONC, '4 5'),
    ])
    out += [port(*bologna), port(*coimbra), port(*fork), port(*paulo, S.DIF, True),
            port(*olinda, S.DIF, True), port(*rio, S.CONC)]
    out.extend(caption(x, y, name, anchor=anchor, size=15 if portrait else 16)
               for x, y, name, anchor in labels)
    out.extend(italic(x, y, words, anchor="end", fill=color, size=14 if portrait else 16)
               for x, y, words, color in extra)
    return S.svg(width, height, 'Linhagem do ensino jurídico de Bolonha e Coimbra aos cursos jurídicos brasileiros', out)


def insignias():
    out = [
        paper_path('M31 253H361', color=S.GRID),
        paper_path('M55 166Q41 146 62 121Q81 104 109 113Q129 121 128 146Q128 170 110 183Q77 204 55 166Z', weight=2),
        paper_path('M62 165Q52 147 69 130Q85 117 105 123Q118 128 119 143Q117 162 103 173Q80 190 62 165Z'),
        paper_path('M67 117l4-18 21-10 23 9 3 20M71 99l20 6 24-7M91 105v11'),
        paper_path('M154 159l7-49 25-14 31 5 22 17 6 41-32 20-34-3Z', weight=2),
        paper_path('M161 110l23 30 35 3 20-25M184 140l-5 36M219 143l-6 36M186 96l-2 44'),
        paper_path('M262 125h98m-91 10h85m-85 10h78m-78 10h83m-83 10h56', color=S.MUTED),
        paper_path('M264 116v61h96v-61', color=S.GRID),
        S.circle(335, 174, 13, fill=S.PAPER, stroke=S.INK2),
        paper_path('M332 188l-6 15 9-3 6 5 4-19'),
        caption(84, 221, 'Anel', anchor='middle'),
        caption(198, 221, 'Barrete', anchor='middle'),
        caption(311, 221, 'Prerrogativas', anchor='middle'),
        italic(32, 278, 'Grau do bacharel'),
        italic(358, 278, 'Estatuto do lente', anchor='end'),
    ]
    return S.svg(390, 305, 'Insígnias do bacharel e prerrogativas dos lentes', out)


COIMBRA = [
    ('1º ano', 'Método e princípios', 'Direito Natural e elementos romanos'),
    ('2º–4º ano', 'Cânones e Digesto', 'História da Igreja e Direito Civil Romano'),
    ('5º ano', 'Leis pátrias e fatos', 'Ordenações e resolução de dúvidas'),
]


def coimbra(state):
    out = []
    for i, (year, title, gloss) in enumerate(COIMBRA, 1):
        y = 22 + (i - 1) * 134
        active = state == i
        ink = S.INK if active else S.MUTED
        out.extend([
            paper_path(f'M20 {y+105}H370m-350 5h342m-342 5h334', color=ink, weight=1.6 if active else .7),
            paper_path(f'M23 {y+104}V{y+15}Q111 {y+8} 196 {y+26}Q264 {y+6} 365 {y+15}V{y+104}', color=ink),
            paper_path(f'M196 {y+27}v75', color=S.GRID),
            S.text(37, y+38, year, 14, S.MONO, ink),
            caption(37, y+63, title, fill=ink),
            italic(37, y+87, gloss, fill=ink),
        ])
    return S.svg(390, 424, 'Disciplinas de Coimbra segundo a posição no curso', out)


# Trecho da costa do vetor Natural Earth usado pelo atlas do sítio. As
# coordenadas são da projeção já preparada em latam-build/geo/latam_paths.
COAST = [(556, 285), (552.7, 289.4), (543.6, 299.2), (537.7, 308.6), (533.9, 308.3),
         (533, 313.5), (532.5, 320.2), (531.9, 339.7), (520.5, 362.3), (514, 370.9),
         (506.6, 371.8), (503.3, 373.7), (497.6, 375.4), (488.7, 378.7), (476.3, 387.5)]
CITIES = [
    ('Olinda', -34.86, -8.01, 14, 14),
    ('Rio de Janeiro', -43.17, -22.91, 16, -10),
    ('São Paulo', -46.63, -23.55, -39, 27),
]


def atlas_position(x, y):
    return 36 + (x - 474) * 2.5, 68 + (y - 284) * 2.38


def atlas_city(lon, lat):
    return atlas_position(29.0627 + (lon + 118.5) * .990268 * 6.4, 12 + (33.5 - lat) * 6.4)


def sedes(state):
    title = ('1823 · Constituinte', '1823 · Projeto de Cairu', '1825–1827 · Decreto e lei')[state-1]
    xy = [atlas_position(*point) for point in COAST]
    coast = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in xy)
    out = [
        paper_path(coast, color=S.MUTED),
        caption(18, 22, title, size=16),
        italic(256, 173, 'Atlântico', fill=S.MUTED),
    ]
    for lat in (-10, -15, -20, -25):
        _, y = atlas_city(-45, lat)
        out.append(S.line(26, y, 368, y, stroke=S.GRID, stroke_width=.65, stroke_dasharray='2 4'))
    notes = [
        ('universidade', '', 'universidade e curso'),
        ('', 'universidade proposta', ''),
        ('curso criado', 'curso sem instalação', 'curso criado'),
    ]
    for i, (name, lon, lat, dx, dy) in enumerate(CITIES):
        x, y = atlas_city(lon, lat)
        note = notes[state-1][i]
        color = (S.CONC if i == 1 else S.DIF) if state == 3 else S.INK
        if note and state < 3:
            out.append(paper_path(f'M{x:.1f} {y:.1f}v-25l14 5-14 5', color=color, weight=1.4))
        out.append(port(x, y, color if note else S.GRID, state == 3 and i != 1))
        if state == 3 and i == 1:
            out.append(S.line(x+10, y, x+27, y, stroke=S.CONC, stroke_width=1.5, stroke_dasharray='3 3'))
        anchor = 'start'
        out.append(caption(x+dx, y+dy, name, anchor=anchor, fill=color if note else S.MUTED))
        if note:
            out.append(italic(x+dx, y+dy+19, note, anchor=anchor, fill=color))
    return S.svg(390, 365, title, out)


PROGRAMA = [
    ('Anexo', 'Exames de ingresso'),
    ('1º', 'Direito Natural e Institutas'),
    ('2º', 'Gentes, diplomacia e comércio'),
    ('3º', 'Direito Pátrio e Constituição'),
    ('4º', 'Obrigações, crime e economia'),
    ('5º', 'Hermenêutica e prática'),
]


def programa():
    out = [caption(28, 26, 'Estatutos de Cachoeira', size=16),
           S.text(366, 26, '1825', 15, S.MONO, anchor='end')]
    for index, (year, text) in enumerate(PROGRAMA):
        y = 53 + index * 40
        out.append(S.line(28, y, 366, y, stroke=S.INK if index == 1 else S.GRID,
                          stroke_width=1.4 if index == 1 else .8))
        out.append(S.text(36, y+25, year, 14, S.MONO, S.MUTED))
        out.append(italic(105, y+25, text, size=17))
    out.append(S.line(90, 53, 90, 293, stroke=S.GRID, stroke_width=1))
    return S.svg(390, 308, 'A ordem das matérias no projeto de 1825, precedidas pelo Anexo', out)


THREADS = [
    ('Direito romano', 85, ((1, 3, 4), (1,), ())),
    ('Direito pátrio', 195, ((5,), (3, 4, 5), (3, 4))),
    ('Economia Política', 305, ((), (4,), (5,))),
]


def tear(state):
    title = ('Coimbra', 'Cachoeira', 'Lei de 1827')[state-1]
    out = [caption(22, 26, title, fill=S.DIF if state == 3 else S.INK, size=17)]
    for i in range(1, 6):
        y = 58 + (i - 1) * 43
        out.append(S.line(33, y, 367, y, stroke=S.GRID, stroke_width=.8))
        out.append(S.text(19, y+5, f'{i}º', 14, S.MONO, S.MUTED, anchor='middle'))
    for label, x, tracks in THREADS:
        years = tracks[state-1]
        out.append(italic(x, 273, label, anchor='middle', size=15,
                          fill=S.INK if years else S.MUTED))
        if not years:
            out.append(S.line(x, 72, x, 245, stroke=S.GRID, stroke_width=1, stroke_dasharray='2 5'))
            continue
        y_first, y_last = (58 + (year - 1) * 43 for year in (years[0], years[-1]))
        ink = S.DIF if state == 3 else S.INK
        out.append(paper_path(f'M{x} 44V{y_first-7}M{x} {y_last+7}V249', color=S.MUTED, weight=.8))
        out.append(paper_path(f'M{x} {y_first}V{y_last}', color=ink, weight=2))
        for year in years:
            y = 58 + (year - 1) * 43
            out.append(S.path(f'M{x-14} {y}q14-16 28 0q-14 16-28 0Z',
                              fill=S.PAPER, stroke=ink, stroke_width=1.9))
    return S.svg(390, 293, f'Posição de três matérias nos cinco anos: {title}', out)


def build(params):
    mode = params['mode']
    state = params.get('state', 1)
    if mode == 'carta':
        drawing = carta(params.get('portrait', False))
    elif mode in ('coimbra', 'sedes', 'tear'):
        drawing = {'coimbra': coimbra, 'sedes': sedes, 'tear': tear}[mode](state)
    else:
        drawing = {'insignias': insignias, 'programa': programa}[mode]()
    return drawing, []
