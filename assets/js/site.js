// penidelema.com: the signature drawing itself on the home page, the photography decks, phone menu, the +.
(function () {
  var root = document.documentElement;
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  root.classList.add('js');

  // ---------- The signature writes itself, once a visit ----------
  var sig = document.querySelector('.sig');
  if (sig && !still) {
    var seen = false;
    try { seen = sessionStorage.getItem('pl-drawn') === '1'; sessionStorage.setItem('pl-drawn', '1'); } catch (e) {}
    if (!seen) {
      var strokes = [].slice.call(sig.querySelectorAll('path')).map(function (p) {
        var L = p.getTotalLength(); p.__L = L; p.style.strokeDasharray = L; p.style.strokeDashoffset = L; return p;
      });
      var ease = function (t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
      var t0 = performance.now();
      (function f(now) {
        var t = (now - t0) / 750;
        var a = Math.min(Math.max((t - .1) / .6, 0), 1), b = Math.min(Math.max((t - .6) / 1.4, 0), 1);
        strokes[0].style.strokeDashoffset = strokes[0].__L * (1 - ease(a));
        strokes[1].style.strokeDashoffset = strokes[1].__L * (1 - ease(b));
        if (t < 2) requestAnimationFrame(f);
      })(t0);
    }
  }

  // ---------- Photography: a deck scrolls sideways, with the wheel or the arrow keys ----------
  document.querySelectorAll('.track').forEach(function (track) {
    track.addEventListener('wheel', function (e) {
      if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
      var max = track.scrollWidth - track.clientWidth;
      if (max <= 0) return;
      e.preventDefault();
      track.scrollLeft = Math.max(0, Math.min(max, track.scrollLeft + e.deltaY * (e.deltaMode === 1 ? 32 : 1)));
    }, { passive: false });
    var step = function (dir) {
      var slides = [].slice.call(track.children), x = track.scrollLeft, pad = parseFloat(getComputedStyle(track).paddingLeft) || 0;
      var target = dir > 0 ? slides.find(function (s) { return s.offsetLeft - pad > x + 4; })
                           : slides.slice().reverse().find(function (s) { return s.offsetLeft - pad < x - 4; });
      track.scrollTo({ left: target ? target.offsetLeft - pad : (dir > 0 ? track.scrollWidth : 0), behavior: still ? 'auto' : 'smooth' });
    };
    document.addEventListener('keydown', function (e) {
      if (e.target.closest && e.target.closest('input, textarea, canvas')) return;
      if (e.key === 'ArrowRight' || e.key === 'PageDown' || (e.key === ' ' && !e.shiftKey)) { e.preventDefault(); step(1); }
      if (e.key === 'ArrowLeft' || e.key === 'PageUp' || (e.key === ' ' && e.shiftKey)) { e.preventDefault(); step(-1); }
    });
  });

  // ---------- Phone menu ----------
  var overlay = document.querySelector('.overlay');
  document.querySelectorAll('[data-menu]').forEach(function (b) {
    b.addEventListener('click', function () {
      var open = b.dataset.menu === 'open';
      overlay.hidden = !open;
      document.querySelectorAll('[data-menu="open"]').forEach(function (o) { o.setAttribute('aria-expanded', open ? 'true' : 'false'); });
      if (open) { var c = overlay.querySelector('[data-menu="close"]'); if (c) c.focus(); }
    });
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && overlay && !overlay.hidden) overlay.hidden = true; });

  // ---------- The +: the page's line ends on the paper; each visitor adds one more ----------
  // Lines are not shared between visitors yet; that comes with a database.
  var cv = document.querySelector('.sheet canvas');
  if (cv) {
    var ctx = cv.getContext('2d');
    var seedLine = [[0.3, 0], [0.3, 0.1], [0.285, 0.24], [0.32, 0.38], [0.4, 0.47], [0.5, 0.5], [0.58, 0.47]], mine = [], down = false, done = false;
    var seg = function (p, w, h) {
      if (p.length < 2) return; ctx.beginPath(); ctx.moveTo(p[0][0] * w, p[0][1] * h);
      for (var i = 1; i < p.length - 1; i++) ctx.quadraticCurveTo(p[i][0] * w, p[i][1] * h, (p[i][0] + p[i + 1][0]) / 2 * w, (p[i][1] + p[i + 1][1]) / 2 * h);
      ctx.lineTo(p[p.length - 1][0] * w, p[p.length - 1][1] * h); ctx.stroke();
    };
    var paint = function () {
      var r = cv.getBoundingClientRect(); ctx.clearRect(0, 0, r.width, r.height); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.lineWidth = 1; ctx.strokeStyle = '#000'; seg(seedLine, r.width, r.height);
      ctx.lineWidth = 1.4; seg(mine, r.width, r.height);
    };
    var size = function () { var r = cv.getBoundingClientRect(); if (!r.width) return; var d = window.devicePixelRatio || 1; cv.width = r.width * d; cv.height = r.height * d; ctx.setTransform(d, 0, 0, d, 0, 0); paint(); };
    var at = function (e) { var r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height]; };
    var status = document.querySelector('[data-plus-status]');
    var thanks = function () { if (status) status.textContent = 'Your line is in. Thank you.'; };
    cv.addEventListener('pointerdown', function (e) { if (done) return; down = true; mine = [at(e)]; cv.setPointerCapture(e.pointerId); });
    cv.addEventListener('pointermove', function (e) { if (down) { mine.push(at(e)); paint(); } });
    cv.addEventListener('pointerup', function () { down = false; done = mine.length > 1; if (done) thanks(); });
    cv.addEventListener('keydown', function (e) {
      if (done || (e.key !== 'Enter' && e.key !== ' ')) return;
      e.preventDefault(); var a = seedLine[seedLine.length - 1];
      mine = [a, [a[0] + 0.1, a[1] - 0.08], [a[0] + 0.2, a[1] + 0.06], [a[0] + 0.3, a[1] + 0.02]]; done = true; paint(); thanks();
    });
    window.addEventListener('resize', size); size();
    if (document.fonts) document.fonts.ready.then(size);
  }

})();
