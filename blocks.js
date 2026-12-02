// Leopard embeds: fixed design width (390 phone / 1200 computer) scaled to the frame,
// live prices from prices.json, photo -> worn clip swap (hover on computer, tap on phone).
(function () {
  var root = document.documentElement;
  function fit() {
    var w = window.innerWidth || root.clientWidth;
    var desk = w >= 860, base = desk ? 1200 : 390;
    root.classList.toggle('d', desk);
    root.style.zoom = (desk ? Math.min(1, w / 1200) : w / 390).toString();
  }
  fit();
  window.addEventListener('resize', fit);

  fetch('prices.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (p) {
    document.querySelectorAll('[data-price]').forEach(function (el) {
      var v = p[el.getAttribute('data-price')];
      if (v) el.textContent = (el.getAttribute('data-pre') || '') + v;
    });
  }).catch(function () {});

  function load(v) { if (v && !v.src && v.dataset.src) { v.src = v.dataset.src; } }
  function show(sw) {
    var v = sw.querySelector('video.on');
    if (v) { load(v); try { v.currentTime = 0; } catch (e) {} var pr = v.play(); if (pr && pr.catch) pr.catch(function () {}); }
    sw.classList.add('show');
  }
  function hide(sw) {
    sw.classList.remove('show');
    var v = sw.querySelector('video.on');
    if (v) setTimeout(function () { if (!sw.classList.contains('show')) v.pause(); }, 450);
  }

  var hover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var swaps = Array.prototype.slice.call(document.querySelectorAll('.swap[data-worn]'));
  if (hover) {
    swaps.forEach(function (sw) {
      var card = sw.closest('a') || sw;
      card.addEventListener('mouseenter', function () { show(sw); });
      card.addEventListener('mouseleave', function () { hide(sw); });
      var v = sw.querySelector('video.on'); if (v) v.preload = 'metadata', load(v);
    });
  } else {
    // phones/tablets: nothing plays by itself. 1st tap on a card = play its worn clip; 2nd tap on the same card = open the product.
    // One clip at a time; a clip stops when scrolled away.
    var current = null;
    swaps.forEach(function (sw) {
      var card = sw.closest('a') || sw;
      card.addEventListener('click', function (e) {
        if (sw.classList.contains('show')) return; // already playing: let the link open the product
        e.preventDefault();
        if (current && current !== sw) hide(current);
        show(sw); current = sw;
      });
    });
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (!e.isIntersecting && e.target.classList.contains('show')) { hide(e.target); if (current === e.target) current = null; }
        });
      }, { threshold: 0 });
      swaps.forEach(function (sw) { io.observe(sw); });
    }
  }

  // autoplay videos (moment): play only while visible
  document.querySelectorAll('video.auto').forEach(function (v) {
    if (!('IntersectionObserver' in window)) { load(v); v.play(); return; }
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { load(v); var pr = v.play(); if (pr && pr.catch) pr.catch(function () {}); } else v.pause();
      });
    }, { threshold: 0.25 }).observe(v);
  });
})();
