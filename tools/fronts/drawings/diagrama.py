"""Shared pen for course-front diagrams (after Processo Civil I, Aula 01): documents with ports, threads that travel,
change and arrive, and exits. A lesson number sits on the thing its lesson teaches. A line never means "next lesson".
Each course module draws with it and writes the result to tools/fronts/data/<course>.json (then run front.py <course>)."""
import html
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
FONT = {"serif": "var(--serif)", "sans": "var(--sans)", "mono": "var(--mono)"}
esc = lambda s: html.escape(str(s), quote=True)

CSS = """.dg{margin:0}
.dg svg{display:block;width:100%;height:auto;overflow:visible}
.dg .fio{transition:opacity .15s}
.dg .dim{opacity:.16}
.dg .halo{paint-order:stroke;stroke:var(--paper);stroke-width:5px;stroke-linejoin:round}
.dg .stop{fill:var(--paper);stroke:var(--ink);stroke-width:1.8}
.dg .p2 .stop{fill:var(--ink)}
.dg .sn,.dg .lb{fill:var(--ink)}
.dg .p2 .sn{fill:var(--paper)}
.dg .hit{fill:transparent}
.dg a.hz{cursor:pointer;outline:none}
.dg a.hz:hover .stop,.dg a.hz:focus-visible .stop{fill:var(--dif);stroke:var(--dif)}
.dg a.hz:hover .sn,.dg a.hz:focus-visible .sn{fill:var(--paper)}
.dg a.hz:hover .lb,.dg a.hz:focus-visible .lb{fill:var(--dif);text-decoration:underline}
.dg figcaption{display:flex;flex-wrap:wrap;gap:4px 24px;justify-content:space-between;align-items:baseline;margin-top:14px;padding-top:10px;border-top:1px solid var(--grid-major);font:italic 16px/1.4 var(--serif);color:var(--ink-2);min-height:2.9em}
.dg .cap-idle,.dg .cap-on{flex:1 1 560px}
.dg .cap-on{display:none;color:var(--ink)}
.dg .cap-on b{font-style:normal}
.dg[data-on] .cap-idle{display:none}
.dg[data-on] .cap-on{display:block}
.dg .cap-key{font:600 12.5px var(--sans);color:var(--ink)}
.dg .cap-key i{display:inline-block;width:10px;height:10px;border-radius:50%;border:1.8px solid var(--ink);margin:0 6px 0 14px;vertical-align:-1px}
.dg .cap-key .k2{background:var(--ink)}
"""
JS = """<script>(function(){var f=document.currentScript.previousElementSibling,b=f.querySelector(".cap-on b"),s=f.querySelector(".cap-on span");function off(){f.removeAttribute("data-on");f.querySelectorAll(".dim").forEach(function(e){e.classList.remove("dim")})}function on(e){var a=e.target.closest&&e.target.closest(".hz");off();if(!a)return;f.setAttribute("data-on",a.dataset.n);b.textContent=a.dataset.n+" \\u00b7 "+a.dataset.t+".";s.textContent=" "+a.dataset.d;var k=(a.dataset.fio||"").split(" ").filter(Boolean);if(k.length)f.querySelectorAll(".fio").forEach(function(e){if(!k.some(function(x){return e.classList.contains("f-"+x)}))e.classList.add("dim")})}f.addEventListener("pointerover",on);f.addEventListener("focusin",on);f.addEventListener("pointerleave",off);f.addEventListener("focusout",off)})();</script>"""


class Diagram:
    def __init__(self, course, p2_from=None):
        self.path = DATA / f"{course}.json"
        self.data = json.loads(self.path.read_text(encoding="utf-8"))
        units = self.data.get("units") or [{"lessons": self.data.get("lessons", [])}]
        self.lessons = [l for u in units for l in u.get("lessons", [])]
        self.p2_from = p2_from or 10 ** 6
        self.out, self.used = [], set()

    def raw(self, s): self.out.append(s)

    def line(self, d, color="var(--ink)", w=2, fio="", dash="", extra=""):
        cls = " ".join(["fio"] + [f"f-{k}" for k in fio.split()]) if fio else ""
        self.raw(f'<path{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} d="{d}" fill="none" stroke="{color}" stroke-width="{w}"'
                 f' stroke-linecap="round" stroke-linejoin="round"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}{extra}/>')

    def wave(self, x1, x2, y, amp, period=28):
        """A thread that may still change: a sine between x1 and x2 (whole number of periods)."""
        n = max(1, round((x2 - x1) / period)); p = (x2 - x1) / n / 2
        d = f"M{x1} {y}"
        for i in range(2 * n):
            d += f"q{p / 2:.2f} {-amp * 2 if i % 2 == 0 else amp * 2} {p:.2f} 0"
        return d

    def arrow(self, x, y, way="r", color="var(--ink)", w=2, fio=""):
        d = {"r": f"M{x-7} {y-5}L{x} {y}L{x-7} {y+5}", "l": f"M{x+7} {y-5}L{x} {y}L{x+7} {y+5}",
             "u": f"M{x-5} {y+7}L{x} {y}L{x+5} {y+7}", "d": f"M{x-5} {y-7}L{x} {y}L{x+5} {y-7}"}[way]
        self.line(d, color, w, fio)

    def box(self, x, y, w, h, color="var(--ink)", sw=1.6, dash="", fill="var(--paper)"):
        self.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{color}" stroke-width="{sw}"'
                 f'{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>')

    def text(self, x, y, s, size=14, font="serif", color="var(--ink)", anchor="start", weight=400, italic=False, halo=False, spacing=""):
        self.raw(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{" class=%shalo%s" % (chr(34), chr(34)) if halo else ""} style="font-family:{FONT[font]};'
                 f'font-size:{size}px;font-weight:{weight};fill:{color}{";font-style:italic" if italic else ""}{";letter-spacing:" + spacing if spacing else ""}">{esc(s)}</text>')

    def port(self, x, y, solid=True, color="var(--ink)", r=4):
        self.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color if solid else "var(--paper)"}" stroke="{color}" stroke-width="1.6"/>')

    def bracket(self, x1, x2, y, label, color="var(--ink-2)"):
        self.line(f"M{x1} {y+6}V{y}H{x2}V{y+6}", color, 1.2)
        self.text((x1 + x2) / 2, y - 6, label, 12.5, "mono", color, "middle", spacing=".08em")

    def aula(self, n, x, y, label="", side="r", fio="", size=15.5, weight=400, dy=5, hit=None):
        """Lesson n's number at x, y. side: r, l, t, b (where its name goes)."""
        l = self.lessons[n - 1]; self.used.add(n)
        does = (l.get("reg") or {}).get("does") or l.get("desc") or ""
        tx, ty, a = {"r": (x + 17, y + dy, "start"), "l": (x - 17, y + dy, "end"), "t": (x, y - 18, "middle"), "b": (x, y + 28, "middle")}[side]
        lab = (f'<text class="lb halo" x="{tx}" y="{ty}" text-anchor="{a}" style="font-family:var(--serif);font-size:{size}px;font-weight:{weight}">{esc(label)}</text>' if label else "")
        h = f'<rect class="hit" x="{hit[0]}" y="{hit[1]}" width="{hit[2]}" height="{hit[3]}"/>' if hit else ""
        self.raw(f'<a class="hz{" p2" if n >= self.p2_from else ""}" href="{esc(l["href"])}" data-n="{n:02d}" data-t="{esc(l["title"])}" data-d="{esc(does)}" data-fio="{fio}"'
                 f' aria-label="Aula {n:02d}: {esc(l["title"])}. {esc(does)}">{h}<circle class="stop" cx="{x}" cy="{y}" r="12"/>'
                 f'<text class="sn" x="{x}" y="{y+4.2}" text-anchor="middle" style="font-family:var(--sans);font-size:11.5px;font-weight:700">{n:02d}</text>{lab}</a>')

    def svg(self, w, h, label):
        missing = [i + 1 for i in range(len(self.lessons)) if i + 1 not in self.used]
        if missing: raise SystemExit(f"lessons missing from the drawing: {missing}")
        s = f'<svg viewBox="0 0 {w} {h}" role="group" aria-label="{esc(label)}">' + "".join(self.out) + "</svg>"
        self.out, self.used = [], set()
        return s

    def figure(self, svg, idle, key):
        return (f'<figure class="dg" aria-label="Diagrama do curso">{svg}<figcaption><span class="cap-idle">{esc(idle)}</span>'
                f'<span class="cap-on" aria-live="polite"><b></b><span></span></span><span class="cap-key">{key}</span></figcaption></figure>')

    def save(self, desktop, phone, idle, key="", css=""):
        self.data["drawing"] = {"html": self.figure(desktop, idle, key) + JS, "phone_html": f'<figure class="dg" aria-label="Diagrama do curso">{phone}</figure>',
                                "css": CSS + css, "map": True}
        self.path.write_text(json.dumps(self.data, ensure_ascii=False, indent=1), encoding="utf-8")


KEY = lambda a, b: f'<i class="k1"></i>{esc(a)}<i class="k2"></i>{esc(b)}'
