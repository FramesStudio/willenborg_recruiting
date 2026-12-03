/* =========================================================================
   Maler Willenborg · Recruiting-Landingpage · Version 2 · main.js
   Ein rAF-Loop: Scroll → Fortschrittswerte → CSS Custom Properties.
   Jede Szene läuft in scene() mit try/catch. Fehler schalten Effekte ab,
   Inhalte bleiben sichtbar.
   ========================================================================= */
(function () {
  'use strict';

  /* ---------- Konstanten zum Tunen ---------- */
  // Livegang: echte Empfänger-URL eintragen (POST, JSON). Ohne http(s)-Adresse wird nur simuliert.
  var ENDPOINT = '[PLATZHALTER: https://…/bewerbung]';
  var SIMULATED_SEND_MS = 650;  // Dauer des simulierten Versands
  var LERP = 0.14;              // Glättung der Scroll-Werte (pro 60-Hz-Frame)
  var AUTO_ADVANCE_MS = 160;    // Pause nach Tap auf eine Kachel, bevor Schritt 2 kommt
  var ROOM_STEPS = 6;           // Abkleben, Spachteln, Streichen, Tapezieren, Boden, Fertig
  var ROOM_END = 0.94;          // Anteil der Scrollstrecke, nach dem der Raum fertig ist
  var ROLLER_WAVES = 7;         // wie oft die Farbrolle auf und ab fährt
  var ROLLER_AMP = 38;          // Hub der Farbrolle in SVG-Einheiten

  var html = document.documentElement;
  var MOTION = html.classList.contains('motion');
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var clamp01 = function (v) { return v < 0 ? 0 : v > 1 ? 1 : v; };

  function scene(name, fn) {
    try { fn(); }
    catch (e) {
      if (name === 'scroll') html.classList.remove('sx');
      if (window.console && console.warn) console.warn('[' + name + ']', e);
    }
  }

  var state = { modalOpen: false, applied: false, finalInView: false };

  /* =======================================================================
     Scroll-Loop: Fortschritt, Kopfleiste, Sticky-Button, Fächer, Raum
     ======================================================================= */
  scene('scroll', function () {
    var topbar = $('[data-topbar]');
    var sticky = $('[data-sticky]');
    var heroCta = $('[data-hero-cta]');
    var fan = $('[data-fan]');
    var heroVisual = $('[data-hero-visual]');
    var room = $('[data-room]');
    var roomSvg = room ? $('.room-svg', room) : null;
    var roomSteps = room ? $$('.room-steps li', room) : [];
    var roomNum = room ? $('[data-room-num]', room) : null;
    var roomMeter = room ? $('.room-meter', room) : null;

    if (MOTION) html.classList.add('sx');

    var last = performance.now();
    var cur = { scroll: 0, close: 0, room: 0, tx: 0, ty: 0 };
    var pointer = { x: 0, y: 0 };
    var lastActive = -1;
    var running = true;

    if (MOTION && fan && window.matchMedia('(pointer: fine)').matches) {
      window.addEventListener('pointermove', function (e) {
        pointer.x = (e.clientX / window.innerWidth) * 2 - 1;
        pointer.y = (e.clientY / window.innerHeight) * 2 - 1;
      }, { passive: true });
    }

    function setRoom(p) {
      var seg = Math.min(ROOM_STEPS, (p / ROOM_END) * ROOM_STEPS);
      for (var i = 1; i <= ROOM_STEPS; i++) {
        roomSvg.style.setProperty('--s' + i, clamp01(seg - (i - 1)).toFixed(4));
      }
      var s3 = clamp01(seg - 2);
      roomSvg.style.setProperty('--ry', (Math.sin(s3 * Math.PI * ROLLER_WAVES) * ROLLER_AMP).toFixed(2));
      var active = Math.min(ROOM_STEPS - 1, Math.floor(seg));
      if (active !== lastActive) {
        roomSteps.forEach(function (li, k) { li.classList.toggle('is-active', k === active); });
        if (roomNum) roomNum.textContent = ('0' + (active + 1)).slice(-2);
        lastActive = active;
      }
      if (roomMeter) roomMeter.style.setProperty('--rp', clamp01(p / ROOM_END).toFixed(4));
    }

    function frame(now) {
      if (!running) return;
      try {
        var dt = Math.min(64, now - last); last = now;
        var a = MOTION ? 1 - Math.pow(1 - LERP, dt / 16.667) : 1;
        var vh = window.innerHeight;
        var y = window.scrollY || window.pageYOffset;
        var max = Math.max(1, document.documentElement.scrollHeight - vh);

        cur.scroll += (clamp01(y / max) - cur.scroll) * a;
        html.style.setProperty('--scroll', cur.scroll.toFixed(4));
        if (topbar) topbar.classList.toggle('is-solid', y > 8);

        if (sticky && heroCta) {
          var gone = heroCta.getBoundingClientRect().bottom < 0;
          sticky.classList.toggle('is-on', gone && !state.modalOpen && !state.finalInView);
        }

        if (MOTION && fan && heroVisual) {
          var hr = heroVisual.getBoundingClientRect();
          var closeT = clamp01(-hr.top / Math.max(1, hr.height));
          cur.close += (closeT - cur.close) * a;
          cur.tx += (pointer.y * -6 - cur.tx) * a * 0.6;
          cur.ty += (pointer.x * 8 - cur.ty) * a * 0.6;
          fan.style.setProperty('--close', cur.close.toFixed(4));
          fan.style.setProperty('--tx', cur.tx.toFixed(2) + 'deg');
          fan.style.setProperty('--ty', cur.ty.toFixed(2) + 'deg');
        }

        if (MOTION && room && roomSvg) {
          var rr = room.getBoundingClientRect();
          var span = Math.max(1, rr.height - vh);
          var target = clamp01(-rr.top / span);
          if (rr.top > vh) target = 0;
          var next = cur.room + (target - cur.room) * a;
          if (Math.abs(target - next) < 0.0005) next = target;
          if (next !== cur.room || lastActive === -1) { cur.room = next; setRoom(next); }
        }
      } catch (e) {
        html.classList.remove('sx');
        if (roomSvg) roomSvg.removeAttribute('style');
        if (fan) fan.removeAttribute('style');
        running = false;
        return;
      }
      requestAnimationFrame(frame);
    }

    document.addEventListener('visibilitychange', function () {
      var was = running;
      running = !document.hidden;
      if (running && !was) { last = performance.now(); requestAnimationFrame(frame); }
    });
    requestAnimationFrame(frame);
  });

  /* ---------- Auftritt beim Scrollen (.in) ---------- */
  scene('reveal', function () {
    var items = $$('[data-in]');
    if (!('IntersectionObserver' in window)) { items.forEach(function (el) { el.classList.add('in'); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.2, rootMargin: '0px 0px -6% 0px' });
    items.forEach(function (el) { io.observe(el); });

    var finalSec = $('.final');
    if (finalSec) {
      new IntersectionObserver(function (en) { state.finalInView = en[0].isIntersecting; }, { threshold: 0.1 }).observe(finalSec);
    }
  });

  /* ---------- FAQ-Reiter ---------- */
  scene('tabs', function () {
    var faq = $('.faq');
    var list = $('[data-tabs]');
    if (!faq || !list) return;
    var tabs = $$('[role="tab"]', list);
    var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute('aria-controls')); });

    function select(i, focus) {
      tabs.forEach(function (t, k) {
        var on = k === i;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        panels[k].hidden = !on;
      });
      if (focus) tabs[i].focus();
      tabs[i].scrollIntoView({ block: 'nearest', inline: 'nearest' });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(i, false); });
      t.addEventListener('keydown', function (e) {
        var k = null;
        if (e.key === 'ArrowRight') k = (i + 1) % tabs.length;
        if (e.key === 'ArrowLeft') k = (i - 1 + tabs.length) % tabs.length;
        if (e.key === 'Home') k = 0;
        if (e.key === 'End') k = tabs.length - 1;
        if (k !== null) { e.preventDefault(); select(k, true); }
      });
    });
    faq.classList.add('faq-ready');
    select(0, false);
  });

  /* =======================================================================
     Schnellbewerbung
     ======================================================================= */
  scene('form', function () {
    var dlg = $('[data-apply]');
    var form = $('[data-form]');
    if (!dlg || !form) return;
    var steps = $$('[data-step]', form);
    var label = $('[data-step-label]', dlg);
    var timeEl = $('[data-time]', dlg);
    var success = $('[data-success]', dlg);
    var submitBtn = $('[data-submit]', form);
    var current = 1, t0 = null, timer = null, lastPointer = false, opener = null;
    var canModal = typeof dlg.showModal === 'function';

    dlg.classList.add('form-ready');

    /* --- Öffnen / Schließen --- */
    if (canModal) {
      dlg.removeAttribute('open'); // aus dem Seitenfluss nehmen
    }

    function open(job, from) {
      opener = from || document.activeElement;
      if (job && !state.applied) {
        var r = $('input[name="job"][value="' + job + '"]', form);
        if (r) { r.checked = true; setErr('job'); show(2, null); }
      } else if (!state.applied && current === 1) {
        show(1, null);
      }
      if (!canModal) { dlg.scrollIntoView({ behavior: MOTION ? 'smooth' : 'auto' }); return; }
      if (dlg.open) return;
      dlg.classList.remove('is-closing');
      dlg.showModal();
      state.modalOpen = true;
      html.classList.add('modal-open');
      // Fokus: Pointer-Nutzer sehen keinen Rahmen, Tastatur-Nutzer landen auf der ersten Auswahl
      var target = state.applied ? success : ($('input:checked', steps[current - 1]) || $('input', steps[current - 1]));
      if (target) target.focus({ preventScroll: true });
    }

    function close() {
      if (!canModal || !dlg.open) return;
      var done = function () {
        dlg.classList.remove('is-closing');
        if (dlg.open) dlg.close();
      };
      if (MOTION) { dlg.classList.add('is-closing'); setTimeout(done, 280); }
      else done();
    }

    dlg.addEventListener('close', function () {
      state.modalOpen = false;
      html.classList.remove('modal-open');
      if (opener && opener.focus) opener.focus({ preventScroll: true });
    });
    dlg.addEventListener('cancel', function (e) { e.preventDefault(); close(); }); // Esc mit Animation
    dlg.addEventListener('click', function (e) { if (e.target === dlg) close(); }); // Klick auf den Hintergrund
    $$('[data-close]', dlg).forEach(function (b) { b.addEventListener('click', close); });
    $$('[data-close-link]', dlg).forEach(function (a) {
      a.addEventListener('click', function (e) {
        if (!canModal || !dlg.open) return;
        e.preventDefault();
        var target = document.querySelector(a.getAttribute('href'));
        opener = null;
        close();
        setTimeout(function () { if (target) target.scrollIntoView({ behavior: 'auto' }); }, 320);
      });
    });

    $$('[data-open-apply]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        open(a.getAttribute('data-job'), a);
      });
    });
    if (location.hash === '#bewerben') setTimeout(function () { open(null, null); }, 300);

    /* --- Stoppuhr --- */
    function fmt(ms) { return (ms / 1000).toFixed(1).replace('.', ','); }
    function startTimer() {
      if (t0 !== null || state.applied) return;
      t0 = performance.now();
      timer = setInterval(function () { timeEl.textContent = fmt(performance.now() - t0); }, 100);
    }
    function stopTimer() {
      if (t0 === null) return 0;
      clearInterval(timer);
      var ms = performance.now() - t0;
      timeEl.textContent = fmt(ms);
      return ms;
    }

    /* --- Schritte --- */
    function show(n, focusTarget) {
      current = n;
      steps.forEach(function (s) { s.classList.toggle('is-active', +s.getAttribute('data-step') === n); });
      dlg.style.setProperty('--step-p', (n / 3).toFixed(4));
      label.textContent = 'Schritt ' + n + ' von 3';
      var active = steps[n - 1];
      if (focusTarget === 'input') {
        var inp = $('input[type=text]', active);
        if (inp) inp.focus({ preventScroll: true });
      } else if (focusTarget === 'first') {
        var first = $('input:checked', active) || $('input', active);
        if (first) first.focus({ preventScroll: true });
      }
    }
    function setErr(name, msg) {
      var e = $('[data-err="' + name + '"]', dlg);
      if (e) e.textContent = msg || '';
      var inp = form.elements[name];
      if (inp && inp.setAttribute && inp.type !== 'radio') {
        if (msg) inp.setAttribute('aria-invalid', 'true'); else inp.removeAttribute('aria-invalid');
      }
    }
    function checked(name) { var el = $('input[name="' + name + '"]:checked', form); return el ? el.value : ''; }

    function next() {
      if (current === 1) {
        if (!checked('job')) { setErr('job', 'Bitte wähle aus, was du machen möchtest.'); return; }
        setErr('job'); show(2, lastPointer ? null : 'first');
      } else if (current === 2) {
        if (!checked('erfahrung')) { setErr('erfahrung', 'Bitte wähle deine Erfahrung aus.'); return; }
        setErr('erfahrung'); show(3, 'input');
      }
    }

    dlg.addEventListener('pointerdown', function () { lastPointer = true; startTimer(); }, true);
    dlg.addEventListener('keydown', function (e) { lastPointer = false; if (e.key !== 'Tab' && e.key !== 'Escape') startTimer(); }, true);

    form.addEventListener('change', function (e) {
      var t = e.target;
      if (t.type !== 'radio') return;
      startTimer();
      if (!lastPointer) return; // Tastatur: mit „Weiter“ bestätigen
      if (t.name === 'job') setTimeout(next, AUTO_ADVANCE_MS);
      if (t.name === 'erfahrung') next(); // sofort, damit die Handy-Tastatur aufgehen darf
    });
    $$('[data-next]', form).forEach(function (b) { b.addEventListener('click', next); });
    $$('[data-back]', form).forEach(function (b) {
      b.addEventListener('click', function () { if (current > 1) show(current - 1, 'first'); });
    });
    form.elements.vorname.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { e.preventDefault(); form.elements.telefon.focus(); }
    });
    ['vorname', 'telefon'].forEach(function (n) {
      form.elements[n].addEventListener('input', function () { setErr(n); });
    });

    /* --- Versand --- */
    function send(data) {
      if (/^https?:\/\//.test(ENDPOINT)) {
        return fetch(ENDPOINT, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(data)
        }).then(function (res) { if (!res.ok) throw new Error('HTTP ' + res.status); });
      }
      return new Promise(function (resolve) { setTimeout(resolve, SIMULATED_SEND_MS); });
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (current < 3) { next(); return; }
      var name = form.elements.vorname.value.trim();
      var tel = form.elements.telefon.value.trim();
      var digits = tel.replace(/\D/g, '');
      var ok = true;
      if (name.length < 2) { setErr('vorname', 'Bitte gib deinen Vornamen ein.'); ok = false; } else setErr('vorname');
      if (digits.length < 6) { setErr('telefon', 'Bitte gib eine Handynummer ein, unter der wir dich erreichen.'); ok = false; } else setErr('telefon');
      if (!ok) { (name.length < 2 ? form.elements.vorname : form.elements.telefon).focus(); return; }

      setErr('send');
      submitBtn.setAttribute('aria-busy', 'true');
      submitBtn.textContent = 'Wird verschickt …';

      send({
        job: checked('job'),
        erfahrung: checked('erfahrung'),
        vorname: name,
        telefon: tel,
        whatsapp: form.elements.whatsapp.checked,
        quelle: location.href,
        zeitpunkt: new Date().toISOString()
      }).then(function () {
        var ms = stopTimer();
        state.applied = true;
        dlg.style.setProperty('--step-p', '1');
        label.textContent = 'Geschafft!';
        form.hidden = true;
        $('[data-success-title]', success).textContent = 'Danke, ' + name + '!';
        $('[data-success-time]', success).textContent = ms ? fmt(ms) : '–';
        success.hidden = false;
        requestAnimationFrame(function () { success.classList.add('is-on'); });
        success.focus({ preventScroll: true });
        var inner = $('.apply-inner', dlg);
        if (inner) inner.scrollTop = 0;
      }).catch(function () {
        submitBtn.removeAttribute('aria-busy');
        submitBtn.textContent = 'Bewerbung abschicken';
        setErr('send', 'Das hat leider nicht geklappt. Bitte versuch es noch einmal.');
      });
    });
  });
})();
