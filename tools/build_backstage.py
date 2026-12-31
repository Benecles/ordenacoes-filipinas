#!/usr/bin/env python3
"""Unified, zero-dependency Backstage generator (30/12 overhaul).

Scans every live course and page under courses/, computes real metrics (words,
reading time, SVG figures, words/figure density, quotes, tables, semantic house
marks, chapter outlines), and emits the Prussian-blue blueprint Backstage under
backstage/. Preserves all historical blog posts and both tactile portals
(assets/backstage-egg.js and assets/turn.js).

Usage:
  python3 tools/build_backstage.py [--root /path/to/site]
"""
from __future__ import annotations

import argparse
import html as H
import json
import re
import statistics
import sys
from pathlib import Path

ROOT_DEFAULT = Path(__file__).resolve().parents[1]
COURSES_META = [
    ("teoria-geral-dos-contratos", "Teoria Geral dos Contratos", "DIR02023 · Profa. Giovana Benetti", "Full 23-lesson Gen 5 build with dedicated diagram pass & reading times", "gen5", "Gen 5 · Live"),
    ("direito-constitucional-i", "Direito Constitucional I", "UFRGS 2026/2", "Live Legacy guide · 1 Gen 5 prototype prepared (Canotilho/J.A./Gargarella/Loewenstein OCR'd)", "legacy", "Legacy · 1 proto"),
    ("metodologia-juridica", "Metodologia Jurídica", "UFRGS 2026/2", "Live Legacy benchmark (~8 figs/lesson) · 1 Gen 5 prototype prepared", "legacy", "Legacy · 1 proto"),
    ("processo-civil-i", "Processo Civil I", "DIR02002 · UFRGS 2026/2", "Full Gen 1–4 rebuild (24 lessons) · Carpes reading restored · awaiting Gen 5", "legacy", "Legacy · Gen 1–4"),
    ("controle-de-constitucionalidade", "Controle de Constitucionalidade", "DIR03027 · Prof. Marcelo Schenk Duque", "Slides + statutes + Virgílio/Barroso 7ª/Lenza ready · awaiting Gen 5", "legacy", "Legacy · Gen 1–4"),
    ("teoria-do-delito", "Teoria do Delito", "DIR01199 · UFRGS 2026/2", "15 units + supplements · Brandão/Prado/Zaffaroni/Welzel/CP ready · awaiting Gen 5", "legacy", "Legacy · Gen 1–4"),
    ("direito-latino-americano", "Direito Latino-americano", "DIR03057 · UFRGS 2026/2", "Bilingual sources + Gargarella + CADH (Dec. 678/92) ready · awaiting Gen 5", "legacy", "Legacy · Gen 1–4"),
]
META_MAP = {s: (n, c, note) for s, n, c, note, _, _ in COURSES_META}
FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
    'family=Archivo:wdth,wght@75..125,400..800&'
    'family=IBM+Plex+Mono:wght@400;500;600&'
    'family=Spectral:ital,wght@0,400;0,500;0,600;1,400&'
    'family=Caveat:wght@500;600&display=swap">'
)

E = lambda s: H.escape(str(s or ""), quote=True)


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def shell(title: str, body: str, depth: int, extra_script: str = "", front_href: str | None = None) -> str:
    up = "../" * depth
    bs = "../" * (depth - 1) if depth >= 1 else ""
    turn_tag = f'<script src="{up}assets/turn.js"></script>'
    return (
        "<!doctype html>\n"
        '<html lang="en">\n'
        "<head>\n"
        f"{turn_tag}\n"
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="robots" content="noindex">\n'
        f"<title>{E(title)}</title>\n"
        f"{FONTS}\n"
        f'<link rel="stylesheet" href="{bs}bp.css">\n'
        "</head>\n"
        "<body>\n"
        f'<main id="bp-main" class="bp-wrap">\n{body}\n</main>\n'
        f"{extra_script}\n"
        f'<script src="{up}assets/offline.js" defer></script>\n'
        f'<script src="{bs}bar.js"></script>\n'
        f'<script src="{up}assets/highlight.js" defer></script>\n'
        f'<script src="{up}assets/highlight-panel.js" defer></script>\n'
        "</body>\n</html>\n"
    )


def extract_svg_figures(html: str) -> list[dict]:
    figs = []
    # Prefer <figure>...</figure> containing an <svg>
    used_spans = []
    for fm in re.finditer(r"<figure\b([^>]*)>(.*?)</figure>", html, re.S | re.I):
        f_attrs, f_inner = fm.group(1), fm.group(2)
        sm = re.search(r"<svg\b[^>]*>.*?</svg>", f_inner, re.S | re.I)
        if not sm:
            continue
        svg_raw = sm.group(0)
        # Skip tiny icons (<= 32px)
        vb = re.search(r'viewBox="([^"]+)"', svg_raw)
        if vb:
            parts = [float(x) for x in re.split(r"[\s,]+", vb.group(1).strip()) if x]
            if len(parts) == 4 and max(parts[2], parts[3]) <= 48:
                continue
        used_spans.append((fm.start(), fm.end()))
        aria = re.search(r'aria-label="([^"]*)"', svg_raw)
        genre = re.search(r'data-genre="([^"]*)"', f_attrs)
        does = re.search(r'data-does="([^"]*)"', f_attrs)
        cap = re.search(r"<figcaption\b[^>]*>(.*?)</figcaption>", f_inner, re.S | re.I)
        texts = len(re.findall(r"<text\b", svg_raw, re.I))
        figs.append({
            "svg": svg_raw,
            "viewBox": vb.group(1) if vb else "auto",
            "aria": H.unescape(aria.group(1)) if aria else "",
            "genre": H.unescape(genre.group(1)) if genre else "",
            "does": H.unescape(does.group(1)) if does else "",
            "caption": strip_tags(cap.group(1)) if cap else "",
            "labels": texts,
        })
    return figs


def scan_page(root: Path, slug: str, path: Path, reading_minutes_fn) -> dict:
    raw = path.read_text(encoding="utf-8", errors="replace")
    is_redirect = bool(re.search(r'http-equiv=["\']refresh["\']', raw, re.I))
    rm = re.search(r'content=["\'][^"\']*url=([^"\'>]+)["\']', raw, re.I) if is_redirect else None
    redirect_to = rm.group(1).strip() if rm else ""

    tm = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
    title = strip_tags(tm.group(1)).split("·")[0].strip() if tm else path.stem
    h1m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S | re.I)
    if h1m:
        h1 = strip_tags(h1m.group(1))
        if h1:
            title = h1

    # Isolate main prose body
    mm = re.search(r"<main\b[^>]*>(.*?)</main>", raw, re.S | re.I)
    main_html = mm.group(1) if mm else raw
    no_noise = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", main_html, flags=re.S | re.I)
    words = len(re.findall(r"\b\w+\b", strip_tags(no_noise)))
    minutes = reading_minutes_fn(main_html)
    figs = extract_svg_figures(main_html)
    blockquotes = len(re.findall(r"<blockquote\b", main_html, re.I))
    tables = len(re.findall(r"<table\b", main_html, re.I))
    blue_marks = len(re.findall(r'class="[^"]*\b(?:held|dif|hl-blue|mark-dif|t-dif)\b[^"]*"', main_html))
    orange_marks = len(re.findall(r'class="[^"]*\b(?:limit|conc|hl-orange|mark-conc|t-conc)\b[^"]*"', main_html))

    # Outline h2 / h3 with anchors
    outline = []
    for hm in re.finditer(r"<(h[23])\b([^>]*)>(.*?)</\1>", main_html, re.S | re.I):
        tag, attrs, inner = hm.group(1).lower(), hm.group(2), hm.group(3)
        idm = re.search(r'\bid="([^"]+)"', attrs)
        txt = strip_tags(inner)
        if txt and len(txt) <= 140:
            outline.append({"level": int(tag[1]), "text": txt, "id": idm.group(1) if idm else ""})

    density = round(words / len(figs)) if figs else None
    kind = "redirect" if is_redirect else ("index" if path.name == "index.html" else ("lesson" if path.name.startswith(("aula-", "unidade-")) else "page"))
    return {
        "slug": slug,
        "file": path.name,
        "title": title,
        "kind": kind,
        "redirect_to": redirect_to,
        "words": words,
        "minutes": minutes,
        "figs": figs,
        "fig_count": len(figs),
        "density": density,
        "blockquotes": blockquotes,
        "tables": tables,
        "blue": blue_marks,
        "orange": orange_marks,
        "outline": outline[:40],
    }


def density_status(density: int | None, fig_count: int) -> tuple[str, str]:
    if fig_count == 0:
        return "alert", "no figures"
    if density is None:
        return "warn", "—"
    if density <= 600:
        return "ok", f"{density:,} w/fig"
    if density <= 850:
        return "warn", f"{density:,} w/fig"
    return "alert", f"{density:,} w/fig"


def svg_timeline_5gens() -> str:
    gens = [
        ("01", "Everglades", "30/09", "First static guides", "#3fd47e", "manual Markdown → HTML"),
        ("02", "Sequoia", "05/10", "Search & offline", "#9a86ff", "CI checks, packs, manifest"),
        ("03", "Yosemite", "09/10", "House craft", "#e8a03a", "paper grid, blue/orange"),
        ("04", "Grand Canyon", "14/10", "Factory & Backstage", "#25cbd0", "~65 calls · 9–14M tokens"),
        ("05", "The Builder", "30/12", "Single mind + Artist", "#5ce1e6", "6–8 calls · 3 desks · #565"),
    ]
    nodes = []
    xs = [110, 325, 540, 755, 970]
    for i, ((num, name, date, sub, col, meta), x) in enumerate(zip(gens, xs)):
        is_now = i == 4
        r = 16 if is_now else 12
        stroke = col if is_now else "#f3f6fb"
        sw = 3 if is_now else 2
        dash = "" if i < 4 else ' stroke-dasharray="4 3"'
        ring = f'<circle cx="{x}" cy="112" r="24" fill="none" stroke="{col}" stroke-width="1.2"{dash}/>' if is_now else ""
        nodes.append(
            f'<g>{ring}<circle cx="{x}" cy="112" r="{r}" fill="#0e284d" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<text x="{x}" y="116" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="{stroke}">{num}</text>'
            f'<text x="{x}" y="70" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#ffd84a">{date}</text>'
            f'<text x="{x}" y="52" text-anchor="middle" font-family="Archivo, sans-serif" font-size="17" font-weight="700" fill="#f3f6fb">{E(name)}</text>'
            f'<text x="{x}" y="156" text-anchor="middle" font-family="Spectral, serif" font-size="14" fill="#c9d6ea">{E(sub)}</text>'
            f'<text x="{x}" y="176" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#93add1">{E(meta)}</text></g>'
        )
    return (
        '<svg viewBox="0 0 1080 206" role="img" aria-label="Five generations of benecles.dev from Everglades (30/09) to The Builder (30/12)">'
        '<title>Five generations of benecles.dev</title>'
        '<line x1="70" y1="112" x2="1010" y2="112" stroke="rgba(243,246,251,0.35)" stroke-width="2"/>'
        '<line x1="755" y1="112" x2="970" y2="112" stroke="#5ce1e6" stroke-width="2.5"/>'
        + "".join(nodes)
        + "</svg>"
    )


def svg_pipeline() -> str:
    stages = [
        ("01", "Sources", "Course.md · Drive.md", 108, "stage-sources.html"),
        ("02", "Shelf & Plan", "shelf.py · plan.py", 324, "stage-shelf.html"),
        ("03", "Write & Quote", "writer.md · quote.py", 540, "stage-write.html"),
        ("04", "Draw", "artist.md · pen.py", 756, "stage-draw.html"),
        ("05", "Verify & Ship", "reader · shot · CI", 972, "stage-verify.html"),
    ]
    parts = [
        '<svg viewBox="0 0 1080 230" role="img" aria-label="Five-stage lesson builder pipeline: Sources, Shelf and Plan, Write and Quote, Draw, Verify and Ship. Click any stage to open its full blueprint.">',
        '<title>Five-stage lesson builder pipeline (clickable)</title>',
        '<defs><marker id="bp-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9 Z" fill="#ffd84a"/></marker></defs>',
        '<line x1="168" y1="108" x2="254" y2="108" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-arr)"/>',
        '<line x1="384" y1="108" x2="470" y2="108" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-arr)"/>',
        '<line x1="600" y1="108" x2="686" y2="108" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-arr)"/>',
        '<line x1="816" y1="108" x2="902" y2="108" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-arr)"/>',
        # Return feedback loop from Verify -> Write/Draw
        '<path d="M972 156 V196 H540 V162" fill="none" stroke="#ff6b5b" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#bp-arr)"/>',
        '<text x="756" y="216" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#ff6b5b">reader + geometry fixes loop back before ship</text>',
        # Segregated exam papers gate
        '<path d="M108 32 V58" fill="none" stroke="#ff6b5b" stroke-width="1.5" stroke-dasharray="3 3"/>',
        '<rect x="26" y="10" width="164" height="24" fill="#0e284d" stroke="#ff6b5b" stroke-width="1.2"/>',
        '<text x="108" y="26" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#ff6b5b">EXAMS EXCLUDED</text>',
    ]
    for num, label, sub, cx, href in stages:
        parts.append(
            f'<a class="bp-pipe-link" href="{E(href)}" aria-label="Open Stage {num}: {E(label)} blueprint">'
            f'<rect x="{cx-68}" y="62" width="136" height="92" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.8"/>'
            f'<rect x="{cx-68}" y="62" width="136" height="24" fill="#0e284d" stroke="#f3f6fb" stroke-width="1.2"/>'
            f'<text x="{cx-58}" y="78" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="#ffd84a">{num}</text>'
            f'<text x="{cx+58}" y="78" text-anchor="end" font-family="IBM Plex Mono, monospace" font-size="10" fill="#93add1">OPEN →</text>'
            f'<text x="{cx}" y="112" text-anchor="middle" font-family="Archivo, sans-serif" font-size="16" font-weight="700" fill="#f3f6fb">{E(label)}</text>'
            f'<text x="{cx}" y="136" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#c9d6ea">{E(sub)}</text></a>'
        )
    parts.append("</svg>")
    return "".join(parts)


def svg_gen4_vs_gen5() -> str:
    return (
        '<svg viewBox="0 0 1080 250" role="img" aria-label="Comparison between Generation 4 Factory and Generation 5 Builder on model calls and tokens per lesson">'
        '<title>Gen 4 Factory vs Gen 5 Builder</title>'
        # Left panel: Model calls
        '<text x="40" y="34" font-family="IBM Plex Mono, monospace" font-size="12" fill="#ffd84a">MODEL CALLS / LESSON</text>'
        '<text x="40" y="78" font-family="IBM Plex Mono, monospace" font-size="12" fill="#c9d6ea">Gen 4 · Factory</text>'
        '<rect x="190" y="58" width="290" height="26" fill="none" stroke="rgba(243,246,251,0.45)" stroke-width="1.5"/>'
        '<rect x="190" y="58" width="290" height="26" fill="rgba(243,246,251,0.12)"/>'
        '<text x="490" y="76" font-family="IBM Plex Mono, monospace" font-size="12" fill="#f3f6fb">~65</text>'
        '<text x="40" y="122" font-family="IBM Plex Mono, monospace" font-size="12" fill="#5ce1e6">Gen 5 · Builder</text>'
        '<rect x="190" y="102" width="36" height="26" fill="rgba(92,225,230,0.28)" stroke="#5ce1e6" stroke-width="1.8"/>'
        '<text x="236" y="120" font-family="IBM Plex Mono, monospace" font-size="12" fill="#5ce1e6">6–8 calls</text>'
        # Right panel: Tokens per lesson
        '<text x="580" y="34" font-family="IBM Plex Mono, monospace" font-size="12" fill="#ffd84a">TOKENS / LESSON (FIRST FINISHED BUILD)</text>'
        '<text x="580" y="78" font-family="IBM Plex Mono, monospace" font-size="12" fill="#c9d6ea">Gen 4 · Metodologia</text>'
        '<rect x="755" y="58" width="240" height="26" fill="rgba(243,246,251,0.12)" stroke="rgba(243,246,251,0.45)" stroke-width="1.5"/>'
        '<text x="1004" y="76" font-family="IBM Plex Mono, monospace" font-size="12" fill="#f3f6fb">9–14M</text>'
        '<text x="580" y="122" font-family="IBM Plex Mono, monospace" font-size="12" fill="#c9d6ea">Gen 5 · Sonnet (01–03)</text>'
        '<rect x="755" y="102" width="60" height="26" fill="rgba(255,216,74,0.22)" stroke="#ffd84a" stroke-width="1.5"/>'
        '<text x="824" y="120" font-family="IBM Plex Mono, monospace" font-size="12" fill="#ffd84a">2.7–3.3M</text>'
        '<text x="580" y="166" font-family="IBM Plex Mono, monospace" font-size="12" fill="#5ce1e6">Gen 5 · Sol (04)</text>'
        '<rect x="755" y="146" width="28" height="26" fill="rgba(92,225,230,0.28)" stroke="#5ce1e6" stroke-width="1.8"/>'
        '<text x="792" y="164" font-family="IBM Plex Mono, monospace" font-size="12" fill="#5ce1e6">1.38M*</text>'
        # Bottom note
        '<line x1="40" y1="202" x2="1040" y2="202" stroke="rgba(243,246,251,0.2)"/>'
        '<text x="40" y="228" font-family="IBM Plex Mono, monospace" font-size="11" fill="#93add1">*Sol 04 verified against session totals (writer 1.20M + reader 0.18M; ~73% cached input). Live Metodologia median: 55 min · 9,650 w · 8 figs.</text>'
        "</svg>"
    )


def svg_three_desks() -> str:
    return (
        '<svg viewBox="0 0 1080 220" role="img" aria-label="Three-harness chair protocol: Claude Code, Codex Sol, and Antigravity coordinated via chair.py and LANES.md">'
        '<title>Three-harness chair protocol</title>'
        '<rect x="30" y="28" width="290" height="110" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.6"/>'
        '<text x="48" y="54" font-family="IBM Plex Mono, monospace" font-size="11" fill="#ffd84a">HARNESS 1 · MAIN HOLDER</text>'
        '<text x="48" y="82" font-family="Archivo, sans-serif" font-size="20" font-weight="700" fill="#f3f6fb">Claude Code</text>'
        '<text x="48" y="106" font-family="IBM Plex Mono, monospace" font-size="11" fill="#c9d6ea">ENGINE=claude · Sonnet/Haiku</text>'
        '<text x="48" y="124" font-family="IBM Plex Mono, monospace" font-size="11" fill="#93add1">Contratos · Processo front</text>'

        '<rect x="395" y="28" width="290" height="110" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.6"/>'
        '<text x="413" y="54" font-family="IBM Plex Mono, monospace" font-size="11" fill="#5ce1e6">HARNESS 2 · OWN MODEL</text>'
        '<text x="413" y="82" font-family="Archivo, sans-serif" font-size="20" font-weight="700" fill="#f3f6fb">Codex (Sol)</text>'
        '<text x="413" y="106" font-family="IBM Plex Mono, monospace" font-size="11" fill="#c9d6ea">ENGINE=codex · gpt-6.2-sol</text>'
        '<text x="413" y="124" font-family="IBM Plex Mono, monospace" font-size="11" fill="#93add1">Port 8942 · wt-machine-site-codex</text>'

        '<rect x="760" y="28" width="290" height="110" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.6"/>'
        '<text x="778" y="54" font-family="IBM Plex Mono, monospace" font-size="11" fill="#3fd47e">HARNESS 3 · OWN MODEL</text>'
        '<text x="778" y="82" font-family="Archivo, sans-serif" font-size="20" font-weight="700" fill="#f3f6fb">Antigravity (agy)</text>'
        '<text x="778" y="106" font-family="IBM Plex Mono, monospace" font-size="11" fill="#c9d6ea">ENGINE=agy · native Gemini</text>'
        '<text x="778" y="124" font-family="IBM Plex Mono, monospace" font-size="11" fill="#93add1">Controle audit · Backstage 8945</text>'

        '<line x1="175" y1="138" x2="175" y2="162" stroke="rgba(243,246,251,0.5)" stroke-width="1.5"/>'
        '<line x1="540" y1="138" x2="540" y2="162" stroke="rgba(243,246,251,0.5)" stroke-width="1.5"/>'
        '<line x1="905" y1="138" x2="905" y2="162" stroke="rgba(243,246,251,0.5)" stroke-width="1.5"/>'
        '<rect x="30" y="162" width="1020" height="40" fill="#0e284d" stroke="#ffd84a" stroke-width="1.5"/>'
        '<text x="540" y="187" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" fill="#ffd84a">chair.py + LANES.md  ·  mind.py parent-process own-harness lock (no bypass)  ·  isolated git worktrees  ·  no live push without approval</text>'
        "</svg>"
    )


def svg_course_anatomy(lessons: list[dict]) -> str:
    items = [x for x in lessons if x["kind"] not in ("index", "redirect")]
    if not items:
        return ""
    n = len(items)
    pad_l, pad_r, pad_t, pad_b = 54, 24, 34, 86
    w = max(780, min(1160, pad_l + pad_r + n * 30))
    h = 276
    plot_w = w - pad_l - pad_r
    plot_h = h - pad_t - pad_b
    max_w = max((x["words"] for x in items), default=1)
    step = plot_w / n
    bw = max(8, min(22, step * 0.68))

    bars = [
        f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Bar chart of lesson word counts colored by figure density">',
        '<title>Course anatomy: word count and figure density</title>',
        f'<line x1="{pad_l}" y1="{pad_t + plot_h}" x2="{w - pad_r}" y2="{pad_t + plot_h}" stroke="rgba(243,246,251,0.4)" stroke-width="1.2"/>',
        f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{pad_t + plot_h}" stroke="rgba(243,246,251,0.25)" stroke-width="1"/>',
        f'<text x="{pad_l - 8}" y="{pad_t + 6}" text-anchor="end" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#93add1">{max_w//1000}k</text>',
        f'<text x="{pad_l - 8}" y="{pad_t + plot_h}" text-anchor="end" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#93add1">0</text>',
    ]
    for i, x in enumerate(items):
        bh = max(4, round((x["words"] / max_w) * plot_h))
        bx = pad_l + i * step + (step - bw) / 2
        by = pad_t + plot_h - bh
        st, _ = density_status(x["density"], x["fig_count"])
        fill = {"ok": "rgba(92,225,230,0.42)", "warn": "rgba(255,216,74,0.40)", "alert": "rgba(255,107,91,0.45)"}[st]
        stroke = {"ok": "#5ce1e6", "warn": "#ffd84a", "alert": "#ff6b5b"}[st]
        short = re.sub(r"^(?:aula|unidade)-", "", x["file"].replace(".html", ""))
        if len(short) > 8:
            short = short[:7] + "…"
        lx = bx + bw / 2
        ly_lbl = pad_t + plot_h + 10
        tip = f"{x['title']} · {x['words']:,} w · {x['fig_count']} figs"
        bars.append(
            f'<a href="{E(x["file"])}"><title>{E(tip)}</title>'
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
            f'<text x="{lx:.1f}" y="{ly_lbl:.1f}" transform="rotate(-40 {lx:.1f} {ly_lbl:.1f})" text-anchor="end" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#c9d6ea">{E(short)}</text></a>'
        )
    # Legend
    ly = h - 14
    bars.append(
        f'<rect x="{pad_l}" y="{ly-8}" width="10" height="10" fill="rgba(92,225,230,0.42)" stroke="#5ce1e6"/>'
        f'<text x="{pad_l+15}" y="{ly}" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#c9d6ea">≤600 w/fig</text>'
        f'<rect x="{pad_l+110}" y="{ly-8}" width="10" height="10" fill="rgba(255,216,74,0.4)" stroke="#ffd84a"/>'
        f'<text x="{pad_l+125}" y="{ly}" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#c9d6ea">601–850 w/fig</text>'
        f'<rect x="{pad_l+240}" y="{ly-8}" width="10" height="10" fill="rgba(255,107,91,0.45)" stroke="#ff6b5b"/>'
        f'<text x="{pad_l+255}" y="{ly}" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#c9d6ea">&gt;850 w/fig or 0 figs</text>'
        "</svg>"
    )
    return "".join(bars)


def write_redirect(path: Path, target_rel: str, label: str, depth: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    body = (
        '<div class="bp-redirect">'
        '<p class="eyebrow">Backstage · consolidated 30/12</p>'
        f'<h1 style="margin:8px 0 12px;font-family:var(--display);font-size:28px;">Moved to {E(label)}</h1>'
        f'<p style="color:var(--ink-2);margin:0 0 18px;">This blueprint sheet was folded into the unified Backstage. Follow the link below if your browser does not redirect automatically.</p>'
        f'<a class="bp-btn primary" href="{E(target_rel)}">Open {E(label)} →</a>'
        "</div>"
        f'<meta http-equiv="refresh" content="0;url={E(target_rel)}">'
    )
    path.write_text(shell(f"Moved · {label} · Backstage", body, depth), encoding="utf-8")


def build_index(courses: list[dict], all_pages: list[dict]) -> str:
    total_lessons = sum(c["lesson_count"] for c in courses)
    total_words = sum(c["words"] for c in courses)
    total_mins = sum(c["minutes"] for c in courses)
    total_figs = sum(c["figs"] for c in courses)
    densities = [p["density"] for p in all_pages if p["kind"] == "lesson" and p["density"] is not None]
    med_density = int(statistics.median(densities)) if densities else 0

    gen5_count = sum(1 for c in courses if c.get("gen") == "gen5")
    legacy_count = len(courses) - gen5_count
    gen5_pct = round(100 * gen5_count / max(1, len(courses)))
    cards = []
    for c in courses:
        is_g5 = c.get("gen") == "gen5"
        pill_cls = "gen5" if is_g5 else "legacy"
        pill_lbl = c.get("gen_label") or ("Gen 5 · Live" if is_g5 else "Legacy · Gen 1–4")
        st, st_lbl = density_status(c["median_density"], c["figs"])
        pct = min(100, max(6, round(100 * 600 / max(c["median_density"] or 1200, 300))))
        cards.append(
            f'<article class="bp-card{" bp-card-gen5" if is_g5 else ""}" data-course-card data-hay="{E((c["name"] + " " + c["slug"] + " " + c["sub"] + " " + c["note"] + " " + pill_lbl).lower())}">'
            '<div class="bp-card-head">'
            f'<div><h3><a href="courses/{E(c["slug"])}/">{E(c["name"])}</a></h3>'
            f'<p style="font-family:var(--mono);font-size:11.5px;color:var(--muted);margin-top:4px;">{E(c["sub"])}</p></div>'
            f'<span class="bp-pill {pill_cls}">{E(pill_lbl)}</span></div>'
            f'<p>{E(c["note"])}</p>'
            '<div class="bp-card-metrics">'
            f'<div><span>Pages</span><b>{c["page_count"]}</b></div>'
            f'<div><span>Reading</span><b>{c["minutes"]/60:.1f} h</b></div>'
            f'<div><span>SVG Figs</span><b>{c["figs"]}</b></div>'
            '</div>'
            '<div class="bp-meter-wrap">'
            f'<div class="bp-meter-label"><span>Density</span><span>{E(st_lbl)} · ≤600</span></div>'
            f'<div class="bp-meter {st}"><i style="inline-size:{pct}%"></i></div>'
            '</div>'
            '<div class="bp-card-foot">'
            f'<a href="courses/{E(c["slug"])}/">Blueprint →</a>'
            f'<a href="archive.html?c={E(c["slug"])}">Figures</a>'
            f'<a href="../courses/{E(c["slug"])}/index.html">Front of house ↗</a>'
            '</div></article>'
        )

    body = f'''
<section class="bp-hero">
  <div class="bp-kicker"><span>Ordenações Filipinas · Blueprint Sheet</span><strong>Gen 5 · The Builder (30/12)</strong></div>
  <h1>The back of the sheet.</h1>
  <p class="bp-dek">A live architectural X-ray of every course, figure, token, and rule powering <code>benecles.dev</code>. Flip any reader page with the bottom-right corner or <kbd>⌘⇧K</kbd>, unlock this side from the home grid, or jump anywhere with <kbd>⌘K</kbd>.</p>
  <div class="bp-actions">
    <a class="bp-btn primary" href="system.html">Explore the 30/12 system →</a>
    <a class="bp-btn" href="dictionary.html">Design dictionary</a>
    <a class="bp-btn" href="archive.html">Figure X-Ray ({total_figs})</a>
    <a class="bp-btn" href="../index.html" data-turn>↺ Flip to front of house</a>
  </div>
</section>

<section class="bp-stats" aria-label="Live site metrics">
  <div class="bp-stat"><div class="k">Live courses</div><div class="v">{len(courses)}</div><div class="s">UFRGS law study guides</div></div>
  <div class="bp-stat"><div class="k">Lesson pages</div><div class="v">{total_lessons}</div><div class="s">{len(all_pages)} total HTML pages</div></div>
  <div class="bp-stat"><div class="k">Total reading</div><div class="v">{total_mins/60:.0f} h</div><div class="s">{total_words:,} visible words</div></div>
  <div class="bp-stat"><div class="k">SVG figures</div><div class="v">{total_figs}</div><div class="s">median {med_density:,} w/fig</div></div>
  <div class="bp-stat"><div class="k">Active generation</div><div class="v">5.0</div><div class="s">The Builder · 30/12</div></div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head">
    <h2><span class="sn">01</span>Five generations</h2>
    <span class="meta"><a href="generations.html">full history →</a> · <a href="blog/2026-12-30-the-builder-and-three-desks.html">30/12 chronicle →</a></span>
  </div>
  <figure class="bp-plate">
    {svg_timeline_5gens()}
    <figcaption>From hand-built static guides (30/09) to the single-mind Builder with a dedicated Artist pass, verified quote insertion, and three coordinated harnesses (30/12).</figcaption>
  </figure>
</section>

<section class="bp-sec">
  <div class="bp-sec-head">
    <h2><span class="sn">02</span>Live course blueprints · Gen 5 vs. Legacy</h2>
    <span class="meta">scanned directly from courses/</span>
  </div>
  <div class="bp-callout bp-gen5-strip">
    <div class="bp-gen5-strip-top">
      <strong>Gen 5 migration: {gen5_count} / {len(courses)} courses live on Gen 5</strong>
      <span class="meta">{legacy_count} Legacy (Gen 1–4) awaiting rebuild</span>
    </div>
    <div class="bp-meter ok" style="margin-top:10px;height:8px;"><i style="inline-size:{gen5_pct}%"></i></div>
  </div>
  <div class="bp-toolbar">
    <label class="visually-hidden" for="bp-course-filter">Filter courses</label>
    <input class="bp-input" id="bp-course-filter" type="search" placeholder="Filter courses by name, code, or note…">
  </div>
  <div class="bp-grid" id="bp-course-grid">
    {"".join(cards)}
  </div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head">
    <h2><span class="sn">03</span>Three desks, one chair</h2>
    <span class="meta">own harness only · enforced by mind.py</span>
  </div>
  <figure class="bp-plate">
    {svg_three_desks()}
    <figcaption>Live coordination architecture: each AI runs strictly on its own harness and isolated worktree, claiming courses in LANES.md before writing.</figcaption>
  </figure>
</section>
'''
    script = '''<script>
(() => {
  const inp = document.getElementById('bp-course-filter');
  const cards = [...document.querySelectorAll('[data-course-card]')];
  if (!inp) return;
  inp.addEventListener('input', () => {
    const q = inp.value.toLowerCase().trim();
    cards.forEach(c => { c.hidden = q && !c.getAttribute('data-hay').includes(q); });
  });
})();
</script>'''
    return shell("Backstage · Blueprint Board · Ordenações Filipinas", body, 1, script)


STAGE_PAGES = [
    ("01", "stage-sources.html", "Sources", "Sources & Syllabus", "Syllabus, local disks, Drive, statutes, and exam quarantine."),
    ("02", "stage-shelf.html", "Shelf & Plan", "Shelf & Plan", "How books become clean indexed text, printed pages, and ordered lessons (0 tokens)."),
    ("03", "stage-write.html", "Write & Quote", "Write & Quote", "One continuous writer session, exact quote splicing, and cache-safe retries."),
    ("04", "stage-draw.html", "Draw", "Draw", "Dedicated Artist pass with connected heroes, alternating glosses, and house colors."),
    ("05", "stage-verify.html", "Verify & Ship", "Verify & Ship", "Blind reader screenshots, WebKit geometry checks, CI, and human sign-off."),
]


def stage_nav(active_file: str) -> str:
    links = [f'<a class="bp-stage-back" href="system.html">← System overview</a>']
    for num, href, short, _full, _desc in STAGE_PAGES:
        cur = ' aria-current="page"' if href == active_file else ""
        links.append(f'<a href="{E(href)}"{cur}>{num} · {E(short)}</a>')
    return f'<nav class="bp-stage-nav" aria-label="Pipeline stages">{"".join(links)}</nav>'


def stage_endnav(active_file: str) -> str:
    idx = next(i for i, row in enumerate(STAGE_PAGES) if row[1] == active_file)
    prev_row = STAGE_PAGES[idx - 1] if idx > 0 else None
    next_row = STAGE_PAGES[idx + 1] if idx + 1 < len(STAGE_PAGES) else None
    prev_html = (
        f'<a href="{E(prev_row[1])}"><span>← Stage {prev_row[0]}</span>{E(prev_row[3])}</a>'
        if prev_row else '<a href="system.html"><span>Overview</span>← System blueprint</a>'
    )
    mid_html = '<a href="system.html"><span>All 5 stages</span>System blueprint</a>'
    next_html = (
        f'<a href="{E(next_row[1])}"><span>Stage {next_row[0]} →</span>{E(next_row[3])}</a>'
        if next_row else '<a href="dictionary.html"><span>Next reference →</span>Design dictionary</a>'
    )
    return f'<nav class="bp-endnav" aria-label="Adjacent pipeline stages">{prev_html}{mid_html}{next_html}</nav>'


def svg_stage_sources() -> str:
    return (
        '<svg viewBox="0 0 1080 264" role="img" aria-label="Source intake funnel from syllabus, disk, Drive, and statutes through the audit table into reading pool vs quarantined exam vault">'
        '<title>Stage 01 — Sources &amp; Syllabus intake funnel</title>'
        '<defs><marker id="bp-s1-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9 Z" fill="#ffd84a"/></marker></defs>'
        # Left inputs
        '<rect x="20" y="24" width="268" height="44" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.5"/>'
        '<text x="154" y="44" text-anchor="middle" font-family="Archivo, sans-serif" font-size="13.5" font-weight="700" fill="#f3f6fb">UFRGS Plano de Ensino</text>'
        '<text x="154" y="60" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="#c9d6ea">topics, order, required editions</text>'
        '<rect x="20" y="84" width="268" height="44" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.5"/>'
        '<text x="154" y="104" text-anchor="middle" font-family="Archivo, sans-serif" font-size="13.5" font-weight="700" fill="#f3f6fb">Local Disk First</text>'
        '<text x="154" y="120" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#c9d6ea">corpus/ · materials/ · 130 Skydive books</text>'
        '<rect x="20" y="144" width="268" height="44" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.5"/>'
        '<text x="154" y="164" text-anchor="middle" font-family="Archivo, sans-serif" font-size="13.5" font-weight="700" fill="#f3f6fb">Google Drive (drive.py)</text>'
        '<text x="154" y="180" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="#c9d6ea">felipe.chaves · refresh when missing</text>'
        '<rect x="20" y="204" width="268" height="44" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.5"/>'
        '<text x="154" y="224" text-anchor="middle" font-family="Archivo, sans-serif" font-size="13.5" font-weight="700" fill="#f3f6fb">Compiled Planalto Laws</text>'
        '<text x="154" y="240" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="#c9d6ea">CF/88 · CC/2002 · CDC · CPC/2015</text>'
        # Arrows to audit table
        '<line x1="288" y1="46" x2="352" y2="118" stroke="#ffd84a" stroke-width="1.6" marker-end="url(#bp-s1-arr)"/>'
        '<line x1="288" y1="106" x2="352" y2="128" stroke="#ffd84a" stroke-width="1.6" marker-end="url(#bp-s1-arr)"/>'
        '<line x1="288" y1="166" x2="352" y2="140" stroke="#ffd84a" stroke-width="1.6" marker-end="url(#bp-s1-arr)"/>'
        '<line x1="288" y1="226" x2="352" y2="152" stroke="#ffd84a" stroke-width="1.6" marker-end="url(#bp-s1-arr)"/>'
        # Middle Audit Gate
        '<rect x="360" y="72" width="286" height="124" fill="#0e284d" stroke="#ffd84a" stroke-width="2"/>'
        '<text x="503" y="98" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="#ffd84a">4-COLUMN SOURCE AUDIT</text>'
        '<line x1="378" y1="110" x2="628" y2="110" stroke="rgba(243,246,251,0.28)"/>'
        '<text x="503" y="132" text-anchor="middle" font-family="Spectral, serif" font-size="14" fill="#f3f6fb">listed  |  on disk  |  missing  |  unreadable</text>'
        '<text x="503" y="156" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#c9d6ea">edition mismatches logged honestly</text>'
        '<text x="503" y="176" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#93add1">no writing while main reading is missing</text>'
        # Fork arrows to outputs
        '<line x1="646" y1="112" x2="748" y2="82" stroke="#5ce1e6" stroke-width="2" marker-end="url(#bp-s1-arr)"/>'
        '<line x1="646" y1="158" x2="748" y2="192" stroke="#ff6b5b" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#bp-s1-arr)"/>'
        # Right outputs
        '<rect x="756" y="42" width="296" height="78" fill="#1a4177" stroke="#5ce1e6" stroke-width="2"/>'
        '<text x="904" y="68" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="#5ce1e6">ROLE: READING</text>'
        '<text x="904" y="90" text-anchor="middle" font-family="Archivo, sans-serif" font-size="15" font-weight="700" fill="#f3f6fb">Clean Reading Pool → Stage 02</text>'
        '<text x="904" y="108" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="#c9d6ea">books · slides · articles · statutes · cases</text>'
        '<rect x="756" y="152" width="296" height="78" fill="#0e284d" stroke="#ff6b5b" stroke-width="2" stroke-dasharray="5 3"/>'
        '<text x="904" y="178" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="#ff6b5b">ROLE: EXAM (QUARANTINED)</text>'
        '<text x="904" y="200" text-anchor="middle" font-family="Archivo, sans-serif" font-size="15" font-weight="700" fill="#f3f6fb">Past Exams &amp; Answer Keys</text>'
        '<text x="904" y="218" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="#c9d6ea">hidden from Writer &amp; contents.txt forever</text>'
        '</svg>'
    )


def svg_shelf_assembly() -> str:
    steps = [
        ("STEP 1", "Fingerprint & Dedup", "CRC32 (PDF text) · SHA1", "drops renamed copies", "#f3f6fb", 136),
        ("STEP 2", "Exam Quarantine", "path & name filter", "tags role='exam'", "#ff6b5b", 398),
        ("STEP 3", "Page Offset Vote", "header/footer numbers", "pdf_page - shift", "#ffd84a", 660),
        ("STEP 4", "Split & Health Gate", "chapters · slides · arts", "<20 w/pg → blocked", "#5ce1e6", 922),
    ]
    out = [
        '<svg viewBox="0 0 1080 232" role="img" aria-label="Four-step shelf.py assembly line: Fingerprint and deduplicate, Exam quarantine, Printed-page offset voting, and Section splitting with health gate">',
        '<title>How shelf.py processes raw files (0 AI tokens)</title>',
        '<defs><marker id="bp-sh-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9 Z" fill="#ffd84a"/></marker></defs>',
        '<line x1="252" y1="104" x2="274" y2="104" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-sh-arr)"/>',
        '<line x1="514" y1="104" x2="536" y2="104" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-sh-arr)"/>',
        '<line x1="776" y1="104" x2="798" y2="104" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-sh-arr)"/>',
    ]
    for kicker, title, line1, line2, col, cx in steps:
        out.append(
            f'<rect x="{cx-116}" y="42" width="232" height="124" fill="#1a4177" stroke="{col}" stroke-width="1.8"/>'
            f'<rect x="{cx-116}" y="42" width="232" height="28" fill="#0e284d" stroke="{col}" stroke-width="1.2"/>'
            f'<text x="{cx}" y="60" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="{col}">{kicker}</text>'
            f'<text x="{cx}" y="98" text-anchor="middle" font-family="Archivo, sans-serif" font-size="15.5" font-weight="700" fill="#f3f6fb">{E(title)}</text>'
            f'<text x="{cx}" y="124" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#c9d6ea">{E(line1)}</text>'
            f'<text x="{cx}" y="144" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#93add1">{E(line2)}</text>'
        )
    out.append(
        '<rect x="20" y="186" width="1040" height="32" fill="#0e284d" stroke="rgba(243,246,251,0.3)"/>'
        '<text x="540" y="206" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11.5" fill="#5ce1e6">100% deterministic Python (shelf.py) · 0 AI tokens spent · runs in seconds per course · reproducible from disk</text>'
        '</svg>'
    )
    return "".join(out)


def svg_shelf_files_to_plan() -> str:
    return (
        '<svg viewBox="0 0 1080 264" role="img" aria-label="Shelf files on disk (sources.json, sections.json, contents.txt, blocked.json) feeding one-call plan.py into plan/lessons.json and verified library orders">'
        '<title>From shelf files on disk to lesson plan and verified orders</title>'
        '<defs><marker id="bp-sf-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9 Z" fill="#ffd84a"/></marker></defs>'
        # Left column: 4 shelf files
        '<rect x="26" y="20" width="290" height="46" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.5"/>'
        '<text x="42" y="40" font-family="IBM Plex Mono, monospace" font-size="12" font-weight="600" fill="#ffd84a">sources.json</text>'
        '<text x="42" y="56" font-family="Spectral, serif" font-size="13" fill="#c9d6ea">registry · role · fingerprint · page_shift · health</text>'
        '<rect x="26" y="78" width="290" height="46" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.5"/>'
        '<text x="42" y="98" font-family="IBM Plex Mono, monospace" font-size="12" font-weight="600" fill="#ffd84a">sections.json</text>'
        '<text x="42" y="114" font-family="Spectral, serif" font-size="13" fill="#c9d6ea">IDs S001..Snnn · titles · printed page ranges</text>'
        '<rect x="26" y="136" width="290" height="46" fill="#1a4177" stroke="#5ce1e6" stroke-width="1.8"/>'
        '<text x="42" y="156" font-family="IBM Plex Mono, monospace" font-size="12" font-weight="600" fill="#5ce1e6">contents.txt</text>'
        '<text x="42" y="172" font-family="Spectral, serif" font-size="13" fill="#c9d6ea">compact Table of Contents (fits one prompt)</text>'
        '<rect x="26" y="194" width="290" height="46" fill="#0e284d" stroke="#ff6b5b" stroke-width="1.5" stroke-dasharray="4 3"/>'
        '<text x="42" y="214" font-family="IBM Plex Mono, monospace" font-size="12" font-weight="600" fill="#ff6b5b">blocked.json</text>'
        '<text x="42" y="230" font-family="Spectral, serif" font-size="13" fill="#c9d6ea">image-only scans / garbled OCR awaiting fix</text>'
        # Arrows into plan.py
        '<line x1="316" y1="159" x2="412" y2="124" stroke="#5ce1e6" stroke-width="2" marker-end="url(#bp-sf-arr)"/>'
        '<line x1="316" y1="43" x2="412" y2="96" stroke="#ffd84a" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#bp-sf-arr)"/>'
        # Middle: plan.py
        '<rect x="420" y="64" width="236" height="106" fill="#0e284d" stroke="#ffd84a" stroke-width="2"/>'
        '<text x="538" y="90" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="#ffd84a">1 AI CALL / COURSE</text>'
        '<text x="538" y="116" text-anchor="middle" font-family="Archivo, sans-serif" font-size="18" font-weight="700" fill="#f3f6fb">plan.py</text>'
        '<text x="538" y="138" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#c9d6ea">reads contents.txt + syllabus</text>'
        '<text x="538" y="156" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#93add1">resumes cleanly from disk</text>'
        # Arrow into plan/lessons.json
        '<line x1="656" y1="117" x2="736" y2="90" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-sf-arr)"/>'
        '<path d="M316 101 H356 V206 H736" fill="none" stroke="#5ce1e6" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#bp-sf-arr)"/>'
        # Right top: plan/lessons.json
        '<rect x="744" y="34" width="310" height="96" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.8"/>'
        '<text x="762" y="58" font-family="IBM Plex Mono, monospace" font-size="12" font-weight="600" fill="#ffd84a">plan/lessons.json</text>'
        '<text x="762" y="80" font-family="Spectral, serif" font-size="13.5" fill="#f3f6fb">• ordered lessons &amp; main questions</text>'
        '<text x="762" y="99" font-family="Spectral, serif" font-size="13.5" fill="#f3f6fb">• explicit promises per lesson</text>'
        '<text x="762" y="118" font-family="Spectral, serif" font-size="13.5" fill="#f3f6fb">• reading_map (primary + support IDs)</text>'
        # Right bottom: verified library order
        '<rect x="744" y="150" width="310" height="86" fill="#0e284d" stroke="#5ce1e6" stroke-width="1.8"/>'
        '<text x="762" y="174" font-family="IBM Plex Mono, monospace" font-size="11.5" font-weight="600" fill="#5ce1e6">VERIFIED LIBRARY ORDER (STAGE 03)</text>'
        '<text x="762" y="196" font-family="Spectral, serif" font-size="13.5" fill="#f3f6fb">Writer requests (ID + exact title).</text>'
        '<text x="762" y="216" font-family="Spectral, serif" font-size="13.5" fill="#c9d6ea">Mismatch is rejected — no wrong pages!</text>'
        '</svg>'
    )


def svg_stage_write() -> str:
    return (
        '<svg viewBox="0 0 1080 232" role="img" aria-label="Continuous Writer session loop: read pinned prefix, order sections by ID and title, write prose with quote pointers, splice exact quotes with quote.py, and apply smart diff fixes">'
        '<title>Stage 03 — Single-mind Writer &amp; Quote loop</title>'
        '<defs><marker id="bp-w-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9 Z" fill="#ffd84a"/></marker></defs>'
        '<rect x="28" y="42" width="184" height="106" fill="#1a4177" stroke="#5ce1e6" stroke-width="1.8"/>'
        '<text x="120" y="68" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#5ce1e6">1 · READ (CACHED)</text>'
        '<text x="120" y="96" text-anchor="middle" font-family="Archivo, sans-serif" font-size="15" font-weight="700" fill="#f3f6fb">Static prefix first</text>'
        '<text x="120" y="118" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#c9d6ea">&lt;example&gt; + contents.txt</text>'
        '<text x="120" y="134" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#93add1">before {core}</text>'

        '<rect x="242" y="42" width="176" height="106" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.6"/>'
        '<text x="330" y="68" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#ffd84a">2 · ORDER</text>'
        '<text x="330" y="96" text-anchor="middle" font-family="Archivo, sans-serif" font-size="15" font-weight="700" fill="#f3f6fb">Extra sections</text>'
        '<text x="330" y="118" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#c9d6ea">matched by ID + title</text>'
        '<text x="330" y="134" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#93add1">printed pages kept</text>'

        '<rect x="448" y="42" width="184" height="106" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.6"/>'
        '<text x="540" y="68" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#ffd84a">3 · WRITE</text>'
        '<text x="540" y="96" text-anchor="middle" font-family="Archivo, sans-serif" font-size="15" font-weight="700" fill="#f3f6fb">One full lesson</text>'
        '<text x="540" y="118" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#c9d6ea">rule first · PT-BR</text>'
        '<text x="540" y="134" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#93add1">quote pointers only</text>'

        '<rect x="662" y="42" width="184" height="106" fill="#0e284d" stroke="#5ce1e6" stroke-width="1.8"/>'
        '<text x="754" y="68" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#5ce1e6">4 · QUOTE.PY</text>'
        '<text x="754" y="96" text-anchor="middle" font-family="Archivo, sans-serif" font-size="15" font-weight="700" fill="#f3f6fb">Exact splice</text>'
        '<text x="754" y="118" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#c9d6ea">0 typed quotes</text>'
        '<text x="754" y="134" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#93add1">garbled OCR rejected</text>'

        '<rect x="876" y="42" width="176" height="106" fill="#1a4177" stroke="#ffd84a" stroke-width="1.6"/>'
        '<text x="964" y="68" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#ffd84a">5 · FIX (&lt;diff&gt;)</text>'
        '<text x="964" y="96" text-anchor="middle" font-family="Archivo, sans-serif" font-size="15" font-weight="700" fill="#f3f6fb">Surgical edits</text>'
        '<text x="964" y="118" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#c9d6ea">tools="" · text only</text>'
        '<text x="964" y="134" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="#93add1">voice cap ≤ 7%</text>'

        '<line x1="212" y1="95" x2="236" y2="95" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-w-arr)"/>'
        '<line x1="418" y1="95" x2="442" y2="95" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-w-arr)"/>'
        '<line x1="632" y1="95" x2="656" y2="95" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-w-arr)"/>'
        '<line x1="846" y1="95" x2="870" y2="95" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-w-arr)"/>'

        '<rect x="28" y="176" width="1024" height="36" fill="#0e284d" stroke="rgba(243,246,251,0.3)"/>'
        '<text x="540" y="198" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#ffd84a">JSONL rollback guard in mind.py: failed API / rate-limit retries never stack duplicate prompts into the session transcript</text>'
        '</svg>'
    )


def svg_stage_draw() -> str:
    return (
        '<svg viewBox="0 0 1080 264" role="img" aria-label="Lesson drawing rhythm: full-width connected hero diagram at top, alternating 372px side glosses alongside prose, and 1084px wide diagrams breaking long sections">'
        '<title>Stage 04 — Visual rhythm &amp; three figure formats</title>'
        # Hero plate
        '<rect x="36" y="20" width="1008" height="66" fill="#1a4177" stroke="#5ce1e6" stroke-width="2"/>'
        '<text x="540" y="48" text-anchor="middle" font-family="Archivo, sans-serif" font-size="15.5" font-weight="700" fill="#f3f6fb">CONNECTED HERO · 1084 × 400–460</text>'
        '<text x="540" y="68" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#5ce1e6">one connected system with stage brackets + ruled strip — never disconnected clip-art boxes</text>'
        # Mid prose + side glosses
        '<rect x="36" y="106" width="320" height="62" fill="#0e284d" stroke="#ffd84a" stroke-width="1.6"/>'
        '<text x="196" y="132" text-anchor="middle" font-family="Archivo, sans-serif" font-size="13.5" font-weight="700" fill="#ffd84a">Side Gloss · 372w (left)</text>'
        '<text x="196" y="150" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="#c9d6ea">sits beside 2–4 paragraphs</text>'
        '<rect x="376" y="106" width="328" height="62" fill="rgba(243,246,251,0.06)" stroke="rgba(243,246,251,0.35)" stroke-dasharray="4 3"/>'
        '<text x="540" y="134" text-anchor="middle" font-family="Spectral, serif" font-size="14" fill="#c9d6ea">Prose column (20px Spectral)</text>'
        '<text x="540" y="152" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="#93add1">blue = rule · terracotta = stop/limit</text>'
        '<rect x="724" y="106" width="320" height="62" fill="#0e284d" stroke="#ff6b5b" stroke-width="1.6"/>'
        '<text x="884" y="132" text-anchor="middle" font-family="Archivo, sans-serif" font-size="13.5" font-weight="700" fill="#ff6b5b">Side Gloss · 372w (right)</text>'
        '<text x="884" y="150" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10" fill="#c9d6ea">alternates sides · ≥3 shapes/label</text>'
        # Wide figure
        '<rect x="36" y="188" width="1008" height="54" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.6"/>'
        '<text x="540" y="212" text-anchor="middle" font-family="Archivo, sans-serif" font-size="14.5" font-weight="700" fill="#f3f6fb">WIDE FIGURE · 1084w · breaks long stretches</text>'
        '<text x="540" y="230" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#c9d6ea">target cadence: 1 drawing every 220–600 words · artist defects route to Artist (look-3), never Writer</text>'
        '</svg>'
    )


def svg_stage_verify() -> str:
    gates = [
        ("GATE 1", "Blind Reader", "close-up PNGs + promises", "checks accuracy & flow", "#5ce1e6", 136),
        ("GATE 2", "WebKit Geometry", "shot.swift · 1440 & 390", "overflow · overlap · font", "#ffd84a", 398),
        ("GATE 3", "Site Checks", "offline_build + check_all.sh", "fronts · clocks · JS · packs", "#f3f6fb", 660),
        ("GATE 4", "CI & Human Yes", "checks.yml + Benecles", "squash-merge to main", "#3fd47e", 922),
    ]
    out = [
        '<svg viewBox="0 0 1080 226" role="img" aria-label="Four verification gates before publishing: Blind Reader, WebKit Geometry, Site Checks, and CI plus human approval">',
        '<title>Stage 05 — Four gates before anything ships</title>',
        '<defs><marker id="bp-v-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9 Z" fill="#ffd84a"/></marker></defs>',
        '<line x1="252" y1="100" x2="274" y2="100" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-v-arr)"/>',
        '<line x1="514" y1="100" x2="536" y2="100" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-v-arr)"/>',
        '<line x1="776" y1="100" x2="798" y2="100" stroke="#ffd84a" stroke-width="2" marker-end="url(#bp-v-arr)"/>',
    ]
    for kicker, title, line1, line2, col, cx in gates:
        out.append(
            f'<rect x="{cx-116}" y="40" width="232" height="120" fill="#1a4177" stroke="{col}" stroke-width="1.8"/>'
            f'<rect x="{cx-116}" y="40" width="232" height="26" fill="#0e284d" stroke="{col}" stroke-width="1.2"/>'
            f'<text x="{cx}" y="57" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="{col}">{kicker}</text>'
            f'<text x="{cx}" y="94" text-anchor="middle" font-family="Archivo, sans-serif" font-size="15.5" font-weight="700" fill="#f3f6fb">{E(title)}</text>'
            f'<text x="{cx}" y="118" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.2" fill="#c9d6ea">{E(line1)}</text>'
            f'<text x="{cx}" y="138" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.2" fill="#93add1">{E(line2)}</text>'
        )
    out.append(
        '<path d="M398 162 V196 H136 V166" fill="none" stroke="#ff6b5b" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#bp-v-arr)"/>'
        '<text x="540" y="200" font-family="IBM Plex Mono, monospace" font-size="11" fill="#ff6b5b">defects loop back to Writer (prose/facts) or Artist (look-3 drawings) until clean</text>'
        '</svg>'
    )
    return "".join(out)


def build_stage_sources() -> str:
    body = f'''
{stage_nav("stage-sources.html")}
<section class="bp-hero">
  <div class="bp-kicker"><span>Pipeline Stage 01 of 05 · Course.md &amp; Drive.md</span><strong>Mandatory Source Gate</strong></div>
  <h1>Sources &amp; Syllabus.</h1>
  <p class="bp-dek">Before a single word of any lesson is planned or written, we lock down the real UFRGS syllabus, audit <strong>every Básica and Complementar</strong> entry against local disk and Google Drive, actively search Drive for auxiliary material, and hand Benecles the missing-books shopping list.</p>
</section>

<div class="bp-callout warn">
  <strong>Hard Pre-Build Gate (updated 30/12):</strong> Never start <code>plan.py</code> or lesson building without first sending Benecles the full missing-books list. Missing syllabus or missing <em>Básica</em> reading = hard stop. For already-built courses, run the exact same check as a post-mortem.
</div>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">01</span>Intake &amp; quarantine funnel</h2><span class="meta">Course.md · Drive.md</span></div>
  <figure class="bp-plate">
    {svg_stage_sources()}
    <figcaption>Every source enters through the 4-column audit table. Only clean readings proceed into the Shelf (Stage 02); past exams and answer keys stay quarantined forever.</figcaption>
  </figure>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">02</span>The five rules of Stage 01</h2><span class="meta">plain-English summary</span></div>
  <div class="bp-stage-cols">
    <article class="bp-stage-box"><div class="tag-line">Search order</div><h3>Disk first, then full Drive index</h3><p>Check local folders (<code>corpus/</code>, <code>materials/</code>, 130 Skydive books) first, then query <code>drive.py</code> (<code>felipe.chaves</code> account). Confirm key book drives (<code>CAAR</code>, <code>drive da mily</code>, <code>FACULDADE</code>, <code>Drive Tchecufrgs</code>) are not blind-spot <code>0 files</code> entries before concluding a book is missing.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Exploratory search</div><h3>Look beyond the syllabus list</h3><p>Because Drive folders are organized by semester or owner (not course), run exploratory <code>drive.py find</code> searches by professor name, course title, UFRGS semester folder, and USP cadernos to surface slides, notes, articles, and newer editions.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Honesty rule</div><h3>Log edition mismatches upfront</h3><p>Audit <strong>both</strong> <em>Básica</em> and <em>Complementar</em> entries. When a local PDF is older than the 2026/2 syllabus (e.g., Venosa 17ª vs. 26ª, Pereira 18ª vs. 26ª, Gomes 26ª vs. 28ª), log that mismatch and verify every rule against current compiled Planalto law.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Audit &amp; handoff</div><h3>Four explicit statuses + shopping list</h3><p>Every syllabus item gets one status: <strong>on disk/shelf</strong>, <strong>on Drive / Skydive</strong>, <strong>missing</strong>, or <strong>unreadable scan</strong>. Hand Benecles the missing-books shopping list before writing — never silently build from half a shelf.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Hard wall</div><h3>Exam quarantine</h3><p>Past P1/P2 exams, gabaritos, and student review notes are tagged as exams and kept out of the reading pool — while double-checking false positives (like <em>Carpes</em>'s book on <em>ônus da prova</em> in Processo Civil I) so real books aren't quarantined by mistake.</p></article>
    <article class="bp-stage-box"><div class="tag-line">0-token OCR &amp; statutes</div><h3>Apple Vision OCR, governing laws &amp; web rule</h3><p>Scanned PDFs run through <code>workshop/ocr.py</code> (native Apple Vision, auto-splits 2-page spreads, <code>pt</code>/<code>es</code>). Always fetch governing Planalto statutes (CF/88, CC, LINDB, CP, CPC, CDC, treaties) even if omitted from the syllabus. Web fetches happen only in Stage 1 from official primary sources — Stage 3 stays strictly shelf-pinned.</p></article>
  </div>
</section>
{stage_endnav("stage-sources.html")}
'''
    return shell("Stage 01 · Sources & Syllabus · Backstage", body, 1)


def build_stage_shelf() -> str:
    shelf_rows = [
        ("Teoria Geral dos Contratos", "Gen 5 live · 117 sources · Rodrigo da Guia + Caio 22ª + Gomes 27ª + Nery 11ª", "9,739 secs", "0 leaks", "ok", "1 surgical (S127)"),
        ("Metodologia Jurídica", "Legacy live · 1 Gen 5 proto · 5/6 Básica", "44 KB", "0 leaks", "ok", "Cirne Lima n.62 n/a"),
        ("Processo Civil I", "Legacy live · 92 sources · Carpes restored", "7,718 secs", "0 leaks", "ok", "Ready for Gen 5"),
        ("Direito Constitucional I", "Legacy live · 46 sources · Canotilho/J.A./Neves/Gargarella/Loewenstein OCR'd", "8,881 secs", "0 leaks", "ok", "Ready for Gen 5"),
        ("Controle de Constitucionalidade", "Legacy live · 172 sources · Barroso 7ª + Virgílio + Lenza + CF/88", "20,588 secs", "0 leaks", "ok", "Ready for Gen 5"),
        ("Direito Latino-americano", "Legacy live · 93 sources · Gargarella + CADH (Dec. 678/92)", "3,810 secs", "0 leaks", "ok", "Ready for Gen 5"),
        ("Teoria do Delito", "Legacy live · 110 sources · Brandão/Prado/Zaffaroni/Welzel/CP", "14,903 secs", "0 leaks", "ok", "Ready for Gen 5"),
    ]
    rows_html = "".join(
        f'<tr><td><b>{E(name)}</b></td><td>{E(stats)}</td><td class="num">{E(toc)}</td>'
        f'<td class="num ok">{E(leaks)}</td><td class="num"><span class="bp-pill {st}">{E(status)}</span></td></tr>'
        for name, stats, toc, leaks, st, status in shelf_rows
    )
    body = f'''
{stage_nav("stage-shelf.html")}
<section class="bp-hero">
  <div class="bp-kicker"><span>Pipeline Stage 02 of 05 · shelf.py, plan.py &amp; course.py diff</span><strong>0 AI tokens for the whole Shelf</strong></div>
  <h1>How the Shelf &amp; Plan work.</h1>
  <p class="bp-dek">Instead of dumping giant 700-page PDFs into an AI chat (expensive, slow, and prone to wrong page numbers), <strong>the Shelf</strong> turns a course's entire folder of books, slides, articles, and laws into a clean, numbered library card catalog — using plain Python and <strong>zero AI tokens</strong>. Newer editions automatically become primary (while pure statutes stay primary over commentaries), and <code>course.py diff</code> flags newly arrived sources against already-built lessons for surgical updates.</p>
</section>

<div class="bp-callout">
  <strong>In one sentence:</strong> Think of the Shelf as a librarian who checks every PDF, throws out duplicate copies, hides old exams in a locked drawer, figures out the <em>real printed book page numbers</em>, flags blurry scans, and hands the Writer a compact Table of Contents (<code>contents.txt</code>) plus exact section numbers to request.
</div>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">01</span>The 4-step shelf.py assembly line</h2><span class="meta">runs deterministically in seconds</span></div>
  <figure class="bp-plate">
    {svg_shelf_assembly()}
    <figcaption>Every file in the course folder passes through four automated gates before it is allowed onto the Writer's desk.</figcaption>
  </figure>
  <div class="bp-stage-cols">
    <article class="bp-stage-box">
      <div class="tag-line">Step 1 · Deduplication</div>
      <h3>Content fingerprinting (CRC32 &amp; SHA1)</h3>
      <p>People download the same book twice under different names (<code>Venosa_final.pdf</code> and <code>Venosa(1).pdf</code>). <code>shelf.py</code> fingerprints PDFs by their extracted text (CRC32) and non-PDF files by SHA1, automatically keeping one canonical copy and dropping duplicates.</p>
    </article>
    <article class="bp-stage-box">
      <div class="tag-line">Step 2 · Safety wall</div>
      <h3>Exam quarantine</h3>
      <p>Path and filename rules identify past exams, P1/P2 papers, gabaritos, and solved tests, tagging them <code>role: "exam"</code>. Anything tagged as an exam is excluded from <code>contents.txt</code> and cannot be ordered by writers during lesson drafting.</p>
    </article>
    <article class="bp-stage-box">
      <div class="tag-line">Step 3 · Real page numbers</div>
      <h3>Printed-page offset voting</h3>
      <p>PDF page 42 is almost never book page 42 (because of covers, prefaces, and Roman numerals). <code>shelf.py</code> reads page headers and footers across the whole book and votes on the most common shift: <code>printed_page = pdf_page − shift</code>. That way every citation matches the physical book.</p>
    </article>
    <article class="bp-stage-box">
      <div class="tag-line">Step 4 · Splitting &amp; health gate</div>
      <h3>Catch blurry scans early</h3>
      <p>Books split into chapters/sections, slide decks by deck, and statutes by article. If a PDF is just photos of pages or garbled OCR (fewer than <strong>20 readable words per page</strong>), it goes straight into <code>blocked.json</code> (<code>no-text</code> or <code>garbled</code>) instead of poisoning a lesson silently.</p>
    </article>
  </div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">02</span>The 4 files on disk → 1-call Plan</h2><span class="meta">shelf/ → plan/lessons.json</span></div>
  <figure class="bp-plate">
    {svg_shelf_files_to_plan()}
    <figcaption>After shelf.py writes four predictable JSON/text files, plan.py makes exactly ONE AI call per course to turn the syllabus + contents.txt into the complete lesson blueprint.</figcaption>
  </figure>
  <div class="bp-stage-cols">
    <article class="bp-stage-box">
      <div class="tag-line">The 4 shelf files</div>
      <h3>What sits in <code>shelf/</code></h3>
      <ul>
        <li><strong><code>sources.json</code>:</strong> master list of every file, its role (<code>reading</code> vs <code>exam</code>), fingerprint, printed page shift, and health status.</li>
        <li><strong><code>sections.json</code>:</strong> every slice of every source with an ID (<code>S001…</code>), exact title, printed page range, and word count.</li>
        <li><strong><code>contents.txt</code>:</strong> the compact human-readable Table of Contents that fits comfortably inside a single prompt.</li>
        <li><strong><code>blocked.json</code>:</strong> quarantined unreadable scans that need OCR or a better PDF copy.</li>
      </ul>
    </article>
    <article class="bp-stage-box">
      <div class="tag-line">Planning &amp; checkout</div>
      <h3>One-call <code>plan.py</code> &amp; safe ordering</h3>
      <ul>
        <li><strong><code>plan.py</code> runs once per course:</strong> reads <code>contents.txt</code> + the syllabus and outputs <code>plan/lessons.json</code> (ordered lessons, main questions, explicit promises, and <code>reading_map</code>).</li>
        <li><strong>ID + exact title checkout:</strong> when the Writer asks the library for an extra section in Stage 03, it must send <em>both</em> the section ID and the exact section title. If they don't match, the order is rejected — wrong pages can never sneak in silently.</li>
      </ul>
    </article>
  </div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">03</span>All 7 courses — Shelf readiness snapshot (30/12)</h2><span class="meta">audit: all-7-shelves-readiness-agy</span></div>
  <div class="bp-table-scroll">
    <table class="bp-table">
      <thead><tr>
        <th scope="col">Course</th>
        <th scope="col">Indexed scope</th>
        <th scope="col">contents.txt</th>
        <th scope="col">Exam leaks</th>
        <th scope="col">Status</th>
      </tr></thead>
      <tbody>{rows_html}</tbody>
    </table>
  </div>
  <p style="font-size:13.5px;color:var(--muted);margin-top:10px;">Snapshot baked into <code>tools/build_backstage.py</code> so GitHub Actions CI builds cleanly without local <code>~/website/machine/</code> folders.</p>
</section>
{stage_endnav("stage-shelf.html")}
'''
    return shell("Stage 02 · How the Shelf & Plan Work · Backstage", body, 1)


def build_stage_write() -> str:
    body = f'''
{stage_nav("stage-write.html")}
<section class="bp-hero">
  <div class="bp-kicker"><span>Pipeline Stage 03 of 05 · write.py · writer.md · quote.py</span><strong>One mind, zero typed quotes</strong></div>
  <h1>Write &amp; Quote.</h1>
  <p class="bp-dek">Instead of 65 tiny disconnected AI calls arguing with each other, one continuous Writer session reads the real book sections, writes the full lesson in clear Portuguese, and leaves quotation markers for <code>quote.py</code> to fill verbatim from the Shelf.</p>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">01</span>The continuous Writer loop</h2><span class="meta">cache-safe static prefix</span></div>
  <figure class="bp-plate">
    {svg_stage_write()}
    <figcaption>Static reference blocks (&lt;example&gt; + contents.txt) sit before changing per-lesson context so prompt caching stays warm across every turn.</figcaption>
  </figure>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">02</span>Key safeguards in Stage 03</h2><span class="meta">quality &amp; cost discipline</span></div>
  <div class="bp-stage-cols">
    <article class="bp-stage-box"><div class="tag-line">Quotations</div><h3><code>quote.py</code> splices exact text</h3><p>Models are forbidden from typing direct quotations. They point to a section ID and phrase; <code>quote.py</code> pulls the exact characters from the Shelf and rejects garbled OCR spans automatically.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Voice</div><h3>≤ 7% author-report cap</h3><p>Code measures how often the lesson drifts into book-report prose ("Pereira says, Gomes says"). Today's legal rule comes first; history, debates, and exceptions follow clearly.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Efficiency</div><h3>Smart <code>&lt;diff&gt;</code> &amp; text-only fixes</h3><p>Writer fix turns run with <code>tools=""</code> and no redundant PNG attachments. Small edits pass a compact <code>&lt;diff&gt;</code> block instead of re-sending the entire lesson HTML when unchanged.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Reliability</div><h3>JSONL rollback on retries</h3><p>When a rate limit or API error interrupts a Claude call, <code>mind.py</code> rolls the session transcript back to its pre-call snapshot so failed prompts never stack up (preventing 800k-token blowups).</p></article>
  </div>
</section>
{stage_endnav("stage-write.html")}
'''
    return shell("Stage 03 · Write & Quote · Backstage", body, 1)


def build_stage_draw() -> str:
    body = f'''
{stage_nav("stage-draw.html")}
<section class="bp-hero">
  <div class="bp-kicker"><span>Pipeline Stage 04 of 05 · artist.md · pen.py</span><strong>Added 30/12</strong></div>
  <h1>Draw (the Artist pass).</h1>
  <p class="bp-dek">When the first Builder drafts came back with too few, too plain drawings, we gave drawing its own dedicated step. The Artist reads the finished lesson and builds real visual relations — aiming for <strong>one drawing every 220–600 words</strong>.</p>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">01</span>The three house figure formats</h2><span class="meta">artist.md · pen.py</span></div>
  <figure class="bp-plate">
    {svg_stage_draw()}
    <figcaption>Every lesson pairs one connected Hero diagram with alternating side glosses and occasional wide breaks so the eye always sees the structure of the rule.</figcaption>
  </figure>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">02</span>Drawing grammar &amp; defect routing</h2><span class="meta">strict separation of concerns</span></div>
  <div class="bp-stage-cols">
    <article class="bp-stage-box"><div class="tag-line">Craft rule</div><h3>Understandable without labels</h3><p>Every figure depicts one visual relation using real objects from the case — never text boxes joined by arrows or generic clip-art. Minimum <strong>3 shapes per label</strong>.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Color grammar</div><h3>Two meaningful colors only</h3><p>Ink carries structure. <strong>Blue (<code>DIF</code>)</strong> marks the rule, holding, or winning path. <strong>Terracotta (<code>CONC</code>)</strong> marks the stop, limit, exception, or risk. Everything else stays calm paper and ink.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Cadence</div><h3>220–600 words per figure</h3><p>Measured automatically across every live page in Backstage. Courses with fewer drawings surface yellow/red in the <a href="archive.html">Figure X-Ray</a> and course blueprint bar charts.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Routing</div><h3>Drawing fixes go to Artist</h3><p><code>_split_bad()</code> separates prose/fact issues from figure/geometry defects. Visual bugs route directly back to the Artist (<code>look-3</code>) without burning a Writer turn.</p></article>
  </div>
</section>
{stage_endnav("stage-draw.html")}
'''
    return shell("Stage 04 · Draw · Backstage", body, 1)


def build_stage_verify() -> str:
    body = f'''
{stage_nav("stage-verify.html")}
<section class="bp-hero">
  <div class="bp-kicker"><span>Pipeline Stage 05 of 05 · reader · shot.swift · check_all.sh</span><strong>Nothing ships unchecked</strong></div>
  <h1>Verify &amp; Ship.</h1>
  <p class="bp-dek">A lesson is only done after a fresh blind reader inspects rendered screenshots, real WebKit checks catch layout bugs on desktop and phone, site-wide checks verify every link and offline pack, and Benecles approves the merge.</p>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">01</span>The four gates before main</h2><span class="meta">zero silent regressions</span></div>
  <figure class="bp-plate">
    {svg_stage_verify()}
    <figcaption>Each gate catches a different class of mistake: legal accuracy, pixel geometry, broken links/manifests, and final editorial sign-off.</figcaption>
  </figure>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">02</span>What each gate inspects</h2><span class="meta">concrete checks</span></div>
  <div class="bp-stage-cols">
    <article class="bp-stage-box"><div class="tag-line">Gate 1 · Blind Reader</div><h3>Sees pixels + promises</h3><p>A fresh session inspects close-up figure PNGs (skipping redundant full-page captures), checks every promise from <code>plan/lessons.json</code>, verifies arithmetic and examples, and checks <code>contents.txt</code> for missed sections.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Gate 2 · WebKit Shot</div><h3>1440px &amp; 390px geometry</h3><p><code>shot.swift</code> renders real WebKit pages and flags horizontal overflow, clipped labels, overlapping text, broken SVG bounds, and unreadable tiny type on both laptop and phone widths.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Gate 3 · check_all.sh</div><h3>Whole-site integrity</h3><p>Runs <code>offline_build.py</code>, course front order &amp; reading-time clocks, anchor checks, figure floor checks, JS syntax (<code>node --check</code>), Backstage freshness, and offline download manifest verification.</p></article>
    <article class="bp-stage-box"><div class="tag-line">Gate 4 · CI &amp; Merge</div><h3>Zero-Playwright GitHub CI</h3><p><code>.github/workflows/checks.yml</code> runs the exact same checks on every PR. <code>build_backstage.py</code> uses Python stdlib only, so GitHub Actions builds and verifies the entire Backstage in under 3 seconds.</p></article>
  </div>
</section>
{stage_endnav("stage-verify.html")}
'''
    return shell("Stage 05 · Verify & Ship · Backstage", body, 1)


def build_system() -> str:
    stages = [
        ("01", "Sources & Syllabus", "Before a single sentence is written", "Course.md & Drive.md", "stage-sources.html",
         "Every course starts with its current UFRGS plano de ensino and a source audit table: listed | on disk | missing | unreadable scan. Exam papers are strictly quarantined so writers never see exam keys.",
         ["Disk first (corpus/, materials/, 130 Skydive books), then Drive (felipe.chaves account via drive.py).",
          "Edition mismatches are recorded honestly before writing (e.g., Venosa 17ª vs. 26ª; Pereira 18ª vs. 26ª).",
          "No live writing starts while a main syllabus reading is missing without explicit approval."]),
        ("02", "Shelf & Plan", "Clean text, printed pages, ordered promises", "shelf.py & plan.py", "stage-shelf.html",
         "Every source becomes clean indexed text with section IDs, printed page numbers, and a single course contents list — at 0 AI tokens. One planning call turns the syllabus into ordered lessons with questions, promises, and main readings.",
         ["CRC32/SHA1 deduplication drops renamed copies; exam papers get role='exam' and stay hidden.",
          "Printed-page offset voting matches citations to the real physical book page, not the PDF index.",
          "Every library order carries both ID and exact section title so wrong pages cannot sneak in silently."]),
        ("03", "Write & Quote", "One mind, own voice, zero typed quotes", "write.py · writer.md · quote.py", "stage-write.html",
         "One continuous writer session reads its main reading and the course contents list, orders any extra sections it needs, and writes the full Portuguese lesson with quotation pointers instead of typed quotes.",
         ["quote.py inserts exact book text and rejects garbled OCR spans.",
          "Code measures author-report voice ('Pereira diz, Gomes diz'), capped at 7%.",
          "Today's rule comes first; history, critics, and exceptions follow clearly."]),
        ("04", "Draw", "Dedicated Artist pass with real case objects", "artist.md · pen.py", "stage-draw.html",
         "Added 30/12 after Benecles noted fewer, plainer drawings in the first Builder drafts. A separate Artist pass sees the finished prose and draws one visual relation per hard passage — targeting 1 drawing every 220–600 words.",
         ["Hero (1084×400–460): one connected system with stage brackets and ruled strip — never side-by-side sketches.",
          "Small glosses (372 wide) alternate sides beside 2–4 paragraphs; wide figures (1084 wide) break long stretches.",
          "At least 3 shapes per label; blue (DIF) = rule/holding, terracotta (CONC) = stop/limit/exception."]),
        ("05", "Verify & Ship", "Fresh reader, geometry, CI, human yes", "reader · shot.swift · check_all.sh", "stage-verify.html",
         "A fresh blind reader inspects rendered screenshots, promised points, examples, sums, and the library contents list. Geometry checks run at 1440px and 390px. Nothing goes live or merges without Benecles's explicit yes.",
         ["shot.swift captures real WebKit screenshots and flags horizontal overflow, tiny text, and overlaps.",
          "tools/offline_build.py + tools/check_all.sh validate fronts, anchors, JS syntax, and offline manifest.",
          "Every PR on main is checked by .github/workflows/checks.yml."]),
    ]
    tabs_html = "".join(
        f'<button type="button" class="bp-tab" role="tab" id="tab-{s[0]}" aria-selected="{"true" if i == 0 else "false"}" aria-controls="panel-{s[0]}">{s[0]} · {E(s[1])}</button>'
        for i, s in enumerate(stages)
    )
    panels_html = "".join(
        f'<div class="bp-panel" role="tabpanel" id="panel-{s[0]}" aria-labelledby="tab-{s[0]}"{" hidden" if i else ""}>'
        f'<p class="eyebrow" style="margin-bottom:6px;">{E(s[3])}</p>'
        f'<h3>{E(s[1])} — {E(s[2])}</h3>'
        f'<p>{E(s[5])}</p>'
        '<ul>' + "".join(f'<li>{E(b)}</li>' for b in s[6]) + '</ul>'
        f'<div class="bp-actions" style="margin-top:14px;"><a class="bp-btn primary" href="{E(s[4])}">Open full Stage {s[0]} blueprint →</a></div></div>'
        for i, s in enumerate(stages)
    )
    stage_cards_html = "".join(
        f'<a class="bp-stage-card" href="{E(href)}">'
        f'<span class="num">STAGE {num}</span>'
        f'<h3>{E(full)}</h3>'
        f'<p>{E(desc)}</p>'
        f'<span class="go">Open blueprint →</span></a>'
        for num, href, _short, full, desc in STAGE_PAGES
    )

    body = f'''
<section class="bp-hero">
  <div class="bp-kicker"><span>Backstage · System Blueprint</span><strong>30/12 Architecture</strong></div>
  <h1>How books become lessons.</h1>
  <p class="bp-dek">The old Factory (65 calls, ~9–14M tokens per lesson, overlapping gates) is retired. Click any of the five stages below to open its dedicated deep-dive blueprint — starting with how <a href="stage-shelf.html">the Shelf &amp; Plan</a> work at zero AI tokens.</p>
  <div class="bp-actions">
    <a class="bp-btn primary" href="stage-shelf.html">How the Shelf works →</a>
    <a class="bp-btn" href="dictionary.html">Design dictionary</a>
    <a class="bp-btn" href="index.html">← Blueprint board</a>
  </div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head">
    <h2><span class="sn">01</span>The 5-stage Builder pipeline</h2>
    <span class="meta">click any box or tab to inspect</span>
  </div>
  <figure class="bp-plate">
    {svg_pipeline()}
    <figcaption>Every box links directly to its full blueprint page. Exam papers never cross into Stage 02–04. Reader + geometry findings loop back before anything ships.</figcaption>
  </figure>
  <div class="bp-tabs" role="tablist" aria-label="Pipeline stages">{tabs_html}</div>
  {panels_html}
  <div class="bp-stage-grid">{stage_cards_html}</div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head">
    <h2><span class="sn">02</span>Gen 4 Factory vs. Gen 5 Builder</h2>
    <span class="meta">measured 30/12 from calls.jsonl &amp; session logs</span>
  </div>
  <figure class="bp-plate">
    {svg_gen4_vs_gen5()}
    <figcaption>Accounting note: Codex resumed sessions report cumulative usage per turn in calls.jsonl; Sol 04 is summed once per session (1.20M writer + 0.18M reader = 1.38M).</figcaption>
  </figure>
</section>

<section class="bp-sec">
  <div class="bp-sec-head">
    <h2><span class="sn">03</span>Three desks &amp; live site shell</h2>
    <span class="meta">chair.py · LANES.md · mind.py</span>
  </div>
  <figure class="bp-plate">
    {svg_three_desks()}
    <figcaption>Own harness only: mind.py walks the parent process tree first, refuses silent fallbacks to Claude, and blocks cross-engine invocations with no override flag.</figcaption>
  </figure>
  <div class="bp-grid-3">
    <article class="bp-card"><h3>Shared reader shell</h3><p><code>casa.css</code>, <code>casa.js</code>, <code>turn.js</code> (corner flip + <code>⌘⇧K</code>), <code>highlight.js</code>, <code>offline.js</code>, and the live draggable Reading-Width line (<code>#565</code>, 540–820px centered, desktop only).</p></article>
    <article class="bp-card"><h3>Site verification</h3><p><code>tools/offline_build.py</code> keeps scripts and offline manifest in sync. <code>tools/check_all.sh</code> checks fronts, anchors, anatomy, color rules, JS syntax, and offline manifest.</p></article>
    <article class="bp-card"><h3>Backstage generator</h3><p>One stdlib script — <code>tools/build_backstage.py</code> — rebuilds every blueprint page directly from live <code>courses/</code> HTML in under 3 seconds, with no Playwright dependency.</p></article>
  </div>
</section>
'''
    script = '''<script>
(() => {
  const tabs = [...document.querySelectorAll('.bp-tab')];
  const panels = [...document.querySelectorAll('.bp-panel')];
  function select(tab) {
    tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute('aria-selected', String(on));
      const p = document.getElementById(t.getAttribute('aria-controls'));
      if (p) p.hidden = !on;
    });
  }
  tabs.forEach((tab, i) => {
    tab.addEventListener('click', () => select(tab));
    tab.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { e.preventDefault(); const n = tabs[(i + 1) % tabs.length]; n.focus(); select(n); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); const n = tabs[(i - 1 + tabs.length) % tabs.length]; n.focus(); select(n); }
    });
  });
})();
</script>'''
    return shell("System · 30/12 Blueprint · Backstage", body, 1, script)


def build_dictionary(root: Path) -> str:
    def tok(name: str, val: str, swatch: str | None = None) -> str:
        sw = f'<span class="bp-swatch" style="background:{swatch}"></span>' if swatch else ""
        return f'<button type="button" class="bp-copy" data-copy="{E(val)}">{sw}<span>{E(name)}</span></button>'

    fam_path = root / "tools/backstage_figures.html"
    families_html = fam_path.read_text(encoding="utf-8") if fam_path.exists() else ""

    body = f'''
<section class="bp-hero">
  <div class="bp-kicker"><span>Backstage · Living Design Dictionary</span><strong>Updated 30/12</strong></div>
  <h1>Design dictionary &amp; house rules.</h1>
  <p class="bp-dek">Every visual token, prose mark, typography rule, diagram standard, and course-front principle currently in force on <code>benecles.dev</code>. Replaces the separate <code>rules.html</code> list. Click any token chip to copy it.</p>
  <div class="bp-actions">
    <a class="bp-btn primary" href="archive.html">See live figures →</a>
    <a class="bp-btn" href="system.html">← System blueprint</a>
  </div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">01</span>Surfaces &amp; colour</h2><span class="meta">paper front · blueprint back</span></div>
  <div class="bp-dict-grid">
    <article class="bp-token-card">
      <h3>Reader surfaces</h3>
      <p>Warm paper sheet with 120px/24px drafting grid, centered reading column, and dark mode support via <code>theme-toggle.js</code>.</p>
      <div class="bp-token-row">
        {tok("--paper #f2eee3", "#f2eee3", "#f2eee3")}
        {tok("--ink #1d2530", "#1d2530", "#1d2530")}
      </div>
    </article>
    <article class="bp-token-card">
      <h3>Backstage blueprint</h3>
      <p>Prussian blue drafting mat. White linework distinguishes state by weight, dash, and hatch. Yellow marks decisions; terracotta marks limits.</p>
      <div class="bp-token-row">
        {tok("--mat #15386a", "#15386a", "#15386a")}
        {tok("--ink #f3f6fb", "#f3f6fb", "#f3f6fb")}
        {tok("--dif #ffd84a", "#ffd84a", "#ffd84a")}
        {tok("--conc #ff6b5b", "#ff6b5b", "#ff6b5b")}
      </div>
    </article>
    <article class="bp-token-card">
      <h3>House colours in prose</h3>
      <p>At most one blue and one terracotta mark per paragraph, ≤ 8 words each, never inside verbatim quotations. Blue = rule or holding; terracotta = exception or limit.</p>
      <div class="bp-sample-prose">Pelo art. 421-A, os contratos empresariais <span class="dif">presumem-se paritários e simétricos</span>, mas essa presunção cai diante de <span class="conc">elementos concretos em contrário</span>.</div>
    </article>
  </div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">02</span>Typography &amp; reading width (#565)</h2><span class="meta">live on every lesson since 30/12</span></div>
  <div class="bp-dict-grid">
    <article class="bp-token-card">
      <h3>Body &amp; chapter openings</h3>
      <p>Standard body is <code>20px</code> Spectral. Chapter openings scale <code>20–22px</code> with <code>1.58</code> line-height (replacing the oversized 27px lead caught in Contratos 04). Heading tracking eased to <code>-0.018em</code>.</p>
      <div class="bp-token-row">
        {tok("body 20px", "20px")}
        {tok("lead clamp(20px,22px)", "clamp(20px, 1.5vw, 22px)")}
        {tok("tracking -0.018em", "-0.018em")}
      </div>
    </article>
    <article class="bp-token-card">
      <h3>Draggable Reading-Width line</h3>
      <p>Merged in PR <code>#565</code>. Hover near a paragraph edge on desktop to reveal the solid orange vertical line; drag outward/inward to resize between <strong>540–820px</strong> (centered, light grid snap). Double-click resets; saved per browser; ignored on phones.</p>
      <div class="bp-token-row">
        {tok("range 540–820px", "540px / 820px")}
        {tok("default 650px", "650px")}
      </div>
    </article>
  </div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">03</span>Sources, drawings &amp; course fronts</h2><span class="meta">writer.md · artist.md · MainPages.md</span></div>
  <div class="bp-dict-grid">
    <article class="bp-token-card">
      <h3>Sources &amp; quotations</h3>
      <p>Writers never type verbatim quotations: <code>quote.py</code> inserts exact shelf text and rejects garbled OCR. Always cite the edition actually read; distinguish current statute text from older manuals; keep exam papers out of writers' hands.</p>
      <div class="bp-token-row">{tok("voice cap ≤ 7%", "7%")}</div>
    </article>
    <article class="bp-token-card">
      <h3>Artist craft (<code>artist.md</code>)</h3>
      <p>One visual relation per drawing, understandable with labels covered. Real objects from the case; ≥ 3 shapes per label. Target <strong>1 drawing every 220–600 words</strong>. Connected Hero (1084×400–460) fills edge to edge. Never words in boxes joined by arrows or cartoon clip-art.</p>
      <div class="bp-token-row">
        {tok("hero 1084×400–460", "1084x430")}
        {tok("gloss 372w", "372")}
        {tok("cadence 220–600w", "220-600w")}
      </div>
    </article>
    <article class="bp-token-card">
      <h3>Course fronts (#564 &amp; MainPages.md)</h3>
      <p>Bounded real-mechanism diagram (never stretched across the viewport, never a building/room metaphor). Compose title, short question, filter tabs, diagram at Metodologia scale (~14px labels), and hover reading panel. Separate vertical drawing for phones.</p>
      <div class="bp-token-row">{tok("label scale ~14px", "14px")}</div>
    </article>
  </div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">04</span>Portals &amp; motion</h2><span class="meta">always respect prefers-reduced-motion</span></div>
  <div class="bp-dict-grid">
    <article class="bp-token-card">
      <h3>Secret grid cut</h3>
      <p><code>assets/backstage-egg.js</code>: on desktop home paper (square col 2, row 3), click the four inner cells clockwise (each within 2s) to cut and drop the tile into Backstage. Shortcut: <code>⌃⌘B</code>.</p>
    </article>
    <article class="bp-token-card">
      <h3>Dog-eared corner flip</h3>
      <p><code>assets/turn.js</code>: bottom-right corner curls on hover (reader) or stays visible (Backstage), flipping directly between any page and its turned-over twin via cross-document view transitions. Shortcut: <code>⌘⇧K</code>.</p>
    </article>
    <article class="bp-token-card">
      <h3>Motion discipline</h3>
      <p>Motion answers a user action — never idle loops. Respect <code>prefers-reduced-motion</code> on every transition and animation. Keep targets ≥ 24×24px with high-contrast <code>:focus-visible</code> outlines.</p>
    </article>
  </div>
</section>

<div class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">05</span>Canonical figure families</h2><span class="meta">verified by check_course_floors.py</span></div>
  {families_html}
</div>
'''
    return shell("Dictionary · Design System · Backstage", body, 1)


def build_course_index(course: dict, pages: list[dict]) -> str:
    slug = course["slug"]
    st, st_lbl = density_status(course["median_density"], course["figs"])
    rows = []
    for p in pages:
        if p["kind"] in ("index", "redirect"):
            continue
        pst, plbl = density_status(p["density"], p["fig_count"])
        rows.append(
            f'<tr data-row data-hay="{E((p["title"] + " " + p["file"]).lower())}" '
            f'data-words="{p["words"]}" data-figs="{p["fig_count"]}" data-dens="{p["density"] or 99999}" data-mins="{p["minutes"]}">'
            f'<td><a href="{E(p["file"])}">{E(p["title"])}</a><br><span style="font:400 11px var(--mono);color:var(--muted);">{E(p["file"])}</span></td>'
            f'<td class="num">{p["minutes"]} min</td>'
            f'<td class="num">{p["words"]:,}</td>'
            f'<td class="num">{p["fig_count"]}</td>'
            f'<td class="num {pst}">{E(plbl)}</td>'
            f'<td class="num">{p["blockquotes"]}</td>'
            f'<td class="num"><a href="../../../courses/{E(slug)}/{E(p["file"])}">Front ↗</a></td>'
            '</tr>'
        )
    body = f'''
<section class="bp-hero">
  <div class="bp-kicker"><span>Course Blueprint · {E(slug)}</span><strong>{E(course["sub"])}</strong></div>
  <h1>{E(course["name"])}</h1>
  <p class="bp-dek">{E(course["note"])}. Live metrics extracted straight from the committed HTML pages under <code>courses/{E(slug)}/</code>.</p>
  <div class="bp-actions">
    <a class="bp-btn primary" href="../../../courses/{E(slug)}/index.html" data-turn>↺ Flip to course front</a>
    <a class="bp-btn" href="../../archive.html?c={E(slug)}">Course figures ({course["figs"]})</a>
    <a class="bp-btn" href="../../index.html">← Blueprint board</a>
  </div>
</section>

<section class="bp-stats">
  <div class="bp-stat"><div class="k">Pages</div><div class="v">{course["page_count"]}</div><div class="s">{course["lesson_count"]} lessons</div></div>
  <div class="bp-stat"><div class="k">Total reading</div><div class="v">{course["minutes"]/60:.1f} h</div><div class="s">{course["words"]:,} words</div></div>
  <div class="bp-stat"><div class="k">SVG figures</div><div class="v">{course["figs"]}</div><div class="s">live inline SVGs</div></div>
  <div class="bp-stat"><div class="k">Median density</div><div class="v">{course["median_density"] or "—"}</div><div class="s">{E(st_lbl)}</div></div>
  <div class="bp-stat"><div class="k">Blockquotes</div><div class="v">{course["quotes"]}</div><div class="s">across all pages</div></div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">01</span>Course anatomy</h2><span class="meta">click any bar to open that page's blueprint</span></div>
  <figure class="bp-plate">
    {svg_course_anatomy(pages)}
    <figcaption>Each bar plots a page's visible word count; its colour encodes figure density against the 220–600 words/figure target.</figcaption>
  </figure>
</section>

<section class="bp-sec">
  <div class="bp-sec-head"><h2><span class="sn">02</span>All turned-over pages</h2><span class="meta">sortable &amp; filterable</span></div>
  <div class="bp-toolbar">
    <label class="visually-hidden" for="bp-page-filter">Filter pages</label>
    <input class="bp-input" id="bp-page-filter" type="search" placeholder="Filter by title or filename…">
  </div>
  <div class="bp-table-scroll">
    <table class="bp-table" id="bp-page-table">
      <thead><tr>
        <th scope="col">Page</th>
        <th scope="col"><button type="button" data-sort="mins">Time ⇅</button></th>
        <th scope="col"><button type="button" data-sort="words">Words ⇅</button></th>
        <th scope="col"><button type="button" data-sort="figs">Figs ⇅</button></th>
        <th scope="col"><button type="button" data-sort="dens">Density ⇅</button></th>
        <th scope="col">Quotes</th>
        <th scope="col">Reader</th>
      </tr></thead>
      <tbody>{"".join(rows)}</tbody>
    </table>
  </div>
</section>
'''
    script = '''<script>
(() => {
  const inp = document.getElementById('bp-page-filter');
  const tbody = document.querySelector('#bp-page-table tbody');
  if (!tbody) return;
  const rows = [...tbody.querySelectorAll('tr[data-row]')];
  if (inp) inp.addEventListener('input', () => {
    const q = inp.value.toLowerCase().trim();
    rows.forEach(r => { r.hidden = q && !r.getAttribute('data-hay').includes(q); });
  });
  const dir = {};
  document.querySelectorAll('[data-sort]').forEach(btn => btn.addEventListener('click', () => {
    const k = btn.getAttribute('data-sort');
    dir[k] = !dir[k];
    const sign = dir[k] ? -1 : 1;
    rows.sort((a, b) => sign * (Number(a.getAttribute('data-' + k)) - Number(b.getAttribute('data-' + k))));
    rows.forEach(r => tbody.appendChild(r));
  }));
})();
</script>'''
    return shell(f"{course['name']} · Backstage · Ordenações Filipinas", body, 3, script)


def build_lesson_back(course_name: str, p: dict, prev_p: dict | None, next_p: dict | None) -> str:
    slug = p["slug"]
    st, st_lbl = density_status(p["density"], p["fig_count"])
    outline_html = (
        '<ol>' + "".join(
            f'<li class="l{o["level"]}"><a href="../../../courses/{E(slug)}/{E(p["file"])}{("#" + E(o["id"])) if o["id"] else ""}">{E(o["text"])}</a></li>'
            for o in p["outline"]
        ) + '</ol>'
        if p["outline"] else '<p style="font-size:13px;color:var(--muted);margin:0;">No h2/h3 outline headings detected.</p>'
    )
    if p["figs"]:
        figs_html = '<div class="bp-figlist">' + "".join(
            f'<article class="bp-figcard">'
            f'<div class="bp-fig-stage">{f["svg"]}</div>'
            f'<div class="bp-fig-meta">'
            f'<div class="top"><span>Figure {i+1:02d} · {E(f["genre"] or "svg")} · {E(f["viewBox"])}</span><span>{f["labels"]} text labels</span></div>'
            f'<div class="label">{E(f["aria"] or f["caption"] or "Untitled diagram")}</div>'
            + (f'<div class="does">{E(f["does"])}</div>' if f["does"] else "")
            + '</div></article>'
            for i, f in enumerate(p["figs"])
        ) + '</div>'
    else:
        figs_html = '<div class="bp-panel"><h3>No inline SVG figures</h3><p>This page currently has zero inline diagram figures larger than 48px. Consider an Artist pass (<code>artist.md</code>) targeting 1 drawing per 220–600 words.</p></div>'

    prev_link = f'<a href="{E(prev_p["file"])}"><span>← Previous back</span>{E(prev_p["title"])}</a>' if prev_p else f'<a href="index.html"><span>Course</span>{E(course_name)}</a>'
    next_link = f'<a href="{E(next_p["file"])}"><span>Next back →</span>{E(next_p["title"])}</a>' if next_p else f'<a href="index.html"><span>Course</span>{E(course_name)}</a>'

    body = f'''
<section class="bp-hero">
  <div class="bp-kicker"><span><a href="index.html" style="color:inherit;text-decoration:none;">{E(course_name)}</a> · {E(p["file"])}</span><strong>Turned-over sheet</strong></div>
  <h1>{E(p["title"])}</h1>
  <div class="bp-actions">
    <a class="bp-btn primary" href="../../../courses/{E(slug)}/{E(p["file"])}" data-turn>↺ Flip to front of house</a>
    <button type="button" class="bp-btn" data-fig-toggle aria-pressed="false">View on blueprint</button>
    <a class="bp-btn" href="index.html">← Course blueprint</a>
  </div>
</section>

<section class="bp-stats">
  <div class="bp-stat"><div class="k">Words</div><div class="v">{p["words"]:,}</div><div class="s">{p["minutes"]} min read</div></div>
  <div class="bp-stat"><div class="k">SVG figures</div><div class="v">{p["fig_count"]}</div><div class="s">{E(st_lbl)}</div></div>
  <div class="bp-stat"><div class="k">Blockquotes</div><div class="v">{p["blockquotes"]}</div><div class="s">{p["tables"]} table(s)</div></div>
  <div class="bp-stat"><div class="k">House marks</div><div class="v">{p["blue"]} / {p["orange"]}</div><div class="s">blue / terracotta</div></div>
</section>

<section class="bp-sec">
  <div class="bp-split">
    <aside class="bp-outline" aria-label="Chapter outline">
      <h2>Chapter outline ({len(p["outline"])})</h2>
      {outline_html}
    </aside>
    <div>
      <div class="bp-sec-head" style="margin-top:0;">
        <h2><span class="sn">FIG</span>Blueprint figure strip</h2>
        <span class="meta">{p["fig_count"]} drawing(s) · status: <span class="bp-pill {st}">{E(st_lbl)}</span></span>
      </div>
      {figs_html}
    </div>
  </div>
</section>

<nav class="bp-endnav" aria-label="Adjacent sheets">
  {prev_link}
  <a href="../../../courses/{E(slug)}/{E(p["file"])}" data-turn><span>Front of house</span>Flip this sheet (⌘⇧K)</a>
  {next_link}
</nav>
'''
    return shell(f"{p['title']} · Backstage · {course_name}", body, 3)


def build_archive(all_figs: list[dict], courses: list[dict]) -> str:
    # Store compact JSON metadata separately so archive.html stays snappy even with 600+ SVGs
    opts = "".join(f'<option value="{E(c["slug"])}">{E(c["name"])} ({c["figs"]})</option>' for c in courses)
    body = f'''
<section class="bp-hero">
  <div class="bp-kicker"><span>Backstage · Live Figure X-Ray</span><strong>{len(all_figs)} drawings indexed</strong></div>
  <h1>Every diagram on the live site.</h1>
  <p class="bp-dek">Search and filter all inline SVG figures across the 7 live courses by course, genre, or caption. Click any figure to jump to its lesson front or turned-over blueprint strip. Replaces old <code>figures.html</code> and <code>pairs.html</code>.</p>
  <div class="bp-actions">
    <a class="bp-btn primary" href="dictionary.html">Artist rules &amp; dictionary →</a>
    <a class="bp-btn" href="index.html">← Blueprint board</a>
  </div>
</section>

<section class="bp-sec">
  <div class="bp-toolbar">
    <label class="visually-hidden" for="fig-course">Filter by course</label>
    <select class="bp-select" id="fig-course"><option value="">All courses ({len(all_figs)})</option>{opts}</select>
    <label class="visually-hidden" for="fig-q">Search figures</label>
    <input class="bp-input" id="fig-q" type="search" placeholder="Search aria-label, genre, lesson title…">
    <span class="bp-pill" id="fig-count">Showing 0</span>
  </div>
  <div class="bp-table-scroll">
    <table class="bp-table bp-fig-table">
      <colgroup>
        <col style="inline-size:24%">
        <col style="inline-size:37%">
        <col style="inline-size:11%">
        <col style="inline-size:11%">
        <col style="inline-size:6%">
        <col style="inline-size:11%">
      </colgroup>
      <thead><tr><th scope="col">Course / Page</th><th scope="col">Description</th><th scope="col">Genre</th><th scope="col">Size</th><th scope="col">Labels</th><th scope="col">Open</th></tr></thead>
      <tbody id="fig-tbody"></tbody>
    </table>
  </div>
  <div class="bp-more-row" id="fig-more-wrap" hidden>
    <button type="button" class="bp-btn" id="fig-more">Show 50 more</button>
    <button type="button" class="bp-btn" id="fig-all" style="margin-inline-start:8px;">Show all</button>
  </div>
</section>
'''
    data_json = json.dumps(all_figs, ensure_ascii=False).replace("</", "<\\/")
    script = f'''<script>
(() => {{
  const DATA = {data_json};
  const sel = document.getElementById('fig-course');
  const inp = document.getElementById('fig-q');
  const tbody = document.getElementById('fig-tbody');
  const cnt = document.getElementById('fig-count');
  const moreWrap = document.getElementById('fig-more-wrap');
  const moreBtn = document.getElementById('fig-more');
  const allBtn = document.getElementById('fig-all');
  const esc = s => String(s || '').replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
  const initC = new URLSearchParams(location.search).get('c');
  if (initC && [...sel.options].some(o => o.value === initC)) sel.value = initC;
  let limit = 50;
  let lastHits = [];
  function render() {{
    const c = sel.value;
    const q = inp.value.toLowerCase().trim();
    lastHits = DATA.filter(f => (!c || f.slug === c) && (!q || (f.aria + ' ' + f.caption + ' ' + f.does + ' ' + f.genre + ' ' + f.page_title + ' ' + f.slug).toLowerCase().includes(q)));
    const shown = lastHits.slice(0, limit);
    cnt.textContent = shown.length < lastHits.length ? 'Showing ' + shown.length + ' of ' + lastHits.length : 'Showing ' + lastHits.length;
    tbody.innerHTML = shown.map(f => {{
      const desc = f.aria || f.caption || f.does || 'Untitled diagram';
      const sub = (f.aria || f.caption) && f.does ? '<br><span style="font:400 11px var(--mono);color:var(--muted);">' + esc(f.does.slice(0, 96)) + '</span>' : '';
      const backHref = 'courses/' + esc(f.slug) + '/' + (f.file === 'index.html' ? '' : esc(f.file));
      return '<tr><td><b>' + esc(f.page_title) + '</b><br><span style="font:400 10.5px var(--mono);color:var(--muted);">' + esc(f.slug + '/' + f.file) + '</span></td>' +
        '<td>' + esc(desc.slice(0, 150)) + sub + '</td>' +
        '<td class="num">' + esc(f.genre || '—') + '</td>' +
        '<td class="num">' + esc(f.viewBox) + '</td>' +
        '<td class="num">' + f.labels + '</td>' +
        '<td class="num"><a href="' + backHref + '">Back</a> · <a href="../courses/' + esc(f.slug) + '/' + esc(f.file) + '">Front ↗</a></td></tr>';
    }}).join('');
    moreWrap.hidden = shown.length >= lastHits.length;
  }}
  sel.addEventListener('change', () => {{ limit = 50; render(); }});
  inp.addEventListener('input', () => {{ limit = 50; render(); }});
  moreBtn.addEventListener('click', () => {{ limit += 50; render(); }});
  allBtn.addEventListener('click', () => {{ limit = lastHits.length; render(); }});
  render();
}})();
</script>'''
    return shell("Figures · Live X-Ray · Backstage", body, 1, script)


def build_generations() -> str:
    body = f'''
<section class="bp-hero">
  <div class="bp-kicker"><span>Backstage · Release Architecture</span><strong>5 generations</strong></div>
  <h1>Generations.</h1>
  <p class="bp-dek">Each generation names a distinct way lessons were built and designed on <code>benecles.dev</code>. The first four were named after U.S. national parks; Generation 5 names the 30/12 pivot straight to its job: <strong>The Builder</strong>.</p>
  <div class="bp-actions">
    <a class="bp-btn primary" href="blog/2026-12-30-the-builder-and-three-desks.html">Read the 30/12 post →</a>
    <a class="bp-btn" href="system.html">Inspect Gen 5 pipeline</a>
  </div>
</section>

<section class="bp-sec">
  <figure class="bp-plate">{svg_timeline_5gens()}</figure>
  <div class="bp-grid">
    <article class="bp-card"><div class="bp-card-head"><h3>1 · Everglades</h3><span class="bp-pill">30/09</span></div><p>First static course guides built from private Markdown inputs into standalone HTML pages.</p></article>
    <article class="bp-card"><div class="bp-card-head"><h3>2 · Sequoia</h3><span class="bp-pill">05/10</span></div><p>Added offline packs, search index, service worker, and CI consistency checks (<code>checks.yml</code>).</p></article>
    <article class="bp-card"><div class="bp-card-head"><h3>3 · Yosemite</h3><span class="bp-pill">09/10</span></div><p>Established the house craft: warm paper drafting grid, blue/orange semantic marks, editorial typography.</p></article>
    <article class="bp-card"><div class="bp-card-head"><h3>4 · Grand Canyon</h3><span class="bp-pill">14/10</span></div><p>The multi-agent Factory and original Blueprint Backstage. Produced strong courses at ~65 calls and 9–14M tokens/lesson.</p></article>
    <article class="bp-card" style="border-color:var(--gen-builder);"><div class="bp-card-head"><h3>5 · The Builder</h3><span class="bp-pill ok">30/12 · Active</span></div><p>One mind reads the real books, <code>quote.py</code> inserts verbatim quotes, <code>artist.md</code> draws the lessons, three harnesses work strictly on their own models, and PR <code>#565</code> ships draggable Reading-Width.</p></article>
  </div>
</section>
'''
    return shell("Generations · Backstage · Ordenações Filipinas", body, 1)


def build_blog_post_1230() -> str:
    body = '''
<article class="sheet">
  <p class="eyebrow"><a href="./">← Chronicle</a> · 30 December 2026 · Generation 5</p>
  <h1>The Builder, the Artist, and three desks</h1>
  <p style="font-size:20px;line-height:1.45;color:var(--ink);">In one night we replaced the 65-call Factory with a 6–8 call single-mind Builder, locked three AI harnesses into their own lanes, shipped the draggable Reading-Width line to every live lesson, and rebuilt this entire Backstage from scratch.</p>
  <div class="note">Status snapshot on 30/12: Contratos lessons are being finished by Claude using the new dedicated Artist pass (<code>artist.md</code>). Codex (Sol) completed lesson 04 and saved its checkpoint. Antigravity audited Contratos 01–03, audited Controle de Constitucionalidade's syllabus, hardened the own-harness guardrails, and rebuilt this Backstage + docs index.</div>

  <h2><span class="sn">§1</span>Why the Factory retired</h2>
  <p>The old pipeline took ~65 model calls and 9–14M tokens per lesson because dozens of small workers could not see the whole argument or each other. The Builder replaces that with one continuous writer reading real book pages, one <code>quote.py</code> verifier that never lets a model type quotations, and one blind reader seeing the finished rendered PNGs.</p>

  <h2><span class="sn">§2</span>What the first four Contratos drafts taught us</h2>
  <ul>
    <li><strong>Editions matter:</strong> the shelf manuals were older than the 2026/2 syllabus (Venosa 2017 vs. 26ª; Pereira 2014 vs. 26ª; Gomes 2007 vs. 28ª), pre-dating Lei 13.874/2019. Every rule now gets checked against compiled current law.</li>
    <li><strong>Drawings needed their own voice:</strong> the first Builder drafts averaged 900–2,100 words per figure, far behind the approved 220–460 word bar in Metodologia and Processo. Splitting out <code>artist.md</code> solves it directly.</li>
    <li><strong>Typography caught in the wild:</strong> Sol caught oversized 27px chapter openings in Contratos 04 and tuned them down to 20–22px with clearer semantic blue/orange marks.</li>
  </ul>

  <h2><span class="sn">§3</span>The Reading-Width line (#565) &amp; three desks</h2>
  <p>On the live site, PR <code>#565</code> shipped the draggable orange vertical line on desktop lessons (540–820px centered, light snap to the drafting grid, double-click reset). Behind the scenes, <code>mind.py</code> now walks the parent process tree first and refuses cross-harness calls with no bypass flag, keeping Claude, Codex (Sol), and Antigravity strictly on their own models.</p>

  <h2><span class="sn">§4</span>Why Backstage was consolidated</h2>
  <p>Backstage had grown to 44 generator scripts and overlapping pages (<code>workshop.html</code>, <code>line.html</code>, <code>planta.html</code>, <code>surfaces.html</code>, <code>rules.html</code>, <code>figures.html</code>, <code>pairs.html</code>). The new <code>tools/build_backstage.py</code> is a single fast stdlib script that scans live <code>courses/</code> HTML directly, keeps both tactile portals intact (the 4-cell secret cut and the <code>⌘⇧K</code> corner flip), adds a <code>⌘K</code> quick-jump palette, and removes Playwright from CI.</p>

  <nav class="nav3">
    <a href="2026-12-15-the-chair-and-the-sources.html">← The chair and the sources</a>
    <a href="./">All posts</a>
    <a href="../system.html">Inspect 30/12 system →</a>
  </nav>
</article>
'''
    return shell("The Builder, the Artist, and three desks · Chronicle · Backstage", body, 2)


def build_blog_index(blog_dir: Path) -> str:
    posts = []
    for p in sorted(blog_dir.glob("*.html"), reverse=True):
        if p.name == "index.html":
            continue
        raw = p.read_text(encoding="utf-8", errors="replace")
        tm = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
        title = strip_tags(tm.group(1)).split("·")[0].strip() if tm else p.stem
        dm = re.match(r"(\d{4}-\d{2}-\d{2})", p.name)
        date = dm.group(1) if dm else "—"
        tag = "stub / moved" if title.lower() == "moved" else ("gen 5" if date >= "2026-12-30" else "archive")
        posts.append((date, p.name, title, tag))

    items = "".join(
        f'<li><a href="{E(name)}"><span class="d">{E(date)}</span><span class="t">{E(title)}</span><span class="tag">{E(tag)}</span></a></li>'
        for date, name, title, tag in posts
    )
    body = f'''
<section class="bp-hero">
  <div class="bp-kicker"><span>Backstage · Chronicle</span><strong>{len(posts)} entries</strong></div>
  <h1>The build log.</h1>
  <p class="bp-dek">Informal engineering notes from every major milestone of <code>benecles.dev</code>. All historical posts are preserved untouched.</p>
</section>
<section class="bp-sec">
  <ul class="bp-post-list">{items}</ul>
</section>
'''
    return shell("Chronicle · Backstage · Ordenações Filipinas", body, 2)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=ROOT_DEFAULT)
    args = ap.parse_args()
    root = args.root.resolve()
    sys.path.insert(0, str(root))
    from tools.reading_time import reading_minutes

    bs = root / "backstage"
    courses_dir = root / "courses"
    courses_summary = []
    all_pages = []
    all_figs = []
    search_index = [
        {"title": "Blueprint Board", "kind": "page", "href": ""},
        {"title": "System · 30/12 Pipeline", "kind": "page", "href": "system.html"},
        {"title": "Stage 01 · Sources & Syllabus", "kind": "stage", "href": "stage-sources.html"},
        {"title": "Stage 02 · Shelf & Plan (how the shelf works)", "kind": "stage", "href": "stage-shelf.html"},
        {"title": "Stage 03 · Write & Quote", "kind": "stage", "href": "stage-write.html"},
        {"title": "Stage 04 · Draw (Artist pass)", "kind": "stage", "href": "stage-draw.html"},
        {"title": "Stage 05 · Verify & Ship", "kind": "stage", "href": "stage-verify.html"},
        {"title": "Design Dictionary & House Rules", "kind": "page", "href": "dictionary.html"},
        {"title": "Live Figure X-Ray", "kind": "page", "href": "archive.html"},
        {"title": "Generations (1–5)", "kind": "page", "href": "generations.html"},
        {"title": "Chronicle / Blog", "kind": "page", "href": "blog/"},
        {"title": "References", "kind": "page", "href": "references.html"},
    ]

    for slug, name, sub, note, gen, gen_label in COURSES_META:
        cdir = courses_dir / slug
        if not cdir.is_dir():
            continue
        html_files = sorted(cdir.glob("*.html"))
        pages = [scan_page(root, slug, p, reading_minutes) for p in html_files]
        real_pages = [p for p in pages if p["kind"] != "redirect"]
        non_idx = [p for p in real_pages if p["kind"] != "index"]
        redirects = [p for p in pages if p["kind"] == "redirect"]
        dens = [p["density"] for p in non_idx if p["density"] is not None]
        summary = {
            "slug": slug,
            "name": name,
            "sub": sub,
            "note": note,
            "gen": gen,
            "gen_label": gen_label,
            "page_count": len(real_pages),
            "lesson_count": sum(1 for p in real_pages if p["kind"] == "lesson"),
            "words": sum(p["words"] for p in real_pages),
            "minutes": sum(p["minutes"] for p in real_pages),
            "figs": sum(p["fig_count"] for p in real_pages),
            "quotes": sum(p["blockquotes"] for p in real_pages),
            "median_density": int(statistics.median(dens)) if dens else None,
        }
        courses_summary.append(summary)
        all_pages.extend(real_pages)
        search_index.append({"title": name, "kind": "course", "course": slug, "href": f"courses/{slug}/"})

        out_cdir = bs / "courses" / slug
        out_cdir.mkdir(parents=True, exist_ok=True)
        (out_cdir / "index.html").write_text(build_course_index(summary, real_pages), encoding="utf-8")

        # Include course-front diagrams in the live Figure X-Ray so totals match everywhere (704 = 704)
        for p in real_pages:
            if p["kind"] == "index":
                for f in p["figs"]:
                    all_figs.append({
                        "slug": slug,
                        "file": p["file"],
                        "page_title": f"{name} (course front)",
                        "aria": f["aria"],
                        "caption": f["caption"],
                        "does": f["does"],
                        "genre": f["genre"],
                        "viewBox": f["viewBox"],
                        "labels": f["labels"],
                    })

        for i, p in enumerate(non_idx):
            prev_p = non_idx[i - 1] if i > 0 else None
            next_p = non_idx[i + 1] if i + 1 < len(non_idx) else None
            (out_cdir / p["file"]).write_text(build_lesson_back(name, p, prev_p, next_p), encoding="utf-8")
            search_index.append({
                "title": f"{p['title']} ({p['file']})",
                "kind": name.split()[0],
                "course": slug,
                "href": f"courses/{slug}/{p['file']}",
            })
            for f in p["figs"]:
                all_figs.append({
                    "slug": slug,
                    "file": p["file"],
                    "page_title": p["title"],
                    "aria": f["aria"],
                    "caption": f["caption"],
                    "does": f["does"],
                    "genre": f["genre"],
                    "viewBox": f["viewBox"],
                    "labels": f["labels"],
                })

        for r in redirects:
            target = r["redirect_to"] or "index.html"
            write_redirect(out_cdir / r["file"], target, f"{name} · {target}", 3)

        # Legacy top-level course alias redirect (backstage/<slug>/index.html -> ../courses/<slug>/index.html)
        legacy_dir = bs / slug
        if legacy_dir.is_dir():
            write_redirect(legacy_dir / "index.html", f"../courses/{slug}/index.html", f"{name} blueprint", 2)

    # Core pages
    (bs / "index.html").write_text(build_index(courses_summary, all_pages), encoding="utf-8")
    (bs / "system.html").write_text(build_system(), encoding="utf-8")
    (bs / "stage-sources.html").write_text(build_stage_sources(), encoding="utf-8")
    (bs / "stage-shelf.html").write_text(build_stage_shelf(), encoding="utf-8")
    (bs / "stage-write.html").write_text(build_stage_write(), encoding="utf-8")
    (bs / "stage-draw.html").write_text(build_stage_draw(), encoding="utf-8")
    (bs / "stage-verify.html").write_text(build_stage_verify(), encoding="utf-8")
    (bs / "dictionary.html").write_text(build_dictionary(root), encoding="utf-8")
    (bs / "archive.html").write_text(build_archive(all_figs, courses_summary), encoding="utf-8")
    (bs / "generations.html").write_text(build_generations(), encoding="utf-8")

    # Blog: add new 30/12 entry & rebuild index (preserve all existing posts!)
    blog_dir = bs / "blog"
    blog_dir.mkdir(parents=True, exist_ok=True)
    (blog_dir / "2026-12-30-the-builder-and-three-desks.html").write_text(build_blog_post_1230(), encoding="utf-8")
    (blog_dir / "index.html").write_text(build_blog_index(blog_dir), encoding="utf-8")
    search_index.append({"title": "The Builder, the Artist, and three desks (30/12)", "kind": "blog", "href": "blog/2026-12-30-the-builder-and-three-desks.html"})

    # Redirects for overlapping retired blueprint pages
    for old_name, target, label in [
        ("workshop.html", "system.html", "System blueprint"),
        ("line.html", "system.html", "System blueprint"),
        ("planta.html", "system.html", "System blueprint"),
        ("surfaces.html", "system.html", "System blueprint"),
        ("rules.html", "dictionary.html", "Design dictionary"),
        ("figures.html", "archive.html", "Figure X-Ray"),
        ("pairs.html", "archive.html", "Figure X-Ray"),
    ]:
        write_redirect(bs / old_name, target, label, 1)

    (bs / "search-index.json").write_text(json.dumps(search_index, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"build_backstage: OK ({len(courses_summary)} courses, {len(all_pages)} pages, {len(all_figs)} figures, {len(search_index)} search items)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
