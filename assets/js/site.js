/* Sumacom site behaviour: header, menus, tabs, diagrams, filters, forms */
(function () {
  'use strict';
  var d = document, $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  d.documentElement.classList.remove('no-js');
  var WHATSAPP = '919369811105';

  /* browsing the files directly (file:// or a plain static server): point page links at the .html files */
  if (location.protocol === 'file:' || /\.html$/.test(location.pathname)) {
    $$('a[href]').forEach(function (a) {
      var h = a.getAttribute('href');
      if (!h || /^([a-z]+:|#|\/\/)/i.test(h)) return;
      var m = h.match(/^([^?#]*)(.*)$/), p = m[1];
      if (!p || /\.[a-z0-9]+$/i.test(p)) return;
      p = /\/$/.test(p) ? p + 'index.html' : p + '.html';
      a.setAttribute('href', p + m[2]);
    });
  }

  /* email links (address kept out of the HTML source) */
  var MAIL = '';
  $$('.js-mail').forEach(function (a) {
    var addr = a.getAttribute('data-mu') + '@' + a.getAttribute('data-md');
    MAIL = MAIL || addr;
    a.href = 'mailto:' + addr;
    if (a.hasAttribute('data-show')) a.textContent = addr;
  });

  /* header state */
  var hdr = $('.site-header');
  function onScroll() { if (hdr) hdr.classList.toggle('solid', window.scrollY > 80); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* desktop mega menus */
  var openBtn = null;
  function closeMega(focusBack) {
    if (!openBtn) return;
    var p = d.getElementById(openBtn.getAttribute('aria-controls'));
    openBtn.setAttribute('aria-expanded', 'false'); if (p) p.classList.remove('show');
    hdr.classList.remove('open-mega');
    if (focusBack) openBtn.focus();
    openBtn = null;
  }
  $$('[data-mega]').forEach(function (b) {
    var panel = d.getElementById(b.getAttribute('aria-controls')), li = b.parentNode, t = null;
    function open() { if (openBtn === b) return; closeMega(); b.setAttribute('aria-expanded', 'true'); panel.classList.add('show'); hdr.classList.add('open-mega'); openBtn = b; }
    b.addEventListener('click', function () { if (openBtn === b) closeMega(); else open(); });
    if (window.matchMedia('(hover: hover)').matches) {
      li.addEventListener('mouseenter', function () { clearTimeout(t); open(); });
      li.addEventListener('mouseleave', function () { t = setTimeout(function () { if (openBtn === b) closeMega(); }, 180); });
      panel.addEventListener('mouseenter', function () { clearTimeout(t); });
      panel.addEventListener('mouseleave', function () { t = setTimeout(function () { if (openBtn === b) closeMega(); }, 180); });
    }
  });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closeMega(true); closeMobile(); } });
  d.addEventListener('click', function (e) { if (openBtn && !e.target.closest('.site-header')) closeMega(); });

  /* mobile menu with focus trap */
  var mnav = $('#mnav'), mbtn = $('.menu-btn'), lastFocus = null;
  function focusables() { return $$('a[href], button:not([disabled])', mnav).filter(function (x) { return x.offsetParent !== null; }); }
  function openMobile() { lastFocus = d.activeElement; mnav.classList.add('show'); d.body.classList.add('lock'); mbtn.setAttribute('aria-expanded', 'true'); var f = focusables(); if (f[0]) f[0].focus(); }
  function closeMobile() { if (!mnav || !mnav.classList.contains('show')) return; mnav.classList.remove('show'); d.body.classList.remove('lock'); mbtn.setAttribute('aria-expanded', 'false'); if (lastFocus) lastFocus.focus(); }
  if (mnav && mbtn) {
    mbtn.addEventListener('click', openMobile);
    $('.mnav-close', mnav).addEventListener('click', closeMobile);
    mnav.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab') return;
      var f = focusables(), first = f[0], last = f[f.length - 1];
      if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    $$('.mnav-acc', mnav).forEach(function (b) {
      b.addEventListener('click', function () {
        var open = b.getAttribute('aria-expanded') !== 'true';
        b.setAttribute('aria-expanded', String(open));
        d.getElementById(b.getAttribute('aria-controls')).classList.toggle('show', open);
      });
    });
    window.addEventListener('resize', function () { if (window.innerWidth >= 1024) closeMobile(); });
  }

  /* tabs (desktop) and accordions (mobile) */
  $$('.tabs').forEach(function (w) {
    var tabs = $$('[role="tab"]', w), panels = $$('[role="tabpanel"]', w);
    function sel(i, focus) {
      tabs.forEach(function (t, k) { t.setAttribute('aria-selected', String(k === i)); t.tabIndex = k === i ? 0 : -1; panels[k].hidden = k !== i; });
      if (focus) tabs[i].focus();
    }
    sel(0);
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { sel(i); });
      t.addEventListener('keydown', function (e) {
        var n = tabs.length, k = e.key === 'ArrowRight' ? (i + 1) % n : e.key === 'ArrowLeft' ? (i - 1 + n) % n : e.key === 'Home' ? 0 : e.key === 'End' ? n - 1 : -1;
        if (k >= 0) { e.preventDefault(); sel(k, true); }
      });
    });
    $$('.tab-acc', w).forEach(function (b) {
      b.addEventListener('click', function () {
        var open = b.getAttribute('aria-expanded') !== 'true';
        b.setAttribute('aria-expanded', String(open));
        d.getElementById(b.getAttribute('aria-controls')).classList.toggle('show', open);
      });
    });
  });

  /* methodology steps */
  $$('.method').forEach(function (m) {
    var steps = $$('.mstep', m), det = $$('[data-mdetail]', m.parentNode);
    det.forEach(function (x, k) { x.hidden = k !== 0; });
    steps.forEach(function (s, i) {
      $('button', s).addEventListener('click', function () {
        steps.forEach(function (x, k) { if (k === i) x.setAttribute('data-on', ''); else x.removeAttribute('data-on'); $('button', x).setAttribute('aria-pressed', String(k === i)); });
        det.forEach(function (x, k) { x.hidden = k !== i; });
      });
    });
  });

  /* interactive diagrams */
  $$('.diagram').forEach(function (g) {
    var nodes = $$('.node', g), infos = $$('.node-info', g);
    infos.forEach(function (x, k) { x.hidden = k !== 0; });
    nodes.forEach(function (x, k) { x.setAttribute('aria-pressed', String(k === 0)); });
    g.addEventListener('keydown', function (e) { if (e.key === 'Escape' && g.contains(d.activeElement) && d.activeElement.classList.contains('node')) d.activeElement.blur(); });
    nodes.forEach(function (n, i) {
      n.addEventListener('click', function () {
        nodes.forEach(function (x, k) { x.setAttribute('aria-pressed', String(k === i)); });
        infos.forEach(function (x, k) { x.hidden = k !== i; });
      });
    });
  });

  /* project filters with query string */
  var pf = $('#projFilters');
  if (pf) {
    var cards = $$('[data-proj]'), selI = $('#fInd'), selS = $('#fSvc'), cnt = $('#projCount'), empty = $('#projEmpty');
    var q = new URLSearchParams(location.search);
    if (q.get('industry')) selI.value = q.get('industry');
    if (q.get('service')) selS.value = q.get('service');
    function apply(push) {
      var i = selI.value, s = selS.value, n = 0;
      cards.forEach(function (c) {
        var ok = (!i || c.getAttribute('data-ind').split(' ').indexOf(i) >= 0) && (!s || c.getAttribute('data-svc').split(' ').indexOf(s) >= 0);
        c.hidden = !ok; if (ok) n++;
      });
      cnt.textContent = 'Showing ' + n + ' of ' + cards.length + ' projects';
      empty.hidden = n > 0;
      if (push) {
        var p = new URLSearchParams(); if (i) p.set('industry', i); if (s) p.set('service', s);
        history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p : ''));
      }
    }
    selI.addEventListener('change', function () { apply(true); });
    selS.addEventListener('change', function () { apply(true); });
    $('#fReset').addEventListener('click', function () { selI.value = ''; selS.value = ''; apply(true); selI.focus(); });
    apply(false);
  }

  /* forms: validation and WhatsApp hand-off */
  $$('form[data-enquiry]').forEach(function (f) {
    var q = new URLSearchParams(location.search), kind = f.getAttribute('data-enquiry');
    if (q.get('service')) { var cb = $('input[name="service"][value="' + q.get('service') + '"]', f); if (cb) cb.checked = true; }
    if (q.get('industry')) { var si = $('select[name="industry"]', f); if (si) si.value = q.get('industry'); }
    if (q.get('nda') === 'yes') { var nr = $('input[name="nda"][data-nda-yes]', f); if (nr) nr.checked = true; }
    var desc = $('textarea[name="description"]', f), ctr = $('#descCount');
    if (desc && ctr) { var upd = function () { ctr.textContent = desc.value.length + ' / 3,000'; }; desc.addEventListener('input', upd); upd(); }
    var serviceBoxes = $$('input[name="service"]', f), notSure = $('input[name="service"][value="not-sure"]', f);
    serviceBoxes.forEach(function (b) {
      b.addEventListener('change', function () {
        if (b === notSure && b.checked) serviceBoxes.forEach(function (x) { if (x !== b) x.checked = false; });
        else if (b !== notSure && b.checked && notSure) notSure.checked = false;
      });
    });

    function val(n) { var e = f.elements[n]; if (!e) return ''; if (e.length && !e.tagName) { for (var i = 0; i < e.length; i++) if (e[i].checked) return e[i].value; return ''; } if (e.type === 'checkbox') return e.checked ? e.value : ''; return (e.value || '').trim(); }
    function label(n) { var e = f.elements[n]; if (!e) return ''; if (e.tagName === 'SELECT') return e.value ? e.options[e.selectedIndex].text : ''; return val(n); }
    function setErr(name, msg) {
      var box = d.getElementById('err-' + name), el = f.elements[name];
      if (box) box.textContent = msg || '';
      var target = el && el.tagName ? el : null;
      if (target) { if (msg) target.setAttribute('aria-invalid', 'true'); else target.removeAttribute('aria-invalid'); }
    }
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var errs = [];
      $$('[data-req]', f).forEach(function (el) {
        var n = el.getAttribute('data-req'), v = val(n), msg = '';
        if (!v) msg = el.getAttribute('data-msg');
        setErr(n, msg); if (msg) errs.push([n, msg]);
      });
      var mail = val('email');
      if (mail && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail)) { setErr('email', 'Enter a valid email address, like name@company.com.'); errs.push(['email', 'Enter a valid email address.']); }
      var ph = val('phone').replace(/[\s()-]/g, '');
      if (ph && !/^\+?\d{8,15}$/.test(ph)) { setErr('phone', 'Enter a phone number with 8 to 15 digits, for example +91 98765 43210.'); errs.push(['phone', 'Enter a valid phone number.']); }
      if (desc && desc.value.trim()) {
        var L = desc.value.trim().length;
        if (L < 50 || L > 3000) { var m2 = 'Describe the project in 50 to 3,000 characters. You have ' + L + '.'; setErr('description', m2); errs.push(['description', m2]); }
      }
      if ($('#err-service', f)) {
        var any = serviceBoxes.some(function (b) { return b.checked; });
        $('#err-service', f).textContent = any ? '' : 'Choose at least one service, or "Not sure yet".';
        if (!any) errs.push(['service', 'Choose at least one service.']);
      }
      var sum = $('.err-summary', f);
      if (errs.length) {
        var seen = {};
        $('ul', sum).innerHTML = errs.filter(function (x) { if (seen[x[0]]) return false; seen[x[0]] = 1; return true; }).map(function (x) {
          var id = (f.elements[x[0]] && f.elements[x[0]].id) || (f.elements[x[0]] && f.elements[x[0]][0] && f.elements[x[0]][0].id) || '';
          return '<li><a href="#' + id + '">' + x[1] + '</a></li>';
        }).join('');
        sum.hidden = false; sum.focus();
        return;
      }
      sum.hidden = true;
      var services = serviceBoxes.filter(function (b) { return b.checked; }).map(function (b) { return b.getAttribute('data-label'); });
      var lines = [kind === 'project' ? 'New project enquiry from the Sumacom website' : 'New enquiry from the Sumacom website', ''];
      var add = function (k, v) { if (v) lines.push(k + ': ' + v); };
      add('Name', val('name')); add('Company', val('company')); add('Designation', val('designation'));
      add('Email', val('email')); add('Phone', val('phone')); add('Industry', label('industry'));
      add('Services', services.join(', ')); add('Product or molecule', val('product'));
      add('Existing scale', val('existing_scale')); add('Target scale', val('target_scale'));
      add('Technical specifications', val('specs')); add('NDA required', val('nda'));
      add('Subject', label('subject'));
      if (val('description')) { lines.push(''); lines.push(val('description')); }
      if (val('message')) { lines.push(''); lines.push(val('message')); }
      var url = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(lines.join('\n'));
      var ok = $('.success', f.parentNode);
      $('a.wa', ok).href = url;
      var mb = $('a.mail', ok);
      if (mb) {
        if (MAIL) {
          var subj = (kind === 'project' ? 'Project enquiry' : 'Enquiry') + ' from ' + (val('company') || val('name'));
          mb.href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(lines.join('\n'));
        } else mb.hidden = true;
      }
      f.hidden = true; ok.hidden = false; ok.focus();
      window.open(url, '_blank', 'noopener');
    });
    var again = $('.again', f.parentNode);
    if (again) again.addEventListener('click', function () { $('.success', f.parentNode).hidden = true; f.hidden = false; f.reset(); if (ctr) ctr.textContent = '0 / 3,000'; f.elements[0].focus(); });
  });

  /* reveal on scroll */
  var rv = $$('.rv');
  if ('IntersectionObserver' in window && !(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) {
    var io = new IntersectionObserver(function (en) { en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(function (el) { io.observe(el); });
  } else rv.forEach(function (el) { el.classList.add('in'); });
})();
