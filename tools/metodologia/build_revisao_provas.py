#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera courses/metodologia-juridica/revisao-provas.html a partir de tools/metodologia/revisao_data.json."""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = Path(__file__).resolve().parent / "revisao_data.json"
DOSSIE_DIR = Path(__file__).resolve().parent / "revisao_dossies"
COURSE_DIR = ROOT / "courses" / "metodologia-juridica"
OUT_PATH = ROOT / "courses" / "metodologia-juridica" / "revisao-provas.html"


STATS: dict = {}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def rich(text: str) -> str:
    escaped = esc(text)
    escaped = re.sub(
        r"\[\[([^\[\]|\n]+)\|([^\[\]|\n]+)\]\]",
        r'<span class="term" tabindex="0" data-def="\2" aria-description="\2">\1</span>',
        escaped,
    )
    return re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", escaped)


def paras_html(text: str) -> str:
    parts = [p.strip() for p in text.strip().split("\n\n") if p.strip()]
    return "\n".join(f"<p>{rich(p)}</p>" for p in parts)


def render_context(blocks: list[dict]) -> str:
    out = []
    for blk in blocks:
        head = blk.get("head", "").strip()
        ps = [p.strip() for p in blk.get("paragraphs", []) if p.strip()]
        p_html = "\n".join(f"<p>{rich(p)}</p>" for p in ps)
        h_html = f'<h5 class="rp-subhead">{rich(head)}</h5>\n' if head else ""
        out.append(f'<div class="rp-ctx-part">\n{h_html}{p_html}\n</div>')
    return "\n".join(out)


def render_options(options: dict, key: str) -> str:
    cards = []
    for letter in ("a", "b", "c", "d"):
        entry = options.get(letter)
        if not entry:
            continue
        is_key = letter == key
        cls = "rp-opt-card is-key" if is_key else "rp-opt-card"
        badge = "Correta" if is_key else "Incorreta"
        focus = entry.get("focus", "").strip()
        text = entry.get("text", "").strip()
        cards.append(
            f'<div class="{cls}">'
            f'<div class="rp-opt-head">'
            f'<span class="rp-opt-letter">Alternativa {letter})</span>'
            f'<span class="rp-opt-status">{badge}</span>'
            f'<span class="rp-opt-focus">{rich(focus)}</span>'
            f'</div>'
            f'{paras_html(text)}'
            f'</div>'
        )
    return "\n".join(cards)


def render_evidence(evidence: list[dict]) -> str:
    if not evidence:
        return ""
    items = []
    for ev in evidence:
        loc = ev.get("locator", "").strip()
        claim = ev.get("claim", "").strip()
        exact = ev.get("exact", "").strip()
        items.append(
            f'<li>'
            f'<p class="rp-ev-claim"><strong>{esc(loc)}</strong> — {rich(claim)}</p>'
            f'<blockquote class="rp-ev-quote">“{esc(exact)}”</blockquote>'
            f'</li>'
        )
    return (
        f'<details class="rp-ev">'
        f'<summary>Trechos literais conferidos nas fontes ({len(evidence)})</summary>'
        f'<ul class="rp-ev-list">\n' + "\n".join(items) + '\n</ul>'
        f'</details>'
    )


def _plain(text: str) -> str:
    return re.sub(r"\[\[([^\[\]|\n]+)\|[^\[\]|\n]+\]\]", r"\1", text)


def _href_ok(href: str) -> bool:
    page, _, anchor = href.partition("#")
    if not page or "://" in page or page.startswith("/"):
        return False
    fp = COURSE_DIR / page
    if not fp.is_file():
        return False
    return not anchor or f'id="{anchor}"' in fp.read_text(encoding="utf-8")


def load_dossie(qid: str):
    path = DOSSIE_DIR / (qid.replace("-q", "-") + ".json")
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def dossie_words(d: dict) -> int:
    parts = [d.get("thesis", ""), d.get("prompt", ""), d.get("variation", ""), d.get("turn", "")]
    parts += d.get("essay", []) + d.get("sources", [])
    for b in d.get("context", []):
        parts += [b.get("head", "")] + b.get("paragraphs", [])
    for o in d.get("options", {}).values():
        parts += [o.get("focus", ""), o.get("text", "")]
    return len(_plain(" ".join(x for x in parts if x)).split())


def render_dossie(qid: str, title: str, key: str) -> tuple[str, int]:
    d = load_dossie(qid)
    if not d:
        return "", 0
    words = dossie_words(d)
    minutes = max(1, round(words / 200))
    out = [
        f'<details class="rp-dossie" id="{qid}-dossie">',
        f'<summary>Aprofundamento · {esc(title)} <span class="rp-dossie-time">≈ {minutes} min de leitura</span></summary>',
        '<div class="rp-dossie-body">',
    ]
    if d.get("thesis", "").strip():
        out.append(f'<div class="rp-dossie-lead">{paras_html(d["thesis"])}</div>')
    ctx = [b for b in d.get("context", []) if b.get("head") or b.get("paragraphs")]
    for i, b in enumerate(ctx, 1):
        out.append(f'<h4 id="{qid}-ctx-{i}">{rich(b.get("head", "").strip())}</h4>')
        out.extend(f"<p>{rich(p.strip())}</p>" for p in b.get("paragraphs", []) if p.strip())
    opts = d.get("options", {})
    if opts:
        out.append(f'<h4 id="{qid}-alternativas">As quatro alternativas</h4>')
        for letter in "abcd":
            o = opts.get(letter)
            if not o:
                continue
            tail = ""
            if letter == key:
                tail = " <em>(gabarito)</em>"
            elif o.get("wrong"):
                tail = " <em>(alternativa incorreta)</em>"
            if isinstance(o.get("wrong"), str) and o["wrong"].strip():
                tail = f' <em>({rich(o["wrong"].strip())})</em>'
            out.append(
                f'<p><strong>{letter}) {rich(o.get("focus", "").strip())}.</strong> '
                f'{rich(o.get("text", "").strip())}{tail}</p>'
            )
    if d.get("prompt") or d.get("essay"):
        out.append(f'<h4 id="{qid}-discursiva">Para a prova discursiva</h4>')
        if d.get("prompt"):
            out.append(f'<p class="rp-dossie-prompt"><em>{rich(d["prompt"].strip())}</em></p>')
        out.extend(f"<p>{rich(p.strip())}</p>" for p in d.get("essay", []) if p.strip())
    if d.get("variation") or d.get("turn"):
        out.append(f'<h4 id="{qid}-variacao">Variação</h4>')
        if d.get("variation"):
            out.append(f'<p class="rp-dossie-prompt"><em>{rich(d["variation"].strip())}</em></p>')
        if d.get("turn"):
            out.append(paras_html(d["turn"]))
    srcs = [x for x in d.get("sources", []) if x.strip()]
    links = [l for l in d.get("links", []) if _href_ok(l.get("href", ""))]
    if srcs or links:
        out.append(f'<h4 id="{qid}-leituras">Leituras</h4>')
        if srcs:
            out.append("<ul>" + "".join(f"<li>{rich(x.strip())}</li>" for x in srcs) + "</ul>")
        if links:
            out.append("<ul>" + "".join(
                f'<li><a href="{esc(l["href"])}">{esc(l["label"])}</a></li>' for l in links) + "</ul>")
    out.append("</div></details>")
    return "\n".join(out), words


def render_question(q: dict) -> str:
    qid = q["id"]
    tag = f"{q['exam']} · Questão {q['num']}"
    aula_href = f"aula-{q['aula']}.html"

    opts_li = []
    for letter in ("a", "b", "c", "d"):
        opts_li.append(
            f'<li><button type="button" data-opt="{letter}">'
            f'<span class="l">{letter})</span>'
            f'<span>{esc(q["opts"][letter])}</span>'
            f'</button></li>'
        )
    opts_html = "".join(opts_li)

    qt = q["quote"]
    ctx_html = render_context(q["context"])
    opt_cards_html = render_options(q["options"], q["key"])
    essay_html = "\n".join(f"<p>{rich(p.strip())}</p>" for p in q["essay"] if p.strip())
    sources_html = "\n".join(f"<li>{rich(s.strip())}</li>" for s in q.get("sources", []) if s.strip())

    links_parts = [f'<a class="rp-chip" href="{aula_href}">Aula {q["aula"]} · {esc(q["aula_title"])}</a>']
    for lk in q.get("links", []):
        links_parts.append(f'<a class="rp-chip" href="{esc(lk["href"])}">{esc(lk["label"])} →</a>')
    links_html = "\n".join(links_parts)

    ev_html = render_evidence(q.get("evidence", []))
    dossie_html, dossie_n = render_dossie(qid, q["title"], q["key"])
    STATS[qid] = dossie_n

    return f"""<section class="rp-item" id="{qid}" aria-labelledby="{qid}-h">
  <header class="rp-item-head">
    <div class="rp-item-meta">
      <span class="rp-badge">{esc(tag)}</span>
      <span class="rp-src">{esc(q["source_ref"])}</span>
    </div>
    <a class="rp-aula-link" href="{aula_href}">Aula {q["aula"]} · {esc(q["aula_title"])} ↗</a>
  </header>
  <h3 class="rp-topic" id="{qid}-h">{esc(q["title"])}</h3>

  <article class="xq" id="{qid}-quiz" data-key="{q["key"]}">
    <p class="xq-src">Enunciado original de prova · Gabarito da prova corrigida ao responder</p>
    <p class="xq-q">{esc(q["enunciado"])}</p>
    <ol class="xq-opts">{opts_html}</ol>
    <div class="xq-ground"><div><p class="xq-verdict" aria-live="polite"></p><h4>Gabarito comentado · letra {q["key"].upper()}</h4><p>{rich(q["ground"])}</p></div></div>
  </article>

  <div class="rp-dossier">
    <aside class="fonte rp-fonte">
      <blockquote><p>“{esc(qt["text"])}”</p></blockquote>
      <footer><span>{esc(qt["author"])}</span><span class="loc">{esc(qt["loc"])}</span></footer>
    </aside>

    <div class="rp-thesis">
      <h4>Tese central</h4>
      {paras_html(q["thesis"])}
    </div>

    <div class="rp-block">
      <h4>1. Contexto histórico, doutrinário e personagens</h4>
      {ctx_html}
    </div>

    <div class="rp-block">
      <h4>2. Análise das quatro alternativas (a–d)</h4>
      <div class="rp-opts-grid">
        {opt_cards_html}
      </div>
    </div>

    <div class="rp-block rp-essay">
      <h4>3. Resposta discursiva modelo (recuperação)</h4>
      <p class="rp-prompt"><strong>Pergunta-guia:</strong> {rich(q["prompt"])}</p>
      {essay_html}
    </div>

    <div class="rp-block rp-turn">
      <h4>4. Se a prova variar o ângulo</h4>
      <p class="rp-prompt"><strong>Variação possível:</strong> {rich(q["variation"])}</p>
      {paras_html(q["turn"])}
    </div>

    <div class="rp-block rp-refs">
      <h4>Fontes e trechos de apoio</h4>
      <ul class="rp-sources">
        {sources_html}
      </ul>
      <div class="rp-chips">
        {links_html}
      </div>
      {ev_html}
    </div>
  </div>
{dossie_html}
</section>"""


def render_index_col(items: list[dict]) -> str:
    rows = []
    for q in items:
        rows.append(
            f'<li><a href="#{q["id"]}"><span class="rp-ix-n">Q{q["num"]}</span>'
            f'<span class="rp-ix-t">{esc(q["title"])}</span>'
            f'<span class="rp-ix-a">Aula {q["aula"]} · {q["key"].upper()}</span></a></li>'
        )
    return "\n".join(rows)


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    p1_items = data["p1"]
    p2_items = data["p2"]

    p1_cards = "\n\n".join(render_question(q) for q in p1_items)
    p2_cards = "\n\n".join(render_question(q) for q in p2_items)
    p1_idx = render_index_col(p1_items)
    p2_idx = render_index_col(p2_items)

    doc = f"""<!doctype html>
<html lang="pt-BR">
<head>
<script src="../../assets/turn.js"></script>
<script src="../../assets/theme-toggle.js"></script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Revisão das Provas (P1 e P2) · Metodologia Jurídica</title>
<meta name="description" content="As 20 questões originais da P1 e da P2 de Metodologia Jurídica (UFRGS 2026/2), com gabarito comentado, citações literais das leituras do semestre, análise de todas as alternativas, dissertação modelo e variações para a recuperação.">
<link rel="stylesheet" href="assets/curso.css">
<link rel="stylesheet" href="../../assets/casa.css">
<script src="assets/curso.js" defer></script>
<script src="../../assets/casa.js" defer></script>
<style>
.rp-hero{{max-width:980px;margin:0 auto;padding:20px clamp(16px,4vw,48px) 18px}}
.rp-hero h1{{font:800 clamp(30px,4.4vw,52px)/1.04 var(--sans);letter-spacing:-.035em;margin:18px 0 14px;max-width:22ch}}
.rp-hero .deck{{font:400 clamp(18px,1.8vw,21px)/1.5 var(--serif);max-width:64ch;color:var(--ink-2);margin:0 0 24px}}
.rp-main{{max-width:980px;margin:0 auto;padding:12px clamp(16px,4vw,48px) 72px}}
.rp-jump{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin:18px 0 28px}}
.rp-jump-card{{border:1.5px solid var(--ink);background:var(--paper);padding:18px 20px}}
.rp-jump-card h2{{font:700 18px/1.25 var(--sans);margin:0 0 4px}}
.rp-jump-sub{{font:11px/1.4 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--ink-2);margin:0 0 14px}}
.rp-ix{{list-style:none;margin:0;padding:0;border-top:1px solid var(--rule)}}
.rp-ix li{{border-bottom:1px solid var(--rule)}}
.rp-ix a{{display:grid;grid-template-columns:38px minmax(0,1fr) auto;gap:8px 10px;align-items:baseline;padding:8px 4px;text-decoration:none;color:var(--ink);font:400 14.5px/1.35 var(--serif)}}
.rp-ix a:hover .rp-ix-t{{text-decoration:underline;text-underline-offset:3px}}
.rp-ix-n{{font:600 11px/1.2 var(--mono);color:var(--conc);letter-spacing:.05em}}
.rp-ix-a{{font:10.5px/1.2 var(--mono);color:var(--ink-2);white-space:nowrap}}
.rp-tools{{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:8px 0 34px;padding:12px 16px;border:1px solid var(--rule);background:var(--paper-2)}}
.rp-btn{{appearance:none;border:1.5px solid var(--ink);background:var(--paper);color:var(--ink);padding:8px 14px;font:600 12px/1.2 var(--mono);letter-spacing:.05em;text-transform:uppercase;cursor:pointer;text-decoration:none}}
.rp-btn:hover{{background:var(--ink);color:var(--paper)}}
.rp-btn-note{{margin-left:auto;font:400 14px/1.4 var(--serif);color:var(--ink-2)}}
.rp-part-head{{margin:48px 0 26px;padding:24px 0 12px;border-top:2.5px solid var(--ink)}}
.rp-part-head .num{{font:700 12px/1.2 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--conc);display:block;margin-bottom:6px}}
.rp-part-head h2{{font:750 clamp(26px,3.2vw,36px)/1.12 var(--sans);letter-spacing:-.025em;margin:0 0 8px}}
.rp-part-head p{{font:400 18px/1.55 var(--serif);color:var(--ink-2);margin:0;max-width:64ch}}
.rp-item{{margin:0 0 58px;padding:28px 30px 30px;border:1.5px solid var(--ink);background:var(--paper);box-shadow:5px 5px 0 var(--grid-major)}}
.rp-item-head{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px 16px;padding-bottom:12px;border-bottom:1px solid var(--rule)}}
.rp-item-meta{{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px}}
.rp-badge{{display:inline-block;padding:3px 9px;background:var(--ink);color:var(--paper);font:600 11px/1.2 var(--mono);letter-spacing:.07em;text-transform:uppercase}}
.rp-src{{font:500 11.5px/1.3 var(--mono);color:var(--ink-2)}}
.rp-aula-link{{font:600 12px/1.3 var(--mono);letter-spacing:.04em;text-transform:uppercase;color:var(--dif);text-decoration:underline;text-underline-offset:3px}}
.rp-topic{{font:700 clamp(20px,2.2vw,26px)/1.25 var(--sans);letter-spacing:-.02em;margin:16px 0 16px}}
.rp-item .xq{{margin:0 0 24px;max-width:none}}
.rp-item .xq .xq-q{{font:600 18.5px/1.45 var(--serif);color:var(--ink)}}
.rp-dossier{{display:flex;flex-direction:column;gap:24px;border-top:1.5px solid var(--ink);padding-top:24px}}
.rp-fonte{{margin:0;padding:14px 18px;border-left:3px solid var(--dif);background:var(--paper-2)}}
.rp-fonte blockquote{{margin:0 0 8px;padding:0}}
.rp-fonte blockquote p{{margin:0;font:italic 400 17.5px/1.55 var(--serif);color:var(--ink)}}
.rp-fonte footer{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;font:500 11px/1.3 var(--mono);letter-spacing:.05em;text-transform:uppercase;color:var(--ink-2)}}
.rp-thesis{{padding:16px 18px;border-left:3px solid var(--ink);background:var(--paper-2)}}
.rp-thesis h4,.rp-block h4{{font:700 12.5px/1.3 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--ink);margin:0 0 10px}}
.rp-thesis p,.rp-block p{{font:400 18px/1.66 var(--serif);margin:0 0 12px;color:var(--ink)}}
.rp-thesis p:last-child,.rp-block p:last-child{{margin-bottom:0}}
.rp-ctx-part{{margin:0 0 18px}}
.rp-ctx-part:last-child{{margin-bottom:0}}
.rp-subhead{{font:700 18px/1.3 var(--sans);letter-spacing:-.01em;color:var(--ink);margin:0 0 8px}}
.rp-opts-grid{{display:flex;flex-direction:column;gap:14px}}
.rp-opt-card{{padding:15px 18px;border:1px solid var(--rule);border-left:3px solid var(--conc);background:var(--paper)}}
.rp-opt-card.is-key{{border-left-color:var(--dif);background:var(--dif-wash)}}
.rp-opt-head{{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 12px;margin:0 0 8px}}
.rp-opt-letter{{font:700 12px/1.2 var(--mono);text-transform:uppercase;color:var(--conc)}}
.rp-opt-card.is-key .rp-opt-letter{{color:var(--dif)}}
.rp-opt-status{{font:600 10.5px/1.2 var(--mono);text-transform:uppercase;letter-spacing:.06em;padding:2px 6px;border:1px solid currentColor;color:var(--conc)}}
.rp-opt-card.is-key .rp-opt-status{{color:var(--dif)}}
.rp-opt-focus{{font:600 16px/1.3 var(--sans);color:var(--ink)}}
.rp-opt-card p{{font:400 17px/1.62 var(--serif)}}
.rp-essay{{padding:20px 22px;border:1px solid var(--rule);background:var(--paper-2)}}
.rp-essay h4{{color:var(--conc)}}
.rp-turn{{padding:18px 20px;border-left:3px solid var(--dif);background:var(--paper-2)}}
.rp-turn h4{{color:var(--dif)}}
.rp-prompt{{padding-bottom:10px;border-bottom:1px solid var(--rule);margin-bottom:14px!important}}
.rp-refs{{padding-top:16px;border-top:1px solid var(--rule)}}
.rp-sources{{margin:0 0 14px;padding-left:20px;display:flex;flex-direction:column;gap:6px}}
.rp-sources li{{font:400 15.5px/1.5 var(--serif);color:var(--ink-2)}}
.rp-chips{{display:flex;flex-wrap:wrap;gap:8px 10px;margin:0 0 14px}}
.rp-chip{{display:inline-block;padding:6px 11px;border:1px solid var(--ink);background:var(--paper);color:var(--dif);font:600 11.5px/1.25 var(--mono);letter-spacing:.03em;text-decoration:none}}
.rp-chip:hover{{background:var(--dif-wash);text-decoration:underline;text-underline-offset:3px}}
.rp-ev{{margin-top:8px;border:1px solid var(--rule);background:var(--paper)}}
.rp-ev summary{{cursor:pointer;padding:10px 14px;font:600 12px/1.3 var(--mono);letter-spacing:.05em;text-transform:uppercase;color:var(--ink-2)}}
.rp-ev[open] summary{{border-bottom:1px solid var(--rule);color:var(--ink)}}
.rp-ev-list{{list-style:none;margin:0;padding:14px 16px;display:flex;flex-direction:column;gap:12px}}
.rp-ev-list li{{padding-bottom:10px;border-bottom:1px solid var(--rule)}}
.rp-ev-list li:last-child{{padding-bottom:0;border-bottom:0}}
.rp-ev-claim{{font:400 15px/1.45 var(--serif)!important;color:var(--ink-2)!important;margin:0 0 6px!important}}
.rp-ev-quote{{margin:0;padding-left:12px;border-left:2px solid var(--dif);font:italic 400 15.5px/1.5 var(--serif);color:var(--ink)}}
.rp-dossie{{margin:24px 0 0;border:1.5px solid var(--ink);background:var(--paper)}}
.rp-dossie>summary{{cursor:pointer;padding:12px 16px;font:700 13px/1.35 var(--mono);letter-spacing:.05em;text-transform:uppercase;color:var(--ink);background:var(--paper-2)}}
.rp-dossie[open]>summary{{border-bottom:1.5px solid var(--ink)}}
.rp-dossie-time{{font-weight:500;color:var(--ink-2);white-space:nowrap}}
.rp-dossie-body{{max-width:68ch;margin:0 auto;padding:20px clamp(14px,3vw,28px) 26px}}
.rp-dossie-body p{{font:400 18px/1.7 var(--serif);margin:0 0 14px;color:var(--ink);overflow-wrap:anywhere}}
.rp-dossie-lead p{{font:400 20px/1.6 var(--serif);color:var(--ink)}}
.rp-dossie-body h4{{font:700 18px/1.3 var(--sans);letter-spacing:-.01em;color:var(--ink);margin:28px 0 10px;scroll-margin-top:72px}}
.rp-dossie-body ul{{margin:0 0 14px;padding-left:20px}}
.rp-dossie-body li{{font:400 16px/1.55 var(--serif);color:var(--ink-2);margin-bottom:6px;overflow-wrap:anywhere}}
.rp-dossie-body a{{color:var(--dif)}}
.rp-dossie-prompt{{padding-left:12px;border-left:2px solid var(--rule)}}
.of-prog{{background:var(--conc)!important;height:3px!important}}
:root[data-theme="dark"] .rp-item{{box-shadow:5px 5px 0 #0b0d11}}
@media (max-width:760px) and (orientation:portrait){{
  .rp-jump{{grid-template-columns:1fr}}
  .rp-item{{padding:18px 16px 20px}}
  .rp-essay,.rp-turn{{padding:14px 14px}}
  .rp-btn-note{{margin-left:0}}
  .rp-ix a{{grid-template-columns:34px minmax(0,1fr);gap:2px 8px}}
  .rp-ix-a{{grid-column:2}}
}}
@media print{{
  .rp-tools,.rp-jump{{display:none}}
  .rp-dossie>summary{{break-after:avoid}}
  .rp-item{{box-shadow:none;break-inside:auto;border:1px solid #888}}
  .xq-ground{{display:block!important}}
}}
</style>
</head>
<body>
<nav class="topbar">
  <a href="index.html">← Metodologia Jurídica</a>
  <span>Revisão das Provas · P1 e P2 (2026/2)</span>
  <button class="theme-toggle" type="button" aria-pressed="false" title="Alternar modo noite"><span class="tt-track" aria-hidden="true"><span class="tt-knob"></span></span><span class="tt-label">Modo noite</span></button>
</nav>

<header class="hero rp-hero">
  <div class="kicker label"><span>UFRGS · DIR03044</span><span>Turma A · 2026/2</span><span>Prof. Alfredo de J. Flores</span></div>
  <h1>Revisão das provas (P1 e P2)</h1>
  <p class="deck">Todas as 20 questões originais aplicadas no semestre, com enunciado e alternativas a–d para testar sua resposta e um dossiê completo por questão — citações literais das leituras do Moodle 2026/2, contexto histórico e personagens, exame das quatro alternativas, dissertação modelo e variações para a recuperação. Para memorizar em cerca de uma hora, use a <a href="revisao-rapida.html">revisão rápida</a> (resposta curta e três pontos por questão).</p>
  <div class="titleblock label" role="list">
    <div role="listitem">Provas cobertas<b>P1 (22/09/2026) · P2 (08/12/2026)</b></div>
    <div role="listitem">Questões<b>20 oficiais comentadas</b></div>
    <div role="listitem">Base<b>Leituras Moodle 2026/2</b></div>
    <div role="listitem">Uso na recuperação<b>Simulado + dossiê discursivo</b></div>
  </div>
</header>

<main class="rp-main">
  <section class="rp-jump" aria-label="Índice rápido das 20 questões">
    <div class="rp-jump-card">
      <h2>P1 · 22/09/2026 (Aulas 01–06)</h2>
      <p class="rp-jump-sub">Tradição do direito comum, Índias, casuísmo e Solórzano</p>
      <ol class="rp-ix">
        {p1_idx}
      </ol>
    </div>
    <div class="rp-jump-card">
      <h2>P2 · 08/12/2026 (Aulas 07–15)</h2>
      <p class="rp-jump-sub">Costume, sistema, Pombal, Savigny, ensino jurídico e Cirne Lima</p>
      <ol class="rp-ix">
        {p2_idx}
      </ol>
    </div>
  </section>

  <div class="rp-tools">
    <a class="rp-btn" href="#sec-p1">Ir para P1</a>
    <a class="rp-btn" href="#sec-p2">Ir para P2</a>
    <button type="button" class="rp-btn" id="rp-reveal-all">Mostrar todos os gabaritos nos testes</button>
    <button type="button" class="rp-btn" id="rp-open-dossies" aria-pressed="false">Abrir todos os aprofundamentos</button>
    <span class="rp-btn-note">Os dossiês completos e dissertações modelo permanecem abertos abaixo de cada questão.</span>
  </div>

  <section id="sec-p1" aria-labelledby="sec-p1-title">
    <header class="rp-part-head">
      <span class="num">Primeira Prova · 22/09/2026 · Questões 01–10</span>
      <h2 id="sec-p1-title">P1 · Direito comum, Portugal e Índias Ocidentais</h2>
      <p>Questões 01 a 10 da P1 sobre glosadores e comentadores, mimetismo e hispanização em Portugal, literatura normativa pragmática, casuísmo castelhano-indiano, Mogrovejo, Toledo e Solórzano Pereira.</p>
    </header>
    {p1_cards}
  </section>

  <section id="sec-p2" aria-labelledby="sec-p2-title">
    <header class="rp-part-head">
      <span class="num">Segunda Prova · 08/12/2026 · Questões 01–10</span>
      <h2 id="sec-p2-title">P2 · Costume, sistema, reformas pombalinas, Savigny e Brasil</h2>
      <p>Questões 01 a 10 da P2 sobre F. Gény e o costume indígena em Tau, ascensão da ideia de sistema desde Roma, reformas de Pombal e Lei da Boa Razão em Portugal e no Brasil, Savigny contra Bártolo/codificação, Visconde da Cachoeira e Ruy Cirne Lima.</p>
    </header>
    {p2_cards}
  </section>

  <nav class="endnav" aria-label="Navegação do curso">
    <a href="index.html"><span>← Índice do curso</span>Metodologia Jurídica (15 aulas)</a>
    <a href="exames-palestras.html" style="text-align:right"><span>Material complementar →</span>Palestras indicadas no Moodle</a>
  </nav>
</main>

<script>
(() => {{
  const btn = document.getElementById('rp-reveal-all');
  if (!btn) return;
  let shown = false;
  btn.addEventListener('click', () => {{
    shown = !shown;
    document.querySelectorAll('.rp-item .xq').forEach(q => {{
      const key = q.getAttribute('data-key');
      const opts = q.querySelectorAll('.xq-opts button[data-opt]');
      const verdict = q.querySelector('.xq-verdict');
      if (shown) {{
        q.classList.add('open', 'done');
        opts.forEach(o => {{
          const isKey = o.getAttribute('data-opt') === key;
          o.classList.toggle('key', isKey);
          o.classList.remove('miss');
          o.setAttribute('aria-pressed', String(isKey));
        }});
        if (verdict) verdict.textContent = 'Gabarito da prova corrigida: ' + key + '.';
      }} else {{
        q.classList.remove('open', 'done');
        opts.forEach(o => {{
          o.classList.remove('key', 'miss');
          o.setAttribute('aria-pressed', 'false');
        }});
        if (verdict) verdict.textContent = '';
      }}
    }});
    btn.textContent = shown ? 'Ocultar todos os gabaritos nos testes' : 'Mostrar todos os gabaritos nos testes';
  }});
}})();
</script>
<script>
(() => {{
  const btn = document.getElementById('rp-open-dossies');
  if (!btn) return;
  let open = false;
  btn.addEventListener('click', () => {{
    open = !open;
    document.querySelectorAll('details.rp-dossie').forEach(d => {{ d.open = open; }});
    btn.setAttribute('aria-pressed', String(open));
    btn.textContent = open ? 'Fechar todos os aprofundamentos' : 'Abrir todos os aprofundamentos';
  }});
}})();
</script>
<script src="../../assets/offline.js" defer></script>
<script src="../../assets/highlight.js" defer></script>
<script src="../../assets/highlight-panel.js" defer></script>
</body>
</html>
"""
    OUT_PATH.write_text(doc, encoding="utf-8")
    if STATS:
        print("dossier words:", min(STATS.values()), "-", max(STATS.values()))
    print(f"Wrote {OUT_PATH}: {len(doc.encode('utf-8'))} bytes, {len(doc.split())} words")


if __name__ == "__main__":
    main()
