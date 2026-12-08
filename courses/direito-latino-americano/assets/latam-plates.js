/* Declarative controller for native interactive exhibits in Direito Latino-americano.
   Zero external dependencies; updates DOM safely via textContent. */
(function () {
  'use strict';

  function parseRecords(root) {
    var script = root.querySelector('script.lp-data');
    if (!script) return {};
    try {
      return JSON.parse(script.textContent || '{}');
    } catch (e) {
      return {};
    }
  }

  function applyReadout(target, entry) {
    if (!target || !entry) return;
    if (entry.tone) target.setAttribute('data-tone', entry.tone);
    var k = target.querySelector('[data-field="k"]');
    var h = target.querySelector('[data-field="h"]');
    var p = target.querySelector('[data-field="p"]');
    var q = target.querySelector('[data-field="q"]');
    if (k && typeof entry.k === 'string') k.textContent = entry.k;
    if (h && typeof entry.h === 'string') h.textContent = entry.h;
    if (p && typeof entry.p === 'string') p.textContent = entry.p;
    if (q) {
      if (typeof entry.q === 'string' && entry.q) {
        q.textContent = entry.q;
        q.hidden = false;
      } else {
        q.textContent = '';
        q.hidden = true;
      }
    }
  }

  // 1. Accessible ARIA tablists ([data-lp-tabs])
  document.querySelectorAll('[data-lp-tabs]').forEach(function (box) {
    var list = box.querySelector('[role="tablist"]');
    if (!list) return;
    var tabs = Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));
    var panels = Array.prototype.slice.call(box.querySelectorAll(':scope > [role="tabpanel"]'));

    function activate(tab, moveFocus) {
      var id = tab.id;
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
      });
      panels.forEach(function (p) {
        var match = p.getAttribute('aria-labelledby') === id;
        p.hidden = !match;
      });
      if (moveFocus) tab.focus();
    }

    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () { activate(tab, false); });
      tab.addEventListener('keydown', function (e) {
        var i = tabs.indexOf(tab);
        var next = null;
        if (e.key === 'ArrowRight') next = tabs[(i + 1) % tabs.length];
        else if (e.key === 'ArrowLeft') next = tabs[(i - 1 + tabs.length) % tabs.length];
        else if (e.key === 'Home') next = tabs[0];
        else if (e.key === 'End') next = tabs[tabs.length - 1];
        if (next) {
          e.preventDefault();
          activate(next, true);
        }
      });
    });

    var current = tabs.find(function (t) { return t.getAttribute('aria-selected') === 'true'; }) || tabs[0];
    if (current) activate(current, false);
  });

  // 2. Interactive inspectors & rule toggles ([data-lp-group])
  document.querySelectorAll('[data-lp-group]').forEach(function (group) {
    var records = parseRecords(group);
    var items = Array.prototype.slice.call(group.querySelectorAll('[data-lp-item]'));
    var targetSel = group.getAttribute('data-lp-target');
    var target = targetSel ? group.querySelector(targetSel) : group.querySelector('.lp-note, .lp-read');
    var tiers = Array.prototype.slice.call(group.querySelectorAll('[data-tier-id]'));

    function select(btn) {
      var key = btn.getAttribute('data-lp-item');
      items.forEach(function (b) {
        b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
      });
      var state = btn.getAttribute('data-set-state');
      if (state) group.setAttribute('data-state', state);

      var activeTiers = (btn.getAttribute('data-active-tiers') || '').split(',').filter(Boolean);
      if (tiers.length) {
        tiers.forEach(function (tier) {
          var tid = tier.getAttribute('data-tier-id');
          tier.classList.remove('is-active', 'is-dim');
          if (activeTiers.length) {
            tier.classList.add(activeTiers.indexOf(tid) !== -1 ? 'is-active' : 'is-dim');
          }
        });
      }

      if (records[key]) applyReadout(target, records[key]);
    }

    items.forEach(function (btn) {
      btn.addEventListener('click', function () { select(btn); });
    });

    var initial = items.find(function (b) { return b.getAttribute('aria-pressed') === 'true'; }) || items[0];
    if (initial) select(initial);
  });

  // 3. Synchronize sticky step tabs inside .scrolly.scrolly-native
  document.querySelectorAll('.scrolly.scrolly-native').forEach(function (block) {
    var navBtns = Array.prototype.slice.call(block.querySelectorAll('[data-stage-jump]'));
    var panels = Array.prototype.slice.call(block.querySelectorAll('.stage .panel'));
    var counter = block.querySelector('.stage-step');
    if (!navBtns.length || !panels.length) return;

    function syncNav() {
      var active = panels.find(function (p) { return p.classList.contains('on'); }) || panels[0];
      var aid = active ? active.id : '';
      navBtns.forEach(function (b) {
        b.classList.toggle('is-on', b.getAttribute('data-stage-jump') === aid);
      });
      if (counter && active) {
        var idx = panels.indexOf(active);
        if (idx !== -1) counter.textContent = (idx + 1) + ' / ' + panels.length;
      }
    }

    navBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var pid = btn.getAttribute('data-stage-jump');
        panels.forEach(function (p) { p.classList.toggle('on', p.id === pid); });
        syncNav();
        var step = block.querySelector('.step[data-panel="' + pid + '"]');
        if (step && window.innerWidth > 860) {
          var r = step.getBoundingClientRect();
          if (r.bottom < 80 || r.top > window.innerHeight - 80) {
            step.scrollIntoView({ behavior: 'auto', block: 'center' });
          }
        }
      });
    });

    if ('MutationObserver' in window) {
      var mo = new MutationObserver(syncNav);
      panels.forEach(function (p) { mo.observe(p, { attributes: true, attributeFilter: ['class'] }); });
    }
    syncNav();
  });
})();
