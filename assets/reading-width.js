/* Reading width the reader can set (desktop only). Hover beside a paragraph and drag the line: the text widens or narrows
   equally on both sides, so it stays centred. Double-click returns to the page's own width. One width per browser, for all lessons.
   Lessons are built in many ways, so nothing here names a course: the page is measured, and only centred running text follows.
   Wide quotations, drawings, cards, side-by-side blocks and exercises keep their width. Until a reader sets a width, no lesson changes.
   Loaded by highlight-panel.js. */
(function () {
  if (window.__ofReadingWidth) return; window.__ofReadingWidth = true;
  var MIN = 540, WIDE = 820, GAP = 24, NOTE = 200, KEY = 'of-largura', root = document.documentElement;
  var desk = matchMedia('(hover:hover) and (pointer:fine) and (min-width:1000px)');
  var SKIP = '.bank-question,blockquote,aside,figure,details,table,li,dd,nav,header,footer,form,fieldset,dialog,button,.card,.xq,.bet,.quiz,.step,.stage,.hero,[class*="cu-hl"],[role="dialog"]';
  var std = 0, max = 0, width = 0, cols = [], loose = [], rows = [], inner = [], items = [], L, R, para = null, drag = null;

  function stored() { try { var v = parseFloat(localStorage.getItem(KEY)); return v >= 300 && v <= 2000 ? v : 0; } catch (e) { return 0; } }
  function save() { try { width === std ? localStorage.removeItem(KEY) : localStorage.setItem(KEY, width); } catch (e) {} }
  function clamp(w) { return Math.max(MIN, Math.min(max, Math.round(w))); }

  function plain(el) { var s = getComputedStyle(el); return (s.display === 'block' || s.display === 'flow-root') && s.float === 'none' && !parseFloat(s.borderLeftWidth) && !parseFloat(s.borderRightWidth) && s.columnCount === 'auto' && !/mono/i.test(s.fontFamily.split(',')[0]); }
  /* find the page's running text at its natural width */
  function measure() {
    root.classList.remove('lg-set');
    cols.forEach(function (e) { e.classList.remove('lg-col'); }); loose.forEach(function (e) { e.classList.remove('lg-txt'); }); rows.forEach(function (e) { e.classList.remove('lg-row', 'lg-row1', 'lg-row2'); });
    inner.forEach(function (e) { e.classList.remove('lg-in'); e.style.removeProperty('--lg-in'); });
    cols = []; loose = []; rows = []; inner = []; items = []; std = 0;
    if (!desk.matches) return;
    var mid = root.clientWidth / 2, tally = {}, room = {}, found = [];
    document.querySelectorAll('p').forEach(function (p) {
      if (p.textContent.length < 60 || p.closest(SKIP)) return;
      var b = p.getBoundingClientRect(), k = p.parentElement;
      if (b.width < 480 || Math.abs((b.left + b.right) / 2 - mid) > 3 || !plain(p) || !plain(k)) return;
      var kb = k.getBoundingClientRect(), own = kb.width <= 760 && Math.abs(kb.width - b.width) < 5 && k !== document.body && k.tagName !== 'MAIN';
      found.push({ p: p, k: k, own: own, w: b.width });
      var key = Math.round(b.width); tally[key] = (tally[key] || 0) + p.textContent.length;
      room[key] = Math.max(room[key] || 0, own ? k.parentElement.clientWidth : kb.width);
    });
    if (found.length < 3) return;                                 // no running text to speak of
    std = +Object.keys(tally).sort(function (a, b) { return tally[b] - tally[a]; })[0];
    max = Math.floor(Math.min(Math.max(WIDE, std), Math.max(room[std], std)));
    found.forEach(function (f) {
      if (Math.abs(f.w - std) > 30) return;                       // a deliberately different measure stays as it is
      if (f.own) { if (cols.indexOf(f.k) < 0 && !f.k.parentElement.closest('.lg-col')) { f.k.classList.add('lg-col'); cols.push(f.k); } }
      else [].forEach.call(f.k.children, function (e) {
        if (!/^(P|UL|OL|H3|H4|H5)$/.test(e.tagName) || loose.indexOf(e) >= 0 || !plain(e)) return;
        var b = e.getBoundingClientRect(); if (b.width && (Math.abs((b.left + b.right) / 2 - mid) > 3 || Math.abs(b.width - std) > 30)) return;
        e.classList.add('lg-txt'); loose.push(e);
      });
      items.push(f.p);
    });
    /* text inside a column that has a slightly smaller limit of its own keeps the same difference */
    cols.forEach(function (k) {
      var kb = k.getBoundingClientRect();
      [].forEach.call(k.children, function (e) {
        if (!/^(P|UL|OL|H3|H4|H5)$/.test(e.tagName) || getComputedStyle(e).maxWidth === 'none') return;
        var b = e.getBoundingClientRect(), d = kb.width - b.width; if (!b.width || d < 1 || d > 140 || Math.abs(b.left - kb.left) > 3) return;
        e.style.setProperty('--lg-in', d + 'px'); e.classList.add('lg-in'); inner.push(e);
      });
    });
    /* a centred column with a margin note beside it: the column may grow while the note keeps a readable width */
    cols.forEach(function (k) {
      var g = k.parentElement, s = getComputedStyle(g); if (s.display !== 'grid' || rows.indexOf(g) >= 0) return;
      var t = s.gridTemplateColumns.split(' ').map(parseFloat), three = t.length === 3 && Math.abs(t[1] - std) < 5, two = t.length === 2 && Math.abs(t[0] - std) < 5 && parseFloat(s.paddingLeft) > 100;
      if (t.length === 1) { rows.push(g); g.classList.add('lg-row1'); return; }          // the note has dropped below the text
      if (!three && !two) return;
      rows.push(g); g.classList.add(three ? 'lg-row' : 'lg-row2');
      max = Math.min(max, Math.max(std, Math.floor(g.clientWidth - 2 * (NOTE + (parseFloat(s.columnGap) || 0)))));
    });
    if (max - MIN < 60) std = 0;
  }
  function apply(w) {
    if (!std) return; width = clamp(w); if (Math.abs(width - std) < 1) width = std;
    root.style.setProperty('--leitura', width + 'px'); root.classList.toggle('lg-set', width !== std); say();
  }

  var css = document.createElement('style');
  css.textContent = '@media screen{.lg-set .lg-col,.lg-set .lg-txt{max-width:var(--leitura)!important;width:auto!important;margin-left:auto!important;margin-right:auto!important}' +
    '.lg-set .lg-in{max-width:calc(var(--leitura) - var(--lg-in))!important}' +
    '.lg-set .lg-row{grid-template-columns:minmax(0,1fr) var(--leitura) minmax(0,1fr)!important}.lg-set .lg-row1{grid-template-columns:minmax(0,1fr)!important}.lg-set .lg-row2{grid-template-columns:var(--leitura) minmax(0,1fr)!important;padding-left:calc((100% - var(--leitura))/2)!important}}' +
    '.lg{position:absolute;z-index:40;width:22px;margin-left:-11px;cursor:ew-resize;opacity:0;pointer-events:none;transition:opacity .14s;touch-action:none;outline:none}' +
    '.lg::before{content:"";position:absolute;left:10px;top:0;bottom:0;border-left:2px solid var(--conc,#b4432a)}' +
    '.lg.on{opacity:.75;pointer-events:auto}.lg.on:hover,.lg.drag,.lg:focus-visible{opacity:1}.lg.twin{opacity:.5;pointer-events:none}' +
    '.lg span{position:absolute;top:-22px;left:50%;transform:translateX(-50%);white-space:nowrap;font:600 12px/1 var(--sans,sans-serif);color:var(--conc,#b4432a);opacity:0;transition:opacity .14s}' +
    '.lg.drag span,.lg:focus-visible span{opacity:1}' +
    'html.lg-drag,html.lg-drag *{cursor:ew-resize!important;user-select:none!important;-webkit-user-select:none!important}html.lg-drag{overflow-anchor:none}' +
    '@media print{.lg{display:none}}@media (prefers-reduced-motion:reduce){.lg,.lg span{transition:none}}';
  document.head.appendChild(css);

  function make(side) {
    var e = document.createElement('div'); e.className = 'lg'; e.dataset.side = side; e.style.top = '0'; e.appendChild(document.createElement('span'));
    if (side === 'left') { e.setAttribute('role', 'slider'); e.setAttribute('aria-label', 'Largura do texto'); e.title = 'Arraste para mudar a largura do texto; dois cliques voltam ao padrão'; }
    else e.setAttribute('aria-hidden', 'true');
    document.body.appendChild(e); return e;
  }
  function say() {
    if (!L) return; var t = width === std ? 'padrão' : width === MIN ? 'mínimo' : width === max ? 'máximo' : (width > std ? '+' : '−') + Math.round(Math.abs(width / std - 1) * 100) + '%';
    L.lastChild.textContent = R.lastChild.textContent = t; L.setAttribute('aria-valuemin', MIN); L.setAttribute('aria-valuemax', max); L.setAttribute('aria-valuenow', width); L.setAttribute('aria-valuetext', t);
  }
  function place() {
    if (!para) return; var b = para.getBoundingClientRect(), o = document.body.getBoundingClientRect(), pos = getComputedStyle(document.body).position !== 'static';
    var dx = pos ? -o.left : scrollX, dy = pos ? -o.top : scrollY;
    [[L, Math.max(12, b.left - GAP)], [R, Math.min(root.clientWidth - 12, b.right + GAP)]].forEach(function (x) { x[0].style.left = x[1] + dx + 'px'; x[0].style.top = b.top + dy + 'px'; x[0].style.height = b.height + 'px'; });
  }
  function show(side) { [L, R].forEach(function (e) { e.classList.toggle('on', e.dataset.side === side); }); }
  function hide() { if (!drag && L) { show(null); para = null; } }

  var last = 0;
  addEventListener('pointermove', function (e) {
    if (drag || !std || e.buttons || e.pointerType === 'touch' || e.timeStamp - last < 24) return; last = e.timeStamp;
    if (e.target.closest && e.target.closest('.lg.on')) return;
    var hit = null, side = null, over = e.target;
    for (var i = 0; i < items.length; i++) {
      var b = items[i].getBoundingClientRect(); if (e.clientY < b.top - 6 || e.clientY > b.bottom + 6 || !b.width) continue;
      if (e.clientX > b.left - 90 && e.clientX < b.left + 40) { hit = items[i]; side = 'left'; } else if (e.clientX < b.right + 90 && e.clientX > b.right - 40) { hit = items[i]; side = 'right'; }
      if (hit) break;
    }
    if (hit && over.closest && !hit.contains(over) && !over.contains(hit)) hit = null;          // a margin note or drawing sits there
    if (!hit) return hide(); para = hit; place(); show(side);
  }, { passive: true });

  function gridStep() { var m = (getComputedStyle(document.body).backgroundSize.match(/[\d.]+px/g) || []).map(parseFloat).filter(Boolean); return m.length ? Math.min.apply(0, m) : 0; }
  function settle(w, centre) {
    if (Math.abs(w - std) < 8) return std;
    var g = gridStep(); if (!g) return w;
    var x = centre - w / 2 - GAP, near = Math.round(x / g) * g;
    return Math.abs(near - x) < 3 ? w + 2 * (x - near) : w;
  }
  function setKeeping(w) {            // the paragraph in hand must not slide away while the text above it reflows
    var t = para.getBoundingClientRect().top; apply(w); scrollBy({ top: para.getBoundingClientRect().top - t, behavior: 'instant' }); place();
  }
  function down(e) {
    if (e.button || !para) return; e.preventDefault(); var b = para.getBoundingClientRect(), me = e.currentTarget;
    drag = { x: e.clientX, w: width, s: me === L ? -1 : 1, c: (b.left + b.right) / 2, me: me, id: e.pointerId };
    try { me.setPointerCapture(e.pointerId); } catch (x) {}
    [L, R].forEach(function (x) { x.classList.add('drag', 'on'); if (x !== me) x.classList.add('twin'); }); root.classList.add('lg-drag');
  }
  var raf = 0;
  function want(e) { return settle(clamp(drag.w + 2 * drag.s * (e.clientX - drag.x)), drag.c); }
  function move(e) { if (!drag) return; var w = want(e); cancelAnimationFrame(raf); raf = requestAnimationFrame(function () { if (drag) setKeeping(w); }); }
  function up(e) {
    if (!drag) return; cancelAnimationFrame(raf); var side = drag.me.dataset.side;
    if (e.type === 'pointerup' && Math.abs(e.clientX - drag.x) > 1) { setKeeping(want(e)); save(); } else setKeeping(drag.w);
    drag = null; root.classList.remove('lg-drag'); [L, R].forEach(function (x) { x.classList.remove('drag', 'twin'); }); show(side);
  }
  function key(e) {
    var d = { ArrowLeft: -20, ArrowRight: 20, ArrowUp: 20, ArrowDown: -20 }[e.key]; if (!para || (!d && e.key !== 'Home')) return;
    e.preventDefault(); e.stopPropagation(); setKeeping(d ? width + d : std); save();
  }
  function start() {
    if (drag) return; hide(); measure(); if (!std) { if (L) L.tabIndex = -1; return; }
    if (!L) {
      L = make('left'); R = make('right');
      [L, R].forEach(function (e) {
        e.addEventListener('pointerdown', down); e.addEventListener('pointermove', move); e.addEventListener('pointerup', up); e.addEventListener('pointercancel', up);
        e.addEventListener('dblclick', function () { if (para) { setKeeping(std); save(); } });
      });
      L.addEventListener('focus', function () { if (drag || para) return; para = items.find(function (p) { var b = p.getBoundingClientRect(); return b.width && b.bottom > 120 && b.top < innerHeight - 80; }) || null; if (para) { place(); show('left'); } });
      L.addEventListener('blur', hide); L.addEventListener('keydown', key);
      document.addEventListener('pointerleave', hide);
    }
    L.tabIndex = 0; apply(stored() || std);
  }
  var t = 0, seen = root.clientWidth;
  addEventListener('resize', function () { if (root.clientWidth === seen) return; seen = root.clientWidth; clearTimeout(t); t = setTimeout(start, 120); });
  addEventListener('storage', function (e) { if (e.key === KEY && std && !drag) apply(stored() || std); });
  start();
  if (document.readyState !== 'complete') addEventListener('load', start);            // widths in "ch" settle only once the fonts are in
  if (document.fonts && document.fonts.status !== 'loaded') document.fonts.ready.then(start);
})();
