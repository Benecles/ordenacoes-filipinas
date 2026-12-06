/* CASA-1: translation toggle for source blocks (.fonte). Original stays the default; the translation sits under it. */
document.querySelectorAll('.fonte [data-tr]').forEach(function (b) {
  b.addEventListener('click', function () {
    var s = b.closest('.fonte'), t = s.querySelector('.tr'), show = t.hidden;
    t.hidden = !show;
    b.setAttribute('aria-expanded', String(show));
    b.textContent = show ? 'ocultar tradução' : 'ver tradução';
  });
});

/* CASA-2: exam items (.xq). Pick an option: it is marked, the key (data-key on the item, when a key exists) is shown,
   and the grounds open. Open questions open their grounds from "Ver fundamento". */
document.querySelectorAll('.xq').forEach(function (q) {
  var key = q.getAttribute('data-key'), verdict = q.querySelector('.xq-verdict'), show = q.querySelector('.xq-show');
  var opts = [].slice.call(q.querySelectorAll('.xq-opts button[data-opt]'));
  q.classList.add('armed');
  function open(on) { q.classList.toggle('open', on); if (show) { show.setAttribute('aria-expanded', String(on)); show.textContent = on ? 'Ocultar fundamento' : 'Ver fundamento'; } }
  opts.forEach(function (b) {
    b.setAttribute('aria-pressed', 'false');
    b.addEventListener('click', function () {
      var pick = b.getAttribute('data-opt');
      opts.forEach(function (o) {
        var mine = o === b, isKey = !!key && o.getAttribute('data-opt') === key;
        o.setAttribute('aria-pressed', String(mine));
        o.classList.toggle('key', isKey);
        o.classList.toggle('miss', mine && !!key && !isKey);
      });
      q.classList.add('done');
      if (verdict) verdict.textContent = !key ? 'Você marcou ' + pick + '.' : pick === key ? 'Você marcou ' + pick + ': correto.' : 'Você marcou ' + pick + '; a resposta é ' + key + '.';
      open(true);
    });
  });
  if (show) show.addEventListener('click', function () { open(!q.classList.contains('open')); });
  // once open, the reader can put the answer away again and retry (owner 12/11)
  var g = q.querySelector('.xq-ground > div');
  if (g && opts.length) {
    var hide = document.createElement('button');
    hide.type = 'button'; hide.className = 'xq-hide'; hide.textContent = 'Ocultar resposta';
    hide.addEventListener('click', function () {
      open(false); q.classList.remove('done');
      opts.forEach(function (o) { o.setAttribute('aria-pressed', 'false'); o.classList.remove('key', 'miss'); });
      if (verdict) verdict.textContent = '';
      var first = opts[0]; if (first) first.focus({ preventScroll: true });
    });
    g.appendChild(hide);
  }
});

/* CASA-3: universal scrollytelling fallback for any course (24/11). Activates .panel[id] matching
   the .step[data-panel] nearest the reading line; skips blocks already wired by a course's own curso.js. */
document.querySelectorAll('.scrolly').forEach(function (block) {
  var panels = [].slice.call(block.querySelectorAll('.panel[id]'));
  var steps = [].slice.call(block.querySelectorAll('.step[data-panel]'));
  if (!panels.length || !steps.length) return;
  if (block.querySelector('.panel.on') && window.__cursoScrolly) return;
  function activate(id) {
    panels.forEach(function (p) { p.classList.toggle('on', p.id === id); });
    steps.forEach(function (s) { s.classList.toggle('on', s.getAttribute('data-panel') === id); });
  }
  activate(steps[0].getAttribute('data-panel'));
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) activate(e.target.getAttribute('data-panel'));
      });
    }, { rootMargin: '-30% 0px -50% 0px', threshold: 0 });
    steps.forEach(function (s) { io.observe(s); });
  }
});

/* CASA-4: universal interactive case/regime switcher (.switcher).
   Buttons with [data-pick="key"] activate matching [data-view="key"] panels/explanations inside the same .switcher,
   letting any lesson build live hypothesis testers or regime comparators with zero per-page JS. */
document.querySelectorAll('.switcher').forEach(function (box) {
  var picks = [].slice.call(box.querySelectorAll('[data-pick]'));
  var views = [].slice.call(box.querySelectorAll('[data-view]'));
  if (!picks.length || !views.length) return;
  function select(key) {
    picks.forEach(function (b) {
      var on = b.getAttribute('data-pick') === key;
      b.classList.toggle('on', on);
      b.setAttribute('aria-pressed', String(on));
    });
    views.forEach(function (v) {
      var on = v.getAttribute('data-view') === key;
      v.classList.toggle('on', on);
      v.hidden = !on;
    });
  }
  picks.forEach(function (b) {
    b.addEventListener('click', function () { select(b.getAttribute('data-pick')); });
  });
  var initial = box.querySelector('[data-pick].on') || picks[0];
  select(initial.getAttribute('data-pick'));
});

/* CASA-6 (26/11): every choose-instrument wires itself. A figure holding [data-opt] choices and [data-ans] answers
   shows the answer whose key matches the chosen option, marks the choice pressed, and works by keyboard. No page
   script is needed (Aula 04 shipped four instruments whose page script named the wrong ids). Page scripts that do the
   same are harmless: picking is idempotent. Exam options (.xq-opts) are not figures and are left alone.
   MOBILE-2 (29/11): on portrait phones, SVG choose-instruments get native full-width HTML touch rows (>=44px, >=8px apart)
   carrying the exact verbatim desktop words, with each answer appearing directly under its chosen row. */
[].forEach.call(document.querySelectorAll('figure'), function (f) {
  var opts = [].slice.call(f.querySelectorAll('[data-opt]')), ans = [].slice.call(f.querySelectorAll('[data-ans]'));
  if (!opts.length || !ans.length || f.hasAttribute('data-casa6')) return;
  f.setAttribute('data-casa6', '');
  var mBtns = [], mAns = [], mPics = [];
  var pick = function (k) {
    ans.forEach(function (a) { a.setAttribute('display', a.getAttribute('data-ans') === k ? 'inline' : 'none'); });
    opts.forEach(function (o) { o.setAttribute('aria-pressed', o.getAttribute('data-opt') === k ? 'true' : 'false'); });
    mBtns.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-m-opt') === k ? 'true' : 'false'); });
    mAns.forEach(function (d) { d.hidden = d.getAttribute('data-m-ans') !== k; });
    mPics.forEach(function (g) { g.setAttribute('display', g.getAttribute('data-m-pic') === k ? 'inline' : 'none'); });
  };
  opts.forEach(function (o) {
    o.style.cursor = 'pointer';
    if (!o.hasAttribute('tabindex')) o.setAttribute('tabindex', '0');
    if (!o.hasAttribute('role')) o.setAttribute('role', 'button');
    o.addEventListener('click', function () { pick(o.getAttribute('data-opt')); });
    o.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(o.getAttribute('data-opt')); } });
  });
  // Build portrait phone HTML instrument from the SVG's own verbatim text (only for SVG-based choose-instruments)
  var svg = f.querySelector('svg');
  if (svg && opts[0].closest('svg')) {
    var cleanText = function (el) {
      var ts = [].slice.call(el.querySelectorAll('text'));
      if (ts.length) return ts.map(function (t) { return t.textContent.trim(); }).filter(Boolean).join(' · ');
      return (el.getAttribute('aria-label') || el.textContent || '').replace(/\s+/g, ' ').trim();
    };
    var ansLines = function (el) {
      var ts = [].slice.call(el.querySelectorAll('text'));
      return ts.map(function (t) { return t.textContent.trim(); }).filter(Boolean);
    };
    var wrap = document.createElement('div');
    wrap.className = 'm-only m-inst';
    // Optional verbatim header from top-level SVG <text> outside [data-opt]/[data-ans]
    var allBaseTexts = [].slice.call(svg.querySelectorAll('text')).filter(function (t) {
      return !t.closest('[data-opt],[data-ans]');
    });
    var headTexts = allBaseTexts.map(function (t) { return t.textContent.trim(); }).filter(Boolean);
    if (headTexts.length) {
      var hd = document.createElement('div');
      hd.className = 'm-inst-head';
      hd.textContent = headTexts[0];
      wrap.appendChild(hd);
    }
    // Live-synced 350px portrait drawing above the tap rows (Job 1: never hide the picture on phones)
    var NS = 'http://www.w3.org/2000/svg';
    var picSvg = document.createElementNS(NS, 'svg');
    picSvg.setAttribute('viewBox', '0 0 350 132');
    picSvg.setAttribute('class', 'm-inst-pic');
    picSvg.setAttribute('role', 'img');
    picSvg.setAttribute('aria-label', svg.getAttribute('aria-label') || headTexts[0] || 'Diagrama interativo');
    var mk = function (tag, attrs, text) {
      var el = document.createElementNS(NS, tag);
      for (var ak in attrs) el.setAttribute(ak, attrs[ak]);
      if (text != null) el.textContent = text;
      return el;
    };
    // Extract up to 3 short verbatim node labels from the desktop SVG's base diagram (excluding the title)
    var baseNodes = headTexts.slice(1).filter(function (s) { return s.length >= 2 && s.length <= 26; });
    // Deduplicate while keeping order
    baseNodes = baseNodes.filter(function (s, idx, arr) { return arr.indexOf(s) === idx; }).slice(0, 3);
    // Base laid cord across the 350px stage (y = 54)
    var yC = 54, x0 = 26, x1 = 324;
    picSvg.appendChild(mk('path', { d: 'M' + x0 + ',' + yC + ' H' + x1, fill: 'none', stroke: 'var(--dif,#2b5597)', 'stroke-width': '2', 'stroke-linecap': 'round', opacity: '0.35' }));
    var nodeXs = baseNodes.length === 3 ? [46, 175, 304] : baseNodes.length === 2 ? [64, 286] : [175];
    baseNodes.forEach(function (lbl, idx) {
      var nx = nodeXs[idx];
      picSvg.appendChild(mk('circle', { cx: nx, cy: yC, r: '5.5', fill: 'var(--paper,#f2eee3)', stroke: 'var(--ink,#1d2530)', 'stroke-width': '1.8' }));
      var anc = idx === 0 && baseNodes.length > 1 ? 'start' : (idx === baseNodes.length - 1 && baseNodes.length > 1 ? 'end' : 'middle');
      var tx = anc === 'start' ? Math.max(14, nx - 12) : (anc === 'end' ? Math.min(336, nx + 12) : nx);
      picSvg.appendChild(mk('text', { x: tx, y: yC - 16, 'text-anchor': anc, 'font-family': 'var(--sans,sans-serif)', 'font-size': '14', 'font-weight': '600', fill: 'var(--ink,#1d2530)' }, lbl.length > 22 ? lbl.slice(0, 21) + '…' : lbl));
    });
    // Per-choice live visual layer synced with pick(k)
    opts.forEach(function (o, idx) {
      var k = o.getAttribute('data-opt');
      var matching = ans.filter(function (a) { return a.getAttribute('data-ans') === k; });
      var ansHtml = matching.map(function (a) { return a.innerHTML; }).join('');
      var isLimit = /--conc|#b4432a|#9b4e35|resolu|recusa|nula|negad|imped|abus|fora|vedad/i.test(ansHtml);
      var col = isLimit ? 'var(--conc,#b4432a)' : 'var(--dif,#2b5597)';
      var aLines = [];
      matching.forEach(function (a) { aLines = aLines.concat(ansLines(a)); });
      var badge = (aLines[0] || cleanText(o)).trim();
      if (badge.length > 36) badge = badge.slice(0, 35) + '…';
      var g = mk('g', { 'data-m-pic': k, display: 'none' });
      // Active cord stretch + marker position stepping along the cord per option
      var px = opts.length > 1 ? Math.round(x0 + 20 + (idx / (opts.length - 1)) * (x1 - x0 - 40)) : 175;
      g.appendChild(mk('path', { d: 'M' + x0 + ',' + yC + ' H' + px, fill: 'none', stroke: col, 'stroke-width': '2.6', 'stroke-linecap': 'round' }));
      if (isLimit) {
        g.appendChild(mk('line', { x1: px, y1: yC - 14, x2: px, y2: yC + 14, stroke: col, 'stroke-width': '2.6', 'stroke-linecap': 'round' }));
      } else {
        g.appendChild(mk('circle', { cx: px, cy: yC, r: '7', fill: col, stroke: 'var(--paper,#f2eee3)', 'stroke-width': '2' }));
      }
      g.appendChild(mk('line', { x1: px, y1: yC + 12, x2: px, y2: yC + 30, stroke: col, 'stroke-width': '1.2' }));
      g.appendChild(mk('text', { x: 175, y: 112, 'text-anchor': 'middle', 'font-family': 'var(--serif,Georgia,serif)', 'font-style': 'italic', 'font-size': '15', fill: col }, badge));
      picSvg.appendChild(g);
      mPics.push(g);
    });
    wrap.appendChild(picSvg);
    var list = document.createElement('div');
    list.className = 'm-inst-list';
    var activeKey = null;
    opts.forEach(function (o) {
      var k = o.getAttribute('data-opt');
      var isOn = o.getAttribute('aria-pressed') === 'true';
      if (isOn) activeKey = k;
      var item = document.createElement('div');
      item.className = 'm-inst-item';
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'm-inst-btn';
      btn.setAttribute('data-m-opt', k);
      btn.setAttribute('aria-pressed', isOn ? 'true' : 'false');
      btn.textContent = cleanText(o);
      btn.addEventListener('click', function () { pick(k); });
      item.appendChild(btn);
      mBtns.push(btn);
      var matching = ans.filter(function (a) { return a.getAttribute('data-ans') === k; });
      var lines = [];
      matching.forEach(function (a) { lines = lines.concat(ansLines(a)); });
      var box = document.createElement('div');
      box.className = 'm-inst-ans';
      box.setAttribute('data-m-ans', k);
      box.hidden = !isOn;
      lines.forEach(function (ln, idx) {
        var p = document.createElement('p');
        if (idx === 0) p.className = 'm-inst-lead';
        p.textContent = ln;
        box.appendChild(p);
      });
      item.appendChild(box);
      mAns.push(box);
      list.appendChild(item);
    });
    if (!activeKey && opts.length) {
      var firstVis = ans.find(function (a) { return a.getAttribute('display') !== 'none'; });
      activeKey = firstVis ? firstVis.getAttribute('data-ans') : opts[0].getAttribute('data-opt');
    }
    if (activeKey) pick(activeKey);
    wrap.appendChild(list);
    var cap = f.querySelector('figcaption');
    if (cap) f.insertBefore(wrap, cap); else f.appendChild(wrap);
    f.classList.add('m-has-inst');
  }
});

/* CASA-7 (27/11): a drawing that follows its text holds at the screen's vertical centre, never pinned to the top; one
   taller than the screen (less 64px) stays still. A follower with no drawing in it stays still too (text never follows).
   On portrait phones (MOBILE.md §2), nothing is sticky. */
(() => {
  const isPhone = () => matchMedia('(max-width: 760px) and (orientation: portrait)').matches;
  const place = () => document.querySelectorAll('.margin-run > figure, .spread > figure').forEach(f => {
    f.classList.remove('casa-still'); f.style.removeProperty('--stick');
    if (isPhone()) { f.classList.add('casa-still'); return; }
    const h = f.getBoundingClientRect().height, vh = innerHeight;
    if (h > vh - 64 || !f.querySelector('svg, img, canvas')) { f.classList.add('casa-still'); return; }
    f.style.setProperty('--stick', Math.max(32, Math.round((vh - h) / 2)) + 'px');
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', place); else place();
  addEventListener('load', place); let t; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(place, 120); });
})();

/* MOBILE-1 (29/11): tap equivalent for .term[data-def] tooltips and keyboard-scrollable pan frames. */
(() => {
  const init = () => {
    // 1. Tap-to-toggle .term[data-def] (no hover-only definitions)
    const terms = [].slice.call(document.querySelectorAll('.term[data-def]'));
    const closeTerms = (except) => terms.forEach(el => {
      if (el !== except) { el.classList.remove('open'); el.setAttribute('aria-expanded', 'false'); }
    });
    terms.forEach(el => {
      if (!el.hasAttribute('tabindex')) el.setAttribute('tabindex', '0');
      if (!el.hasAttribute('role')) el.setAttribute('role', 'button');
      el.setAttribute('aria-expanded', 'false');
      const toggle = (e) => {
        e.stopPropagation();
        const willOpen = !el.classList.contains('open');
        closeTerms(el);
        el.classList.toggle('open', willOpen);
        el.setAttribute('aria-expanded', String(willOpen));
      };
      el.addEventListener('click', toggle);
      el.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(e); } });
    });
    if (terms.length) {
      document.addEventListener('click', () => closeTerms(null));
      document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeTerms(null); });
    }

    // 2. Keyboard-scrollable region semantics for [data-mobile="pan"] figures
    const panSize = () => document.querySelectorAll('figure[data-mobile="pan"]').forEach(fig => {
      const col = fig.clientWidth || fig.parentElement.clientWidth; let pans = false;
      fig.querySelectorAll('svg').forEach(sv => {
        const vb = (sv.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number);
        const w = vb.length === 4 && vb[2] > 0 ? Math.round(Math.min(Math.max(vb[2], col), 2.2 * col)) : col;
        sv.style.setProperty('--pan-w', w + 'px'); if (w > col + 8) pans = true;
      });
      fig.classList.toggle('pans', pans);
    });
    if (matchMedia('(max-width: 760px) and (orientation: portrait)').matches) panSize();
    addEventListener('resize', () => { if (matchMedia('(max-width: 760px) and (orientation: portrait)').matches) panSize(); });
    document.querySelectorAll('figure[data-mobile="pan"]').forEach(fig => {
      if (!fig.hasAttribute('tabindex')) fig.setAttribute('tabindex', '0');
      if (!fig.hasAttribute('role')) fig.setAttribute('role', 'region');
      if (!fig.hasAttribute('aria-label')) {
        const cap = fig.querySelector('figcaption');
        fig.setAttribute('aria-label', cap ? cap.textContent.trim().slice(0, 120) : 'Diagrama com rolagem horizontal');
      }
    });
    // 4. Portrait closing-knot navigation ([data-go])
    document.querySelectorAll('[data-go]').forEach(el => {
      el.addEventListener('click', () => { const u = el.getAttribute('data-go'); if (u) location.href = u; });
    });

    // 5. Clickable primary-source drawer ([data-src-pin] reading #course-sources JSON)
    const srcEl = document.getElementById('course-sources');
    const pins = [].slice.call(document.querySelectorAll('button.src-pin[data-src-pin]'));
    if (srcEl && pins.length) {
      let bank = {};
      try { bank = JSON.parse(srcEl.textContent || '{}'); } catch (e) { bank = {}; }
      const drawer = document.createElement('aside');
      drawer.className = 'src-drawer';
      drawer.setAttribute('role', 'dialog');
      drawer.setAttribute('aria-label', 'Fonte primária');
      drawer.hidden = true;
      drawer.innerHTML =
        '<div class="src-drawer-head">' +
          '<div class="src-drawer-cite" data-cite></div>' +
          '<button type="button" class="src-drawer-close" aria-label="Fechar fonte">Fechar ×</button>' +
        '</div>' +
        '<blockquote class="src-drawer-quote" data-quote></blockquote>';
      document.body.appendChild(drawer);
      const citeEl = drawer.querySelector('[data-cite]');
      const quoteEl = drawer.querySelector('[data-quote]');
      const closeBtn = drawer.querySelector('.src-drawer-close');
      let activeBtn = null;
      const closeDrawer = () => {
        drawer.hidden = true;
        if (activeBtn) { activeBtn.setAttribute('aria-expanded', 'false'); activeBtn = null; }
      };
      closeBtn.addEventListener('click', closeDrawer);
      document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !drawer.hidden) closeDrawer(); });
      document.addEventListener('click', (e) => {
        if (!drawer.hidden && !drawer.contains(e.target) && !e.target.closest('button.src-pin')) closeDrawer();
      });
      pins.forEach(btn => {
        btn.setAttribute('aria-expanded', 'false');
        btn.addEventListener('click', (e) => {
          e.stopPropagation();
          const key = btn.getAttribute('data-src-pin');
          const entry = bank[key];
          if (!entry) return;
          if (activeBtn === btn && !drawer.hidden) { closeDrawer(); return; }
          if (activeBtn) activeBtn.setAttribute('aria-expanded', 'false');
          activeBtn = btn;
          btn.setAttribute('aria-expanded', 'true');
          citeEl.textContent = (entry.author || '') + ' · p. ' + (entry.printed_page || entry.pdf_page || '');
          quoteEl.textContent = entry.excerpt || '';
          drawer.hidden = false;
        });
      });
    }
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
