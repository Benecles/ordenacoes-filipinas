#!/usr/bin/env python3
"""Render the Direito Constitucional I atlas with the site's Natural Earth coastlines."""

from collections import defaultdict
from html import escape
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
COURSE = ROOT / "courses" / "direito-constitucional-i"
GEOMETRY = ROOT / "tools" / "figkit" / "geo" / "ne50_atlantic.json"

# lon/lat limits, sea label, and label position. Phone plates have their own
# extent, graticule, leaders, and type; the desktop chart is never scaled down.
CHARTS = {
    "atlantico": (
        (-91, 25, 23, 65), (-88, 19, 21, 66),
        "ATLÂNTICO NORTE", (-38, 36), (-39, 29),
    ),
    "imperio": (
        (-67, -40, 13, 53), (-59, -35, 9, 51),
        "ATLÂNTICO SUL", (-19, -23), (-23, -15),
    ),
    "republica": (
        (-79, -38, -29, 12), (-76, -38, -29, 11),
        "ATLÂNTICO SUL", (-36, -29), (-41, -31),
    ),
    "controle": (
        (-91, -36, 30, 61), (-88, -32, 29, 61),
        "OCEANO ATLÂNTICO", (-35, 24), (-37, 16),
    ),
}
TITLES = {
    "atlantico": "Origens",
    "imperio": "Império e federação",
    "republica": "Quebras da ordem",
    "controle": "Guarda da Constituição",
}
MAP_NOTES = {
    "atlantico": "Lugares dos documentos. Costas atuais, Natural Earth.",
    "imperio": "Lisboa e Rio de Janeiro concentram atos diferentes. O contorno atual do Brasil serve de referência geográfica.",
    "republica": "O Rio e Brasília localizam a sede do poder nas datas escolhidas. Contorno atual do Brasil.",
    "controle": "Sedes dos órgãos e das decisões. Costas atuais, Natural Earth.",
}

DRILLS = [
    {
        "title": "O rei suspende uma lei por conta própria.",
        "prompt": "Qual documento do atlas responde diretamente a essa pretensão?",
        "answer": "O Bill of Rights inglês. A Coroa não pode suspender leis ou sua execução sem o consentimento do Parlamento. A resposta começa pela competência exercida, e só depois trata da forma da Constituição.",
        "link": "#atlantico",
        "label": "Voltar às origens",
    },
    {
        "title": "O texto de 1937 prevê um plebiscito.",
        "prompt": "A previsão no documento equivale à participação popular na sua origem?",
        "answer": "Não. O art. 187 previa um plebiscito que jamais ocorreu. A previsão ajuda a separar a promessa de legitimação no texto da maneira como a Carta foi imposta e aplicada.",
        "link": "#republica",
        "label": "Voltar às rupturas",
    },
    {
        "title": "Uma lei contraria a Constituição em um processo concreto.",
        "prompt": "O juiz brasileiro precisa esperar uma ADI para resolver o caso?",
        "answer": "O juiz pode afastar a aplicação da norma incompatível no caso concreto. Uma ADI, por sua vez, tem como objeto a própria norma. No Brasil os dois caminhos coexistem.",
        "link": "#controle",
        "label": "Voltar à guarda da Constituição",
    },
]


def points_path(points, project, closed=False):
    coords = [project(lon, lat) for lon, lat in points]
    prefix = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in coords)
    return prefix + ("Z" if closed else "")


def simplify(points, tolerance):
    """Remove vertices within tolerance of a projected coastline segment."""
    if len(points) <= 2:
        return points
    start, end = points[0], points[-1]
    dx, dy = end[0] - start[0], end[1] - start[1]
    length_sq = dx * dx + dy * dy

    def distance(point):
        x, y = point[0] - start[0], point[1] - start[1]
        t = min(1, max(0, (x * dx + y * dy) / length_sq)) if length_sq else 0
        return math.hypot(x - t * dx, y - t * dy)

    index, deviation = max(enumerate(map(distance, points[1:-1]), 1), key=lambda pair: pair[1])
    if deviation <= tolerance:
        return [start, end]
    return simplify(points[:index + 1], tolerance)[:-1] + simplify(points[index:], tolerance)


def plotted_land(geo, frame, project, highlight_brazil):
    west, south, east, north = frame
    paths = defaultdict(list)
    for country, rings in geo.items():
        for ring in rings:
            lons, lats = zip(*ring)
            if (max(lons) < west or min(lons) > east or max(lats) < south
                    or min(lats) > north or max(lons) - min(lons) > 180):
                continue
            if (max(lons) - min(lons)) * (max(lats) - min(lats)) < 0.009:
                continue
            reduced = simplify([project(lon, lat) for lon, lat in ring], tolerance=0.85)
            if len(reduced) < 4:
                continue
            family = "atlas-brazil" if highlight_brazil and country == "BRA" else "atlas-land"
            paths[family].append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in reduced) + "Z")
    return "".join(f'<path class="{name}" d="{"".join(parts)}"/>' for name, parts in paths.items())


def graticule(frame, project):
    west, south, east, north = frame
    step = 10 if east - west < 95 else 15
    paths = []
    for lon in range(math.ceil(west / step) * step, east, step):
        paths.append(points_path([(lon, lat) for lat in range(south, north + 1, 2)], project))
    for lat in range(math.ceil(south / step) * step, north, step):
        paths.append(points_path([(lon, lat) for lon in range(west, east + 1, 2)], project))
    return f'<path class="atlas-grid" d="{"".join(paths)}"/>'


def markers(module, project, width, height):
    locations = defaultdict(list)
    for stop in module["stops"]:
        locations[stop["lon"], stop["lat"], stop["label"]].append(stop)
    output = []
    for (lon, lat, label), stops in locations.items():
        x, y = project(lon, lat)
        # Adjacent London and Paris get different open margins on the chart.
        westward = label.casefold() in {"londres", "viena"} or x + 30 + len(label) * 10 > width
        lift = label.casefold() != "paris"
        tx = max(13, min(width - 13, x + (-18 if westward else 18)))
        ty = max(22, min(height - 22, y + (-23 if lift else 32)))
        anchor = "end" if westward else "start"
        ids = " ".join(stop_id(module, stop) for stop in stops)
        years = " · ".join(stop["year"] for stop in stops)
        name = escape(f"{label}, {years}")
        output.append(f'''<a class="atlas-marker" href="#{stop_id(module, stops[0])}" data-points="{ids}" data-lk="{stop_id(module, stops[0])}"
 aria-label="{name}">
 <path class="atlas-leader" d="M{x:.1f},{y:.1f}L{tx:.1f},{ty + (-5 if lift else -10):.1f}"/>
 <circle class="atlas-hit" cx="{x:.1f}" cy="{y:.1f}" r="23"/>
 <circle class="atlas-halo" cx="{x:.1f}" cy="{y:.1f}" r="11"/>
 <circle class="atlas-pin" cx="{x:.1f}" cy="{y:.1f}" r="4"/>
 <text class="atlas-place" x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}">{escape(label)}</text>
 </a>''')
    return "".join(output)


def chart(module, geo, phone=False):
    key = module["id"]
    wide, portrait, sea, sea_wide, sea_phone = CHARTS[key]
    west, south, east, north = frame = portrait if phone else wide
    width, height = (388, 428) if phone else (740, 510)
    mid_lon, mid_lat = (west + east) / 2, (south + north) / 2
    lon_scale = (width - 38) / (east - west)
    lat_scale = (height - 44) / (north - south)

    def project(lon, lat):
        # A low-curvature regional chart keeps nearby labels separable without
        # implying measured distances. The longitude scale narrows poleward.
        compression = 0.85 + 0.15 * math.cos(math.radians(lat)) / math.cos(math.radians(mid_lat))
        return width / 2 + (lon - mid_lon) * lon_scale * compression, height / 2 - (lat - mid_lat) * lat_scale

    x, y = project(*(sea_phone if phone else sea_wide))
    variant = "phone" if phone else "desktop"
    route = ""
    if key == "republica":
        rio, brasilia = module["stops"][0], module["stops"][-1]
        x0, y0 = project(rio["lon"], rio["lat"])
        x1, y1 = project(brasilia["lon"], brasilia["lat"])
        mid_x, mid_y = (x1 + x0) / 2, (y1 + y0) / 2
        route = (
            f'<path class="atlas-transfer" d="M{x0:.1f},{y0:.1f}Q{mid_x - 34:.1f},{mid_y + 36:.1f} {x1:.1f},{y1:.1f}"/>'
            f'<text class="atlas-transfer-name" x="{mid_x - 23:.1f}" y="{mid_y + 30:.1f}" text-anchor="end">1960 · nova capital</text>'
        )
    return f'''<svg class="atlas-chart atlas-{variant}" viewBox="0 0 {width} {height}"
 aria-label="{escape(TITLES[key])} no mapa">
 <rect class="atlas-sea" width="{width}" height="{height}"/>
 {plotted_land(geo, frame, project, key in {"imperio", "republica"})}
 {graticule(frame, project)}
 <g class="atlas-compass">
  <circle cx="35" cy="47" r="13"/>
  <path d="M20 47H50M35 32V62M28 40l14 14m0-14L28 54"/>
  <path class="atlas-compass-needle" d="M35 33l3 14-3 10-3-10z"/>
 </g>
 <text class="atlas-north" x="35" y="27" text-anchor="middle">N</text>
 <text class="atlas-watername" x="{x:.1f}" y="{y:.1f}" text-anchor="middle">{sea}</text>
{route}
 {markers(module, project, width, height)}
 </svg>'''


def stop_id(module, stop):
    return f'{module["id"]}-{stop["id"]}'


def record(module, stop):
    lesson = stop["lesson"]
    sources = "".join(
        f'<a href="{escape(source["url"], quote=True)}">{escape(source["label"])} <span aria-hidden="true">↗</span></a>'
        for source in [stop["source"], *stop.get("source_more", [])]
    )
    key = stop_id(module, stop)
    return f'''<article class="atlas-record" data-record="{key}" id="{key}">
 <p class="atlas-record-place">{escape(stop["label"])} <span>{escape(stop["year"])}</span></p>
 <h3 tabindex="-1">{escape(stop["title"])}</h3>
 <p>{escape(stop["body"])}</p>
 <p class="atlas-hinge">{escape(stop["hinge"])}</p>
 <div class="atlas-record-links">
   {sources}
   <a href="{escape(lesson["href"], quote=True)}">{escape(lesson["label"])} <span aria-hidden="true">→</span></a>
 </div>
 </article>'''


def chapter(module, geo):
    key = module["id"]
    choices = "".join(
        f'<a href="#{stop_id(module, stop)}" data-choice="{stop_id(module, stop)}">'
        f'<span>{escape(stop["year"])}</span>{escape(stop["label"])}</a>'
        for stop in module["stops"]
    )
    comparison = "".join(
        f'<li><p class="atlas-kicker">{escape(stop["label"])} · {escape(stop["year"])}</p>'
        f'<h3>{escape(stop["title"])}</h3><p>{escape(stop["hinge"])}</p></li>'
        for stop in module["stops"]
    )
    return f'''<section class="atlas-chapter atlas-chapter-{key}" id="{key}" aria-labelledby="{key}-title">
 <header class="atlas-chapter-head">
  <p class="atlas-kicker">{escape(module["kicker"])}</p>
  <h2 id="{key}-title">{escape(module["title"])}</h2>
  <p>{escape(module["intro"])}</p>
 </header>
 <div class="atlas-spread">
  <figure class="atlas-figure" data-genre="mapa" data-does="comparar · o leitor seleciona uma cidade → o mapa destaca o lugar e exibe a nota do documento">
   {chart(module, geo)}
   {chart(module, geo, phone=True)}
   <figcaption>{MAP_NOTES[key]}</figcaption>
  </figure>
  <div class="atlas-study">
   <nav class="atlas-choices" aria-label="Documentos em {escape(TITLES[key], quote=True)}">{choices}</nav>
   <div class="atlas-records">{"".join(record(module, stop) for stop in module["stops"])}</div>
   <p class="atlas-status visually-hidden" role="status"></p>
  </div>
 </div>
 <details class="atlas-comparison">
  <summary>Comparar os documentos</summary>
  <ol>{comparison}</ol>
 </details>
 </section>'''


def render(modules, geo):
    toc = "".join(f'<a href="#{key}">{escape(TITLES[key])}</a>' for key in TITLES)
    exercises = "".join(
        f'<details><summary><strong>{escape(item["title"])}</strong><span>{escape(item["prompt"])}</span></summary>'
        f'<div><p>{escape(item["answer"])}</p><a href="{item["link"]}">{escape(item["label"])} →</a></div></details>'
        for item in DRILLS
    )
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<script src="../../assets/turn.js"></script>
<script>try{{if(localStorage.getItem('ordenacoes-theme')==='dark')document.documentElement.dataset.theme='dark'}}catch(e){{}}</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Atlas constitucional · Direito Constitucional I</title>
<meta name="description" content="Compare catorze documentos e decisões que mudaram a organização e os limites do poder, de Londres e Filadélfia a Lisboa, Rio e Brasília.">
<link rel="stylesheet" href="assets/curso.css">
<link rel="stylesheet" href="assets/atlas.css">
</head>
<body class="constitutional-atlas">
<nav class="topbar">
 <a href="index.html">← Direito Constitucional I</a>
 <div class="atlas-tools">
  <button class="theme-toggle" type="button" aria-pressed="false"><span class="tt-track" aria-hidden="true"><span class="tt-knob"></span></span><span class="tt-label">Modo noite</span></button>
 </div>
</nav>
<main class="atlas-main">
 <header class="atlas-heading">
  <p class="atlas-kicker">Direito Constitucional I · Aulas 01 a 05</p>
  <h1>Atlas <em>constitucional</em></h1>
  <p>Onde se põe um limite ao poder, quem pode mudá-lo e quem o faz valer? Compare os documentos nos lugares onde essas perguntas tiveram respostas diferentes.</p>
 </header>
 <nav class="atlas-toc" aria-label="Seções do atlas">{toc}<a href="#casos">Teste de leitura</a></nav>
 {"".join(chapter(module, geo) for module in modules)}
 <section class="atlas-drills" id="casos" aria-labelledby="casos-title">
  <p class="atlas-kicker">Teste de leitura</p>
  <h2 id="casos-title">Três situações. Qual é a regra?</h2>
  {exercises}
 </section>
 <nav class="atlas-end" aria-label="Continuação do estudo">
  <a href="index.html">← Índice do curso</a>
  <a href="revisao-p1.html">Revisão da P1 →</a>
 </nav>
</main>
<script src="assets/curso.js"></script>
<script src="assets/atlas.js" defer></script>
<script src="../../assets/offline.js" defer></script>
<script src="../../assets/highlight.js" defer></script>
<script src="../../assets/highlight-panel.js" defer></script>
</body>
</html>
'''


def main():
    geo = json.loads(GEOMETRY.read_text(encoding="utf-8"))
    modules = json.loads((HERE / "constitucional.json").read_text(encoding="utf-8"))
    if [module["id"] for module in modules] != list(TITLES):
        raise SystemExit("Os quatro capítulos do atlas devem seguir a ordem do curso.")
    (COURSE / "atlas-constitucional.html").write_text(render(modules, geo), encoding="utf-8")


if __name__ == "__main__":
    main()
