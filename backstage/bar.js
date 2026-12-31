// Backstage navigation shell (30/12 overhaul).
// Follows Modern Web Guidance: single semantic <nav>, native popover menu + Courses dropdown
// with anchor-positioning fallback, native <dialog> ⌘K quick-jump palette, aria-current="page".
(() => {
  const me = document.currentScript && document.currentScript.src;
  const root = me ? me.slice(0, me.lastIndexOf('/') + 1) : '';
  const here = location.href.split(/[?#]/)[0].replace(/index\.html$/, '');
  const rel = p => root + p;
  const page = here.indexOf(root) === 0 ? here.slice(root.length) : '';

  const NAV = [
    ['Board', ''],
    ['System', 'system.html'],
    ['Dictionary', 'dictionary.html'],
    ['Figures', 'archive.html'],
    ['Chronicle', 'blog/'],
  ];

  const COURSES = [
    ['controle-de-constitucionalidade', 'Controle de Constitucionalidade'],
    ['direito-constitucional-i', 'Direito Constitucional I'],
    ['direito-latino-americano', 'Direito Latino-americano'],
    ['metodologia-juridica', 'Metodologia Jurídica'],
    ['processo-civil-i', 'Processo Civil I'],
    ['teoria-do-delito', 'Teoria do Delito'],
    ['teoria-geral-dos-contratos', 'Teoria Geral dos Contratos'],
  ];

  const isCurrent = p => {
    if (p === '') return page === '';
    if (p === 'system.html' && /^stage-[a-z-]+\.html$/.test(page)) return true;
    if (p.endsWith('/')) return page.startsWith(p);
    return page === p;
  };

  const courseMatch = page.match(/^courses\/([^/]+)\//);
  const queryCourse = new URLSearchParams(location.search).get('c');
  const activeCourse = courseMatch ? courseMatch[1] : (COURSES.some(([s]) => s === queryCourse) ? queryCourse : '');

  const css = `
.bsbar {
  position: sticky;
  inset-block-start: 0;
  z-index: 60;
  border-block-end: 1px solid var(--rule-strong, rgba(243,246,251,.3));
  background: rgba(14, 40, 77, .94);
  backdrop-filter: blur(8px);
  font: 500 11.5px/1.3 var(--mono, "IBM Plex Mono", Menlo, monospace);
  letter-spacing: .04em;
  text-transform: uppercase;
  color: var(--ink-2, #c9d6ea);
}
.bsbar .in {
  max-inline-size: 1240px;
  margin-inline: auto;
  padding: 8px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.bsbar .in > * { flex-shrink: 0; white-space: nowrap; }
.bsbar .brand {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: var(--ink, #f3f6fb);
  font-weight: 600;
  letter-spacing: .08em;
  text-decoration: none;
  min-block-size: 32px;
}
.bsbar .brand::before {
  content: "";
  inline-size: 10px;
  block-size: 10px;
  border: 1.5px solid var(--dif, #ffd84a);
  background: transparent;
}
.bsbar-nav { display: flex; align-items: center; gap: 6px; }
.bsbar-menu {
  list-style: none;
  margin: 0;
  padding: 10px;
  background: #0e284d;
  border: 1px solid var(--rule-strong, rgba(243,246,251,.45));
  box-shadow: 0 20px 44px rgba(0, 0, 0, .55);
}
.bsbar-menu a,
.bsbar-trigger {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-block-size: 32px;
  padding: 4px 8px;
  color: var(--ink-2, #c9d6ea);
  text-decoration: none;
  border: 0;
  border-block-end: 2px solid transparent;
  background: transparent;
  font: inherit;
  letter-spacing: inherit;
  text-transform: inherit;
  cursor: pointer;
}
.bsbar-menu a:hover,
.bsbar-trigger:hover { color: var(--ink, #f3f6fb); }
.bsbar-menu a[aria-current="page"],
.bsbar-trigger.on {
  color: var(--ink, #f3f6fb);
  border-block-end-color: var(--dif, #ffd84a);
}
.bsbar-toggle {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-block-size: 32px;
  padding: 5px 10px;
  border: 1px solid var(--rule, rgba(243,246,251,.25));
  background: transparent;
  color: var(--ink, #f3f6fb);
  font: inherit;
  letter-spacing: inherit;
  text-transform: inherit;
  cursor: pointer;
}
.bsbar-toggle { anchor-name: --bs-menu-btn; }
.bsbar-menu[popover] {
  position: fixed;
  inset: auto;
  inset-block-start: 3.4rem;
  inset-block-start: anchor(--bs-menu-btn bottom);
  inset-inline-end: 14px;
  inline-size: min(84dvw, 21rem);
  max-block-size: calc(100dvh - 5rem);
  margin-block-start: 6px;
  overflow: auto;
}
.bsbar-sub {
  list-style: none;
  margin: 4px 0 0;
  padding: 6px;
  background: #0e284d;
  border: 1px solid var(--rule-strong, rgba(243,246,251,.45));
  box-shadow: 0 20px 44px rgba(0, 0, 0, .55);
  min-inline-size: 16rem;
}
.bsbar-sub a {
  display: flex;
  justify-content: space-between;
  inline-size: 100%;
  padding: 7px 10px;
  border-block-end: 0;
  border-inline-start: 2px solid transparent;
  text-transform: none;
  letter-spacing: .01em;
  font-size: 12.5px;
}
.bsbar-sub a:hover, .bsbar-sub a[aria-current="page"] {
  background: #1a4177;
  border-inline-start-color: var(--dif, #ffd84a);
  color: var(--ink, #f3f6fb);
}
.bsbar-actions { display: flex; align-items: center; gap: 8px; }
.bsbar-cmd, .bsbar-foh {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-block-size: 32px;
  padding: 4px 10px;
  border: 1px solid var(--rule, rgba(243,246,251,.25));
  background: rgba(21, 56, 106, .75);
  color: var(--ink-2, #c9d6ea);
  text-decoration: none;
  font: inherit;
  letter-spacing: inherit;
  text-transform: inherit;
  cursor: pointer;
}
.bsbar-cmd:hover, .bsbar-foh:hover { border-color: var(--dif, #ffd84a); color: var(--ink, #f3f6fb); }
.bsbar-cmd kbd {
  font: 500 10px/1 var(--mono, monospace);
  padding: 2px 4px;
  border: 1px solid var(--rule, rgba(243,246,251,.3));
  color: var(--muted, #93add1);
}
.bsbar.is-wide .bsbar-toggle { display: none; }
.bsbar.is-wide .bsbar-menu {
  position: static;
  display: flex;
  align-items: center;
  gap: 4px;
  padding: 0;
  border: 0;
  background: transparent;
  box-shadow: none;
  overflow: visible;
}
.bsbar.is-wide .bsbar-menu::backdrop { display: none; }
.bsbar.is-wide .bsbar-sub[popover] {
  position: absolute;
  position-area: block-end span-inline-end;
  position-try-fallbacks: flip-block, flip-inline;
  inset: auto;
  height: auto;
  margin-block-start: 6px;
  overflow: visible;
}
.bsbar.is-wide .bsbar-sub:not(:is(:popover-open, .\:popover-open)) { display: none; }
.bsbar.is-wide .bsbar-sub:is(:popover-open, .\:popover-open) { display: grid; gap: 2px; }
@supports not (position-area: block-end) {
  .bsbar.is-wide .bsbar-sub[popover] { position: fixed; margin: 0; }
}
.bsbar.is-measuring * { transition: none !important; }
@media (pointer: coarse) {
  .bsbar-toggle, .bsbar-cmd, .bsbar-foh {
    min-block-size: 44px;
    min-inline-size: 44px;
    justify-content: center;
  }
}
@media (max-width: 640px) and (orientation:portrait) {
  .bsbar .in { padding: 8px 14px; }
  .bsbar-foh .lbl-long { display: none; }
  .bsbar-cmd kbd { display: none; }
}
`;
  document.head.insertAdjacentHTML('beforeend', `<style>${css}</style>`);

  const skip = document.createElement('a');
  skip.className = 'bp-skip';
  skip.href = '#bp-main';
  skip.textContent = 'Skip to content';

  const header = document.createElement('header');
  header.className = 'bsbar';
  const navLinks = NAV.map(([label, href]) =>
    `<li><a href="${rel(href)}"${isCurrent(href) ? ' aria-current="page"' : ''}>${label}</a></li>`
  ).join('');
  const courseLinks = COURSES.map(([slug, label]) =>
    `<li><a href="${rel('courses/' + slug + '/')}"${slug === activeCourse ? ' aria-current="page"' : ''}>${label}</a></li>`
  ).join('');

  const courseSubMatch = page.match(/^courses\/([^/]+)\/(.*)$/);
  const fohHref = courseSubMatch
    ? rel(`../courses/${courseSubMatch[1]}/${courseSubMatch[2] || 'index.html'}`)
    : rel('../index.html');

  header.innerHTML = `
    <div class="in">
      <a class="brand" href="${rel('')}">Backstage</a>
      <nav class="bsbar-nav" aria-label="Backstage">
        <button class="bsbar-toggle" type="button" popovertarget="bs-nav-menu" popovertargetaction="toggle" aria-controls="bs-nav-menu">Menu</button>
        <ul id="bs-nav-menu" class="bsbar-menu" popover="auto">
          ${navLinks}
          <li>
            <button class="bsbar-trigger${activeCourse ? ' on' : ''}" type="button" aria-expanded="false" aria-controls="bs-courses-menu" popovertarget="bs-courses-menu">Courses ▾</button>
            <ul id="bs-courses-menu" class="bsbar-sub">${courseLinks}</ul>
          </li>
        </ul>
      </nav>
      <div class="bsbar-actions">
        <button class="bsbar-cmd" type="button" id="bs-cmd-btn" aria-label="Quick jump (Command K)">Find <kbd>⌘K</kbd></button>
        <a class="bsbar-foh" href="${fohHref}" data-turn aria-label="Front of house · turn page"><span class="lbl-long">Front of house </span>↺</a>
      </div>
    </div>`;

  const main = document.querySelector('main');
  if (main && !main.id) main.id = 'bp-main';

  document.body.prepend(header);
  document.body.prepend(skip);

  // Command palette dialog (native <dialog>)
  const dlg = document.createElement('dialog');
  dlg.className = 'bp-dialog';
  dlg.id = 'bs-cmd';
  dlg.setAttribute('aria-label', 'Quick jump');
  dlg.innerHTML = `
    <div class="bp-dialog-head">
      <label class="visually-hidden" for="bs-cmd-input">Search backstage</label>
      <input id="bs-cmd-input" type="search" placeholder="Jump to course, lesson, system, token…" autocomplete="off">
      <button type="button" class="bp-dialog-close" id="bs-cmd-close">Esc</button>
    </div>
    <div class="bp-dialog-body"><ul class="bp-cmd-list" id="bs-cmd-list"></ul></div>`;
  document.body.appendChild(dlg);

  // Responsive wide/collapsed synchronization
  const inner = header.querySelector('.in');
  const menu = header.querySelector('#bs-nav-menu');
  const trigger = header.querySelector('.bsbar-trigger');
  const submenu = header.querySelector('#bs-courses-menu');
  const hasPopover = typeof HTMLElement !== 'undefined' && Object.hasOwn(HTMLElement.prototype, 'popover');

  let lastNarrowWidth = 0;
  function syncLayout() {
    if (!hasPopover) {
      const wide = inner.clientWidth >= 820;
      header.classList.toggle('is-wide', wide);
      submenu.hidden = !wide;
      return;
    }
    const wasOpen = menu.matches(':popover-open');
    header.classList.add('is-measuring', 'is-wide');
    menu.removeAttribute('popover');
    submenu.setAttribute('popover', 'auto');
    submenu.hidden = false;
    const wide = inner.scrollWidth <= inner.clientWidth + 1;
    header.classList.toggle('is-wide', wide);
    if (wide) {
      trigger.setAttribute('aria-expanded', 'false');
    } else {
      submenu.removeAttribute('popover');
      submenu.hidden = true;
      menu.setAttribute('popover', 'auto');
      trigger.setAttribute('aria-expanded', 'false');
      if (wasOpen && menu.showPopover) { try { menu.showPopover(); } catch (e) {} }
      lastNarrowWidth = header.clientWidth;
    }
    requestAnimationFrame(() => header.classList.remove('is-measuring'));
  }

  submenu.addEventListener('toggle', e => {
    const open = e.newState === 'open';
    trigger.setAttribute('aria-expanded', String(open));
    if (open && header.classList.contains('is-wide') && !CSS.supports('position-area', 'block-end')) {
      const r = trigger.getBoundingClientRect();
      const s = submenu.getBoundingClientRect();
      let top = r.bottom + 6;
      if (top + s.height > innerHeight) top = Math.max(8, r.top - s.height - 6);
      const left = Math.max(8, Math.min(r.left, innerWidth - s.width - 8));
      submenu.style.top = top + 'px';
      submenu.style.left = left + 'px';
    }
  });
  trigger.addEventListener('click', e => {
    if (header.classList.contains('is-wide') && hasPopover) return;
    e.preventDefault();
    const isHidden = submenu.hidden;
    submenu.hidden = !isHidden;
    trigger.setAttribute('aria-expanded', String(isHidden));
  });

  if (typeof ResizeObserver !== 'undefined') {
    const ro = new ResizeObserver(() => {
      if (header.classList.contains('is-wide') || header.clientWidth > lastNarrowWidth + 4) syncLayout();
    });
    ro.observe(header);
  }
  syncLayout();

  // Command palette logic
  let indexData = null;
  const cmdBtn = header.querySelector('#bs-cmd-btn');
  const cmdInput = dlg.querySelector('#bs-cmd-input');
  const cmdList = dlg.querySelector('#bs-cmd-list');
  const cmdClose = dlg.querySelector('#bs-cmd-close');

  function esc(s) {
    return String(s || '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }

  function renderCmd(q) {
    if (!indexData) {
      cmdList.innerHTML = '<li><span style="padding:10px;display:block;color:var(--muted);font-family:var(--mono);font-size:12px;">Loading index…</span></li>';
      return;
    }
    const terms = (q || '').toLowerCase().trim().split(/\s+/).filter(Boolean);
    const hits = indexData.filter(it => {
      const hay = (it.title + ' ' + it.kind + ' ' + (it.course || '')).toLowerCase();
      return terms.every(t => hay.includes(t));
    }).slice(0, 40);
    cmdList.innerHTML = hits.length
      ? hits.map(it => `<li><a href="${esc(rel(it.href))}"><span>${esc(it.title)}</span><small>${esc(it.kind)}</small></a></li>`).join('')
      : '<li><span style="padding:10px;display:block;color:var(--muted);font-family:var(--mono);font-size:12px;">No matches.</span></li>';
  }

  function openCmd() {
    if (typeof dlg.showModal === 'function') dlg.showModal();
    else dlg.setAttribute('open', '');
    cmdInput.focus();
    if (!indexData) {
      fetch(rel('search-index.json'))
        .then(r => r.ok ? r.json() : [])
        .then(d => { indexData = d; renderCmd(cmdInput.value); })
        .catch(() => { indexData = []; renderCmd(cmdInput.value); });
    } else {
      renderCmd(cmdInput.value);
    }
  }

  cmdBtn.addEventListener('click', openCmd);
  cmdClose.addEventListener('click', () => dlg.close());
  cmdInput.addEventListener('input', () => renderCmd(cmdInput.value));
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });

  addEventListener('keydown', e => {
    if ((e.metaKey || e.ctrlKey) && !e.shiftKey && !e.altKey && e.code === 'KeyK') {
      if (e.target.closest && e.target.closest('input, textarea, [contenteditable]')) return;
      e.preventDefault();
      if (dlg.open) dlg.close();
      else openCmd();
    }
  });

  // Live polite announcer + token copy buttons
  const toast = document.createElement('div');
  toast.className = 'bp-toast';
  toast.setAttribute('role', 'status');
  toast.setAttribute('aria-live', 'polite');
  document.body.appendChild(toast);
  let toastTimer = null;
  document.addEventListener('click', e => {
    const btn = e.target.closest && e.target.closest('[data-copy]');
    if (!btn) return;
    const val = btn.getAttribute('data-copy');
    const done = () => {
      toast.textContent = 'Copied: ' + val;
      toast.classList.add('on');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.remove('on'), 1600);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(val).then(done, done);
    } else done();
  });

  // Global figure backdrop toggle (paper vs blueprint invert)
  document.addEventListener('click', e => {
    const btn = e.target.closest && e.target.closest('[data-fig-toggle]');
    if (!btn) return;
    const next = document.body.getAttribute('data-fig-mode') === 'bp' ? 'paper' : 'bp';
    document.body.setAttribute('data-fig-mode', next);
    document.querySelectorAll('[data-fig-toggle]').forEach(b => {
      b.textContent = next === 'bp' ? 'View on paper' : 'View on blueprint';
      b.setAttribute('aria-pressed', String(next === 'bp'));
    });
  });
})();
