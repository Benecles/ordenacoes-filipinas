/* Apoio local à segunda passada das questões das provas, sem conta ou rede. */
(function () {
  var page = location.pathname.indexOf('revisao-p1.html') >= 0 ? 'p1' : 'p2';
  var root = document.querySelector('.rv-prac .xq-set');
  if (!root) return;
  var qs = Array.prototype.slice.call(root.querySelectorAll('.xq[id]'));
  if (!qs.length) return;
  var key = 'tgc-review-' + page;
  var state = { marked: [], last: '' };
  try { state = Object.assign(state, JSON.parse(localStorage.getItem(key) || '{}')); } catch (_) {}
  if (!Array.isArray(state.marked)) state.marked = [];
  function save() { try { localStorage.setItem(key, JSON.stringify(state)); } catch (_) {} }
  var bar = document.createElement('section');
  bar.className = 'rv-tools'; bar.setAttribute('aria-label', 'Retomada da revisão');
  bar.innerHTML = '<div><strong>Segunda passada</strong><p>Marque questões para voltar a elas depois; suas escolhas ficam apenas neste aparelho.</p></div><div class="rv-tools-actions"><button type="button" data-filter aria-pressed="false">Ver marcadas (<span data-count>0</span>)</button><a data-resume hidden>Retomar última questão</a><span data-status class="rv-tools-status" aria-live="polite"></span></div>';
  root.parentNode.insertBefore(bar, root);
  var count = bar.querySelector('[data-count]'), filter = bar.querySelector('[data-filter]'), resume = bar.querySelector('[data-resume]'), status = bar.querySelector('[data-status]');
  function render() {
    count.textContent = state.marked.length;
    qs.forEach(function (q) {
      var marked = state.marked.indexOf(q.id) !== -1;
      q.classList.toggle('review-marked', marked);
      q.querySelector('.rv-mark').setAttribute('aria-pressed', String(marked));
      q.querySelector('.rv-mark').textContent = marked ? 'Marcada para rever · remover marca' : 'Marcar para rever';
      q.hidden = filter.getAttribute('aria-pressed') === 'true' && !marked;
    });
    filter.disabled = state.marked.length === 0 && filter.getAttribute('aria-pressed') !== 'true';
    if (state.last && document.getElementById(state.last)) {
      resume.href = '#' + encodeURIComponent(state.last); resume.hidden = false;
    }
  }
  qs.forEach(function (q) {
    var mark = document.createElement('button'); mark.type = 'button'; mark.className = 'rv-mark';
    mark.addEventListener('click', function () {
      state.last = q.id;
      var i = state.marked.indexOf(q.id);
      if (i < 0) state.marked.push(q.id); else state.marked.splice(i, 1);
      save(); render(); status.textContent = i < 0 ? 'Questão marcada.' : 'Marca removida.';
    });
    var src = q.querySelector('.xq-src');
    if (src) src.insertAdjacentElement('afterend', mark); else q.insertBefore(mark, q.firstChild);
    q.addEventListener('focusin', function () { state.last = q.id; save(); render(); });
    q.addEventListener('click', function (e) { if (e.target.closest('.xq-opts')) { state.last = q.id; save(); render(); } });
  });
  filter.addEventListener('click', function () {
    var on = filter.getAttribute('aria-pressed') !== 'true';
    filter.setAttribute('aria-pressed', String(on));
    filter.innerHTML = on ? 'Ver todas as questões (' + state.marked.length + ' marcada(s))' : 'Ver marcadas (<span data-count>' + state.marked.length + '</span>)';
    count = filter.querySelector('[data-count]') || count;
    render(); status.textContent = on ? 'Mostrando apenas questões marcadas.' : 'Mostrando todas as questões.';
  });
  resume.addEventListener('click', function () { status.textContent = 'Questão retomada.'; });
  render();
})();
