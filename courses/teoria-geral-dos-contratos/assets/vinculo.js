/* o vínculo: the page as one cord. Opt in with data-vinculo on <main>; chapters carry data-nome.
   1. a spine down the left margin (twist tightens with the reading line; chapters are knots)
   2. glossed folios: .glosa blocks after a .fonte join it and bracket its .key term. Drawings only; text never moves. */
(function () {
  var root = document.querySelector('[data-vinculo]');
  if (!root) return;
  var NS = 'http://www.w3.org/2000/svg';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var wide = matchMedia('(min-width:1100px)');
  function el(n, a) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); return e; }

  /* ---------- spine ---------- */
  var chs = [].slice.call(root.querySelectorAll('.chapter[data-nome]'));
  var nav, svg, knots = [], H = 0, docH = 1, tops = [], lastP = -1;
  if (chs.length) {
    nav = document.createElement('nav');
    nav.className = 'vinculo-spine';
    nav.setAttribute('aria-label', 'Capítulos da aula');
    svg = el('svg', { 'aria-hidden': 'true' });
    nav.appendChild(svg);
    chs.forEach(function (c, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'vinculo-knot';
      b.innerHTML = '<span class="dot"></span><span class="lab"></span>';
      b.querySelector('.lab').textContent = c.getAttribute('data-nome');
      b.setAttribute('aria-label', 'Ir ao capítulo ' + (i + 1) + ': ' + c.getAttribute('data-nome'));
      b.addEventListener('click', function () { c.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); });
      nav.appendChild(b); knots.push(b);
    });
    document.body.appendChild(nav);
  }
  var CX = 16, AMP = 3.6, VM = 98;
  function draw(yp) {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var segs = [], ph = 0, y, k = 0, cur = null;
    var period = function (yy) {
      if (reduce) return 44;
      var t = Math.max(0, Math.min(1, (yy - (yp - 90)) / 90));   // laid behind the reading line, hardly twisted ahead of it
      return 30 + (150 - 30) * t;
    };
    for (y = 0; y <= H; y += 2) {
      ph += (2 / period(y)) * 2 * Math.PI;
      var kk = Math.floor(ph / Math.PI);
      var ta = Math.min(1, y / 14, (H - y) / 14);
      var dx = AMP * Math.sin(ph) * ta;
      if (!cur || kk !== cur.k) { cur = { k: kk, a: [], b: [] }; segs.push(cur); if (segs.length > 1) { var pv = segs[segs.length - 2]; cur.a.push(pv.a[pv.a.length - 1]); cur.b.push(pv.b[pv.b.length - 1]); } }
      cur.a.push([CX + dx, y]); cur.b.push([CX - dx, y]);
    }
    function d(pts) { return 'M' + pts.map(function (p) { return p[0].toFixed(1) + ',' + p[1]; }).join(' L'); }
    segs.forEach(function (s) {
      var over = s.k % 2 ? s.b : s.a, under = s.k % 2 ? s.a : s.b;
      svg.appendChild(el('path', { d: d(under), 'class': 'under' }));
      svg.appendChild(el('path', { d: d(over), 'class': 'halo' }));
      svg.appendChild(el('path', { d: d(over) }));
    });
    if (!reduce) svg.appendChild(el('circle', { cx: CX, cy: Math.max(3, Math.min(H - 3, yp)), r: 2.6, 'class': 'here' }));
  }
  function measure() {
    if (!nav || !wide.matches) return;
    /* the margin is what lies left of the leftmost content, not of <main> (pages differ: .tgc-body, .lesson-body) */
    var lx = Infinity;
    [].forEach.call(root.querySelectorAll('.chapter p, .chapter h2, .chapter figure, .chapter aside, .chapter table'), function (e) {
      var r = e.getBoundingClientRect(); if (r.width > 40 && r.left < lx) lx = r.left;
    });
    if (!isFinite(lx)) lx = root.getBoundingClientRect().left;
    VM = Math.max(40, Math.round(lx) - 16);
    nav.style.setProperty('--vm', VM + 'px');
    nav.classList.toggle('narrow', VM < 130);  /* no room left of the cord: knots only, names stay in aria-label */
    CX = Math.max(14, VM - 18);
    nav.style.setProperty('--cx', CX + 'px');
    H = nav.clientHeight;
    var de = document.documentElement;
    docH = Math.max(1, de.scrollHeight);
    tops = chs.map(function (c) { return c.getBoundingClientRect().top + window.scrollY; });
    knots.forEach(function (b, i) { b.style.top = Math.round(tops[i] / docH * H) + 'px'; });
    svg.setAttribute('viewBox', '0 0 ' + (CX + 12) + ' ' + H); svg.style.width = (CX + 12) + 'px';
    lastP = -1; update();
  }
  function update() {
    if (!nav || !wide.matches) return;
    nav.classList.toggle('away', chs[0].getBoundingClientRect().top > innerHeight * 0.55);  /* clear of the hero until the first chapter */
    var line = window.scrollY + innerHeight * 0.35;
    var yp = Math.max(0, Math.min(H, line / docH * H));
    var on = -1;
    tops.forEach(function (t, i) { if (t <= line + 4) on = i; });
    knots.forEach(function (b, i) { b.classList.toggle('on', i === on); });
    if (reduce) { if (lastP < 0) draw(0); lastP = 0; return; }
    if (Math.abs(yp - lastP) >= 1) { lastP = yp; draw(yp); }
  }
  var tick = false;
  function onScroll() { if (tick) return; tick = true; requestAnimationFrame(function () { tick = false; update(); }); }

  /* ---------- glossed folios ---------- */
  var glosas = [].slice.call(root.querySelectorAll('.glosa'));
  glosas.forEach(function (g) { var a = g.previousElementSibling; if (a && a.matches('aside.fonte')) { a.appendChild(g); a.classList.add('glosada'); } });
  var folios = [].slice.call(root.querySelectorAll('aside.fonte.glosada .glosa'));
  function all() { measure(); folios.forEach(function (g) { folioIn(g.parentNode, g); }); }
  function folioIn(a, g) {
    var old = a.querySelector('svg.gl-ink'); if (old) old.remove();
    g.style.removeProperty('--gy');
    var key = a.querySelector('.key'), bq = a.querySelector('blockquote');
    if (!wide.matches || !key || !bq) return;
    var ar = a.getBoundingClientRect(), br = bq.getBoundingClientRect();
    var rects = [].slice.call(key.getClientRects()).filter(function (r) { return r.width > 2; });
    if (!rects.length) return;
    var top = Math.min.apply(null, rects.map(function (r) { return r.top; }));
    var bot = Math.max.apply(null, rects.map(function (r) { return r.bottom; }));
    var mid = (top + bot) / 2;
    g.style.setProperty('--gy', Math.max(0, mid - br.top - 12).toFixed(0) + 'px');
    var s = el('svg', { 'class': 'gl-ink', 'aria-hidden': 'true' });
    var xb = br.right - ar.left + 14, yt = top - ar.top - 1, yb = bot - ar.top + 1, ym = mid - ar.top;
    s.appendChild(el('path', { d: 'M' + (xb - 6) + ',' + yt + ' H' + xb + ' V' + yb + ' H' + (xb - 6) }));
    s.appendChild(el('path', { d: 'M' + xb + ',' + ym + ' H' + (xb + 28) }));
    a.appendChild(s);
  }
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', function () { all(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(all);
  addEventListener('load', all);
  all();
})();
