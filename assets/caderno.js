/* Meu caderno — Bancada de estudo local (Study Workbench 2.0).
   Imported values stay plain text; links are rebuilt from validated same-origin paths. */
(function () {
  'use strict';
  var KEY_BM = 'ordenacoes-bm';
  var PREFIX_HL = 'ordenacoes-hl:';
  var KEY_PROG = 'ordenacoes-prog';
  var MAX_FILE = 2 * 1024 * 1024;
  var MAX_ITEMS = 1500;
  var MAX_PROG = 400;
  var COLORS = {
    1: { hex: '#f4d35e', name: 'Amarelo' },
    2: { hex: '#bcd98a', name: 'Verde' },
    3: { hex: '#a9c7ea', name: 'Azul' },
    4: { hex: '#f0b2a4', name: 'Coral' },
    5: { hex: '#d3bde8', name: 'Lilás' }
  };

  var root = document.getElementById('caderno-app');
  if (!root) return;
  var list = root.querySelector('.entries');
  var emptyEl = root.querySelector('[data-empty]');
  var noHitsEl = root.querySelector('[data-no-hits]');
  var status = root.querySelector('[role="status"]');
  var resumeSec = document.getElementById('sec-resume');
  var resumeGrid = root.querySelector('[data-resume]');
  var courseGrid = root.querySelector('[data-courses]');
  var clearCourseBtn = root.querySelector('[data-clear-course]');
  var matchCountEl = root.querySelector('[data-match-count]');
  var searchInp = root.querySelector('[data-search]');

  var unavailable = false;
  var state = { course: '', type: 'all', color: 0, query: '' };
  var catalog = { courses: [], lessonCount: {}, courseName: {} };

  function normalizePath(value) {
    if (typeof value !== 'string' || value.length > 240 || !value.startsWith('/') || value.indexOf('\\') >= 0 || value.indexOf('..') >= 0) return null;
    var url;
    try { url = new URL(value, location.origin); } catch (_) { return null; }
    if (url.origin !== location.origin || url.search || url.hash || url.username || url.password) return null;
    var path = url.pathname.replace(/\/index\.html$/i, '/');
    if (!/^\/courses\/[a-z0-9-]+\/[a-z0-9][a-z0-9-]*\.html$/i.test(path)) return null;
    return path;
  }

  function plainObject(v) {
    return !!v && typeof v === 'object' && !Array.isArray(v) && (Object.getPrototypeOf(v) === Object.prototype || Object.getPrototypeOf(v) === null);
  }

  function fold(s) {
    return String(s || '').toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '');
  }

  function validBookmark(v) {
    if (!plainObject(v)) return null;
    var path = normalizePath(v.path), id = v.chapterId;
    if (!path || typeof id !== 'string' || !/^[\w-]{1,120}$/.test(id)) return null;
    if (typeof v.course !== 'string' || v.course.length > 120 || typeof v.lessonTitle !== 'string' || v.lessonTitle.length > 180 || typeof v.chapterTitle !== 'string' || v.chapterTitle.length > 240) return null;
    if (typeof v.created !== 'string' || v.created.length > 40) return null;
    return { path: path, course: v.course, lessonTitle: v.lessonTitle, chapterId: id, chapterTitle: v.chapterTitle, created: v.created };
  }

  function validHighlight(v) {
    if (!plainObject(v) || typeof v.id !== 'string' || !/^[\w-]{1,120}$/.test(v.id)) return null;
    if (!Number.isSafeInteger(v.s) || !Number.isSafeInteger(v.e) || v.s < 0 || v.e <= v.s || v.e - v.s > 12000) return null;
    var c = typeof v.c === 'string' && /^[1-5]$/.test(v.c) ? +v.c : v.c;
    if (typeof v.q !== 'string' || !v.q.trim() || v.q.length > 12000 || !Number.isInteger(c) || c < 1 || c > 5) return null;
    return { id: v.id, s: v.s, e: v.e, q: v.q, c: c };
  }

  function validProgressEntry(path, v) {
    var norm = normalizePath(path);
    if (!norm || !plainObject(v)) return null;
    var p = Math.round(Number(v.p));
    var t = Number(v.t);
    if (!Number.isFinite(p) || p < 0 || p > 100) return null;
    if (!Number.isFinite(t) || t < 0 || t > 9e15) t = 0;
    var title = typeof v.title === 'string' ? v.title.slice(0, 160) : '';
    var c = typeof v.c === 'string' && /^[a-z0-9-]{0,80}$/.test(v.c) ? v.c : (norm.split('/')[2] || '');
    return { path: norm, p: p, t: t, title: title, c: c };
  }

  function readBookmarks() {
    try {
      var raw = localStorage.getItem(KEY_BM), parsed = raw ? JSON.parse(raw) : [];
      if (!Array.isArray(parsed) || parsed.length > MAX_ITEMS) return [];
      return parsed.map(validBookmark).filter(Boolean);
    } catch (_) { unavailable = true; return []; }
  }

  function readHighlights() {
    var result = Object.create(null), keys = [];
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var k = localStorage.key(i);
        if (k && k.indexOf(PREFIX_HL) === 0) keys.push(k);
      }
      keys.forEach(function (key) {
        var path = normalizePath(key.slice(PREFIX_HL.length));
        if (!path) return;
        var data = JSON.parse(localStorage.getItem(key) || '[]');
        if (!Array.isArray(data)) return;
        var clean = data.slice(0, MAX_ITEMS).map(validHighlight).filter(Boolean);
        if (clean.length) result[path] = clean;
      });
    } catch (_) { unavailable = true; }
    return result;
  }

  function readProgress() {
    var out = Object.create(null);
    try {
      var raw = localStorage.getItem(KEY_PROG);
      if (!raw) return out;
      var parsed = JSON.parse(raw);
      if (!plainObject(parsed)) return out;
      Object.keys(parsed).slice(0, MAX_PROG).forEach(function (k) {
        var clean = validProgressEntry(k, parsed[k]);
        if (clean) out[clean.path] = { p: clean.p, t: clean.t, title: clean.title, c: clean.c };
      });
    } catch (_) { unavailable = true; }
    return out;
  }

  function saveProgressMap(map) {
    try {
      localStorage.setItem(KEY_PROG, JSON.stringify(map));
      return true;
    } catch (_) { unavailable = true; return false; }
  }

  function say(message) { status.textContent = message; }

  function slugTitle(slug) {
    return String(slug || '').replace(/\.html$/i, '').replace(/-/g, ' ').replace(/\b\w/g, function (c) { return c.toUpperCase(); });
  }

  function courseSlugFromPath(path) {
    return (String(path || '').split('/')[2]) || '';
  }

  function courseLabel(path, bookmark) {
    var slug = courseSlugFromPath(path);
    if (catalog.courseName[slug]) return catalog.courseName[slug];
    return bookmark && bookmark.course ? bookmark.course : slugTitle(slug);
  }

  function pageLabel(path, bookmark, progress) {
    if (bookmark && bookmark.lessonTitle) return bookmark.lessonTitle;
    if (progress && progress[path] && progress[path].title) return progress[path].title;
    return slugTitle(path.split('/').pop());
  }

  function relativeTime(ts) {
    if (!ts) return '';
    var diff = Math.max(0, Date.now() - ts);
    var mins = Math.round(diff / 60000);
    if (mins < 1) return 'agora';
    if (mins < 60) return 'há ' + mins + ' min';
    var hrs = Math.round(mins / 60);
    if (hrs < 24) return 'há ' + hrs + ' h';
    var days = Math.round(hrs / 24);
    if (days === 1) return 'ontem';
    if (days < 30) return 'há ' + days + ' d';
    try { return new Date(ts).toLocaleDateString('pt-BR'); } catch (_) { return ''; }
  }

  function safeLink(path, hash) {
    var a = document.createElement('a');
    a.href = path + (hash || '');
    return a;
  }

  function setStat(name, val) {
    var el = root.querySelector('[data-stat="' + name + '"]');
    if (el) el.textContent = String(val);
  }

  function renderResume(progress) {
    var items = Object.keys(progress).map(function (path) {
      return { path: path, p: progress[path].p, t: progress[path].t, title: progress[path].title, c: progress[path].c || courseSlugFromPath(path) };
    }).sort(function (a, b) { return b.t - a.t; }).slice(0, 4);

    resumeGrid.replaceChildren();
    resumeSec.hidden = !items.length;
    items.forEach(function (it) {
      var card = document.createElement('article');
      card.className = 'resume-card';
      var top = document.createElement('div');
      top.className = 'resume-top';
      var cEl = document.createElement('span');
      cEl.textContent = catalog.courseName[it.c] || slugTitle(it.c);
      var pctEl = document.createElement('span');
      pctEl.textContent = it.p + '%';
      top.append(cEl, pctEl);

      var a = safeLink(it.path, '');
      a.className = 'resume-title';
      a.textContent = it.title || slugTitle(it.path.split('/').pop());

      var bar = document.createElement('div');
      bar.className = 'prog-bar' + (it.p >= 85 ? ' done' : '');
      var fill = document.createElement('i');
      fill.style.width = Math.max(4, it.p) + '%';
      bar.appendChild(fill);

      var foot = document.createElement('div');
      foot.className = 'resume-foot';
      var when = document.createElement('span');
      when.textContent = relativeTime(it.t);
      var rm = document.createElement('button');
      rm.type = 'button';
      rm.className = 'resume-rm';
      rm.setAttribute('data-clear-prog', it.path);
      rm.setAttribute('aria-label', 'Remover progresso de ' + a.textContent);
      rm.textContent = 'limpar';
      foot.append(when, rm);

      card.append(top, a, bar, foot);
      resumeGrid.appendChild(card);
    });
  }

  function renderCourses(bookmarks, highlights, progress) {
    var bySlug = Object.create(null);
    function ensure(slug, name) {
      if (!slug) return null;
      if (!bySlug[slug]) bySlug[slug] = { slug: slug, name: name || catalog.courseName[slug] || slugTitle(slug), hl: 0, bm: 0, started: 0, finished: 0, total: catalog.lessonCount[slug] || 0 };
      return bySlug[slug];
    }
    catalog.courses.forEach(function (c) { ensure(c.s, c.n); });
    bookmarks.forEach(function (b) { var row = ensure(courseSlugFromPath(b.path), b.course); if (row) row.bm++; });
    Object.keys(highlights).forEach(function (path) { var row = ensure(courseSlugFromPath(path)); if (row) row.hl += highlights[path].length; });
    Object.keys(progress).forEach(function (path) {
      var row = ensure(courseSlugFromPath(path));
      if (!row) return;
      row.started++;
      if (progress[path].p >= 85) row.finished++;
    });

    var rows = Object.keys(bySlug).map(function (s) { return bySlug[s]; }).sort(function (a, b) {
      return a.name.localeCompare(b.name, 'pt-BR');
    });

    courseGrid.replaceChildren();
    clearCourseBtn.hidden = !state.course;
    rows.forEach(function (r) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'course-card';
      btn.setAttribute('data-course-filter', r.slug);
      btn.setAttribute('aria-pressed', String(state.course === r.slug));

      var nm = document.createElement('span');
      nm.className = 'course-name';
      nm.textContent = r.name;

      var nums = document.createElement('span');
      nums.className = 'course-nums';
      var parts = [];
      if (r.total) parts.push(r.started + '/' + r.total + ' aulas');
      else if (r.started) parts.push(r.started + ' lida(s)');
      if (r.hl) parts.push(r.hl + ' trecho' + (r.hl === 1 ? '' : 's'));
      if (r.bm) parts.push(r.bm + ' cap.');
      if (!parts.length) parts.push(r.total ? r.total + ' aulas' : 'Sem marcas');
      nums.textContent = parts.join(' · ');

      var denom = r.total || Math.max(1, r.started);
      var pct = Math.min(100, Math.round((r.finished / denom) * 100));
      var startedPct = Math.min(100, Math.round((r.started / denom) * 100));
      var bar = document.createElement('div');
      bar.className = 'prog-bar' + (pct >= 85 && r.finished > 0 ? ' done' : '');
      var fill = document.createElement('i');
      fill.style.width = (pct > 0 ? pct : startedPct > 0 ? Math.max(6, Math.round(startedPct * 0.6)) : 0) + '%';
      bar.appendChild(fill);

      btn.append(nm, nums, bar);
      courseGrid.appendChild(btn);
    });
  }

  function makeEntry(type, path, mark) {
    var li = document.createElement('li');
    var main = document.createElement('div');
    var head = document.createElement('div');
    var kind = document.createElement('span');
    var del = document.createElement('button');
    var a;

    li.className = 'entry';
    li.setAttribute('data-entry', '');
    li.dataset.type = type;
    li.dataset.path = path;
    main.className = 'entry-main';
    head.className = 'entry-head';
    kind.className = 'entry-kind';
    kind.textContent = type === 'bookmark' ? 'Capítulo guardado' : 'Trecho marcado';
    head.appendChild(kind);

    if (type === 'bookmark') {
      li.dataset.chapterId = mark.chapterId;
      a = safeLink(path, '#' + encodeURIComponent(mark.chapterId));
      a.textContent = mark.chapterTitle || mark.chapterId;
      main.append(head, a);
    } else {
      var col = COLORS[mark.c] || COLORS[1];
      li.dataset.highlightId = mark.id;
      li.style.setProperty('--sw', col.hex);
      var sw = document.createElement('span');
      sw.className = 'entry-swatch';
      var dot = document.createElement('i');
      dot.setAttribute('aria-hidden', 'true');
      var lbl = document.createElement('span');
      lbl.textContent = col.name;
      sw.append(dot, lbl);
      head.appendChild(sw);

      a = safeLink(path, '#hl=' + encodeURIComponent(mark.id));
      a.textContent = 'Abrir trecho marcado';
      var quote = document.createElement('blockquote');
      quote.textContent = mark.q;
      main.append(head, a, quote);
    }

    del.type = 'button';
    del.className = 'delete';
    del.setAttribute('data-delete', '');
    del.textContent = 'Apagar';
    del.setAttribute('aria-label', 'Apagar ' + (type === 'bookmark' ? 'capítulo guardado' : 'trecho marcado'));
    li.append(main, del);
    return li;
  }

  function render() {
    var bookmarks = readBookmarks();
    var highlights = readHighlights();
    var progress = readProgress();

    var totalHl = Object.keys(highlights).reduce(function (s, k) { return s + highlights[k].length; }, 0);
    var totalBm = bookmarks.length;
    var progKeys = Object.keys(progress);
    var started = progKeys.length;
    var finished = progKeys.filter(function (k) { return progress[k].p >= 85; }).length;
    setStat('highlights', totalHl);
    setStat('bookmarks', totalBm);
    setStat('started', started);
    setStat('finished', finished);

    renderResume(progress);
    renderCourses(bookmarks, highlights, progress);

    var q = fold(state.query).trim();
    var groups = Object.create(null);
    var totalRaw = totalHl + totalBm;
    var shownCount = 0;

    function addGroup(path, bm) {
      if (!groups[path]) {
        groups[path] = {
          path: path,
          slug: courseSlugFromPath(path),
          course: courseLabel(path, bm),
          lesson: pageLabel(path, bm, progress),
          bookmarks: [],
          highlights: []
        };
      }
      return groups[path];
    }

    bookmarks.forEach(function (b) {
      if (state.type === 'highlight' || state.color) return;
      if (state.course && courseSlugFromPath(b.path) !== state.course) return;
      var hay = fold(b.chapterTitle + ' ' + b.lessonTitle + ' ' + courseLabel(b.path, b) + ' ' + b.path);
      if (q && hay.indexOf(q) === -1) return;
      addGroup(b.path, b).bookmarks.push(b);
      shownCount++;
    });

    Object.keys(highlights).forEach(function (path) {
      if (state.type === 'bookmark') return;
      if (state.course && courseSlugFromPath(path) !== state.course) return;
      highlights[path].forEach(function (h) {
        if (state.color && h.c !== state.color) return;
        var gName = courseLabel(path);
        var lName = pageLabel(path, null, progress);
        var hay = fold(h.q + ' ' + lName + ' ' + gName + ' ' + path);
        if (q && hay.indexOf(q) === -1) return;
        addGroup(path).highlights.push(h);
        shownCount++;
      });
    });

    list.replaceChildren();
    var byCourse = Object.create(null);
    Object.keys(groups).sort().forEach(function (path) {
      var g = groups[path];
      (byCourse[g.course] || (byCourse[g.course] = [])).push(g);
    });
    Object.keys(byCourse).sort(function (a, b) { return a.localeCompare(b, 'pt-BR'); }).forEach(function (course) {
      var section = document.createElement('section');
      var h3 = document.createElement('h3');
      section.className = 'course-group';
      h3.textContent = course;
      section.appendChild(h3);
      byCourse[course].sort(function (a, b) { return a.path.localeCompare(b.path); }).forEach(function (g) {
        var block = document.createElement('section');
        var h4 = document.createElement('h4');
        var ol = document.createElement('ol');
        block.className = 'lesson-group';
        h4.textContent = g.lesson;
        ol.className = 'entry-list';
        g.bookmarks.forEach(function (b) { ol.appendChild(makeEntry('bookmark', g.path, b)); });
        g.highlights.slice().sort(function (a, b) { return a.s - b.s; }).forEach(function (h) { ol.appendChild(makeEntry('highlight', g.path, h)); });
        block.append(h4, ol);
        section.appendChild(block);
      });
      list.appendChild(section);
    });

    matchCountEl.textContent = shownCount + (shownCount === 1 ? ' item' : ' itens');
    emptyEl.hidden = totalRaw > 0;
    noHitsEl.hidden = totalRaw === 0 || shownCount > 0;
    list.hidden = shownCount === 0;
  }

  function getData() {
    var out = { version: 1, bookmarks: readBookmarks(), highlights: readHighlights() };
    var prog = readProgress();
    if (Object.keys(prog).length) out.progress = prog;
    return out;
  }

  function canStore() {
    try {
      var s = localStorage, k = '__ordenacoes_test__';
      s.setItem(k, '1');
      s.removeItem(k);
      return true;
    } catch (_) { unavailable = true; return false; }
  }

  function saveBookmarks(items) {
    try { localStorage.setItem(KEY_BM, JSON.stringify(items)); return true; }
    catch (_) { unavailable = true; return false; }
  }

  function identityHighlight(h) { return h.id + '\u0000' + h.q; }

  function downloadFile(content, filename, mime) {
    var blob = new Blob([content], { type: mime });
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }

  function exportJSON() {
    unavailable = false;
    var data = getData();
    if (unavailable) { say('Não foi possível ler as marcações guardadas neste navegador.'); return false; }
    downloadFile(JSON.stringify(data, null, 2), 'meu-caderno-ordenacoes-filipinas.json', 'application/json');
    say('Arquivo JSON preparado para download.');
    return data;
  }

  function exportMarkdown() {
    unavailable = false;
    var data = getData();
    if (unavailable) { say('Não foi possível ler as marcações guardadas neste navegador.'); return false; }
    var groups = Object.create(null);
    data.bookmarks.forEach(function (b) {
      var c = courseLabel(b.path, b);
      var l = pageLabel(b.path, b, data.progress || {});
      if (!groups[c]) groups[c] = Object.create(null);
      if (!groups[c][l]) groups[c][l] = { bm: [], hl: [] };
      groups[c][l].bm.push(b);
    });
    Object.keys(data.highlights).forEach(function (path) {
      var c = courseLabel(path);
      var l = pageLabel(path, null, data.progress || {});
      if (!groups[c]) groups[c] = Object.create(null);
      if (!groups[c][l]) groups[c][l] = { bm: [], hl: [] };
      data.highlights[path].forEach(function (h) { groups[c][l].hl.push(h); });
    });
    var lines = ['# Meu caderno — Ordenações Filipinas', '', 'Exportado em ' + new Date().toLocaleDateString('pt-BR') + '.', ''];
    var courses = Object.keys(groups).sort(function (a, b) { return a.localeCompare(b, 'pt-BR'); });
    if (!courses.length) {
      lines.push('*(Nenhuma marcação salva.)*');
    } else {
      courses.forEach(function (c) {
        lines.push('## ' + c, '');
        Object.keys(groups[c]).sort().forEach(function (l) {
          lines.push('### ' + l, '');
          var g = groups[c][l];
          g.bm.forEach(function (b) {
            lines.push('- **Capítulo guardado:** ' + (b.chapterTitle || b.chapterId));
          });
          g.hl.slice().sort(function (a, b) { return a.s - b.s; }).forEach(function (h) {
            var cname = (COLORS[h.c] && COLORS[h.c].name) || 'Cor ' + h.c;
            lines.push('', '> [' + cname + '] ' + String(h.q).replace(/\n+/g, '\n> '));
          });
          lines.push('');
        });
      });
    }
    var md = lines.join('\n');
    downloadFile(md, 'meu-caderno-ordenacoes-filipinas.md', 'text/markdown;charset=utf-8');
    say('Arquivo Markdown preparado para download.');
    return md;
  }

  function validateImport(raw) {
    if (!plainObject(raw) || raw.version !== 1 || !Array.isArray(raw.bookmarks) || !plainObject(raw.highlights)) {
      throw new Error('Formato inválido: use um arquivo JSON v1 do caderno.');
    }
    if (raw.bookmarks.length > MAX_ITEMS) throw new Error('O arquivo tem marcações demais.');
    var bookmarks = raw.bookmarks.map(validBookmark);
    if (bookmarks.some(function (b) { return !b; })) throw new Error('Há um capítulo ou caminho inválido no arquivo.');
    var total = 0, highlights = Object.create(null);
    Object.keys(raw.highlights).forEach(function (rawPath) {
      var path = normalizePath(rawPath), arr = raw.highlights[rawPath];
      if (!path || !Array.isArray(arr) || arr.length > MAX_ITEMS) throw new Error('Há um caminho ou lista de trechos inválida no arquivo.');
      total += arr.length;
      if (total > MAX_ITEMS) throw new Error('O arquivo tem marcações demais.');
      var items = arr.map(validHighlight);
      if (items.some(function (h) { return !h; })) throw new Error('Há um trecho inválido no arquivo.');
      highlights[path] = (highlights[path] || []).concat(items);
    });
    var progress = null;
    if (raw.progress !== undefined) {
      if (!plainObject(raw.progress)) throw new Error('Há dados de progresso inválidos no arquivo.');
      progress = Object.create(null);
      Object.keys(raw.progress).slice(0, MAX_PROG).forEach(function (k) {
        var clean = validProgressEntry(k, raw.progress[k]);
        if (clean) progress[clean.path] = { p: clean.p, t: clean.t, title: clean.title, c: clean.c };
      });
    }
    return { bookmarks: bookmarks, highlights: highlights, progress: progress };
  }

  function mergeImport(data) {
    if (!canStore()) throw new Error('Este navegador não permite guardar marcações. Nada foi importado.');
    var existingB = readBookmarks(), existingH = readHighlights(), existingP = readProgress();
    if (unavailable) throw new Error('Não foi possível ler as marcações guardadas. Nada foi importado.');
    var bmKeys = Object.create(null), added = 0;
    existingB.forEach(function (b) { bmKeys[b.path + '\u0000' + b.chapterId] = true; });
    data.bookmarks.forEach(function (b) {
      var k = b.path + '\u0000' + b.chapterId;
      if (!bmKeys[k]) { existingB.push(b); bmKeys[k] = true; added++; }
    });
    var nextH = Object.create(null);
    Object.keys(existingH).forEach(function (p) { nextH[p] = existingH[p].slice(); });
    Object.keys(data.highlights).forEach(function (path) {
      var arr = nextH[path] || (nextH[path] = []), seen = Object.create(null);
      arr.forEach(function (h) { seen[identityHighlight(h)] = true; });
      data.highlights[path].forEach(function (h) {
        var k = identityHighlight(h);
        if (!seen[k]) { arr.push(h); seen[k] = true; added++; }
      });
    });
    if (data.progress) {
      Object.keys(data.progress).forEach(function (p) {
        var incoming = data.progress[p], cur = existingP[p];
        if (!cur || incoming.p > cur.p || incoming.t > cur.t) {
          existingP[p] = {
            p: Math.max(incoming.p, cur ? cur.p : 0),
            t: Math.max(incoming.t, cur ? cur.t : 0),
            title: incoming.title || (cur ? cur.title : ''),
            c: incoming.c || (cur ? cur.c : '')
          };
        }
      });
    }
    try {
      if (existingB.length || data.bookmarks.length) localStorage.setItem(KEY_BM, JSON.stringify(existingB));
      Object.keys(data.highlights).forEach(function (path) { localStorage.setItem(PREFIX_HL + path, JSON.stringify(nextH[path])); });
      if (data.progress) localStorage.setItem(KEY_PROG, JSON.stringify(existingP));
    } catch (_) { unavailable = true; throw new Error('O navegador não conseguiu guardar tudo. A importação pode estar incompleta.'); }
    return added;
  }

  root.addEventListener('click', function (event) {
    var rmProg = event.target.closest('[data-clear-prog]');
    if (rmProg) {
      var pp = normalizePath(rmProg.getAttribute('data-clear-prog'));
      if (!pp) return;
      var pm = readProgress();
      delete pm[pp];
      if (saveProgressMap(pm)) { say('Progresso removido.'); render(); }
      else say('Não foi possível atualizar neste navegador.');
      return;
    }
    var courseBtn = event.target.closest('[data-course-filter]');
    if (courseBtn) {
      var slug = courseBtn.getAttribute('data-course-filter');
      state.course = state.course === slug ? '' : slug;
      render();
      return;
    }
    var typeBtn = event.target.closest('[data-type-filter]');
    if (typeBtn) {
      state.type = typeBtn.getAttribute('data-type-filter');
      root.querySelectorAll('[data-type-filter]').forEach(function (b) { b.setAttribute('aria-pressed', String(b === typeBtn)); });
      render();
      return;
    }
    var colBtn = event.target.closest('[data-color-filter]');
    if (colBtn) {
      var c = Number(colBtn.getAttribute('data-color-filter'));
      state.color = state.color === c ? 0 : c;
      root.querySelectorAll('[data-color-filter]').forEach(function (b) { b.setAttribute('aria-pressed', String(Number(b.getAttribute('data-color-filter')) === state.color)); });
      render();
      return;
    }
    var button = event.target.closest('[data-delete]');
    if (!button) return;
    var entry = button.closest('[data-entry]'), type = entry.dataset.type, path = normalizePath(entry.dataset.path);
    if (!path) return;
    try {
      if (type === 'bookmark') {
        var current = readBookmarks().filter(function (b) { return !(b.path === path && b.chapterId === entry.dataset.chapterId); });
        if (!saveBookmarks(current)) { say('Não foi possível apagar neste navegador.'); return; }
      } else {
        var key = PREFIX_HL + path, rows = JSON.parse(localStorage.getItem(key) || '[]'), id = entry.dataset.highlightId;
        if (!Array.isArray(rows)) throw new Error();
        var remaining = rows.filter(function (h) { return !(h && h.id === id); });
        if (remaining.length) localStorage.setItem(key, JSON.stringify(remaining)); else localStorage.removeItem(key);
      }
      say('Marcação apagada.');
      render();
    } catch (_) { unavailable = true; say('Não foi possível apagar neste navegador.'); }
  });

  clearCourseBtn.addEventListener('click', function () { state.course = ''; render(); });
  searchInp.addEventListener('input', function () { state.query = searchInp.value; render(); });
  root.querySelector('[data-export]').addEventListener('click', exportJSON);
  root.querySelector('[data-export-md]').addEventListener('click', exportMarkdown);
  root.querySelector('[data-print]').addEventListener('click', function () { window.print(); });
  root.querySelector('[data-import]').addEventListener('change', function (event) {
    var file = event.target.files && event.target.files[0];
    event.target.value = '';
    if (!file) return;
    if (file.size > MAX_FILE) { say('Arquivo maior que o limite de 2 MB.'); return; }
    var reader = new FileReader();
    reader.onerror = function () { say('Não foi possível ler o arquivo.'); };
    reader.onload = function () {
      try {
        var raw = JSON.parse(String(reader.result)), clean = validateImport(raw), added = mergeImport(clean);
        render();
        say(added ? added + ' marcação(ões) adicionada(s); conflitos mantidos como estavam.' : 'O arquivo não acrescentou marcações novas.');
      } catch (error) { say(error && error.message ? error.message : 'Arquivo inválido.'); }
    };
    reader.readAsText(file);
  });

  var theme = document.querySelector('.theme-toggle');
  if (theme) {
    function syncTheme() {
      var dark = document.documentElement.dataset.theme === 'dark';
      theme.setAttribute('aria-pressed', String(dark));
    }
    syncTheme();
    theme.addEventListener('click', function () {
      var dark = document.documentElement.dataset.theme !== 'dark';
      if (dark) document.documentElement.dataset.theme = 'dark';
      else delete document.documentElement.dataset.theme;
      try { localStorage.setItem('ordenacoes-theme', dark ? 'dark' : 'light'); } catch (_) {}
      syncTheme();
    });
  }

  // Load real course list & lesson counts silently (graceful fallback if offline)
  fetch('assets/search-index.json').then(function (r) {
    if (!r.ok) throw new Error('HTTP ' + r.status);
    return r.json();
  }).then(function (d) {
    if (!d || !Array.isArray(d.courses) || !Array.isArray(d.items)) return;
    catalog.courses = d.courses;
    catalog.courseName = {};
    catalog.lessonCount = {};
    d.courses.forEach(function (c) { catalog.courseName[c.s] = c.n; catalog.lessonCount[c.s] = 0; });
    d.items.forEach(function (it) { if (it.k === 'l') catalog.lessonCount[it.c] = (catalog.lessonCount[it.c] || 0) + 1; });
    render();
  }).catch(function () {});

  window.OrdenacoesCaderno = {
    exportData: exportJSON,
    exportMarkdown: exportMarkdown,
    importData: function (raw) {
      try {
        var added = mergeImport(validateImport(raw));
        render();
        say(added ? added + ' marcação(ões) adicionada(s); conflitos mantidos como estavam.' : 'O arquivo não acrescentou marcações novas.');
        return added;
      } catch (e) { say(e.message || 'Arquivo inválido.'); return false; }
    },
    normalizePath: normalizePath
  };

  render();
})();
