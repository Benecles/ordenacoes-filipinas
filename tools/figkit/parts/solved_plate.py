"""Render solved_plate JSON assets (output by work/compiler/layout_solve.mjs) inside shell pages."""
from __future__ import annotations

import html
import json
from pathlib import Path

R = Path(__file__).resolve().parents[3]
DATA_DIR = R / "tools/figkit/data"


def build(params: dict) -> tuple[str, list]:
    src = params.get("src") or ""
    p = DATA_DIR / src
    if not p.is_file():
        raise FileNotFoundError(f"solved_plate data missing: {p}")
    d = json.loads(p.read_text(encoding="utf-8"))

    genre = d.get("genre") or "objeto"
    if genre not in ("objeto", "medida"):
        genre = "objeto"
    does = html.escape(d.get("does") or f"observar · o leitor percorre {d.get('title', 'a figura')} → identifica sua estrutura", quote=True)
    caption = html.escape(d.get("caption") or d.get("title") or "", quote=False)
    title_attr = html.escape(d.get("title") or "", quote=True)

    d_vb = " ".join(str(x) for x in d["desktop_vb"])
    m_vb = " ".join(str(x) for x in d["mobile_vb"])
    art = d["art_svg"]
    labels = d["desktop_labels_svg"]

    pins_html = "".join(
        f'<span class="sp-pin" style="left:{item["left_pct"]}%;top:{item["top_pct"]}%">{item["num"]}</span>'
        for item in d["mobile_items"]
    )
    legend_html = "".join(
        f'<li class="sp-leg-item"><span class="sp-leg-num">{item["num"]}</span>'
        f'<div class="sp-leg-body"><span class="sp-leg-title">{html.escape(item["text"], quote=False)}</span>'
        f'<span class="sp-leg-sub">{html.escape(item["subtext"], quote=False)}</span></div></li>'
        for item in d["mobile_items"]
    )

    markup = (
        f'<figure class="plate solved-plate" data-genre="{genre}" data-does="{does}" data-mobile="redraw" aria-label="{title_attr}">'
        f'<svg class="d-only sp-svg" viewBox="{d_vb}" xmlns="http://www.w3.org/2000/svg">'
        f'{art}<g class="sp-labels">{labels}</g></svg>'
        f'<div class="m-only sp-mobile">'
        f'<div class="sp-m-stage">'
        f'<svg class="sp-svg-m" viewBox="{m_vb}" xmlns="http://www.w3.org/2000/svg">{art}</svg>'
        f'<div class="sp-pins" aria-hidden="true">{pins_html}</div>'
        f'</div>'
        f'<ol class="sp-legend">{legend_html}</ol>'
        f'</div>'
        f'<figcaption>{caption}</figcaption>'
        f'</figure>'
    )
    return markup, []
