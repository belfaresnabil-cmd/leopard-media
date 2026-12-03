// Home v2: promise strip rotation (arrows work), model tabs filter.
(function () {
  var spans = document.querySelectorAll('.rt span'), i = 0, t;
  function go(n) { if (!spans.length) return; spans[i].classList.remove('on'); i = (n + spans.length) % spans.length; spans[i].classList.add('on'); }
  function auto() { clearInterval(t); t = setInterval(function () { go(i + 1); }, 3200); }
  if (spans.length) { auto(); }
  var ar = document.querySelectorAll('.rot .ra');
  if (ar[0]) ar[0].addEventListener('click', function () { go(i - 1); auto(); });
  if (ar[1]) ar[1].addEventListener('click', function () { go(i + 1); auto(); });

  var tabs = document.querySelectorAll('.tabs button'), row = document.querySelector('.shop .prow');
  tabs.forEach(function (b) {
    b.addEventListener('click', function () {
      tabs.forEach(function (x) { x.classList.toggle('on', x === b); });
      var f = b.getAttribute('data-f');
      row.querySelectorAll('.pcard').forEach(function (c) { c.hidden = f !== 'all' && c.getAttribute('data-m') !== f; });
      if (row) row.scrollLeft = 0;
    });
  });
})();
// computer: arrows on the sliding rows
(function () {
  if (!document.documentElement.classList.contains('d')) return;
  document.querySelectorAll('.prow,.lrow').forEach(function (row) {
    var w = document.createElement('div'); w.className = 'rowwrap';
    row.parentNode.insertBefore(w, row); w.appendChild(row);
    var nav = document.createElement('div'); nav.className = 'rnav'; w.appendChild(nav);
    ['l', 'r'].forEach(function (s) {
      var b = document.createElement('button'); b.className = 'rarr ' + s; b.setAttribute('aria-label', s === 'l' ? 'Précédent' : 'Suivant');
      b.textContent = s === 'l' ? '‹' : '›';
      b.addEventListener('click', function () { row.scrollBy({ left: (s === 'l' ? -1 : 1) * row.clientWidth * 0.8, behavior: 'smooth' }); });
      nav.appendChild(b);
    });
    var bl = w.querySelector('.rarr.l'), br = w.querySelector('.rarr.r');
    function upd() { bl.disabled = row.scrollLeft < 8; br.disabled = row.scrollLeft + row.clientWidth > row.scrollWidth - 8; }
    row.addEventListener('scroll', upd, { passive: true }); setTimeout(upd, 300); upd();
  });
})();
