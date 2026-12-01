// Leopard embeds: fixed design width (390 phone / 1200 computer) scaled to the frame,
// live prices from prices.json, photo -> worn clip swap (hover on computer, timed in view on phone).
(function () {
  var root = document.documentElement;
  function fit() {
    var w = window.innerWidth || root.clientWidth;
    var desk = w >= 860, base = desk ? 1200 : 390;
    root.classList.toggle('d', desk);
    root.style.zoom = (w / base).toString();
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

  var hover = window.matchMedia('(hover: hover)').matches;
  var swaps = Array.prototype.slice.call(document.querySelectorAll('.swap[data-worn]'));
  if (hover) {
    swaps.forEach(function (sw) {
      var card = sw.closest('a') || sw;
      card.addEventListener('mouseenter', function () { show(sw); });
      card.addEventListener('mouseleave', function () { hide(sw); });
      var v = sw.querySelector('video.on'); if (v) v.preload = 'metadata', load(v);
    });
  } else if ('IntersectionObserver' in window) {
    // phones: each card shows its worn clip for ~3.5 s every 7 s while on screen, staggered
    swaps.forEach(function (sw, i) {
      var t1 = null, t2 = null, on = false;
      function cycle() { show(sw); t2 = setTimeout(function () { hide(sw); }, 3500); }
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (e.isIntersecting && !on) {
            on = true; load(sw.querySelector('video.on'));
            t1 = setTimeout(function () { cycle(); t1 = setInterval(cycle, 7000); }, 900 + (i % 4) * 1700);
          } else if (!e.isIntersecting && on) {
            on = false; clearTimeout(t1); clearInterval(t1); clearTimeout(t2); hide(sw);
          }
        });
      }, { threshold: 0.5 });
      io.observe(sw);
    });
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
