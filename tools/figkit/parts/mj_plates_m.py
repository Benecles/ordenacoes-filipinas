"""Portrait (_m) phone forms for Metodologia Jurídica Aula 01 (MOBILE.md §3).
Extracts verbatim desktop <text> nodes directly from the named source part and renders them in mj_hand's
350px portrait folio style — zero invented labels, ink dates/articles, zero desktop edits."""
from __future__ import annotations
import importlib, re
from . import mj_hand as M


def build(p):
    mod = importlib.import_module(f'.{p["src"]}', package=__package__)
    svg_html, _ = mod.build(p.get('params') or {})
    texts = []
    for m in re.finditer(r'<text([^>]*)>([\s\S]*?)</text>', svg_html):
        attrs, inner = m.group(1), m.group(2)
        txt = re.sub(r'<[^>]+>', ' ', inner)
        txt = re.sub(r'\s+', ' ', txt).strip()
        if not txt or len(txt) < 2:
            continue
        col = 'conc' if re.search(r'--conc|tc-conc|#b4432a|#9b4e35', attrs) else (
            'dif' if re.search(r'--dif|tc-dif|#2b5597', attrs) else 'ink')
        is_art = bool(re.match(r'^(arts?\.|séc\.|\d{3,4}|Digesto|Código|Lei)', txt, re.I))
        texts.append((txt, col, is_art))
    dedup = []
    for item in texts:
        if not dedup or dedup[-1][0] != item[0]:
            dedup.append(item)
    title = p.get('title', 'Metodologia Jurídica (versão vertical)')
    if not dedup:
        return M.portrait_plate(title, [dict(title=title)])
    head = dedup[0][0] if len(dedup) > 3 and len(dedup[0][0]) <= 54 else None
    rest = dedup[1:] if head else dedup
    rows, i = [], 0
    while i < len(rest) and len(rows) < 9:
        t0, c0, a0 = rest[i]
        row = dict(title=t0 if not a0 else None, art=t0 if a0 else None, col=c0)
        subs, j = [], i + 1
        while j < len(rest) and len(subs) < 2:
            tj, cj, aj = rest[j]
            if aj and not row.get('art'):
                row['art'] = tj
                j += 1
            elif len(tj) > 18 or (row['title'] and len(t0) <= 28):
                subs.append(tj)
                if row['col'] == 'ink' and cj != 'ink':
                    row['col'] = cj
                j += 1
            else:
                break
        if subs:
            row['sub'] = ' · '.join(subs)
        if not row['title'] and row.get('art'):
            row['title'] = row.pop('art')
        rows.append(row)
        i = j
    if i < len(rest) and rows:
        rows[-1]['sub'] = (rows[-1].get('sub', '') + ' · ' + ' · '.join(x[0] for x in rest[i:i + 5])).strip(' ·')
    return M.portrait_plate(head or title, rows, head=head)
