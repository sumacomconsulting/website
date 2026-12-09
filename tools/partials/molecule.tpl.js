/* Sumacom hero: illustrative 3D ball-and-stick model (coordinates generated with RDKit) */
(function () {
  'use strict';
  var MOLS = /*MOLS*/[];
  var el = document.getElementById('molCanvas');
  if (!el || !el.getContext) return;
  var c = el.getContext('2d');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var COL = { C: ['#E3E9EE', '#9AA6B2', '#46525E'], H: ['#FFFFFF', '#E2E7EC', '#8C97A3'], O: ['#FFC2B5', '#E5584A', '#8A2318'], N: ['#C7D4FF', '#6A8BF0', '#24398F'], S: ['#FFEFB0', '#E9B52B', '#775709'] };
  var RAD = { H: 0.24, C: 0.36, N: 0.35, O: 0.34, S: 0.46 };
  var mol = 0, ax = -0.35, ay = 0.5, vx = 0, vy = reduce ? 0 : 0.004, drag = null, grow = 0, dpr = 1, vis = true;
  var nameEl = document.getElementById('molName'), fEl = document.getElementById('molFormula');

  function fit() {
    var r = el.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    el.width = Math.max(1, Math.round(r.width * dpr));
    el.height = Math.max(1, Math.round(r.height * dpr));
    draw();
  }
  if (window.ResizeObserver) new ResizeObserver(fit).observe(el); else window.addEventListener('resize', fit);
  if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { vis = en[0].isIntersecting; }).observe(el);

  el.addEventListener('pointerdown', function (e) { drag = { x: e.clientX, y: e.clientY }; el.style.cursor = 'grabbing'; });
  window.addEventListener('pointermove', function (e) {
    if (!drag) return;
    var dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    drag = { x: e.clientX, y: e.clientY };
    ay += dx * 0.01; ax += dy * 0.01; vy = dx * 0.002; vx = dy * 0.002;
    if (reduce) draw();
  });
  function release() { drag = null; el.style.cursor = ''; }
  window.addEventListener('pointerup', release);
  window.addEventListener('pointercancel', release);

  function setMol(i) {
    mol = i; grow = reduce ? 1 : 0;
    var m = MOLS[i];
    if (nameEl) nameEl.textContent = m.name;
    if (fEl) fEl.textContent = m.formula + ' · ' + m.mw + ' g/mol';
    el.setAttribute('aria-label', 'Illustrative 3D ball-and-stick model of ' + m.name + ' (' + m.formula + '). Drag to rotate.');
    Array.prototype.forEach.call(document.querySelectorAll('[data-mol]'), function (b) { b.setAttribute('aria-pressed', String(+b.getAttribute('data-mol') === i)); });
    draw();
  }
  Array.prototype.forEach.call(document.querySelectorAll('[data-mol]'), function (b) {
    b.addEventListener('click', function () { setMol(+b.getAttribute('data-mol')); });
  });

  function project(A, rx, ry, sc, cx, cy, f) {
    var cY = Math.cos(ry), sY = Math.sin(ry), cX = Math.cos(rx), sX = Math.sin(rx);
    return A.map(function (a) {
      var x = a[1], y = a[2], z = a[3];
      var x1 = x * cY + z * sY, z1 = -x * sY + z * cY;
      var y1 = y * cX - z1 * sX, z2 = y * sX + z1 * cX;
      var p = f / (f - z2);
      return { x: cx + x1 * sc * p, y: cy - y1 * sc * p, z: z2, p: p, el: a[0] };
    });
  }
  function bond(A, B, order, sc) {
    var dx = B.x - A.x, dy = B.y - A.y, L = Math.hypot(dx, dy) || 1;
    var nx = -dy / L, ny = dx / L, p = (A.p + B.p) / 2;
    var w = (order === 1 ? 0.14 : 0.08) * sc * p, gap = 0.1 * sc * p;
    var offs = order === 1 ? [0] : (order === 2 ? [-gap, gap] : [-gap * 1.5, 0, gap * 1.5]);
    var mx = (A.x + B.x) / 2, my = (A.y + B.y) / 2, ca = COL[A.el] || COL.C, cb = COL[B.el] || COL.C;
    offs.forEach(function (o) {
      var ox = nx * o, oy = ny * o;
      c.lineWidth = w;
      c.strokeStyle = ca[1]; c.beginPath(); c.moveTo(A.x + ox, A.y + oy); c.lineTo(mx + ox, my + oy); c.stroke();
      c.strokeStyle = cb[1]; c.beginPath(); c.moveTo(mx + ox, my + oy); c.lineTo(B.x + ox, B.y + oy); c.stroke();
    });
  }
  function atom(q, sc) {
    var col = COL[q.el] || COL.C, r = (RAD[q.el] || 0.36) * sc * q.p;
    var g = c.createRadialGradient(q.x - r * 0.35, q.y - r * 0.4, r * 0.08, q.x, q.y, r);
    g.addColorStop(0, col[0]); g.addColorStop(0.55, col[1]); g.addColorStop(1, col[2]);
    c.fillStyle = g; c.beginPath(); c.arc(q.x, q.y, r, 0, Math.PI * 2); c.fill();
  }
  function draw() {
    var W = el.width, H = el.height, m = MOLS[mol];
    if (!W || !H || !m) return;
    c.clearRect(0, 0, W, H);
    var e = 1 - Math.pow(1 - grow, 3);
    var sc = Math.min(W, H) * 0.4 / m.r * (0.85 + 0.15 * e);
    var P = project(m.a, ax, ay, sc, W / 2, H / 2, m.r * 3.4), items = [], i, R = m.r;
    for (i = 0; i < P.length; i++) items.push({ z: P[i].z, i: i });
    m.b.forEach(function (b) { items.push({ z: (P[b[0]].z + P[b[1]].z) / 2 - 0.05, b: b }); });
    items.sort(function (u, v) { return u.z - v.z; });
    c.lineCap = 'round';
    items.forEach(function (it) {
      var depth = Math.max(0, Math.min(1, (it.z + R) / (2 * R)));
      c.globalAlpha = (0.4 + 0.6 * depth) * (0.3 + 0.7 * e);
      if (it.b) bond(P[it.b[0]], P[it.b[1]], it.b[2], sc); else atom(P[it.i], sc);
    });
    c.globalAlpha = 1;
  }
  function frame() {
    if (vis && !document.hidden) {
      if (!drag) { ay += vy; ax += vx; vx *= 0.96; if (!reduce) vy += (0.004 - vy) * 0.02; }
      if (grow < 1) grow = Math.min(1, grow + 0.025);
      draw();
    }
    if (!reduce) requestAnimationFrame(frame);
  }
  fit(); setMol(0);
  if (!reduce) requestAnimationFrame(frame);
})();
