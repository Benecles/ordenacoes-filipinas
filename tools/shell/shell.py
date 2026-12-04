#!/usr/bin/env python3
"""The page shell: every reader page's locked frame, generated, so nobody (model or human) writes it again.

  python3 tools/shell/shell.py build            # render every source in tools/shell/src/ to its page
  python3 tools/shell/shell.py check            # fail if any page differs from its source + frame (a hand edit)

A source is `tools/shell/src/<site path>.html`: a front-matter comment, then the page's free part (its own <style>,
its content, its own <script>). The frame (head, fonts and house stylesheets, the paper-and-grid background, the top
bar with the night toggle, the reader scripts the offline build would inject) comes from here and nowhere else.

    <!--shell
    course: processo-civil-i
    title: Porquês · amostra para a Aula 01
    bar: Amostra · Aula 01 · Petição inicial, demanda e emenda
    -->
    <style>…</style>
    <div class="wrap">…</div>
    <script>…</script>

Locked: everything this file writes. Free: everything in the source. Dials live in the source as CSS custom
properties of the house (`--col`, accents), within the ranges in the workshop's HOUSE.md.
"""
import html, re, sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R))
from tools import lesson_check
from tools.reading_time import reading_minutes

SRC = Path(__file__).resolve().parent / 'src'
COURSE_NAMES = {'processo-civil-i': 'Processo Civil I-a', 'metodologia-juridica': 'Metodologia Jurídica', 'teoria-geral-dos-contratos': 'Teoria Geral dos Contratos'}


def meta_of(text):
    m = re.match(r'\s*<!--shell\n(.*?)\n-->\n', text, re.S)
    if not m:
        raise SystemExit('source lacks a <!--shell … --> header')
    meta = dict(l.split(':', 1) for l in m.group(1).splitlines() if ':' in l)
    return {k.strip(): v.strip() for k, v in meta.items()}, text[m.end():]


# ── The visual gate (chairman 03/11 "not instruments"; HOUSE v3, 13/11). Every visual (figure, svg, canvas, stage)
# declares data-genre and an honest data-does "verbo · o leitor <ação> → <o que a página responde>", and the gate
# checks the genre against the markup it was cast into, so the line describes what the figure really does:
#   mapa        controls and trace hooks (data-thread / data-fio / data-lk): the reader traces a thread
#   instrumento a control (button, input, focusable mark): the reader acts and the law answers
#   passos      >= 2 .panel states: a drawing beside a passage that changes as each paragraph is read
#   objeto      a static real object, in the flow
#   medida      a static measured picture, in the flow
# For mapa and instrumento the action must be a real act ("ver, ler, rolar, olhar, assistir" fail). A scene that
# plays by itself while you scroll has no genre.
VISUAL = re.compile(r'^(figure|svg|canvas)$')
DOES = re.compile(r'^\s*\S+ · o leitor (?P<act>.+?) → (?P<ans>.{8,})$')
PASSIVE = re.compile(r'\b(rola|rolar|desce|descer|olha|olhar|v[eê]|ver|l[eê]|ler|assiste|assistir|scroll)\b', re.I)
GENRES = ('mapa', 'instrumento', 'passos', 'objeto', 'medida')
HOOKS = ('data-thread', 'data-fio', 'data-lk')


class _Gate(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack, self.bad, self.n, self.cur = [], [], 0, None
    def _feature(self, tag, a):
        c = self.cur
        if 'panel' in (a.get('class') or '').split(): c['panels'] += 1
        if tag in ('button', 'input', 'select') or a.get('role') == 'button' or a.get('tabindex') not in (None, '-1'):
            c['controls'] += 1
        if any(h in a for h in HOOKS): c['hooks'] += 1
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        visual = bool(VISUAL.match(tag)) or 'stage' in (a.get('class') or '').split()
        covered = any(self.stack)
        if self.cur: self._feature(tag, a)
        if visual and not covered:
            self.n += 1
            m = DOES.match(a.get('data-does') or '')
            line, genre = self.getpos()[0], (a.get('data-genre') or '').strip()
            if not m:
                self.bad.append(f'line {line}: <{tag}> has no data-does "verbo · o leitor <ação> → <resposta>"')
            elif genre not in GENRES:
                self.bad.append(f'line {line}: <{tag}> data-genre {genre!r} is not one of {", ".join(GENRES)} (HOUSE, the visual gate)')
            else:
                self.cur = dict(genre=genre, line=line, act=m.group('act'), panels=0, controls=0, hooks=0,
                                depth=len(self.stack))
        if tag not in ('br', 'img', 'input', 'meta', 'link', 'hr', 'wbr', 'source'):
            self.stack.append(visual)
    def handle_startendtag(self, tag, attrs):   # <rect/>, <path/>, <input/>: nothing to push or pop
        if self.cur: self._feature(tag, dict(attrs))
    def handle_endtag(self, tag):
        if self.stack: self.stack.pop()
        c = self.cur
        if c and len(self.stack) == c['depth']:
            self.cur = None
            g, why = c['genre'], ''
            if g == 'passos' and c['panels'] < 2: why = f"passos needs >= 2 .panel states (has {c['panels']})"
            elif g == 'instrumento' and not c['controls']: why = 'instrumento needs a control the reader acts on'
            elif g == 'mapa' and not (c['controls'] and c['hooks']): why = 'mapa needs controls and trace hooks (data-thread/data-fio/data-lk)'
            elif g in ('objeto', 'medida') and (c['panels'] or c['controls']):
                why = f"{g} is static: it has {c['panels']} panels and {c['controls']} controls (declare passos/instrumento)"
            elif g in ('mapa', 'instrumento') and PASSIVE.search(c['act']):
                why = f"{g} names a passive action ({c['act']!r}): the reader must act"
            if why: self.bad.append(f"line {c['line']}: {why}")


# ── Floors a script can see (Aula 01 audit, 03/11): each was a written rule the hand-built page broke because nothing
# ran it. Every page: no hex colours, no plain bold, square corners, cuts marked "[...]". Lessons (kind: lesson) also: 3–6 chapters,
# own prose over 6,500 words fails (a companion page takes the surplus; word counts decide layout only, never depth, 10/11), ≤ 5 links to other lessons outside the end nav, ledes that narrate, a hero that asks nothing,
# no signposting ("esta aula responde…", "em quatro passos").
def lints(free: str, kind: str) -> list[str]:
    bad = []
    body = re.sub(r'(?is)<script\b.*?</script>', ' ', free)
    css_svg = re.findall(r'(?is)<style\b.*?</style>|<svg\b.*?</svg>|style="[^"]*"', body)
    for blob in css_svg:
        for hx in re.findall(r'#[0-9a-fA-F]{3,8}\b', re.sub(r'/\*.*?\*/', '', blob, flags=re.S)):
            bad.append(f'hex colour {hx}: use a house token (var(--ink), var(--dif)…) so dark mode works'); break
    if re.search(r'<(b|strong)>', body):
        bad.append('plain bold <b>/<strong> in running text: use .held, .limit or .runin')
    for r in re.findall(r'border-radius\s*:\s*([^;}"]+)', ' '.join(css_svg)):
        if r.strip() not in ('0', '0px', '50%'):
            bad.append(f'border-radius {r.strip()}: house paper objects have square corners (50% only for a dot)'); break
    if '[…]' in body:
        bad.append('cut marked "[…]": the house mark is "[...]"')
    if kind == 'lesson':
        text = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(style|svg|figure|nav)\b.*?</\1>', ' ', body)))
        words = lesson_check.word_report(free)['totals']['own_prose']
        chapters = re.findall(r'(?is)<section\b[^>]*class="[^"]*\bchapter\b[^"]*"[^>]*>(.*?)</section>', body)
        if not 3 <= len(chapters) <= 6: bad.append(f'{len(chapters)} chapters (want 3–6)')
        # Size never cuts content (ruling 10/11). Counted on the page's own prose (quotations and figure text apart;
        # lesson_check reports all three). Words decide layout, never depth: no floor; past 6,500 it fails and the
        # surplus becomes a companion page (aula-NN-<slug>.html).
        if words > 6500:
            bad.append(f'C53: {words} own-prose words (over 6,500: move a surplus to a companion page)')
        # Chairman 05/11 reversed the 03/11 "lede = the chapter's question": a lesson is told as a development (where
        # the rule came from, how it works, how others do it, why it changed), so a lede starts the story.
        for i, ch in enumerate(chapters, 1):
            lede = re.search(r'(?is)<p\b[^>]*class="[^"]*\blede\b[^"]*"[^>]*>(.*?)</p>', ch)
            if not lede or '?' in html.unescape(re.sub(r'<[^>]+>', '', lede.group(1))):
                bad.append(f'chapter {i}: the lede must start the chapter\'s story (a fact, a date, an origin), not ask')
        # The first screen shows; it never quizzes (05/11: "the question at the beginning should never be a thing").
        # Before the first chapter: no buttons, no [data-pick-group] / [data-call], no question mark outside the title.
        head = body[:re.search(r'(?is)<section\b[^>]*class="[^"]*\bchapter\b', body).start()] if chapters else body
        if re.search(r'(?is)<button\b|data-pick-group|data-call\b', head):
            bad.append('the hero asks the reader to act on a question: inference comes after the content that equips it')
        if '?' in html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(style|h1)\b.*?</\1>', ' ', head))):
            bad.append('a question before the first chapter: the opening explains, it does not ask')
        sign = re.search(r'(?i)\b(esta aula (responde|mostra|explica|trata)|este capítulo (responde|mostra|explica|trata)|a seguir, |em (dois|três|quatro|cinco|seis) passos|vamos ver (agora|a seguir))\b', text)
        if sign: bad.append(f'signpost "{sign.group(0)}": do the move instead of announcing it')
        links = re.findall(r'href="(aula-[^"#]+)', re.sub(r'(?is)<nav class="endnav".*?</nav>', '', body))
        if len(links) > 5: bad.append(f'{len(links)} links to other lessons (want ≤ 5)')
    return bad


def gate(free: str):
    g = _Gate(); g.feed(free); return g.n, g.bad


PART = re.compile(r'<!--part (\w+) (\{.*?\})-->', re.S)


def cast_parts(free: str) -> str:
    """<!--part autos {params}--> becomes the house part's drawing: positions, counts and numbers are computed."""
    import json
    sys.path.insert(0, str(R))
    from tools.figkit.parts import PARTS
    return PART.sub(lambda m: PARTS[m.group(1)](json.loads(m.group(2)))[0], free)



# ── The lesson sequence at the bottom (10/11: "instead of 1.1 taking you to 2 it takes you to 1.2 that then takes
# you to 2"). Generated, never hand-written: the course folder's aula-NN.html lessons in order, each followed by the
# shell-built companions aula-NN-<slug>.html (labelled NN.2, NN.3 …). First and last point to the course front.
def _title_of(path: Path) -> str:
    """The short title: the shell header's bar after the lesson label, else the built page's <h1>."""
    src = SRC / path.relative_to(R)
    if src.is_file():
        bar = meta_of(src.read_text(encoding='utf-8'))[0].get('bar', '')
        return re.sub(r'^Aula\s*\d+[\d.]*\s*·\s*', '', bar).strip()
    h1 = re.search(r'(?is)<h1\b[^>]*>(.*?)</h1>', path.read_text(encoding='utf-8')) if path.is_file() else None
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h1.group(1)))).strip() if h1 else ''


def sequence(course_dir: Path) -> list[tuple[str, Path]]:
    source_dir = SRC / course_dir.relative_to(R)
    # A shell source takes precedence over its old output, including redirect stubs.
    candidates = {p.name: p for p in course_dir.glob('aula-*.html')}
    candidates.update((p.name, p) for p in source_dir.glob('aula-*.html'))
    cores = sorted(
        course_dir / name for name, p in candidates.items()
        if re.fullmatch(r'aula-\d{2}\.html', name)
        and 'http-equiv="refresh"' not in p.read_text(encoding='utf-8', errors='ignore')[:600].lower()
    )
    out = []
    for c in cores:
        out.append((f'Aula {c.stem[5:]}', c))
        comps = sorted(source_dir.glob(f'{c.stem}-*.html'))
        for i, comp in enumerate(comps, 2):
            out.append((f'Aula {c.stem[5:]}.{i}', course_dir / comp.name))
    return out


def endnav(out: Path, course: str) -> str | None:
    seq = sequence(out.parent)
    idx = next((i for i, (_, p) in enumerate(seq) if p == out), None)
    if idx is None:
        return None
    e = lambda t: html.escape(t, quote=False)
    def link(i, back):
        if 0 <= i < len(seq):
            label, p = seq[i]
            t = _title_of(p)
            return (f'<a href="{p.name}"{"" if back else ' style="text-align:right"'}><span>{"← " if back else ""}{label}{"" if back else " →"}</span>{e(t)}</a>')
        return f'<a href="index.html"{"" if back else ' style="text-align:right"'}><span>{"← " if back else ""}{e(COURSE_NAMES.get(course, course))}{"" if back else " →"}</span>O curso</a>'
    return f'<nav class="endnav" aria-label="Aulas vizinhas">{link(idx - 1, True)}{link(idx + 1, False)}</nav>'

def render(src: Path) -> tuple[Path, str]:
    meta, free = meta_of(src.read_text(encoding='utf-8'))
    if meta.get('kind') == 'lesson' and re.search(r'(?i)\b\d+\s*min(?:utos)?\b', re.sub(r'(?is)<style\b.*?</style>|<script\b.*?</script>|<!--.*?-->', '', free)):
        raise SystemExit(f'shell clock: {src.relative_to(SRC)} hand-types minutes; the shell computes the hero clock')
    if re.search(r'<svg\b', free):
        raise SystemExit(f'drawing gate: {src.relative_to(SRC)} hand-types an <svg>; cast a part instead (<!--part NAME {{params}}-->, tools/figkit/parts)')
    free = cast_parts(free)
    n, bad = gate(free)
    bad += lints(free, meta.get('kind', 'page'))
    for warning in [b for b in bad if b.startswith('WARN ')]:
        print(f'{warning} ({src.relative_to(SRC)})')
    bad = [b for b in bad if not b.startswith('WARN ')]
    bad += [f'{f["check"]}: {f["message"]}' for f in lesson_check.media_parity(free)]
    if bad:
        raise SystemExit(f'shell gate: {src.relative_to(SRC)}\n  ' + '\n  '.join(bad))
    rel = src.relative_to(SRC)
    up = '../' * (len(rel.parts) - 1)
    course = meta['course']
    if meta.get('kind') == 'lesson':  # the bottom sequence is generated (10/11); any hand-written one is replaced
        nav = endnav(R / rel, course)
        if nav:
            # it sits where the page's own column ends (inside the last </main>), so it lines up with the lesson (12/11)
            free = re.sub(r'(?is)\s*<nav class="endnav"[^>]*>.*?</nav>', '', free).rstrip()
            i = free.lower().rfind('</main>')
            free = (free[:i].rstrip() + '\n' + nav + '\n' + free[i:] if i >= 0 else free + '\n' + nav) + '\n'
    if meta.get('kind') == 'lesson':
        minutes = reading_minutes(free)
        if re.search(r'<span class="hero-pos">', free):
            free = re.sub(r'(<span class="hero-pos">)(.*?)(</span>)',
                          lambda m: f'{m[1]}{m[2]} · {minutes} min{m[3]}', free)
        else:
            free = re.sub(r'(<div class="kicker[^"]*">.*?)(</div>)',
                          lambda m: f'{m[1]}<span class="hero-pos">{minutes} min</span>{m[2]}', free, count=1, flags=re.S)
    cdir = f'{up}courses/{course}'
    cdefer = ' defer' if re.search(r'class="[^"]*\bscrolly\b', free) else ''  # curso.js's scrolly block needs the body to exist (10/11)
    base_link = f'\n<link rel="stylesheet" href="{up}assets/lesson-base.css">' if meta.get('base') == 'house' else ''
    e = lambda s: html.escape(s, quote=False)
    page = f'''<!doctype html>
<html lang="pt-BR">
<head>
<script src="{up}assets/turn.js"></script>
<script src="{up}assets/theme-toggle.js"></script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(meta['title'])}</title>
<link rel="stylesheet" href="{cdir}/assets/curso.css">
<link rel="stylesheet" href="{up}assets/casa.css">{base_link}
<script src="{cdir}/assets/curso.js"{cdefer}></script>
<script src="{up}assets/casa.js" defer></script>
</head>
<body>
<nav class="topbar"><a href="{cdir}/index.html">← {e(COURSE_NAMES.get(course, course))}</a><span>{e(meta['bar'])}</span><button class="theme-toggle" type="button" aria-pressed="false" title="Alternar modo noite"><span class="tt-track" aria-hidden="true"><span class="tt-knob"></span></span><span class="tt-label">Modo noite</span></button></nav>
{free.strip()}
<script src="{up}assets/offline.js" defer></script>
<script src="{up}assets/highlight.js" defer></script>
<script src="{up}assets/highlight-panel.js" defer></script>
</body>
</html>
'''
    findings = (lesson_check.check(page, rel)['findings'] if meta.get('kind') == 'lesson'
                else lesson_check.contract(page))
    warnings = Counter(f['check'] for f in findings if f['severity'] == 'warning')
    if warnings:
        print(f'WARN {rel}: ' + ', '.join(f'{name} ({count})' for name, count in sorted(warnings.items()))
              + '; details: python3 tools/lesson_check.py ' + str(rel))
    for f in findings:
        message = f'{f["check"]}: {f["message"]}'
        if f['severity'] == 'error':
            bad.append(message)
    if bad:
        raise SystemExit(f'shell gate: {src.relative_to(SRC)}\n  ' + '\n  '.join(bad))
    return R / rel, page


def main(cmd, targets=()):
    bad = 0
    if targets:
        srcs = []
        for t in targets:
            p = Path(t)
            if not p.is_absolute():
                p = (SRC / p) if (SRC / p).exists() else (R / p)
            if p.is_dir():
                srcs.extend(sorted(p.rglob('*.html')))
            elif p.is_file():
                srcs.append(p)
            else:
                print(f'FAIL shell: target not found: {t}', file=sys.stderr)
                bad += 1
    else:
        srcs = sorted(SRC.rglob('*.html'))
    ok_count = 0
    for s in srcs:
        try:
            out, page = render(s)
        except SystemExit as e:
            print(f'FAIL {e}', file=sys.stderr)
            bad += 1
            continue
        if cmd == 'build':
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page, encoding='utf-8')
            ok_count += 1
        elif not out.is_file() or out.read_text(encoding='utf-8') != page:
            print(f'FAIL shell: {out.relative_to(R)} differs from tools/shell/src/{s.relative_to(SRC)} + frame (edit the source, then build)')
            bad += 1
        else:
            ok_count += 1
    status = f'{ok_count}/{len(srcs)} page(s) {"built" if cmd == "build" else "checked"}'
    if bad:
        print(f'shell: {status}; {bad} failed', file=sys.stderr)
    else:
        print(f'shell: {status}')
    return 1 if bad else 0


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    sys.exit(main(cmd, sys.argv[2:]))
