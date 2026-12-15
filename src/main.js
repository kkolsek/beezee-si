/* beezee.si – majhen skript brez odvisnosti.
   Stran deluje tudi brez njega; tukaj so samo izboljšave:
   mobilni meni, filter portfolia, čebela vodnica, polnjenje z medom, pošiljanje obrazcev brez osvežitve. */
(function () {
  'use strict';
  var d = document;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- mobilni meni ---------- */
  var menu = d.getElementById('mobile-menu');
  var burger = d.getElementById('burger');
  function toggleMenu(open) {
    if (!menu) return;
    var isOpen = typeof open === 'boolean' ? open : !menu.classList.contains('open');
    menu.classList.toggle('open', isOpen);
    d.body.classList.toggle('menu-open', isOpen);
    if (burger) burger.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
  }
  if (burger) burger.addEventListener('click', function () { toggleMenu(); });
  if (menu) {
    menu.querySelectorAll('a, .close').forEach(function (el) { el.addEventListener('click', function () { toggleMenu(false); }); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape') toggleMenu(false); });
  }

  /* ---------- filter portfolia (satovje 3-2-3) ---------- */
  var grid = d.getElementById('grid');
  if (grid) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.hex'));
    var empty = d.getElementById('empty');
    function layout(key) {
      var list = cards.filter(function (c) { return key === 'all' || c.getAttribute('data-cat') === key; });
      grid.innerHTML = '';
      var i = 0, n = 3;
      while (i < list.length) {
        var row = d.createElement('div'); row.className = 'row';
        list.slice(i, i + n).forEach(function (c) { row.appendChild(c); });
        grid.appendChild(row);
        i += n; n = n === 3 ? 2 : 3;
      }
      if (empty) empty.classList.toggle('show', list.length === 0);
    }
    d.querySelectorAll('.filters .pill').forEach(function (b) {
      b.addEventListener('click', function () {
        d.querySelectorAll('.filters .pill').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
        b.setAttribute('aria-pressed', 'true');
        layout(b.getAttribute('data-filter'));
      });
    });
  }

  /* ---------- polnjenje korakov z medom ---------- */
  var steps = d.getElementById('steps');
  if (steps) {
    if (!('IntersectionObserver' in window) || reduce) { steps.classList.add('honey'); }
    else {
      var io = new IntersectionObserver(function (es) {
        if (es.some(function (e) { return e.isIntersecting; })) { steps.classList.add('honey'); io.disconnect(); }
      }, { threshold: 0.25 });
      io.observe(steps);
    }
  }

  /* ---------- čebela vodnica ---------- */
  var bee = d.getElementById('bee');
  if (bee && !reduce && window.innerWidth > 760 && 'requestAnimationFrame' in window) {
    var flip = bee.querySelector('.bee-flip');
    var spots = d.querySelectorAll('[data-bee-spot]');
    if (spots.length) {
      var cur = { x: -100, y: 200, init: false }, lastX = 0, idle = 0;
      var loop = function () {
        requestAnimationFrame(loop);
        var vh = window.innerHeight, best = null, bd = Infinity;
        for (var i = 0; i < spots.length; i++) {
          var r = spots[i].getBoundingClientRect();
          var dist = Math.abs(r.top - vh * 0.42);
          if (dist < bd) { bd = dist; best = r; }
        }
        var tx = best.right + 24, ty = best.top - 50;
        tx = Math.max(8, Math.min(window.innerWidth - 70, tx));
        ty = Math.max(90, Math.min(vh - 80, ty));
        if (!cur.init) { cur.x = tx; cur.y = ty; cur.init = true; bee.style.opacity = '1'; }
        var dx = tx - cur.x, dy = ty - cur.y;
        if (Math.abs(dx) < 0.2 && Math.abs(dy) < 0.2) { if (++idle > 120) return; } else idle = 0;
        cur.x += dx * 0.06; cur.y += dy * 0.06;
        bee.style.transform = 'translate(' + cur.x + 'px,' + cur.y + 'px)';
        if (flip) { var dir = cur.x - lastX; if (Math.abs(dir) > 0.3) flip.style.transform = dir < 0 ? 'scaleX(-1)' : 'scaleX(1)'; }
        lastX = cur.x;
      };
      loop();
    }
  }

  /* ---------- zaščita obrazcev pred roboti (bz-guard.php) ----------
     Pred vsako oddajo doda bz_js=1 in bz_el = sekunde od odprtja strani.
     Capture faza: teče pred handlerji posameznih obrazcev, ki berejo FormData. */
  var bzStart = Date.now();
  d.addEventListener('submit', function (e) {
    var f = e.target;
    if (!f || f.tagName !== 'FORM' || !/\.php(\?|$)/.test(f.getAttribute('action') || '')) return;
    [['bz_js', '1'], ['bz_el', String(Math.round((Date.now() - bzStart) / 1000))]].forEach(function (kv) {
      var i = f.querySelector('input[name="' + kv[0] + '"]');
      if (!i) { i = d.createElement('input'); i.type = 'hidden'; i.name = kv[0]; f.appendChild(i); }
      i.value = kv[1];
    });
  }, true);

  /* ---------- obrazci (fetch, brez osvežitve) ---------- */
  function ajaxForm(form, onOk, onErr) {
    if (!form || !window.fetch || !window.FormData) return;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = form.querySelector('button[type=submit]');
      var label = btn ? btn.textContent : '';
      if (btn) { btn.disabled = true; btn.textContent = form.getAttribute('data-sending') || '…'; }
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok && j && j.ok, j: j }; }); })
        .then(function (res) { if (res.ok) onOk(res.j); else onErr(res.j); })
        .catch(function () { onErr(); })
        .finally(function () { if (btn) { btn.disabled = false; btn.textContent = label; } });
    });
  }

  var cf = d.getElementById('contact-form');
  if (cf) {
    var sentBox = d.getElementById('sent-box');
    var cmsg = d.getElementById('contact-msg');
    ajaxForm(cf,
      function () { cf.style.display = 'none'; if (sentBox) sentBox.classList.add('show'); },
      function () { if (cmsg) { cmsg.textContent = cf.getAttribute('data-error'); cmsg.classList.add('err'); cmsg.hidden = false; } });
  }

  var hf = d.getElementById('hive-form');
  if (hf) {
    var hmsg = d.getElementById('hive-msg');
    var hnote = d.getElementById('hive-note');
    ajaxForm(hf,
      function () { hf.style.display = 'none'; if (hnote) hnote.style.display = 'none'; if (hmsg) { hmsg.textContent = hf.getAttribute('data-thanks'); hmsg.hidden = false; } },
      function () { if (hmsg) { hmsg.textContent = hf.getAttribute('data-error'); hmsg.hidden = false; } });
  }
})();

/* Zagonski popust na /posiljke/ in /posiljke/gls/ (SL, HR): števec iz trgovine.
   trgovina.beezee.si/wp-json/bz/v1/zagon → {dpd:{left,limit,price,full}, gls:{…}} (mu-plugin bz-zagon.php).
   left > 0: oznaka »še N od 10 po 69 €«; left = 0: oznaka, 69 € in besedila [data-zagon-only] izginejo.
   Če trgovina ne odgovori, ostane statično besedilo. */
/* Na /posiljke/ sta dve kartici (DPD in GLS): vsaka po svojem števcu; [data-zagon-only] izgine šele, ko sta razprodani obe. */
(function () {
  var cards = document.querySelectorAll('[data-zagon]');
  if (!cards.length || !window.fetch) return;
  var hr = document.documentElement.lang === 'hr';
  fetch('https://trgovina.beezee.si/wp-json/bz/v1/zagon', { cache: 'no-store' })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (d) {
      if (!d) return;
      var soldOut = 0;
      for (var c = 0; c < cards.length; c++) {
        var card = cards[c];
        var z = d[card.getAttribute('data-zagon')];
        if (!z || typeof z.left !== 'number') continue;
        var tag = card.querySelector('.bp-launch');
        if (z.left > 0) {
          if (tag) tag.textContent = (hr ? 'još ' : 'še ') + z.left + ' od ' + z.limit + ' po ' + (z.price != null ? String(z.price).replace('.', ',') : '69') + ' €';
          continue;
        }
        soldOut++;
        if (tag) tag.parentNode.removeChild(tag);
        var amt = card.querySelector('.bp-amt[data-full]');
        if (amt) amt.innerHTML = amt.getAttribute('data-full');
        var ren = card.querySelector('.bp-renew[data-full]');
        if (ren) ren.textContent = ren.getAttribute('data-full');
      }
      if (soldOut < cards.length) return;
      var only = document.querySelectorAll('[data-zagon-only]');
      for (var i = 0; i < only.length; i++) only[i].parentNode.removeChild(only[i]);
    })
    .catch(function () {});
})();

/* Statistika obiska: Matomo na stats.pausie.app (lasten strežnik), BREZ piškotkov,
   anonimiziran IP (nastavitev v Matomu), upošteva Do Not Track. Opisano na /zasebnost/ in /piskotki/.
   Dogodki: klik »Preizkusi« (link na /prenos/ ali /preuzimanje/), »Kupi licenco« (add-to-cart),
   oddaja obrazcev kontakt in Panj. Ogled v Matomu: Vedenje → Dogodki. */
(function () {
  if (/^(localhost|127\.0\.0\.1)$/.test(location.hostname)) return;
  var u = 'https://stats.pausie.app/', SITE_ID = '__MATOMO_SITE_ID__';
  var _paq = window._paq = window._paq || [];
  _paq.push(['disableCookies']);
  _paq.push(['setDoNotTrack', true]);
  _paq.push(['setDomains', ['*.beezee.si', 'beezee.si']]);
  _paq.push(['trackPageView']);
  _paq.push(['enableLinkTracking']);
  _paq.push(['setTrackerUrl', u + 'matomo.php']);
  _paq.push(['setSiteId', SITE_ID]);
  var g = document.createElement('script');
  g.async = true; g.src = u + 'matomo.js';
  document.head.appendChild(g);

  function ev(cat, act, name) { _paq.push(['trackEvent', cat, act, name || location.pathname]); }
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var h = a.getAttribute('href') || '';
    var gls = /\/gls\//.test(h) || /add-to-cart=5[34]/.test(h);
    if (/\/(prenos|preuzimanje)\/?(\?|#|$)/.test(h)) ev('Pošiljke', 'Preizkusi', gls ? 'GLS' : 'DPD');
    else if (/add-to-cart=(\d+)/.test(h)) ev('Pošiljke', 'Kupi licenco', (gls ? 'GLS #' : 'DPD #') + RegExp.$1);
    else if (/^mailto:/.test(h)) ev('Kontakt', 'E-pošta');
    else if (/^tel:/.test(h)) ev('Kontakt', 'Telefon');
  }, true);
  document.addEventListener('submit', function (e) {
    var f = e.target, id = f && f.id;
    if (id === 'contact-form') ev('Kontakt', 'Obrazec');
    else if (id === 'hive-form') ev('Panj', 'Prijava');
    else if (f && /guide/.test(f.getAttribute('action') || '')) ev('Pošiljke', 'Navodila na e-pošto');
  }, true);
})();
