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
    ("controle-de-constitucionalidade", "Controle de Constitucionalidade", "DIR03027 · Prof. Marcelo Schenk Duque", "Slides + treaties · Gen 4/5"),
    ("direito-constitucional-i", "Direito Constitucional I", "UFRGS 2026/2", "Foundational lectures & cases"),
    ("direito-latino-americano", "Direito Latino-americano", "DIR03057 · UFRGS 2026/2", "Bilingual primary sources"),
    ("metodologia-juridica", "Metodologia Jurídica", "UFRGS 2026/2", "House bar · 55 min median · ~8 figs/lesson"),
    ("processo-civil-i", "Processo Civil I", "UFRGS 2026/2", "Full rebuild (#563) · 24 lessons"),
    ("teoria-do-delito", "Teoria do Delito", "DIR01199 · UFRGS 2026/2", "15 study units + supplements"),
    ("teoria-geral-dos-contratos", "Teoria Geral dos Contratos", "DIR02023 · Profa. Giovana Benetti", "Gen 5 Builder active (Codex/Claude)"),
]
META_MAP = {s: (n, c, note) for s, n, c, note in COURSES_META}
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
        ("01", "Sources", "Course.md · Drive.md", 108),
        ("02", "Shelf & Plan", "shelf.py · plan.py", 324),
        ("03", "Write & Quote", "writer.md · quote.py", 540),
        ("04", "Draw", "artist.md · pen.py", 756),
        ("05", "Verify & Ship", "reader · shot · CI", 972),
    ]
    parts = [
        '<svg viewBox="0 0 1080 230" role="img" aria-label="Five-stage lesson builder pipeline: Sources, Shelf and Plan, Write and Quote, Draw, Verify and Ship">',
        '<title>Five-stage lesson builder pipeline</title>',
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
    for num, label, sub, cx in stages:
        parts.append(
            f'<g><rect x="{cx-68}" y="62" width="136" height="92" fill="#1a4177" stroke="#f3f6fb" stroke-width="1.8"/>'
            f'<rect x="{cx-68}" y="62" width="136" height="24" fill="#0e284d" stroke="#f3f6fb" stroke-width="1.2"/>'
            f'<text x="{cx-58}" y="78" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="#ffd84a">{num}</text>'
            f'<text x="{cx}" y="112" text-anchor="middle" font-family="Archivo, sans-serif" font-size="16" font-weight="700" fill="#f3f6fb">{E(label)}</text>'
            f'<text x="{cx}" y="136" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#c9d6ea">{E(sub)}</text></g>'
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

    cards = []
    for c in courses:
        st, st_lbl = density_status(c["median_density"], c["figs"])
        pct = min(100, max(6, round(100 * 600 / max(c["median_density"] or 1200, 300))))
        cards.append(
            f'<article class="bp-card" data-course-card data-hay="{E((c["name"] + " " + c["slug"] + " " + c["sub"] + " " + c["note"]).lower())}">'
            '<div class="bp-card-head">'
            f'<div><h3><a href="courses/{E(c["slug"])}/">{E(c["name"])}</a></h3>'
            f'<p style="font-family:var(--mono);font-size:11.5px;color:var(--muted);margin-top:4px;">{E(c["sub"])}</p></div>'
            f'<span class="bp-pill {st}">{E(st_lbl)}</span></div>'
            f'<p>{E(c["note"])}</p>'
            '<div class="bp-card-metrics">'
            f'<div><span>Pages</span><b>{c["page_count"]}</b></div>'
            f'<div><span>Reading</span><b>{c["minutes"]/60:.1f} h</b></div>'
            f'<div><span>SVG Figs</span><b>{c["figs"]}</b></div>'
            '</div>'
            '<div class="bp-meter-wrap">'
            f'<div class="bp-meter-label"><span>Median density</span><span>{c["median_density"] or "—"} w/fig · target ≤600</span></div>'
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
    <h2><span class="sn">02</span>Live course blueprints</h2>
    <span class="meta">scanned directly from courses/</span>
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


def build_system() -> str:
    stages = [
        ("01", "Sources & Syllabus", "Before a single sentence is written", "Course.md & Drive.md",
         "Every course starts with its current UFRGS plano de ensino and a source audit table: listed | on disk | missing | unreadable scan. Exam papers are strictly quarantined so writers never see exam keys.",
         ["Disk first (corpus/, materials/, 130 Skydive books), then Drive (felipe.chaves account via drive.py).",
          "Edition mismatches are recorded honestly before writing (e.g., Venosa 17ª vs. 26ª; Pereira 18ª vs. 26ª).",
          "No live writing starts while a main syllabus reading is missing without explicit approval."]),
        ("02", "Shelf & Plan", "Clean text, printed pages, ordered promises", "shelf.py & plan.py",
         "Every source becomes clean indexed text with section IDs, printed page numbers, and a single course contents list. One planning call turns the syllabus into ordered lessons with questions, promises, and main readings.",
         ["Statute texts come from compiled Planalto files (CF/88, CC/2002, CDC, CPC/2015).",
          "Every library order carries both ID and section title so wrong pages cannot be delivered silently.",
          "plan.py is run once per course; subsequent stops resume cleanly from disk."]),
        ("03", "Write & Quote", "One mind, own voice, zero typed quotes", "write.py · writer.md · quote.py",
         "One continuous writer session reads its main reading and the course contents list, orders any extra sections it needs, and writes the full Portuguese lesson with quotation pointers instead of typed quotes.",
         ["quote.py inserts exact book text and rejects garbled OCR spans.",
          "Code measures author-report voice ('Pereira diz, Gomes diz'), capped at 7%.",
          "Today's rule comes first; history, critics, and exceptions follow clearly."]),
        ("04", "Draw", "Dedicated Artist pass with real case objects", "artist.md · pen.py",
         "Added 30/12 after Benecles noted fewer, plainer drawings in the first Builder drafts. A separate Artist pass sees the finished prose and draws one visual relation per hard passage — targeting 1 drawing every 220–600 words.",
         ["Hero (1084×400–460): one connected system with stage brackets and ruled strip — never side-by-side sketches.",
          "Small glosses (372 wide) alternate sides beside 2–4 paragraphs; wide figures (1084 wide) break long stretches.",
          "At least 3 shapes per label; blue (DIF) = rule/holding, terracotta (CONC) = stop/limit/exception."]),
        ("05", "Verify & Ship", "Fresh reader, geometry, CI, human yes", "reader · shot.swift · check_all.sh",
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
        f'<p>{E(s[4])}</p>'
        '<ul>' + "".join(f'<li>{E(b)}</li>' for b in s[5]) + '</ul></div>'
        for i, s in enumerate(stages)
    )

    body = f'''
<section class="bp-hero">
  <div class="bp-kicker"><span>Backstage · System Blueprint</span><strong>30/12 Architecture</strong></div>
  <h1>How books become lessons.</h1>
  <p class="bp-dek">The old Factory (65 calls, ~9–14M tokens per lesson, overlapping gates) is retired. This page replaces <code>workshop.html</code>, <code>line.html</code>, <code>planta.html</code>, and <code>surfaces.html</code> with one accurate blueprint of the 30/12 system.</p>
  <div class="bp-actions">
    <a class="bp-btn primary" href="dictionary.html">Design dictionary →</a>
    <a class="bp-btn" href="index.html">← Blueprint board</a>
  </div>
</section>

<section class="bp-sec">
  <div class="bp-sec-head">
    <h2><span class="sn">01</span>The 5-stage Builder pipeline</h2>
    <span class="meta">select a stage to inspect</span>
  </div>
  <figure class="bp-plate">
    {svg_pipeline()}
    <figcaption>Every arrow is a real artifact on disk. Exam papers never cross into Stage 02–04. Reader + geometry findings loop back before anything ships.</figcaption>
  </figure>
  <div class="bp-tabs" role="tablist" aria-label="Pipeline stages">{tabs_html}</div>
  {panels_html}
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
        {"title": "Design Dictionary & House Rules", "kind": "page", "href": "dictionary.html"},
        {"title": "Live Figure X-Ray", "kind": "page", "href": "archive.html"},
        {"title": "Generations (1–5)", "kind": "page", "href": "generations.html"},
        {"title": "Chronicle / Blog", "kind": "page", "href": "blog/"},
        {"title": "References", "kind": "page", "href": "references.html"},
    ]

    for slug, name, sub, note in COURSES_META:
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
