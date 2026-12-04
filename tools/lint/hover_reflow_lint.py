"""Hover must never change text metrics.

A hover/active state that changes font-weight, font-size, letter-spacing, word-spacing or
line-height can re-wrap the hovered row, push the rows under the pointer, and flip the hover
back and forth many times a second (Metodologia front, 03/12). Indicate hover with colour,
background, outline, opacity or transform instead.
"""
import re
import sys
from pathlib import Path

STATE = re.compile(r':hover|:focus-within|\[data-motion-active\]|\.is-hover|\[data-hover\]')
METRIC = re.compile(r'(?<![-\w])(font-weight|font-size|letter-spacing|word-spacing|line-height|font-family|font)\s*:')
RULE = re.compile(r'([^{}]+)\{([^{}]*)\}')


def findings(css, name='<css>'):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out = []
    for m in RULE.finditer(css):
        selector, body = m.group(1).strip(), m.group(2)
        if selector.startswith('@') or not STATE.search(selector):
            continue
        if all(re.search(r'::?(after|before)\s*$', part.strip()) for part in selector.split(',')):
            continue  # a hover tooltip's own font, drawn out of flow
        hit = METRIC.search(body)
        if hit:
            line = css.count('\n', 0, m.start(1) + len(m.group(1)) - len(m.group(1).lstrip())) + 1
            out.append(f'{name}:{line}: hover changes {hit.group(1)}: {selector[:90]}')
    return out


def files(root):
    for p in sorted(root.glob('assets/**/*.css')):
        yield p
    for p in sorted(root.glob('courses/*/assets/**/*.css')):
        yield p
    for p in sorted(root.glob('courses/*/index.html')):
        yield p
    yield from (p for p in [root / 'index.html'] if p.exists())


def main(argv=None):
    root = Path(__file__).resolve().parents[2]
    bad = []
    for p in files(root):
        text = p.read_text(encoding='utf-8', errors='replace')
        if p.suffix == '.html':
            text = '\n'.join(re.findall(r'(?s)<style[^>]*>(.*?)</style>', text))
        bad += findings(text, str(p.relative_to(root)))
    for b in bad:
        print('FAIL', b)
    print('FAIL hover_reflow_lint' if bad else 'PASS hover_reflow_lint')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
