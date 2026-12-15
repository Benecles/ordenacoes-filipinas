// Scrollytelling: each .step names the figure panel it needs (data-panel).
// Without JS the first panel of each stage stays visible and the text reads normally.
(function () {
  if (!('IntersectionObserver' in window)) return;
  var stages = [];
  document.querySelectorAll('.scrolly').forEach(function (block) {
    var panels = block.querySelectorAll('.panel[id]');
    var steps = Array.prototype.slice.call(block.querySelectorAll('.step[data-panel]'));
    if (!panels.length || !steps.length) return;
    block.setAttribute('data-curso-scrolly', '');
    var caption = block.querySelector('.stage-count');
    var counter = block.querySelector('.stage-step');
    var fig = block.querySelector('figure, .stage');
    var active = null;
    var observer;

    function show(step) {
      if (active === step) return;
      active = step;
      var id = step.getAttribute('data-panel');
      steps.forEach(function (s) { s.classList.toggle('on', s === step); });
      panels.forEach(function (panel) { panel.classList.toggle('on', panel.id === id); });
      if (caption) caption.textContent = step.getAttribute('data-slides') || '';
      if (counter) counter.textContent = (steps.indexOf(step) + 1) + ' / ' + steps.length;
    }

    function observe() {
      if (observer) observer.disconnect();
      // IntersectionObserver resolves percentage margins against width. Use height
      // in pixels so the activation band stays in the viewport on wide displays.
      var inPlace = fig && getComputedStyle(fig).position !== 'sticky';
      var upper = innerHeight * (inPlace ? .62 : .45);
      var lower = innerHeight * (inPlace ? .30 : .45);
      var center = (upper + innerHeight - lower) / 2;
      observer = new IntersectionObserver(function (entries) {
        var closest = null;
        var distance = Infinity;
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          var rect = entry.boundingClientRect;
          var gap = Math.abs((rect.top + rect.bottom) / 2 - center);
          if (gap < distance) {
            distance = gap;
            closest = entry.target;
          }
        });
        if (closest) show(closest);
      }, { rootMargin: '-' + Math.round(upper) + 'px 0px -' + Math.round(lower) + 'px 0px' });
      steps.forEach(function (step) { observer.observe(step); });
    }

    stages.push(observe);
    observe();
  });
  if (!stages.length) return;
  // Resize can arrive many times while the browser chrome or window is moving.
  var width = innerWidth;
  var height = innerHeight;
  var pending;
  addEventListener('resize', function () {
    if (width === innerWidth && height === innerHeight) return;
    width = innerWidth;
    height = innerHeight;
    clearTimeout(pending);
    pending = setTimeout(function () { stages.forEach(function (observe) { observe(); }); }, 120);
  });
})();

// Reading progress hairline + remember the last lesson opened (per-viewer convenience only).
(function () {
  var m = location.pathname.match(/aula-(\d\d)\.html$/);
  if (!m) return;
  function mountProgress() {
    var bar = document.createElement('div');
    bar.className = 'read-progress';
    bar.setAttribute('data-metodologia-progress', '');
    bar.setAttribute('aria-hidden', 'true');
    document.body.appendChild(bar);
    var raf = 0;
    var distance = 0;
    function update() {
      raf = 0;
      bar.style.transform = 'scaleX(' + (distance > 0 ? Math.max(0, Math.min(1, scrollY / distance)) : 0) + ')';
    }
    function queue() {
      if (!raf) raf = requestAnimationFrame(update);
    }
    function measure() {
      distance = document.documentElement.scrollHeight - innerHeight;
      queue();
    }
    addEventListener('scroll', queue, { passive: true });
    addEventListener('resize', measure);
    if ('ResizeObserver' in window) new ResizeObserver(measure).observe(document.body);
    measure();
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mountProgress, { once: true });
  } else {
    mountProgress();
  }
  try {
    var t = document.title.split(' · ')[0];
    localStorage.setItem('ordenacoes-read:' + location.pathname, '1');
    if (!localStorage.getItem('ordenacoes-no-resume')) localStorage.setItem('ordenacoes-dla-last', JSON.stringify({ n: m[1], t: t }));
  } catch (e) {}
})();

// Printing: light theme, every answer open, and each step printed next to its own figure.
(function () {
  var saved = null, opened = [], clones = [];
  addEventListener('beforeprint', function () {
    var r = document.documentElement;
    saved = r.dataset.theme || null; delete r.dataset.theme;
    document.querySelectorAll('details:not([open])').forEach(function (d) { d.open = true; opened.push(d); });
    document.querySelectorAll('.scrolly .step').forEach(function (s) {
      var p = document.getElementById(s.getAttribute('data-panel'));
      var card = s.querySelector('.card');
      if (!p || !card) return;
      var c = p.cloneNode(true);
      c.removeAttribute('id'); c.classList.remove('panel', 'on'); c.classList.add('print-fig');
      c.querySelectorAll('[id]').forEach(function (n) { n.id = n.id + '-print'; });
      c.querySelectorAll('[marker-end]').forEach(function (n) { n.setAttribute('marker-end', n.getAttribute('marker-end').replace(/\)$/, '-print)')); });
      card.insertBefore(c, card.firstChild); clones.push(c);
    });
  });
  addEventListener('afterprint', function () {
    if (saved) document.documentElement.dataset.theme = saved;
    opened.forEach(function (d) { d.open = false; }); opened = [];
    clones.forEach(function (c) { c.remove(); }); clones = [];
  });
})();

// Figure elements with data-go="<panel id>" take the reader to the step that shows that panel.
(function () {
  function go(el) {
    var step = document.querySelector('.step[data-panel="' + el.getAttribute('data-go') + '"]');
    if (step) step.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }
  document.addEventListener('click', function (e) {
    var el = e.target.closest && e.target.closest('[data-go]');
    if (el) go(el);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    var el = e.target.closest && e.target.closest('[data-go]');
    if (el) { e.preventDefault(); go(el); }
  });
})();

// Text ↔ figure links: everything sharing a data-lk key lights up together (hover, or tap on touch screens).
(function () {
  var groups = {};
  document.querySelectorAll('[data-lk]').forEach(function (el) {
    var k = el.getAttribute('data-lk');
    (groups[k] = groups[k] || []).push(el);
  });
  if (!Object.keys(groups).length) return;
  var pinned = null;
  function set(k, on) { (groups[k] || []).forEach(function (el) { el.classList.toggle('on', on); }); }
  document.addEventListener('mouseover', function (e) {
    var el = e.target.closest && e.target.closest('[data-lk]');
    if (el && !pinned) set(el.getAttribute('data-lk'), true);
  });
  document.addEventListener('mouseout', function (e) {
    var el = e.target.closest && e.target.closest('[data-lk]');
    if (el && !pinned) set(el.getAttribute('data-lk'), false);
  });
  document.addEventListener('click', function (e) {
    var el = e.target.closest && e.target.closest('.lk[data-lk]');
    if (pinned) { set(pinned, false); if (el && el.getAttribute('data-lk') === pinned) { pinned = null; return; } pinned = null; }
    if (el && matchMedia('(hover: none)').matches) { pinned = el.getAttribute('data-lk'); set(pinned, true); }
  });
})();

// "Place your bets": answers stay hidden until the reader picks an option; then the court's side is marked.
(function () {
  document.querySelectorAll('.bet').forEach(function (bet) {
    bet.classList.add('js-waiting');
    bet.querySelectorAll('button[data-opt]').forEach(function (b) {
      b.addEventListener('click', function () {
        bet.querySelectorAll('button[data-opt]').forEach(function (o) {
          o.setAttribute('aria-pressed', String(o === b));
          if (o.hasAttribute('data-court')) o.classList.add('court');
        });
        bet.classList.remove('js-waiting');
      });
    });
  });
})();

// Phone: tap a pinned figure to tuck it up for more reading room; tap again to bring it back. One setting for the page.
(function () {
  var mq = matchMedia('(max-width:860px) and (orientation:portrait)');
  var stages = document.querySelectorAll('.scrolly .stage');
  function mark() {
    stages.forEach(function (st) {
      var f = st.querySelector('figure');
      var ok = mq.matches && getComputedStyle(st).position === 'sticky';
      st.classList.toggle('tuckable', ok);
      if (!f) return;
      if (ok) { f.setAttribute('tabindex', '0'); f.setAttribute('role', 'button'); f.setAttribute('aria-expanded', String(!document.body.classList.contains('figs-tucked'))); }
      else { f.removeAttribute('tabindex'); f.removeAttribute('role'); f.removeAttribute('aria-expanded'); }
    });
  }
  function toggle() {
    var on = document.body.classList.toggle('figs-tucked');
    stages.forEach(function (s) { var f = s.querySelector('figure'); if (f && s.classList.contains('tuckable')) f.setAttribute('aria-expanded', String(!on)); });
  }
  stages.forEach(function (st) {
    var f = st.querySelector('figure');
    if (!f) return;
    f.addEventListener('click', function (e) {
      if (!st.classList.contains('tuckable') || e.target.closest('a,button,input,select,summary')) return;
      toggle();
    });
    f.addEventListener('keydown', function (e) {
      if ((e.key === 'Enter' || e.key === ' ') && st.classList.contains('tuckable') && e.target === f) { e.preventDefault(); toggle(); }
    });
  });
  mark();
  (mq.addEventListener ? mq.addEventListener('change', mark) : mq.addListener(mark));
})();

// The review follows exam order. Aula 10 has no question of its own.
(() => {
  const match = /\/aula-(\d{2})\.html$/.exec(location.pathname);
  const hero = document.querySelector("header.hero");
  if (!match || !hero) return;
  const lesson = Number(match[1]);
  if (lesson < 1 || lesson > 15) return;
  const target = [
    "p1-q05", "p1-q02", "p1-q04", "p1-q01", "p1-q03", "p1-q07",
    "p2-q01", "p2-q10", "p2-q05", "sec-p2", "p2-q02", "p2-q03",
    "p2-q04", "p2-q06", "p2-q07"
  ][lesson - 1];
  const link = document.createElement("a");
  link.className = "mj-exam-link";
  link.href = "revisao-provas.html#" + target;
  link.textContent = "Aprofundar e praticar para a prova →";
  hero.append(link);
})();

// Put the study controls in the Metodologia lesson header so they can share
// its reading boundary on a phone. The shared deck loads asynchronously.
(function () {
  function mountStudyDock() {
    var bar = document.querySelector('nav.topbar');
    if (!bar || !/aula-\d{2}\.html$/.test(location.pathname)) return;

    function moveDock() {
      var dock = document.querySelector('body > .of-dock');
      if (!dock) return false;
      bar.appendChild(dock);
      bar.classList.add('mj-has-study-dock');
      return true;
    }

    if (moveDock()) return;
    var observer = new MutationObserver(function () {
      if (moveDock()) observer.disconnect();
    });
    observer.observe(document.body, { childList: true });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mountStudyDock, { once: true });
  } else {
    mountStudyDock();
  }
})();

// Fill each reading clock once, when a touch reader scrolls it into view.
(function () {
  if (!('IntersectionObserver' in window)
      || !matchMedia('(hover: none) and (prefers-reduced-motion: no-preference)').matches) return;

  function observeClocks() {
    var register = document.querySelector('.register');
    if (!register) return;
    var clocks = register.querySelectorAll('.reg-clock');
    if (!clocks.length) return;

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting || entry.intersectionRatio < 0.5) return;
        entry.target.classList.add('is-revealed');
        observer.unobserve(entry.target);
      });
    }, { threshold: 0.5 });

    register.classList.add('clocks-observed');
    clocks.forEach(function (clock) { observer.observe(clock); });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', observeClocks, { once: true });
  } else {
    observeClocks();
  }
})();
