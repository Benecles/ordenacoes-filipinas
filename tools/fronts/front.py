#!/usr/bin/env python3
"""Render course fronts from course JSON and the preserved HTML shell.

To make a front, add a scene with a drawings/ module as its base, desktop and
phone viewBox sizes, named anchors with coordinates in each layout, lessons
(number, href, short name, anchor, unit), units and routes (from, to, encoding,
optional bend and exam cut). Use scene.legend for route keys and supply
scene.exam_year for dated exams or scene.next_exam for a known undated exam.
Write ordenacoes-read:<pathname> = "1" from the lesson shell on open.
Run front.py <slug>, offline_build.py, front_lint.py <slug> (Node Playwright
and Pillow), then check_front.py <slug>.
"""
from __future__ import annotations

import html
import importlib
import json
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent          # tools/fronts
R = HERE.parents[1]                              # repo root (the live site)


sys.path.insert(0, str(R))
from tools.reading_time import reading_minutes


def _esc(value: Any) -> str:
    return html.escape(str(value or ""), quote=True)


def _lesson_page_exists(course: str, href: str) -> bool:
    """Only make a course-front lesson interactive once its page is present."""
    path = Path(href)
    page = R / "courses" / course / path
    return (path.suffix == ".html" and not path.is_absolute() and ".." not in path.parts
            and page.is_file() and 'http-equiv="refresh"' not in page.read_text(encoding="utf-8")[:600])


def _unlink_missing_lesson_anchors(markup: str, course: str) -> str:
    """Keep planned lessons visible in custom drawings without dead links."""
    anchor = re.compile(r'<a\b(?P<attrs>[^>]*)>(?P<body>.*?)</a\s*>', re.I | re.S)
    href_attr = re.compile(r'\s+href=(?P<quote>["\'])(?P<href>.*?)(?P=quote)', re.I | re.S)

    def replace(match: re.Match[str]) -> str:
        attrs = match.group("attrs")
        found = href_attr.search(attrs)
        if not found:
            return match.group(0)
        href = html.unescape(found.group("href"))
        if _lesson_page_exists(course, href):
            return match.group(0)
        attrs = attrs[:found.start()] + attrs[found.end():]
        return f'<span{attrs} aria-disabled="true">{match.group("body")} · em breve</span>'

    return anchor.sub(replace, markup)


def _read_old(course: str) -> str:
    old = HERE / "shell" / f"{course}.html"  # head/script shell captured from the pre-D1 front
    if not old.is_file():
        raise FileNotFoundError(f"Missing immutable old front: {old}")
    return old.read_text(encoding="utf-8")


def _head(old: str) -> str:
    m = re.search(r"<head\b[^>]*>.*?</head\s*>", old, re.I | re.S)
    if not m:
        raise ValueError("Old front has no complete <head>")
    head = m.group(0)
    # front.css lives in the root assets/, which assetver doesn't version: stamp a content hash here
    import hashlib
    ver = hashlib.sha1((R / "assets" / "front.css").read_bytes()).hexdigest()[:10]
    head = re.sub(r'<link rel="stylesheet" href="\.\./\.\./assets/front\.css[^"]*">\n?', "", head)
    head = re.sub(r"</head\s*>", f'<link rel="stylesheet" href="../../assets/front.css?v={ver}">\n</head>', head, flags=re.I)
    return head


def _topbar(old: str, data: dict[str, Any]) -> str:
    m = re.search(r"<nav\b[^>]*class=[\"'][^\"']*topbar[^\"']*[\"'][^>]*>.*?</nav>", old, re.I | re.S)
    nav = m.group(0) if m else '<nav class="topbar" aria-label="Navegação principal"><a href="../../index.html">← Ordenações Filipinas</a><span>' + _esc(data.get("code")) + ' · UFRGS · 2026/2</span></nav>'
    items = data.get("info_items_html") or ""
    biblink = '<a class="bibliografia-link" href="#bibliografia">ver bibliografia completa →</a>' if data.get("bibliografia") else ""
    if items and "fontes-card" in nav:
        replacement = ('<div class="fontes-card" role="dialog" aria-label="Fontes do curso"><h2>Fontes do curso</h2>'
                       f'<ul>{items}</ul>{biblink}</div>')
        nav = re.sub(r'(<details\b[^>]*class=["\'][^"\']*fontes-i[^"\']*["\'][^>]*>.*?<summary\b.*?</summary>).*?(</details>)',
                     lambda m: m.group(1) + replacement + m.group(2), nav, count=1, flags=re.I | re.S)
    elif items:
        fallback = ('<details class="fontes-i front-info-fallback"><summary aria-label="Informações sobre o curso" title="Fontes do curso">i</summary>'
                    '<div class="fontes-card" role="dialog" aria-label="Fontes do curso"><h2>Fontes do curso</h2>'
                    f'{items}{biblink}</div></details>')
        toggle = re.search(r'<button\b[^>]*class=["\'][^"\']*theme-toggle[^"\']*["\'][^>]*>.*?</button>', nav, re.I | re.S)
        nav = nav[:toggle.start()] + fallback + nav[toggle.start():] if toggle else nav.replace('</nav>', fallback + '</nav>')
    # Preserve the original topbar's adjacent behavior (notably the sources-card dismissal).
    tail = old[m.end():] if m else ""
    tailmatch = re.match(r"\s*(<script\b[^>]*>.*?</script>)", tail, re.I | re.S)
    return nav + (tailmatch.group(1) if tailmatch else "")


def _scripts(old: str) -> str:
    """Keep the original page scripts verbatim, including course and offline behavior."""
    found = re.findall(r"<script\b[^>]*>.*?</script\s*>", old, re.I | re.S)
    # The head theme bootstrap and topbar-adjacent script are already retained in place.
    # Retain the old body-end script block and any saved-place script inside the exam row.
    selected: list[str] = []
    for script in found:
        if re.search(r"assets/(?:curso|course)\.js|assets/(?:offline|highlight)", script, re.I):
            if script not in selected:
                selected.append(script)
    return "\n".join(selected)


def _title(data: dict[str, Any], slug: str) -> str:
    duration = ""
    if (data.get("reg") or {}).get("show_duration"):
        lessons = [l for u in _units_for_register(data) for l in u["lessons"] if not l.get("complementary")]
        times = [_minutes(slug, l["href"]) for l in lessons]
        if times and all(times):
            duration = f' · {_hm(sum(times))} de leitura'
    return (f'<header class="front-title"><div class="front-kicker">'
            f'<span>Guia de estudo · {_esc(data.get("area"))} · {_esc(data.get("n_aulas"))} aulas{duration} · {_esc(data.get("prof"))}</span></div>'
            f'<h1>{_esc(data.get("title"))}</h1><p class="front-deck">{_esc(data.get("deck"))}</p></header>')


def _phone_caption(data: dict[str, Any]) -> str:
    lessons = [lesson for unit in _units_for_register(data) for lesson in unit["lessons"]]
    entries = "".join(
        f'<div data-href="{_esc(lesson["href"])}"><strong>{_esc(lesson.get("title"))}</strong>'
        f'<span>{_esc((lesson.get("reg") or {}).get("does") or lesson.get("desc"))}</span></div>'
        for lesson in lessons
    )
    return ('<div class="front-phone-caption">'
            f'<div class="front-phone-caption-sizes" aria-hidden="true">{entries}</div>'
            '<div class="front-phone-caption-current does" aria-live="polite">'
            '<strong></strong><span></span></div></div>'
            """<script>(() => {
  const panel = document.currentScript.parentElement;
  const caption = panel.querySelector('.front-phone-caption-current');
  const entries = new Map(Array.from(panel.querySelectorAll('.front-phone-caption-sizes > div'),
    entry => [entry.dataset.href, entry]));
  function show(event) {
    if (!panel.getClientRects().length) return;
    const link = event.target.closest('svg a[href], figure a[href]');
    const entry = link && entries.get(link.getAttribute('href'));
    if (!entry || caption.dataset.href === entry.dataset.href) return;
    caption.dataset.href = entry.dataset.href;
    caption.replaceChildren(...Array.from(entry.children, child => child.cloneNode(true)));
  }
  const art = panel.closest('.front-drawing');
  art.addEventListener('pointerover', show);
  art.addEventListener('focusin', show);
})();</script>""")


def _drawing(data: dict[str, Any], course: str) -> str:
    drawing = data.get("drawing")
    if not drawing:
        return ''   # no drawing yet: the front says nothing about it (no gap talk)
    if "inner_html" in drawing:  # reconciled from the live front: markup kept verbatim
        art = _unlink_missing_lesson_anchors(drawing["inner_html"], course)
        if course == "direito-latino-americano":
            art += f'<div class="front-art-phone">{_phone_caption(data)}</div>'
        return f'<section class="front-drawing" aria-label="Desenho do curso">{art}</section>'
    art = _unlink_missing_lesson_anchors(drawing.get("html", ""), course)
    phone = drawing.get("phone_html") or ""
    phone = _unlink_missing_lesson_anchors(phone, course)
    if phone:
        phone += _phone_caption(data)
        art = f'<div class="front-art-desktop">{art}</div><div class="front-art-phone">{phone}</div>'
    # Several preserved drawings already own a framed sheet in their markup/CSS.
    # Keep the shared frame for unframed art only so the new standard adds no second shadow.
    css = drawing.get("css", "")
    owns_frame = bool(re.search(r"border\s*:", css, re.I) and re.search(r"box-shadow\s*:", css, re.I))
    sheet = art if owns_frame else f'<div class="front-sheet">{art}</div>'
    return f'<section class="front-drawing" aria-label="Desenho do curso">{sheet}</section>'


@dataclass(frozen=True)
class Label:
    text: str
    point: tuple[float, float]
    radius: float
    encoding: str
    optional: bool = False
    owner: str = ""
    rivals: tuple = ()


@dataclass(frozen=True)
class Box:
    x: float
    y: float
    width: float
    height: float

    def overlaps(self, other: Box) -> bool:
        return (abs(self.x - other.x) < (self.width + other.width) / 2 + 3
                and abs(self.y - other.y) < (self.height + other.height) / 2 + 3)


def _place_labels(labels, obstacles, width, height, font_size, gaps=(4, 7, 10, 24)):
    """Try near positions first. Repack earlier labels when adding an optional name."""
    directions = ((0, -1), (1, 0), (-1, 0), (0, 1), (1, -1), (-1, -1), (1, 1), (-1, 1))
    candidates = {}
    for label in labels:
        # SVG textLength sets the same advance used by the placer. Leave room for italics and glyph height.
        advance = sum(.29 if c in " ilí.'’" else .82 if c in "MWmw" else .52 for c in label.text) * font_size
        half_w, half_h = (advance + 8) / 2, font_size * .8
        x, y = label.point
        choices = []
        for gap in (g for g in gaps if not label.optional or g <= 10):
            for dx, dy in directions:
                box = Box(x + dx * (label.radius + gap + half_w),
                          y + dy * (label.radius + gap + half_h), half_w * 2, half_h * 2)
                # A lesson name must read as its own mark's: no other lesson mark may be as near.
                mine = max(0, abs(box.x - x) - box.width / 2) ** 2 + max(0, abs(box.y - y) - box.height / 2) ** 2
                if any(max(0, abs(box.x - u) - box.width / 2) ** 2 + max(0, abs(box.y - v) - box.height / 2) ** 2 <= mine * 2 + 9
                       for u, v in label.rivals):
                    continue
                if (box.width / 2 + 3 <= box.x <= width - box.width / 2 - 3
                        and box.height / 2 + 3 <= box.y <= height - box.height / 2 - 3
                        and not any(box.overlaps(mark) for mark in obstacles)):
                    choices.append((box, advance, gap > 4))
        candidates[label] = choices

    def solve(wanted):
        ordered = sorted(wanted, key=lambda label: len(candidates[label]))
        placed = {}
        attempts = 0

        def visit(index):
            nonlocal attempts
            if index == len(ordered):
                return True
            label = ordered[index]
            for choice in candidates[label]:
                attempts += 1
                if attempts > 5000:
                    return False
                if any(choice[0].overlaps(other[0]) for other in placed.values()):
                    continue
                placed[label] = choice
                if visit(index + 1):
                    return True
                del placed[label]
            return False

        return placed if visit(0) else None

    required = [label for label in labels if not label.optional]
    placement = solve(required)
    if placement is None:
        raise ValueError("Scene labels do not fit. Give the required anchors more space.")
    for label in (label for label in labels if label.optional):
        revised = solve([*placement, label])
        if revised is not None:
            placement = revised
    return placement


def _point(x, y):
    return f"{x:.2f} {y:.2f}"


def _label_svg(label, choice, size):
    box, advance, leader = choice
    line = ""
    if leader:
        x, y = label.point
        dx, dy = box.x - x, box.y - y
        length = math.hypot(dx, dy)
        end = min(box.width / (2 * abs(dx)) if dx else math.inf,
                  box.height / (2 * abs(dy)) if dy else math.inf)
        start = label.radius / length
        line = (f'<path class="scene-leader" d="M{_point(x + start * dx, y + start * dy)}'
                f'L{_point(box.x - end * dx, box.y - end * dy)}"/>')
    owner = f' data-mark="{label.owner}"' if label.owner else ""
    return (f'<g data-encodes="{label.encoding}" class="scene-label"{owner}>{line}'
            f'<text x="{box.x:.2f}" y="{box.y:.2f}" font-size="{size}" text-anchor="middle" '
            f'dominant-baseline="central" textLength="{advance:.2f}" lengthAdjust="spacingAndGlyphs">'
            f'{_esc(label.text)}</text></g>')


ROUTE_ENCODINGS = {"tradition", "return", "connection"}


def _scene_route(route, anchors, arrow_id):
    x, y = anchors[route["from"]]
    u, v = anchors[route["to"]]
    bend = route.get("bend", 0)
    cx, cy = (x + u) / 2 - (v - y) * bend, (y + v) / 2 + (u - x) * bend
    style = route["encoding"]
    if style not in ROUTE_ENCODINGS:
        raise ValueError(f"Unknown scene route encoding: {style}")
    arrow = f' marker-end="url(#{arrow_id})"' if route.get("arrow") else ""
    path = f'M{_point(x, y)}Q{_point(cx, cy)} {_point(u, v)}'
    svg = f'<path data-encodes="route" class="scene-route {style}" d="{path}"{arrow}/>'
    cut = route.get("exam_cut")
    if cut is not None:
        # Place the cut normal to the route tangent at the requested Bézier parameter.
        q = 1 - cut
        px, py = q*q*x + 2*q*cut*cx + cut*cut*u, q*q*y + 2*q*cut*cy + cut*cut*v
        dx, dy = q*(cx - x) + cut*(u - cx), q*(cy - y) + cut*(v - cy)
        length = math.hypot(dx, dy)
        nx, ny = -dy / length * 7, dx / length * 7
        svg += (f'<path data-encodes="exam" class="scene-exam-cut" '
                f'd="M{_point(px - nx, py - ny)}L{_point(px + nx, py + ny)}"/>')
    return svg


def _coast_only(markup, layout):
    """Land is drawn as a coastline: ink under, fill over, so shared (country) borders vanish."""
    ident = f"scene-land-{layout}"

    def swap(match):
        return (f'<defs><path id="{ident}"{match.group(1)}/></defs>'
                f'<use href="#{ident}" class="scene-coast"/><use href="#{ident}" class="scene-land"/>')
    return re.sub(r'<path class="scene-land"([^>]*?)/>', swap, markup)


def _scene_svg(scene, layout, base, lessons, routes):
    width, height = scene["layouts"][layout]
    phone = layout == "phone"
    size, radius, hit = (14, 12, 23) if phone else (17, 12, 16)
    anchors = {name: tuple(anchor[layout]) for name, anchor in scene["anchors"].items()}
    labels, obstacles, dots = [], [], []
    marks = {unit: [] for unit in scene["units"]}
    for name, anchor in scene["anchors"].items():
        if not anchor.get("label"):
            continue
        x, y = anchors[name]
        dots.append(f'<circle data-encodes="anchor" class="scene-anchor" cx="{x}" cy="{y}" r="2.5"/>')
        obstacles.append(Box(x, y, 5, 5))
        labels.append(Label(anchor["label"], (x, y), 3, "anchor"))
    for unit, spec in scene["units"].items():
        if spec.get("anchor") and spec.get("label"):
            labels.append(Label(spec["label"], anchors[spec["anchor"]], 0, "unit"))
    for entry in scene["lessons"]:
        lesson = lessons.get(entry["href"])
        if lesson is None:  # A planned lesson joins the scene automatically when its page exists.
            continue
        x, y = anchors[entry["anchor"]]
        number = str(entry["number"]).zfill(2)
        title = lesson["title"]
        goal = (lesson.get("reg") or {}).get("does") or lesson.get("desc", "")
        marks[entry["unit"]].append(
            f'<a data-encodes="lesson" href="{_esc(entry["href"])}" tabindex="0" '
            f'data-title="{_esc(title)}" data-goal="{_esc(goal)}" '
            f'aria-label="Aula {number} · {_esc(title)}">'
            f'<rect class="scene-hit" data-hit="" x="{x-hit}" y="{y-hit}" width="{hit*2}" height="{hit*2}"/>'
            f'<circle class="scene-disc" data-mark-body="" cx="{x}" cy="{y}" r="{radius}"/>'
            f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="central">{number}</text>'
            f'<circle class="scene-read" cx="{x+radius-1}" cy="{y-radius+1}" r="3"/></a>')
        obstacles.append(Box(x, y, radius * 2, radius * 2))
        if entry.get("short") and (not phone or entry.get("phone_short")):
            labels.append(Label(entry["short"], (x, y), radius, "lesson", optional=True, owner=number,
                                rivals=tuple(anchors[e["anchor"]] for e in scene["lessons"]
                                             if e is not entry and e["href"] in lessons)))

    arrow_id = f"scene-arrow-{layout}"
    # Routes are obstacles too, so names sit in open water beside a line, never across it.
    lanes = []
    for route in routes:
        (x, y), (u, v) = anchors[route["from"]], anchors[route["to"]]
        bend = route.get("bend", 0)
        cx, cy = (x + u) / 2 - (v - y) * bend, (y + v) / 2 + (u - x) * bend
        steps = max(4, int(math.hypot(u - x, v - y) / 8))
        for i in range(1, steps):
            t = i / steps
            q = 1 - t
            lanes.append(Box(q*q*x + 2*q*t*cx + t*t*u, q*q*y + 2*q*t*cy + t*t*v, 4, 4))
    placed = None
    for field, gaps in ((obstacles + lanes, (4, 7, 10, 24)), (obstacles + lanes, (4, 7, 10, 24, 36)),
                        (obstacles, (4, 7, 10, 24, 36, 48))):
        try:
            placed = _place_labels(labels, field, width, height, size, gaps)
            break
        except ValueError:
            continue
    if placed is None:
        raise ValueError("Scene labels do not fit. Give the required anchors more space.")
    label_art = "".join(_label_svg(label, choice, size) for label, choice in placed.items())
    unit_art = "".join(f'<g data-encodes="unit" role="group" aria-label="{_esc(scene["units"][unit]["label"])}">'
                       f'{"".join(links)}</g>' for unit, links in marks.items() if links)
    return (f'<svg class="front-art-{layout}" viewBox="0 0 {width} {height}" role="group" '
            f'aria-label="{_esc(scene["description"])}">'
            f'<defs><marker id="{arrow_id}" viewBox="0 0 7 8" refX="6" refY="4" markerWidth="7" '
            'markerHeight="8" orient="auto" markerUnits="userSpaceOnUse">'
            '<path d="M1 1L6 4L1 7" fill="none" stroke="context-stroke"/></marker></defs>'
            f'<clipPath id="scene-clip-{layout}"><rect x="1" y="1" width="{width-2}" height="{height-2}"/></clipPath>'
            f'<g data-encodes="base" aria-hidden="true" clip-path="url(#scene-clip-{layout})"><rect class="scene-sea" x="1" y="1" '
            f'width="{width-2}" height="{height-2}"/>{_coast_only(base(layout), layout)}</g>'
            + "".join(_scene_route(route, anchors, arrow_id) for route in routes)
            + "".join(dots) + label_art + unit_art + "</svg>")


def _scene_drawing(data, course):
    scene = data["scene"]
    base = importlib.import_module(f"tools.fronts.drawings.{scene['base']}").draw_base
    live = {lesson["href"]: lesson for unit in _units_for_register(data) for lesson in unit["lessons"]
            if _lesson_page_exists(course, lesson["href"])}
    planned = {entry["anchor"] for entry in scene["lessons"] if entry["href"] not in live}
    routes = [route for route in scene["routes"] if not planned.intersection((route["from"], route["to"]))]
    used = {route["encoding"] for route in routes}
    exams = (data.get("reg") or {}).get("exams", [])
    units = _units_for_register(data)
    below = [unit["title"] for unit in units]
    for unit in units:
        for lesson in unit["lessons"]:
            below.extend((lesson.get("label", ""), lesson.get("title", ""), (lesson.get("reg") or {}).get("does", "")))
    below.extend(exam["label"] for exam in exams)
    below.append(html.unescape(re.sub(r"<[^>]+>", " ", data.get("exam_html") or "")))
    def normalized(text):
        return " ".join(re.findall(r"\w+", text.casefold()))
    register_text = " " + " ".join(map(normalized, below)) + " "
    legend = "".join(
        f'<li><i class="scene-route {kind}" aria-hidden="true"></i>{_esc(label)}</li>'
        for kind, label in scene.get("legend", {}).items()
        if kind in used and f" {normalized(label)} " not in register_text)
    legend = f'<ul class="scene-legend" data-encodes="legend">{legend}</ul>' if legend else ""
    art = "".join(_scene_svg(scene, layout, base, live, routes) for layout in ("desktop", "phone"))
    exam_data = _esc(json.dumps(exams, ensure_ascii=False))
    exam_year = _esc(scene.get("exam_year"))
    next_exam = _esc(scene.get("next_exam"))
    hint = "Explore as aulas pelos números no mapa."
    # The tallest caption at the current width reserves the slot, even before interaction.
    caption_sizes = []
    for entry in scene["lessons"]:
        lesson = live.get(entry["href"])
        if lesson is not None:
            goal = (lesson.get("reg") or {}).get("does") or lesson.get("desc", "")
            caption_sizes.append(f'<div><strong>{_esc(lesson["title"])}</strong><span>{_esc(goal or hint)}</span></div>')
    reserved = "".join(caption_sizes)
    return ('<section class="front-drawing" aria-label="Desenho do curso">'
            f'<figure class="front-scene" data-exams="{exam_data}" data-exam-year="{exam_year}" '
            f'data-next-exam="{next_exam}">{art}{legend}'
            '<figcaption><div class="scene-caption-sizes" aria-hidden="true">'
            f'<div><span>{hint}</span></div>{reserved}</div>'
            f'<div class="scene-caption-current" aria-live="polite"><strong></strong><span>{hint}</span></div>'
            f'</figcaption></figure>{SCENE_SCRIPT}</section>')


SCENE_SCRIPT = """<script>
(() => {
  const scene = document.currentScript.previousElementSibling;
  const caption = scene.querySelector('.scene-caption-current');
  const title = caption.querySelector('strong');
  const goal = caption.querySelector('span');
  const hint = goal.textContent;
  const links = [...scene.querySelectorAll('a[data-encodes="lesson"]')];
  const selector = 'a[data-encodes="lesson"]';
  let hovered, focused, shown;
  function show() {
    const link = focused || hovered;
    if (link === shown) return;
    shown = link;
    title.textContent = link?.dataset.title || '';
    goal.textContent = link?.dataset.goal || hint;
  }
  scene.addEventListener('pointerover', event => { hovered = event.target.closest(selector); show(); });
  scene.addEventListener('pointerleave', () => { hovered = null; show(); });
  scene.addEventListener('focusin', event => { focused = event.target.closest(selector); show(); });
  scene.addEventListener('focusout', () => { focused = null; show(); });
  function updateRead() {
    try {
      for (const link of links) {
        const url = new URL(link.getAttribute('href'), location.href);
        const read = localStorage.getItem('ordenacoes-read:' + url.pathname) === '1';
        link.classList.toggle('scene-is-read', read);
        link.setAttribute('aria-label', link.dataset.originalLabel + (read ? ' · Lida' : ''));
      }
    } catch (_) {}
  }
  const exams = JSON.parse(scene.dataset.exams);
  const year = Number(scene.dataset.examYear);
  const now = new Date();
  const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const next = scene.dataset.nextExam ? exams.find(exam => exam.label === scene.dataset.nextExam) : exams.find(exam => {
    if (!exam.date || !year) return true;
    const [day, month] = exam.date.split('/').map(Number);
    return new Date(year, month - 1, day) >= today;
  });
  for (const link of links) {
    link.dataset.originalLabel = link.getAttribute('aria-label');
    link.classList.toggle('scene-next-exam', next?.covers?.includes(link.getAttribute('href')) || false);
  }
  updateRead();
  addEventListener('pageshow', updateRead);
  addEventListener('storage', updateRead);
})();
</script>"""


SCENE_CSS = """
.front-scene-hero .front-drawing {
  width: min(100%, 1680px); margin-inline: auto; box-sizing: border-box;
  padding-inline: clamp(16px, 4vw, 64px);
}
.front-scene { margin: 12px auto 0; max-width: min(1200px, calc((100svh - 330px) * 2.5)); margin-inline: 0; }
.front-scene .scene-sea { fill: var(--paper); stroke: var(--rule); stroke-width: 1; }
.front-scene svg { width: 100%; height: auto; display: block; overflow: hidden; }
.front-scene svg.front-art-phone { display: none; }
.front-scene .scene-coast { fill: none; stroke: var(--ink-2); stroke-opacity: .7; stroke-width: 1.9px; stroke-linejoin: round; vector-effect: non-scaling-stroke; }
.front-scene .scene-land { fill: var(--paper-2); stroke: var(--paper-2); stroke-width: .7px; stroke-linejoin: round; vector-effect: non-scaling-stroke; }
.front-scene .scene-route { fill: none; stroke: var(--ink-2); stroke-width: 1.2; stroke-linecap: round; }
.front-scene .scene-route.tradition { stroke: var(--dif); stroke-width: 2; }
.front-scene .scene-route.return { stroke-dasharray: 1 5; stroke-linecap: round; }
.front-scene .scene-exam-cut { fill: none; stroke: var(--conc); stroke-width: 2; }
.front-scene .scene-anchor { fill: var(--ink-2); }
.front-scene .scene-label { fill: var(--ink); font-family: var(--serif); font-style: italic; pointer-events: none;
  paint-order: stroke; stroke: var(--paper); stroke-opacity: .85; stroke-width: 3px; stroke-linejoin: round; }
.front-scene .scene-label[data-encodes="anchor"] { fill: var(--ink-2); font-size: 13px; letter-spacing: .02em; }
.front-scene .scene-leader { fill: none; stroke: var(--ink-2); stroke-width: .7; }
.front-scene .scene-hit { fill: transparent; }
.front-scene .scene-disc { fill: var(--paper); stroke: var(--ink); stroke-width: 1.1; }
.front-scene a text { fill: var(--ink); font: 700 12px var(--mono); pointer-events: none; }
.front-scene a.scene-next-exam .scene-disc { stroke: var(--dif); stroke-width: 2; }
.front-scene a:focus-visible .scene-disc, .front-scene a:hover .scene-disc { fill: var(--ink); }
.front-scene a:focus-visible text, .front-scene a:hover text { fill: var(--paper); }
.front-scene .scene-read { fill: var(--ink); stroke: var(--paper); stroke-width: 1; visibility: hidden; pointer-events: none; }
.front-scene .scene-is-read .scene-read { visibility: visible; }
.front-scene .scene-legend { display: flex; flex-wrap: wrap; gap: 5px 24px; padding: 0; margin: 8px 0 0; list-style: none; }
.front-scene .scene-legend li { display: flex; align-items: center; gap: 8px; font: italic 14px/1.4 var(--serif); }
.front-scene .scene-legend i { width: 24px; border-top: 2px solid var(--ink-2); }
.front-scene .scene-legend i.tradition { border-color: var(--dif); }
.front-scene .scene-legend i.return { border-top-style: dotted; }
.front-scene figcaption { position: relative; display: block; margin: 10px 0 0; padding: 10px 0 0; min-height: 4.1em;
  border-top: 1px solid var(--rule); color: var(--ink-2); font: 15px/1.45 var(--serif); }
.front-scene .scene-caption-sizes { display: grid; grid-template-columns: minmax(0, 1fr); visibility: hidden; }
.front-scene .scene-caption-sizes > div { grid-area: 1 / 1; }
.front-scene .scene-caption-current { position: absolute; inset: 10px 0 0; }
.front-scene figcaption strong { display: block; color: var(--ink); font: 650 15px/1.3 var(--sans); }
.front-scene figcaption strong:empty { display: none; }
@media (max-width: 699px) and (orientation: portrait) {
  .front-scene svg.front-art-desktop { display: none; }
  .front-scene svg.front-art-phone { display: block; }
  .front-scene figcaption { min-height: 8em; }
}
"""


def _exam(data: dict[str, Any], old: str) -> str:
    exam = data.get("exam_html") or ""
    review = data.get("review_href")
    review_row = ""
    if review and not re.search(r'href=[\"\']' + re.escape(str(review)) + r'[\"\']', exam):
        review_row = f'<a class="front-review" href="{_esc(review)}">Abrir revisão <span aria-hidden="true">→</span></a>'
    resume = ""
    # Preserve the saved-place behavior only on fronts that already offered it.
    saved_script = next((s for s in re.findall(r"<script\b[^>]*>.*?</script\s*>", old, re.I | re.S)
                         if "Continuar:" in s or re.search(r"ordenacoes-delito-last|ordenacoes-course-last", s, re.I)), None)
    if saved_script and not re.search(r'class=["\'][^"\']*\bresume\b', exam, re.I):
        resume = '<a class="resume front-resume" href="#" hidden>Continuar: <span></span></a>'
    if not exam and not review and not resume:
        return ''
    # Existing exam_html usually already contains the paper card; keep its markup verbatim.
    card = exam if re.search(r'class=["\'][^"\']*\bexam-card\b', exam, re.I) else f'<div class="front-exam-card">{exam}{resume}</div>'
    return (f'<section class="front-exam" aria-label="Avaliações"><div class="front-exam-content">{card}'
            f'{review_row}</div>{saved_script or ""}</section>')


def _lessons(data: dict[str, Any]) -> str:
    if not data.get("units") and data.get("lessons"):
        rows = []
        for lesson in data["lessons"]:
            label = _esc(lesson.get("label", ""))
            title = _esc(lesson.get("title", ""))
            href = _esc(lesson.get("href", "#"))
            extra = ' <span class="complementary-mark">Complementar</span>' if lesson.get("complementary") else ""
            desc = f'<span class="front-lesson-desc">{html.escape(lesson["desc"])}</span>' if lesson.get("desc") else ""
            rows.append(f'<a class="front-lesson-row{" is-complementary" if lesson.get("complementary") else ""}" href="{href}"><span>{label} · {title}{desc}</span>{extra}</a>')
        return ('<section class="front-lessons" id="aulas" aria-labelledby="front-lessons-title">'
                '<div class="front-section-head"><span class="front-label">Caderno de estudo</span><h2 id="front-lessons-title">Aulas</h2></div>'
                '<div class="front-unit-lessons front-flat-lessons">' + "".join(rows) + '</div></section>')
    cards = []
    for unit in data.get("units", []):
        rows = []
        for lesson in unit.get("lessons", []):
            label = _esc(lesson.get("label", ""))
            title = _esc(lesson.get("title", ""))
            href = _esc(lesson.get("href", "#"))
            extra = ' <span class="complementary-mark">Complementar</span>' if lesson.get("complementary") else ""
            desc = f'<span class="front-lesson-desc">{html.escape(lesson["desc"])}</span>' if lesson.get("desc") else ""
            rows.append(f'<a class="front-lesson-row{" is-complementary" if lesson.get("complementary") else ""}" href="{href}"><span>{label} · {title}{desc}</span>{extra}</a>')
        cards.append('<article class="front-unit"><span class="front-unit-label">' + _esc(unit.get("label")) + '</span>'
                     '<h3>' + _esc(unit.get("title")) + '</h3><p class="front-unit-desc">' + _esc(unit.get("desc")) + '</p>'
                     '<div class="front-unit-lessons">' + "".join(rows) + '</div></article>')
    return ('<section class="front-lessons" id="aulas" aria-labelledby="front-lessons-title">'
            '<div class="front-section-head"><span class="front-label">Caderno de estudo</span><h2 id="front-lessons-title">Aulas</h2></div>'
            '<div class="front-unit-grid">' + "".join(cards) + '</div></section>')


# ── The class register: one shared instrument on every course front ──────────────────────
# Anatomy and the reason for each state: specimen/register.html (rendered from SPECIMEN below).
EXAM_TONES = ("conc", "dif", "mix")


def _minutes(slug: str, href: str) -> int | None:
    page = R / "courses" / slug / href
    return reading_minutes(page.read_text(encoding="utf-8")) if _lesson_page_exists(slug, href) else None


def _topics(slug: str, href: str) -> list[str]:
    """The lesson's own section headings (h2), minus the exam-question block: where each topic lives."""
    page = R / "courses" / slug / href
    if not page.is_file():
        return []
    out = []
    for raw in re.findall(r"<h2\b[^>]*>(.*?)</h2>", page.read_text(encoding="utf-8"), re.S):
        text = re.sub(r"^\s*\d+\.\s*", "", html.unescape(re.sub(r"<[^>]+>", "", raw))).strip()
        if text and not re.match(r"Quest(ão|ões) de (prova|revisão|simulado)|(Nas provas|As decisões nas provas)$", text, re.I):
            out.append(text)
    return out


def _hm(minutes: int) -> str:
    h, m = divmod(minutes, 60)
    return f"{h} h {m:02d} min" if h else f"{m} min"


def _clock(minutes: int) -> str:
    """A clock sector that winds to the reading time (60 min = full face).

    Past the hour a darker sector winds over the full face
    for the remaining minutes (capped at two hours)."""
    def pct(m: int) -> str:
        return f"{m / 60 * 100:.4f}".rstrip("0").rstrip(".")
    sector = (f'<circle cx="8" cy="8" r="4" pathLength="100" transform="rotate(-90 8 8)" '
              f'class="reg-clock-fill" style="--clock-fill:{pct(min(minutes, 60))}"/>')
    if minutes > 60:
        sector += (f'<circle cx="8" cy="8" r="4" pathLength="100" transform="rotate(-90 8 8)" '
                   f'class="reg-clock-lap" style="--clock-fill:{pct(min(minutes - 60, 60))}"/>')
    return (f'<svg class="reg-clock" viewBox="0 0 16 16" aria-hidden="true">{sector}'
            '<circle cx="8" cy="8" r="7" class="reg-clock-rim"/></svg>')


def _units_for_register(data: dict[str, Any]) -> list[dict[str, Any]]:
    if data.get("units"):
        return [{"title": u.get("title") or "", "desc": u.get("desc") or "", "lessons": u.get("lessons", [])} for u in data["units"]]
    by_href = {l["href"]: l for l in data.get("lessons", [])}
    reg_units = (data.get("reg") or {}).get("units")
    if reg_units:
        return [{"title": u.get("title") or "", "lessons": [by_href[h] for h in u["lessons"] if h in by_href]} for u in reg_units]
    return [{"title": "", "lessons": data.get("lessons", [])}]


def _register(data: dict[str, Any], slug: str) -> str:
    exams = (data.get("reg") or {}).get("exams") or []
    exam_of: dict[str, int] = {}
    for i, e in enumerate(exams):
        for h in e.get("covers", []):
            exam_of.setdefault(h, i)
    units = _units_for_register(data)
    order = [l["href"] for u in units for l in u["lessons"]]
    last_of = {i: max(order.index(h) for h in e["covers"] if h in order) for i, e in enumerate(exams) if any(h in order for h in e.get("covers", []))}
    fold_after = {order[pos]: i for i, pos in last_of.items()}
    parts: dict[str, list[str]] = {}
    for u in units:  # a lesson's parts are its own pages; complementary readings that share its label are not parts
        for l in u["lessons"]:
            if not l.get("complementary"):
                parts.setdefault(l.get("label", ""), []).append(l["href"])

    def fold(i: int) -> str:
        e = exams[i]
        when = f' <span class="reg-fold-date">{_esc(e["date"])}</span>' if e.get("date") else ""
        return (f'<li class="reg-fold" data-tone="{EXAM_TONES[i % 3]}" aria-label="Fim da matéria de {_esc(e["label"])}">'
                f'<span class="reg-fold-tag">{_esc(e["label"])}{when}</span></li>')

    rich = bool((data.get("reg") or {}).get("rich"))
    out = []
    weights = []
    total_all = 0
    for ui, unit in enumerate(units, 1):
        rows = []
        unit_min = 0
        unit_topics = 0
        for l in unit["lessons"]:
            h = l["href"]; lab = l.get("label", "")
            num = re.search(r"\d+", lab)
            n = f'<span class="reg-n">{num.group(0).zfill(2)}</span>' if num else '<span class="reg-n reg-n-none" aria-hidden="true"></span>'
            sib = parts.get(lab, [h])
            ticks = ""
            if len(sib) > 1 and num and h in sib:
                k = sib.index(h)
                ticks = ('<span class="reg-parts" aria-label="parte ' + str(k + 1) + ' de ' + str(len(sib)) + '">' +
                         "".join(f'<i{" class=on" if j == k else ""}></i>' for j in range(len(sib))) + "</span>")
            does = (l.get("reg") or {}).get("ask") or (l.get("reg") or {}).get("does")
            does_html = f'<span class="reg-does">{_esc(does)}</span>' if does else ""
            status_html = '<span class="reg-does">Em breve</span>'
            mins = l.get("_minutes") or _minutes(slug, h)  # _minutes: specimen only
            unit_min += (mins or 0) if not l.get("complementary") else 0
            if rich and _lesson_page_exists(slug, h):
                tops = _topics(slug, h)
                unit_topics += len(tops)
                if tops:
                    does_html += ('<span class="reg-topics" aria-label="Temas da aula">'
                                  + "".join(f"<span>{_esc(x)}</span>" for x in tops) + "</span>")
            time = (f'<span class="reg-time">{_clock(mins)}<span>{mins}′</span></span>'
                    if mins else (f'<span class="reg-time" data-min="{num.group(0).zfill(2)}">— min</span>'
                                  if data.get("min_placeholder") and num else '<span class="reg-time"></span>'))
            ex = exam_of.get(h)
            attrs = f' data-tone="{EXAM_TONES[ex % 3]}"' if ex is not None else ""
            if len(sib) > 1 and h in sib:
                attrs += f' data-motion-group="aula-{num.group(0).zfill(2) if num else lab}"'
            cls = "reg-row" + (" is-complementary" if l.get("complementary") else "")
            live = _lesson_page_exists(slug, h)
            target = f'<a class="{cls}"{attrs} href="{_esc(h)}">' if live else f'<span class="{cls} is-planned"{attrs} aria-disabled="true">'
            close = "</a>" if live else "</span>"
            rows.append(f'<li>{target}{n}<span class="reg-body"><span class="reg-t">{_esc(l.get("title"))}{ticks}</span>'
                        f'{does_html}{status_html if not live else ""}</span>{time}{close}</li>')
            if h in fold_after:
                rows.append(fold(fold_after[h]))
        total_all += unit_min
        head = (f'<div class="reg-unit-head"><span class="reg-unit-n">{ui:02d}</span><h3>{_esc(unit["title"])}</h3></div>'
                if unit["title"] and len(unit["lessons"]) > 1 else "")
        if rich and head:
            n_l = len([x for x in unit["lessons"] if not x.get("complementary")])
            head = (f'<div class="reg-unit-head"><span class="reg-unit-n">Parte {ui:02d}</span><h3>{_esc(unit["title"])}</h3>'
                    f'<span class="reg-unit-time">{n_l} aulas · {_hm(unit_min)}</span></div>'
                    + (f'<p class="reg-unit-desc">{_esc(unit.get("desc"))}</p>' if unit.get("desc") else ""))  # a one-lesson unit's head would repeat its row
        out.append(f'<li class="reg-unit{"" if head else " is-solo"}">{head}<ol class="reg-rows">{"".join(rows)}</ol></li>')
        weights.append(
            (1.3 if head else 0.0)
            + (0.6 if rich and unit.get("desc") else 0.0)
            + len(unit["lessons"])
            + (0.18 * unit_topics if rich else 0.0)
            + (0.4 if any(l["href"] in fold_after for l in unit["lessons"]) else 0.0)
        )
    lede = ""
    if rich:
        n_all = len([x for u in units for x in u["lessons"] if not x.get("complementary")])
        note = data["reg"].get("note", "Cada aula lista os temas que trata; a linha tracejada marca onde termina a matéria de cada prova.")
        lede = f'<p class="reg-lede">{n_all} aulas · {_hm(total_all)} de leitura no total. {_esc(note)}</p>'
    if len(out) >= 2:
        cut = min(range(1, len(out)), key=lambda i: abs(sum(weights[:i]) - sum(weights[i:])))
        list_html = f'<div class="reg-cols"><ol class="reg">{"".join(out[:cut])}</ol><ol class="reg">{"".join(out[cut:])}</ol></div>'
    else:
        list_html = f'<ol class="reg">{"".join(out)}</ol>'
    return ('<section class="front-lessons register' + (' is-rich' if rich else '') + '" id="aulas" aria-labelledby="front-lessons-title">'
            f'<h2 id="front-lessons-title" class="reg-title">Aulas</h2>{lede}'
            f'{list_html}</section>')


def _bib_item(item: Any, data: dict[str, Any]) -> str:
    """Entry text as written; with `bib_links` in the course data a raw URL becomes a small "ler →" link."""
    text = _esc(item)
    if not data.get("bib_links"):
        return text
    return re.sub(r'(https?://[^\s<]*[^\s<.,;])', lambda m: f'<a href="{m[1]}" rel="noopener">ler →</a>', text)


def _bibliografia(data: dict[str, Any]) -> str:
    bib = data.get("bibliografia")
    if not bib:
        return ""  # no syllabus found: no section (and no ⓘ link), never a visible "not found" note
    groups = []
    if bib.get("used"):
        groups.append('<div class="front-bib-group"><h3>Obras usadas nas aulas</h3><ul>' +
                      "".join(f'<li>{_esc(item)}</li>' for item in bib["used"]) + '</ul></div>')
    for key, label in (("basica", "Básica"), ("complementar", "Complementar")):
        if bib.get("used"):
            label = f'{label} · plano de ensino'
        entries = bib.get(key) or []
        if not entries: continue
        groups.append(f'<div class="front-bib-group"><h3>{label}</h3><ul>' + "".join(f'<li>{_bib_item(item, data)}</li>' for item in entries) + '</ul></div>')
    return '<section class="front-bibliografia" id="bibliografia"><h2>Bibliografia</h2>' + "".join(groups) + '</section>'


def render(data: dict[str, Any], slug: str | None = None) -> str:
    """Return one complete front page, using the immutable original as head/script source."""
    # The source JSON's `course` field may be a public course name. CLI callers
    # provide the stable directory slug; hand-written samples can use a slug.
    course = slug or str(data["course"])
    old = _read_old(course)
    drawing = data.get("drawing")
    inline_drawing_css = f'<style data-front-drawing-css>{drawing.get("css", "")}</style>' if drawing and drawing.get("css") else ""
    head_match = re.search(r"<head\b", old, re.I)
    doc_open = old[:head_match.start()] if head_match else '<!doctype html>\n<html lang="pt-BR">\n'
    page_head = _head(old)
    if data.get("scene"):
        inline_drawing_css = f'<style data-front-drawing-css>{SCENE_CSS}</style>'
    if inline_drawing_css:
        page_head = page_head.replace("</head>", inline_drawing_css + "\n</head>")
    scene = data.get("scene")
    body_cls = ' class="front-map"' if scene or (drawing and drawing.get("map")) else ''
    title = "" if scene else _title(data, course)
    hero = (f'<div class="front-scene-hero">{_title(data, course)}{_scene_drawing(data, course)}</div>'
            if scene else _drawing(data, course))
    body = (f'{doc_open}{page_head}\n<body{body_cls}>\n{_topbar(old, data)}\n{title}\n<main class="front-main">'
            f'{hero}{_exam(data, old)}{"" if data.get("index") == "drawing" else _register(data, course)}{_bibliografia(data)}'
            f'</main>\n<p class="endnote">{data.get("endnote_html") or ""}</p>\n{_scripts(old)}\n</body>\n</html>')
    return body


def write(course: str) -> Path:
    data_path = HERE / "data" / f"{course}.json"
    data = json.loads(data_path.read_text(encoding="utf-8"))
    rendered = render(data, slug=course)
    target = R / "courses" / course / "index.html"
    target.write_text(rendered, encoding="utf-8")
    print(f"rendered {target.relative_to(R)}")
    return target


def update_clocks(course: str) -> Path:
    """Refresh only register clocks, preserving the existing front's design and content."""
    target = R / "courses" / course / "index.html"
    original = target.read_text(encoding="utf-8")

    def row(match):
        markup = match[0]
        href = re.search(r'href="([^"#]+)"', markup)
        mins = _minutes(course, href[1]) if href else None
        if mins is None:
            return markup
        clock = f'<span class="reg-time">{_clock(mins)}<span>{mins}′</span></span>'
        return re.sub(r'<span class="reg-time">.*?</svg><span>.*?</span></span>',
                      lambda _: clock, markup, flags=re.S)

    updated = re.sub(r'<a class="reg-row"[^>]*>.*?</a>', row, original, flags=re.S)
    if updated != original:
        target.write_text(updated, encoding="utf-8")
    print(f'clocks {target.relative_to(R)}')
    return target


if __name__ == "__main__":
    if sys.argv[1:] == ['--clocks']:
        for data in sorted((HERE / 'data').glob('*.json')):
            if (R / 'courses' / data.stem / 'index.html').is_file():
                update_clocks(data.stem)
    else:
        if len(sys.argv) < 2:
            raise SystemExit("usage: python3 tools/fronts/front.py <course-slug> [...] | --clocks")
        for slug in sys.argv[1:]:
            write(slug)
