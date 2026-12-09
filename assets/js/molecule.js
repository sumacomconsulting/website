/* Sumacom hero: illustrative 3D ball-and-stick model (coordinates generated with RDKit) */
(function () {
  'use strict';
  var MOLS = [{"name":"Dimethyl acetylsuccinate","formula":"C8H12O5","mw":188.18,"r":5.59,"a":[["C",4.1,-1.28,0.5],["O",3.08,-0.36,0.87],["C",2.06,-0.27,-0.02],["O",1.99,-0.88,-1.08],["C",1.03,0.72,0.47],["C",-0.31,0.51,-0.24],["C",-1.07,1.82,-0.23],["C",-1.76,2.22,-1.51],["O",-1.14,2.52,0.78],["C",-1.09,-0.6,0.41],["O",-0.62,-1.43,1.17],["O",-2.39,-0.6,-0.02],["C",-3.19,-1.65,0.54],["H",4.58,-0.96,-0.43],["H",4.86,-1.29,1.29],["H",3.69,-2.29,0.4],["H",1.43,1.72,0.27],["H",0.92,0.61,1.56],["H",-0.15,0.23,-1.29],["H",-2.48,1.46,-1.81],["H",-2.29,3.17,-1.36],["H",-1.02,2.36,-2.3],["H",-3.22,-1.56,1.63],["H",-2.8,-2.63,0.24],["H",-4.2,-1.54,0.15]],"b":[[0,1,1],[1,2,1],[2,3,2],[2,4,1],[4,5,1],[5,6,1],[6,7,1],[6,8,2],[5,9,1],[9,10,2],[9,11,1],[11,12,1],[0,13,1],[0,14,1],[0,15,1],[4,16,1],[4,17,1],[5,18,1],[7,19,1],[7,20,1],[7,21,1],[12,22,1],[12,23,1],[12,24,1]]},{"name":"Melamine","formula":"C3H6N6","mw":126.12,"r":3.57,"a":[["N",-0.59,2.6,0.01],["C",-0.28,1.26,0.02],["N",0.98,0.92,-0.19],["C",1.22,-0.38,-0.14],["N",2.52,-0.79,-0.38],["N",0.31,-1.32,0.06],["C",-0.91,-0.87,0.28],["N",-1.9,-1.8,0.52],["N",-1.27,0.41,0.27],["H",0.23,3.15,0.23],["H",-1.42,2.77,0.56],["H",3.02,-0.09,-0.91],["H",2.54,-1.74,-0.72],["H",-2.8,-1.42,0.26],["H",-1.64,-2.69,0.12]],"b":[[0,1,1],[1,2,2],[2,3,1],[3,4,1],[3,5,2],[5,6,1],[6,7,1],[6,8,2],[8,1,1],[0,9,1],[0,10,1],[4,11,1],[4,12,1],[7,13,1],[7,14,1]]},{"name":"Butyl acrylate","formula":"C7H12O2","mw":128.17,"r":5.97,"a":[["C",4.69,0.17,0.03],["C",3.41,0.57,-0.03],["C",2.3,-0.4,0.07],["O",2.43,-1.61,0.22],["O",1.14,0.28,-0.02],["C",-0.03,-0.54,0.06],["C",-1.26,0.36,-0.05],["C",-2.55,-0.44,0.03],["C",-3.77,0.46,-0.09],["H",4.95,-0.88,0.15],["H",5.5,0.88,-0.05],["H",3.15,1.61,-0.16],["H",-0.02,-1.28,-0.75],["H",-0.04,-1.07,1.03],["H",-1.23,1.11,0.74],["H",-1.21,0.91,-1.0],["H",-2.58,-1.19,-0.77],["H",-2.6,-0.99,0.98],["H",-4.69,-0.14,-0.03],["H",-3.78,0.99,-1.05],["H",-3.79,1.2,0.71]],"b":[[0,1,2],[1,2,1],[2,3,2],[2,4,1],[4,5,1],[5,6,1],[6,7,1],[7,8,1],[0,9,1],[0,10,1],[1,11,1],[5,12,1],[5,13,1],[6,14,1],[6,15,1],[7,16,1],[7,17,1],[8,18,1],[8,19,1],[8,20,1]]},{"name":"Isophthalic acid","formula":"C8H6O4","mw":166.13,"r":4.78,"a":[["O",3.53,0.17,0.51],["C",2.48,-0.66,0.61],["O",2.62,-1.8,1.01],["C",1.21,-0.03,0.2],["C",1.14,1.29,-0.24],["C",-0.09,1.85,-0.62],["C",-1.25,1.08,-0.55],["C",-1.19,-0.25,-0.11],["C",0.04,-0.8,0.27],["C",-2.4,-1.1,-0.02],["O",-2.44,-2.26,0.35],["O",-3.52,-0.46,-0.41],["H",4.29,-0.37,0.8],["H",2.04,1.91,-0.3],["H",-0.13,2.88,-0.96],["H",-2.2,1.53,-0.85],["H",0.09,-1.84,0.61],["H",-4.22,-1.13,-0.3]],"b":[[0,1,1],[1,2,2],[1,3,1],[3,4,1],[4,5,2],[5,6,1],[6,7,2],[7,8,1],[7,9,1],[9,10,2],[9,11,1],[8,3,2],[0,12,1],[4,13,1],[5,14,1],[6,15,1],[8,16,1],[11,17,1]]}];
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
