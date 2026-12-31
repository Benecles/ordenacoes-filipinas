/* Ordenações Filipinas — Study Deck: Global Legal Search (Cmd+K / Ctrl+K), Reading Progress Hairline,
   and Live Chapter Outline (Sumário, Cmd+J). Pure vanilla JS, zero dependencies, 100% offline-capable,
   strictly using house tokens (surface.paper, surface.night, colour.ink, colour.blue, colour.orange). */
(function () {
  if (window.__ofStudyDeck) return;
  if (/\/backstage(\/|$)/.test(location.pathname)) return;
  window.__ofStudyDeck = true;

  var scriptSrc = (document.currentScript && document.currentScript.src) || '';
  var rootUrl = './';
  try { rootUrl = new URL('../', scriptSrc).href; } catch (_) {}

  var curCourse = (location.pathname.match(/\/courses\/([^/]+)\//) || [])[1] || '';
  var isMac = /Mac|iPhone|iPad|iPod/i.test(navigator.platform || navigator.userAgent || '');
  var modKey = isMac ? '⌘' : 'Ctrl+';

  function fold(s) {
    return String(s || '').toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '');
  }

  // 1. Scoped drafting-table CSS (strictly house tokens, light + night native)
  var style = document.createElement('style');
  style.textContent = [
    '.of-prog{position:fixed;top:0;left:0;height:3px;width:0;background:var(--conc,#b4432a);z-index:95;pointer-events:none;transition:width .08s linear}',
    '.read-progress{z-index:95}',
    '.of-dock{position:fixed;right:14px;bottom:56px;z-index:81;display:flex;flex-direction:column;align-items:flex-end;gap:7px}',
    '.of-btn{display:inline-flex;align-items:center;gap:7px;border:0;border-bottom:1px solid transparent;background:transparent;color:var(--ink-2,#4d5662);box-shadow:none;padding:3px 2px;font:500 10.5px/1 var(--mono,monospace);letter-spacing:.08em;text-transform:uppercase;cursor:pointer;opacity:1;transition:color .2s,border-color .2s}.of-btn:hover,.of-btn:focus-visible{opacity:1;border-bottom-color:var(--ink-2,#4d5662);outline:none}', /* 28/11 CEO: quiet corner marks (chairman 25/09 'hidden features ... not in your face'; HOUSE T5.9 no boxes or shadows) */
    '.of-btn:hover,.of-btn:focus-visible{color:var(--dif,#2b5597)}',
    '@media(max-width:760px) and (orientation:portrait){.of-btn{background:var(--paper,#f2eee3);padding:4px 6px}}', /* 29/12: on phones the corner marks sat on top of body text; a paper patch (no border, no shadow) keeps them quiet but legible */
    '.of-btn kbd{font:500 10px/1 var(--mono,monospace);padding:0;border:0;color:inherit;opacity:.8}',
    '.of-backdrop{position:fixed;inset:0;z-index:120;background:rgba(12,15,22,.46);display:grid;place-items:start center;padding:min(10vh,84px) 16px 24px}',
    '.of-backdrop[hidden],.of-toc[hidden]{display:none}',
    '.of-modal{width:min(680px,100%);max-height:min(76dvh,640px);display:flex;flex-direction:column;background:var(--paper,#f2eee3);color:var(--ink,#1d2530);border:1.5px solid var(--ink,#1d2530);box-shadow:7px 7px 0 var(--grid-major,#c9c1aa);overflow:hidden}',
    '.of-head{display:flex;align-items:center;gap:10px;padding:12px 16px;border-bottom:1.5px solid var(--ink,#1d2530);background:var(--paper-2,var(--paper,#f2eee3))}',
    '.of-head input{flex:1;min-width:0;border:0;background:transparent;color:var(--ink,#1d2530);font:400 18px/1.3 var(--serif,Georgia,serif);outline:none}',
    '.of-head input::placeholder{color:var(--ink-2,#5c6570);font-style:italic}',
    '.of-head button{border:1px solid var(--ink-2,#5c6570);background:transparent;color:var(--ink-2,#5c6570);font:500 10px/1 var(--mono,monospace);letter-spacing:.08em;text-transform:uppercase;padding:5px 8px;cursor:pointer}',
    '.of-tabs{display:flex;flex-wrap:wrap;gap:6px;padding:9px 16px;border-bottom:1px solid var(--rule,#c9c1aa)}',
    '.of-tab{border:1px solid var(--rule,#c9c1aa);background:transparent;color:var(--ink-2,#5c6570);padding:4px 9px;font:500 10.5px/1.3 var(--mono,monospace);letter-spacing:.06em;text-transform:uppercase;cursor:pointer}',
    '.of-tab[aria-pressed="true"]{border-color:var(--dif,#2b5597);background:var(--dif-wash,rgba(43,85,151,.12));color:var(--dif,#2b5597);font-weight:600}',
    '.of-results{list-style:none;margin:0;padding:0;overflow:auto;flex:1}',
    '.of-results li{border-bottom:1px dotted var(--rule,#c9c1aa)}',
    '.of-results a{display:grid;grid-template-columns:76px minmax(0,1fr);gap:12px;padding:11px 16px;text-decoration:none;color:inherit;align-items:baseline}',
    '.of-results a:hover,.of-results a.of-sel{background:var(--dif-wash,rgba(43,85,151,.1));outline:none}',
    '.of-kind{font:600 10px/1.3 var(--mono,monospace);letter-spacing:.07em;text-transform:uppercase;color:var(--dif,#2b5597)}',
    '.of-kind.k-a{color:var(--conc,#b4432a)}.of-kind.k-t{color:var(--dif,#2b5597)}.of-kind.k-c{color:var(--ink,#1d2530)}',
    '.of-title{display:block;font:650 15px/1.3 var(--sans,system-ui,sans-serif);color:var(--ink,#1d2530)}',
    '.of-desc{display:block;margin-top:2px;font:400 13.5px/1.45 var(--serif,Georgia,serif);color:var(--ink-2,#5c6570)}',
    '.of-meta{display:block;margin-top:3px;font:500 10px/1.2 var(--mono,monospace);letter-spacing:.05em;text-transform:uppercase;color:var(--muted,#777)}',
    '.of-sec{padding:8px 16px 5px;font:600 10px/1.2 var(--mono,monospace);letter-spacing:.09em;text-transform:uppercase;color:var(--conc,#b4432a);background:var(--paper-2,var(--paper,#f2eee3));border-bottom:1px solid var(--rule,#c9c1aa)}',
    '.of-pct{display:inline-block;margin-left:6px;padding:1px 5px;border:1px solid var(--dif,#2b5597);color:var(--dif,#2b5597);font:600 9.5px/1.25 var(--mono,monospace);vertical-align:middle}',
    '.of-kind.k-r{color:var(--conc,#b4432a)}.of-kind.k-n{color:var(--ink,#1d2530)}',
    '.of-foot{display:flex;justify-content:space-between;gap:12px;padding:8px 16px;border-top:1px solid var(--rule,#c9c1aa);font:500 10px/1.4 var(--mono,monospace);letter-spacing:.05em;color:var(--ink-2,#5c6570)}',
    '.of-empty{padding:24px 18px;font:400 15px/1.55 var(--serif,Georgia,serif);color:var(--ink-2,#5c6570)}',
    '.of-toc{position:fixed;right:0;top:0;height:100dvh;width:min(340px,92vw);z-index:115;background:var(--paper,#f2eee3);color:var(--ink,#1d2530);border-left:1.5px solid var(--ink,#1d2530);box-shadow:-4px 0 0 var(--grid-major,#c9c1aa);display:flex;flex-direction:column;padding:20px 18px 24px;box-sizing:border-box}',
    '.of-toc header{display:flex;justify-content:space-between;align-items:baseline;padding-bottom:12px;border-bottom:1.5px solid var(--ink,#1d2530);margin-bottom:10px}',
    '.of-toc h2{margin:0;font:750 20px/1.15 var(--sans,system-ui,sans-serif)}',
    '.of-toc header button{border:1px solid var(--ink-2,#5c6570);background:transparent;color:inherit;font:500 10px/1 var(--mono,monospace);text-transform:uppercase;letter-spacing:.07em;padding:5px 8px;cursor:pointer}',
    '.of-toc ol{list-style:none;margin:0;padding:0;overflow:auto;flex:1}',
    '.of-toc li{border-bottom:1px dotted var(--rule,#c9c1aa)}',
    '.of-toc li a{display:grid;grid-template-columns:26px 1fr;gap:8px;padding:10px 4px;text-decoration:none;color:var(--ink,#1d2530);font:500 14px/1.4 var(--sans,system-ui,sans-serif)}',
    '.of-toc li a .n{font:600 11px/1.6 var(--mono,monospace);color:var(--ink-2,#5c6570)}',
    '.of-toc li a.on,.of-toc li a:hover{color:var(--dif,#2b5597)}',
    '.of-toc li a.on .n{color:var(--dif,#2b5597)}',
    '.of-toc-links{display:flex;flex-wrap:wrap;gap:12px;padding-top:12px;margin-top:10px;border-top:1px solid var(--rule,#c9c1aa);font:600 11px/1.4 var(--mono,monospace);text-transform:uppercase;letter-spacing:.06em}',
    '.of-toc-links a{text-decoration:none;color:var(--conc,#b4432a)}.of-toc-links a:hover{text-decoration:underline}',
    '@media(max-width:760px) and (orientation:portrait){.of-dock{right:10px;bottom:max(54px,calc(12px + env(safe-area-inset-bottom,0px)));gap:10px}.of-btn{min-height:44px;min-width:44px;padding:10px 12px;font-size:11px;justify-content:center}.of-btn kbd{display:none}.of-head button,.of-tab,.of-toc header button{min-height:44px;min-width:44px;padding:8px 12px}.of-toc li a{min-height:44px;align-items:center}.of-results a{grid-template-columns:1fr;gap:3px;min-height:44px}}',
    '@media(prefers-reduced-motion:reduce){.of-prog,.of-btn{transition:none!important}}',
    '@media(max-width:760px) and (orientation:portrait){html:has(.has-study-dock){scroll-padding-top:64px}.topbar.has-study-dock{position:sticky;top:0;z-index:82;gap:8px;padding:4px 12px;background:var(--paper,#f2eee3);border-bottom:1px solid var(--rule,#c9c1aa)}.has-study-dock>span{display:none}.topbar.has-study-dock>a{margin-inline-end:auto;min-width:0;flex:0 1 auto;display:block;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;line-height:44px}.has-study-dock>.theme-toggle{min-width:44px;min-height:44px;justify-content:center}.has-study-dock .tt-label{display:none}.has-study-dock>.of-dock{position:static;flex-direction:row;gap:2px}.has-study-dock .of-btn{padding-inline:6px}}', /* 31/12: lesson pages carry Sumário/Buscar in the sticky top bar on phones (was Metodologia-only) */
    '@media print{.of-prog,.of-dock,.of-backdrop,.of-toc{display:none!important}}'
  ].join('\n');
  document.head.appendChild(style);

  // 2. Floating dock
  var dock = document.createElement('div');
  dock.className = 'of-dock';
  var searchBtn = document.createElement('button');
  searchBtn.type = 'button';
  searchBtn.className = 'of-btn';
  searchBtn.setAttribute('aria-label', 'Buscar em todo o site');
  searchBtn.innerHTML = '<span>Buscar</span><kbd>' + modKey + 'K</kbd>';
  dock.appendChild(searchBtn);

  var PROG_KEY = 'ordenacoes-prog', PROG_MAX = 300;
  function normalizeProgPath(p) {
    if (typeof p !== 'string' || p.length > 240) return '';
    p = p.replace(/\/index\.html$/i, '/');
    return /^\/courses\/[a-z0-9-]+\/[a-z0-9][a-z0-9-]*\.html$/i.test(p) ? p : '';
  }
  function readProgMap() {
    try {
      var raw = JSON.parse(localStorage.getItem(PROG_KEY) || '{}');
      return raw && typeof raw === 'object' && !Array.isArray(raw) ? raw : {};
    } catch (_) { return {}; }
  }
  function writeProgMap(map) {
    try {
      var keys = Object.keys(map);
      if (keys.length > PROG_MAX) {
        keys.sort(function (a, b) { return (Number(map[b] && map[b].t) || 0) - (Number(map[a] && map[a].t) || 0); });
        keys.slice(PROG_MAX).forEach(function (k) { delete map[k]; });
      }
      localStorage.setItem(PROG_KEY, JSON.stringify(map));
    } catch (_) {}
  }
  var progPath = normalizeProgPath(location.pathname);
  var progLastSave = 0;
  var progTimer = null;
  function computeScrollPct() {
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if (h <= 20) return 100;
    return Math.max(0, Math.min(100, Math.round((window.scrollY / h) * 100)));
  }
  function getPageLabel() {
    var h1 = document.querySelector('h1');
    var t = (h1 && h1.textContent || document.title || '').replace(/\s+/g, ' ').trim();
    t = t.split('·')[0].trim();
    return t.slice(0, 140) || progPath.split('/').pop();
  }
  function saveProgress(force) {
    if (!progPath) return;
    var now = Date.now();
    if (!force && now - progLastSave < 400) {
      if (!progTimer) progTimer = setTimeout(function () { progTimer = null; saveProgress(true); }, 420);
      return;
    }
    progLastSave = now;
    var map = readProgMap();
    var prev = map[progPath];
    var pct = computeScrollPct();
    var maxPct = prev && Number.isFinite(prev.p) ? Math.max(prev.p, pct) : pct;
    map[progPath] = {
      p: Math.max(0, Math.min(100, Math.round(maxPct))),
      t: now,
      title: getPageLabel(),
      c: curCourse
    };
    writeProgMap(map);
  }
  if (progPath) {
    saveProgress(true);
    window.addEventListener('scroll', function () { saveProgress(false); }, { passive: true });
    window.addEventListener('pagehide', function () { saveProgress(true); });
  }

  // 3. Reading progress + Chapter outline (Sumário) on lesson pages
  var chapters = document.getElementById('caderno-app') ? [] : [].slice.call(document.querySelectorAll('section.chapter[id], main section[id]')).filter(function (ch) {
    return ch.id !== 'bibliografia' && ch.id !== 'exercicio' && ch.querySelector('h2');
  });
  var tocDrawer = null, tocBtn = null, tocLinks = [];
  if (chapters.length >= 2) {
    if (!document.querySelector('.read-progress, [data-metodologia-progress]')) {
      var prog = document.createElement('div');
      prog.className = 'of-prog';
      prog.setAttribute('aria-hidden', 'true');
      document.body.appendChild(prog);

      var raf = false;
      function updateProg() {
        raf = false;
        var h = document.documentElement.scrollHeight - window.innerHeight;
        var pct = h > 0 ? Math.max(0, Math.min(100, (window.scrollY / h) * 100)) : 0;
        prog.style.width = pct.toFixed(1) + '%';
      }
      window.addEventListener('scroll', function () { if (!raf) { raf = true; requestAnimationFrame(updateProg); } }, { passive: true });
      updateProg();
    }

    tocBtn = document.createElement('button');
    tocBtn.type = 'button';
    tocBtn.className = 'of-btn';
    tocBtn.setAttribute('aria-label', 'Abrir sumário da aula');
    tocBtn.setAttribute('aria-expanded', 'false');
    tocBtn.innerHTML = '<span>Sumário</span><kbd>' + modKey + 'J</kbd>';
    dock.insertBefore(tocBtn, searchBtn);

    tocDrawer = document.createElement('aside');
    tocDrawer.className = 'of-toc';
    tocDrawer.hidden = true;
    tocDrawer.setAttribute('aria-label', 'Sumário desta aula');
    var tocHtml = '<header><h2>Sumário</h2><button type="button" aria-label="Fechar sumário">Fechar</button></header><ol>';
    chapters.forEach(function (ch, idx) {
      var h2 = ch.querySelector('h2');
      var label = h2 ? h2.textContent.trim() : ch.id;
      var num = String(idx + 1).padStart(2, '0');
      tocHtml += '<li><a href="#' + ch.id + '" data-ch="' + ch.id + '"><span class="n">' + num + '</span><span>' + label.replace(/</g, '&lt;') + '</span></a></li>';
    });
    tocHtml += '</ol><div class="of-toc-links">';
    var ex = document.querySelector('#exercicio, .exam-section');
    if (ex && ex.id) tocHtml += '<a href="#' + ex.id + '">Exercícios →</a>';
    tocHtml += '<a href="' + rootUrl + 'caderno.html">Meu caderno →</a></div>';
    tocDrawer.innerHTML = tocHtml;
    document.body.appendChild(tocDrawer);

    tocLinks = [].slice.call(tocDrawer.querySelectorAll('a[data-ch]'));
    function setToc(open) {
      tocDrawer.hidden = !open;
      tocBtn.setAttribute('aria-expanded', String(open));
      if (open) tocDrawer.querySelector('button').focus();
    }
    tocBtn.addEventListener('click', function () { setToc(tocDrawer.hidden); });
    tocDrawer.querySelector('button').addEventListener('click', function () { setToc(false); tocBtn.focus(); });
    tocDrawer.addEventListener('click', function (e) { if (e.target.closest('a')) setToc(false); });

    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            tocLinks.forEach(function (a) { a.classList.toggle('on', a.getAttribute('data-ch') === en.target.id); });
          }
        });
      }, { rootMargin: '-18% 0px -70% 0px' });
      chapters.forEach(function (ch) { io.observe(ch); });
    }
  }
  document.body.appendChild(dock);
  // 31/12: on lesson pages the study controls live in the top bar, so on a phone they never float over the text (shared from Metodologia)
  var topbar = document.querySelector('nav.topbar');
  if (topbar && tocBtn) { topbar.appendChild(dock); topbar.classList.add('has-study-dock'); }

  // 4. Global Cmd+K Legal Search Modal
  var backdrop = document.createElement('div');
  backdrop.className = 'of-backdrop';
  backdrop.hidden = true;
  backdrop.innerHTML = [
    '<div class="of-modal" role="dialog" aria-modal="true" aria-label="Busca global Ordenações Filipinas">',
    '  <div class="of-head"><input type="search" autocomplete="off" spellcheck="false" placeholder="Buscar no texto das aulas, em títulos e artigos…"><button type="button" data-close>Esc</button></div>',
    '  <div class="of-tabs" role="group" aria-label="Filtrar resultados">',
    '    <button type="button" class="of-tab" data-k="all" aria-pressed="true">Tudo</button>',
    '    <button type="button" class="of-tab" data-k="l" aria-pressed="false">Aulas</button>',
    '    <button type="button" class="of-tab" data-k="h" aria-pressed="false">Capítulos</button>',
    '    <button type="button" class="of-tab" data-k="t" aria-pressed="false">Conceitos</button>',
    '    <button type="button" class="of-tab" data-k="a" aria-pressed="false">Artigos & Casos</button>',
    '  </div>',
    '  <ul class="of-results" role="listbox"></ul>',
    '  <div class="of-foot"><span class="of-count">Carregando índice…</span><span>↑↓ navegar · Enter abrir</span></div>',
    '</div>'
  ].join('');
  document.body.appendChild(backdrop);

  var input = backdrop.querySelector('input');
  var listEl = backdrop.querySelector('.of-results');
  var countEl = backdrop.querySelector('.of-count');
  var tabs = [].slice.call(backdrop.querySelectorAll('.of-tab'));
  var indexData = null, courseMap = {}, filterK = 'all', selIdx = 0, visibleItems = [];
  var proseData = null, prosePromise = null, proseFailed = false;
  var KIND_LABEL = { c: 'Curso', l: 'Aula', p: 'Trecho', h: 'Capítulo', t: 'Conceito', a: 'Artigo/Caso', r: 'Retomar', n: 'Caderno' };

  function loadIndex() {
    if (indexData) return Promise.resolve(indexData);
    return fetch(rootUrl + 'assets/search-index.json').then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).then(function (d) {
      d.courses.forEach(function (c) { courseMap[c.s] = c.n; });
      d.items.forEach(function (it) {
        it._t = fold(it.t);
        it._d = fold(it.d);
        it._c = fold(courseMap[it.c] || it.c);
      });
      indexData = d;
      return d;
    });
  }

  function loadProse() {
    prosePromise = fetch(rootUrl + 'assets/search-prose.json').then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).then(function (d) {
      d.forEach(function (row) { row._x = fold(row.x); });
      proseData = d;
    }).catch(function () {
      proseFailed = true;
    }).then(renderResults);
  }

  function proseMatches(q, terms) {
    if (!proseData || !terms.length) return [];
    var best = Object.create(null);
    proseData.forEach(function (row) {
      var text = row._x, positions = [], score = 0, ok = true;
      for (var i = 0; i < terms.length; i++) {
        var at = text.indexOf(terms[i]);
        if (at < 0) { ok = false; break; }
        positions.push(at);
        var hits = 0, from = 0;
        while ((from = text.indexOf(terms[i], from)) !== -1) { hits++; from += terms[i].length || 1; }
        score += 10 + Math.min(hits - 1, 4) * 2;
      }
      if (!ok) return;
      if (text.indexOf(q) !== -1) score += 12;
      if (curCourse && row.c === curCourse) score += 12;
      var lesson = row.u.split('#')[0];
      if (!best[lesson] || best[lesson].score < score) {
        var start = Math.max(0, positions[0] - 68), end = Math.min(row.x.length, positions[0] + 112);
        if (start > 0) {
          var nextSpace = row.x.indexOf(' ', start);
          if (nextSpace >= 0 && nextSpace < positions[0]) start = nextSpace + 1;
        }
        if (end < row.x.length) {
          var lastSpace = row.x.lastIndexOf(' ', end);
          if (lastSpace > positions[0] + terms[0].length) end = lastSpace;
        }
        var snippet = row.x.slice(start, end);
        if (start) snippet = '…' + snippet;
        if (end < row.x.length) snippet += '…';
        best[lesson] = { score: score, item: { k: 'p', c: row.c, t: row.t, d: snippet, u: row.u } };
      }
    });
    return Object.keys(best).map(function (key) {
      return [Math.min(best[key].score, 32), best[key].item];
    });
  }

  function renderResults() {
    if (!indexData) return;
    var q = fold(input.value).trim();
    var terms = q ? q.split(/\s+/).filter(Boolean) : [];
    var searchProse = q.length >= 2 && (filterK === 'all' || filterK === 'l');
    if (searchProse && !prosePromise) loadProse();
    var scored = [];
    for (var i = 0; i < indexData.items.length; i++) {
      var it = indexData.items[i];
      if (filterK !== 'all' && it.k !== filterK) continue;
      var sc = 0;
      if (!terms.length) {
        if (curCourse && it.c === curCourse && (it.k === 'l' || it.k === 'c')) sc = 50;
        else if (!curCourse && it.k === 'c') sc = 40;
        else continue;
      } else {
        var ok = true;
        for (var j = 0; j < terms.length; j++) {
          var w = terms[j];
          if (it._t.indexOf(w) !== -1) sc += (it._t.indexOf(w) === 0 ? 30 : 18);
          else if (it._d.indexOf(w) !== -1) sc += 8;
          else if (it._c.indexOf(w) !== -1) sc += 4;
          else { ok = false; break; }
        }
        if (!ok) continue;
        if (curCourse && it.c === curCourse) sc += 12;
        if (it.k === 'l') sc += 6;
        else if (it.k === 't') sc += 5;
      }
      scored.push([sc, it]);
    }
    if (searchProse) scored = scored.concat(proseMatches(q, terms));
    scored.sort(function (a, b) { return b[0] - a[0]; });
    var seenLessons = Object.create(null);
    scored = scored.filter(function (entry) {
      var it = entry[1];
      if (it.k !== 'l' && it.k !== 'p') return true;
      var key = it.u.split('#')[0];
      if (seenLessons[key]) return false;
      seenLessons[key] = true;
      return true;
    });
    visibleItems = scored.slice(0, 30).map(function (x) { return x[1]; });
    var recentItems = [];
    if (!terms.length && filterK === 'all') {
      var pmap = readProgMap();
      recentItems = Object.keys(pmap).map(function (k) {
        var v = pmap[k];
        if (!v || typeof v !== 'object') return null;
        var norm = normalizeProgPath(k);
        if (!norm || norm === progPath) return null;
        return {
          k: 'r',
          c: v.c || (norm.split('/')[2] || ''),
          t: String(v.title || norm.split('/').pop()),
          d: '',
          u: norm.replace(/^\/+/, ''),
          pct: Math.max(0, Math.min(100, Math.round(Number(v.p) || 0))),
          ts: Number(v.t) || 0
        };
      }).filter(Boolean).sort(function (a, b) { return b.ts - a.ts; }).slice(0, 4);
      var cadernoItem = { k: 'n', c: 'caderno', t: 'Meu caderno', d: 'Capítulos guardados, trechos marcados e progresso', u: 'caderno.html' };
      visibleItems = recentItems.concat([cadernoItem]).concat(visibleItems).slice(0, 30);
    }
    selIdx = 0;

    listEl.replaceChildren();
    if (!visibleItems.length) {
      var empty = document.createElement('li');
      empty.className = 'of-empty';
      var status = searchProse && !proseData
        ? (proseFailed ? 'Busca no texto indisponível' : 'Buscando no texto das aulas…') : '';
      empty.textContent = status || (q ? 'Nenhum resultado para “' + input.value.trim() + '”.'
        : 'Digite um nome, uma expressão ou um número de artigo.');
      listEl.appendChild(empty);
      countEl.textContent = status || '0 resultados';
      return;
    }
    var insertedRecentHead = false, insertedRestHead = false;
    visibleItems.forEach(function (it, idx) {
      if (recentItems.length && it.k === 'r' && !insertedRecentHead) {
        var rh = document.createElement('li');
        rh.className = 'of-sec';
        rh.setAttribute('role', 'presentation');
        rh.textContent = 'Continuar lendo';
        listEl.appendChild(rh);
        insertedRecentHead = true;
      } else if (recentItems.length && it.k !== 'r' && it.k !== 'n' && !insertedRestHead) {
        var bh = document.createElement('li');
        bh.className = 'of-sec';
        bh.setAttribute('role', 'presentation');
        bh.textContent = curCourse ? 'Nesta disciplina' : 'Disciplinas';
        listEl.appendChild(bh);
        insertedRestHead = true;
      }
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = rootUrl + it.u;
      if (idx === 0) a.className = 'of-sel';
      var kind = document.createElement('span');
      kind.className = 'of-kind k-' + it.k;
      kind.textContent = KIND_LABEL[it.k] || '';
      var body = document.createElement('span');
      var tt = document.createElement('span'); tt.className = 'of-title'; tt.textContent = it.t;
      if (it.k === 'r' && typeof it.pct === 'number') {
        var badge = document.createElement('span');
        badge.className = 'of-pct';
        badge.textContent = it.pct + '%';
        tt.appendChild(badge);
      }
      body.appendChild(tt);
      if (it.d) { var dd = document.createElement('span'); dd.className = 'of-desc'; dd.textContent = it.d; body.appendChild(dd); }
      var mm = document.createElement('span'); mm.className = 'of-meta';
      mm.textContent = it.k === 'n' ? 'Neste aparelho' : (courseMap[it.c] || it.c);
      body.appendChild(mm);
      a.append(kind, body);
      a.addEventListener('click', function () { closeSearch(); });
      li.appendChild(a);
      listEl.appendChild(li);
    });
    countEl.textContent = terms.length
      ? scored.length + (scored.length === 1 ? ' resultado' : ' resultados') + (scored.length > 30 ? ' (mostrando 30)' : '')
      : (recentItems.length ? recentItems.length + ' recente(s) · ' : '') + 'digite para buscar em todas as aulas';
  }

  function updateSel() {
    var links = listEl.querySelectorAll('a');
    links.forEach(function (a, i) {
      a.classList.toggle('of-sel', i === selIdx);
      if (i === selIdx) a.scrollIntoView({ block: 'nearest' });
    });
  }

  function openSearch() {
    if (proseFailed) { proseFailed = false; prosePromise = null; }
    if (tocDrawer && !tocDrawer.hidden) { tocDrawer.hidden = true; tocBtn.setAttribute('aria-expanded', 'false'); }
    backdrop.hidden = false;
    input.focus();
    input.select();
    loadIndex().then(renderResults).catch(function () {
      countEl.textContent = 'Índice indisponível neste modo';
    });
  }

  function closeSearch() {
    backdrop.hidden = true;
  }

  searchBtn.addEventListener('click', openSearch);
  backdrop.querySelector('[data-close]').addEventListener('click', closeSearch);
  backdrop.addEventListener('click', function (e) { if (e.target === backdrop) closeSearch(); });
  input.addEventListener('input', renderResults);
  tabs.forEach(function (tb) {
    tb.addEventListener('click', function () {
      filterK = tb.getAttribute('data-k');
      tabs.forEach(function (x) { x.setAttribute('aria-pressed', String(x === tb)); });
      renderResults();
      input.focus();
    });
  });

  document.addEventListener('keydown', function (e) {
    if ((e.metaKey || e.ctrlKey) && !e.shiftKey && !e.altKey && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (backdrop.hidden) openSearch(); else closeSearch();
      return;
    }
    if ((e.metaKey || e.ctrlKey) && !e.shiftKey && !e.altKey && e.key.toLowerCase() === 'j' && tocDrawer) {
      e.preventDefault();
      var open = tocDrawer.hidden;
      tocDrawer.hidden = !open;
      tocBtn.setAttribute('aria-expanded', String(open));
      return;
    }
    if (!backdrop.hidden) {
      if (e.key === 'Escape') { e.preventDefault(); closeSearch(); }
      else if (e.key === 'ArrowDown' && visibleItems.length) { e.preventDefault(); selIdx = (selIdx + 1) % visibleItems.length; updateSel(); }
      else if (e.key === 'ArrowUp' && visibleItems.length) { e.preventDefault(); selIdx = (selIdx - 1 + visibleItems.length) % visibleItems.length; updateSel(); }
      else if (e.key === 'Enter' && visibleItems[selIdx]) {
        e.preventDefault();
        location.href = rootUrl + visibleItems[selIdx].u;
        closeSearch();
      }
    } else if (e.key === 'Escape' && tocDrawer && !tocDrawer.hidden) {
      tocDrawer.hidden = true;
      tocBtn.setAttribute('aria-expanded', 'false');
    }
  });
})();
