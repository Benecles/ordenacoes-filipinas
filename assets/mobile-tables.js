// Stack course comparison tables on portrait phones.
(() => {
  const init = () => {
    const content = document.querySelector('main') || document.body;
    content.querySelectorAll('table').forEach(tbl => {
      const rows = Array.from(tbl.rows);
      if (!rows.some(row => Array.from(row.cells).reduce((count, cell) => count + cell.colSpan, 0) >= 3)) return;
      const first = rows[0];
      const header = tbl.tHead?.rows[0] || (Array.from(first.cells).every(cell => cell.tagName === 'TH') ? first : null);
      const labels = header ? Array.from(header.cells).flatMap(cell => Array(cell.colSpan).fill(cell.textContent.trim())) : [];
      tbl.setAttribute('data-mobile-cards', '');
      for (const body of tbl.tBodies) {
        for (const row of body.rows) {
          if (row === header) continue;
          let column = 0;
          for (const cell of row.cells) {
            const label = labels[column];
            if (cell.tagName === 'TD' && label && (column > 0 || row.querySelector('th'))) {
              cell.setAttribute('data-col', label);
            }
            column += cell.colSpan;
          }
        }
      }
    });
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
