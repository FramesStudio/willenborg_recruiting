/* =========================================================================
   Maler Willenborg · Recruiting-Landingpage · main.js
   Ein rAF-Loop, Scroll → Fortschrittswerte → CSS Custom Properties (--p, --scroll, --par).
   Jede Szene läuft in scene() mit try/catch: Bei Fehlern werden Effekte abgeschaltet,
   Inhalte bleiben sichtbar.
   ========================================================================= */
(function () {
  'use strict';

  /* ---------- Konstanten zum Tunen ---------- */
  // Livegang: echte Empfänger-URL eintragen (POST, JSON). Solange hier kein http(s)-Link steht,
  // wird der Versand nur simuliert.
  var ENDPOINT = '[PLATZHALTER: https://…/bewerbung]';
  var SIMULATED_SEND_MS = 650;   // Dauer des simulierten Versands
  var LERP = 0.14;               // Glättung der Scroll-Werte (pro 60-Hz-Frame)
  var AUTO_ADVANCE_MS = 160;     // Pause nach Tap auf eine Kachel, bevor Schritt 2 kommt
  // Scrollbereiche: [Start, Ende] als Anteil der Fensterhöhe für die Oberkante des Elements
  var RANGE = {
    roll: [0.95, 0.40],          // Video wird eingerollt, fertig bei 40 % Fensterhöhe
    peel: [0.86, 0.46],          // Abklebeband wird abgezogen
    fan:  [0.92, 0.42]           // Farbtonkarte fächert auf
  };

  var html = document.documentElement;
  var MOTION = html.classList.contains('motion');
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  function scene(name, fn) {
    try { fn(); }
    catch (e) {
      if (name === 'scroll') html.classList.remove('sx');
      if (window.console && console.warn) console.warn('[' + name + ']', e);
    }
  }

  /* ---------- Scroll-Effekte ---------- */
  var tracked = [];
  var topbar = $('[data-topbar]');
  var sticky = $('[data-sticky]');
  var heroCta = $('[data-hero-cta]');
  var applyInView = false;
  var applied = false;

  scene('scroll', function () {
    if (MOTION) {
      $$('[data-roll]').forEach(function (el) { tracked.push({ el: el, type: 'roll', cur: 0 }); });
      $$('[data-peel]').forEach(function (el) { tracked.push({ el: el, type: 'peel', cur: 0 }); });
      $$('[data-fan]').forEach(function (el) { tracked.push({ el: el, type: 'fan', cur: 0 }); });
      $$('[data-parallax]').forEach(function (el) {
        tracked.push({ el: el, type: 'par', cur: 0, f: parseFloat(el.getAttribute('data-parallax')) || 0 });
      });
      html.classList.add('sx');
    }

    var last = performance.now();
    var scrollCur = 0;
    var running = true;

    function clamp01(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }

    function frame(now) {
      if (!running) return;
      try {
        var dt = Math.min(64, now - last); last = now;
        var a = 1 - Math.pow(1 - LERP, dt / 16.667);
        var vh = window.innerHeight;
        var max = Math.max(1, document.documentElement.scrollHeight - vh);
        var y = window.scrollY || window.pageYOffset;

        // Seitenfortschritt
        var sTarget = clamp01(y / max);
        scrollCur += (sTarget - scrollCur) * (MOTION ? a : 1);
        html.style.setProperty('--scroll', scrollCur.toFixed(4));

        // Kopfleiste
        if (topbar) topbar.classList.toggle('is-solid', y > 40);

        // Sticky-Button (nur Handy relevant, CSS blendet ihn am Desktop aus)
        if (sticky && heroCta) {
          var ctaGone = heroCta.getBoundingClientRect().bottom < 0;
          sticky.classList.toggle('is-on', ctaGone && !applyInView && !applied);
        }

        for (var i = 0; i < tracked.length; i++) {
          var t = tracked[i];
          var r = t.el.getBoundingClientRect();
          if (r.bottom < -vh || r.top > vh * 2) continue; // weit außerhalb: nichts tun
          var target;
          if (t.type === 'par') {
            target = ((r.top + r.height / 2) - vh / 2) * t.f;
          } else {
            var rg = RANGE[t.type];
            target = clamp01((vh * rg[0] - r.top) / (vh * (rg[0] - rg[1])));
          }
          var next = t.cur + (target - t.cur) * a;
          if (Math.abs(next - t.cur) > 0.0004 || t.first !== true) {
            t.cur = Math.abs(target - next) < 0.0006 ? target : next;
            t.first = true;
            if (t.type === 'par') t.el.style.setProperty('--par', t.cur.toFixed(1));
            else {
              t.el.style.setProperty('--p', t.cur.toFixed(4));
              if (t.type === 'roll') t.el.classList.toggle('is-done', t.cur > 0.995);
            }
          }
        }
      } catch (e) {
        // Fehler im Loop: Effekte abschalten, Inhalte sichtbar lassen
        html.classList.remove('sx');
        tracked.forEach(function (t) { t.el.style.removeProperty('--p'); t.el.style.removeProperty('--par'); });
        tracked = [];
      }
      requestAnimationFrame(frame);
    }

    document.addEventListener('visibilitychange', function () {
      running = !document.hidden;
      if (running) { last = performance.now(); requestAnimationFrame(frame); }
    });
    requestAnimationFrame(frame);
  });

  /* ---------- Überschriften einstreichen (.in) ---------- */
  scene('reveal', function () {
    var items = $$('[data-in]');
    if (!('IntersectionObserver' in window)) { items.forEach(function (el) { el.classList.add('in'); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.35, rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el) { io.observe(el); });
  });

  /* ---------- Videos: nur abspielen, wenn sichtbar ---------- */
  scene('video', function () {
    var vids = $$('video[data-auto]');
    var ICON_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-play"/></svg>';
    var ICON_PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-pause"/></svg>';

    function setBtn(v) {
      var btn = v.parentNode.querySelector('[data-vid-toggle]');
      if (!btn) return;
      var playing = !v.paused;
      btn.innerHTML = playing ? ICON_PAUSE : ICON_PLAY;
      btn.setAttribute('aria-label', playing ? 'Video pausieren' : 'Video abspielen');
    }
    function tryPlay(v) {
      var p = v.play();
      if (p && p.catch) p.catch(function () { setBtn(v); });
    }

    vids.forEach(function (v) {
      v.muted = true;
      v.addEventListener('play', function () { setBtn(v); });
      v.addEventListener('pause', function () { setBtn(v); });
      if (!MOTION) { v.removeAttribute('autoplay'); v.pause(); }
    });

    $$('[data-vid-toggle]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var v = btn.parentNode.querySelector('video');
        if (!v) return;
        if (v.paused) { v.dataset.userPaused = ''; tryPlay(v); }
        else { v.dataset.userPaused = '1'; v.pause(); }
      });
    });

    if (!MOTION) { vids.forEach(setBtn); return; } // reduzierte Bewegung: kein Autoplay
    if (!('IntersectionObserver' in window)) { vids.forEach(tryPlay); return; }

    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var v = en.target;
        if (en.isIntersecting) { if (v.dataset.userPaused !== '1') tryPlay(v); }
        else if (!v.paused) v.pause();
      });
    }, { threshold: 0.2 });
    vids.forEach(function (v) { io.observe(v); });
  });

  /* ---------- Schnellbewerbung ---------- */
  scene('form', function () {
    var card = $('[data-apply]');
    var form = $('[data-form]');
    if (!card || !form) return;
    var steps = $$('[data-step]', form);
    var label = $('[data-step-label]', card);
    var timeEl = $('[data-time]', card);
    var success = $('[data-success]', card);
    var submitBtn = $('[data-submit]', form);
    var section = $('#bewerben');
    var current = 1;
    var t0 = null, timer = null, elapsed = 0;
    var lastPointer = false;

    card.classList.add('form-ready');

    function fmt(ms) { return (ms / 1000).toFixed(1).replace('.', ','); }
    function startTimer() {
      if (t0 !== null || applied) return;
      t0 = performance.now();
      timer = setInterval(function () { timeEl.textContent = fmt(performance.now() - t0); }, 100);
    }
    function stopTimer() {
      if (t0 === null) return 0;
      clearInterval(timer);
      elapsed = performance.now() - t0;
      timeEl.textContent = fmt(elapsed);
      return elapsed;
    }

    function show(n, focusTarget) {
      current = n;
      steps.forEach(function (s) { s.classList.toggle('is-active', +s.getAttribute('data-step') === n); });
      card.style.setProperty('--step-p', (n / 3).toFixed(4));
      label.textContent = 'Schritt ' + n + ' von 3';
      var active = steps[n - 1];
      if (focusTarget === 'input') {
        var inp = $('input[type=text]', active);
        if (inp) inp.focus({ preventScroll: true });
      } else if (focusTarget === 'first') {
        var first = $('input:checked', active) || $('input', active);
        if (first) first.focus({ preventScroll: true });
      }
      // Karte im Blick halten (Handy-Tastatur, Schrittwechsel)
      var r = card.getBoundingClientRect();
      if (r.top < 60) card.scrollIntoView({ block: 'start', behavior: MOTION ? 'smooth' : 'auto' });
    }

    function setErr(name, msg) {
      var e = $('[data-err="' + name + '"]', card);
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

    // Zeitmessung startet bei der ersten Berührung der Karte
    card.addEventListener('pointerdown', function () { lastPointer = true; startTimer(); }, true);
    card.addEventListener('keydown', function (e) { lastPointer = false; if (e.key !== 'Tab') startTimer(); }, true);

    // Kachel antippen → automatisch weiter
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

    // Enter im Vornamen springt zur Nummer
    form.elements.vorname.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { e.preventDefault(); form.elements.telefon.focus(); }
    });
    // Fehler beim Tippen zurücksetzen
    ['vorname', 'telefon'].forEach(function (n) {
      form.elements[n].addEventListener('input', function () { setErr(n); });
    });

    // „Damit bewerben“ auf den Weg-Karten: Weg vorwählen, direkt zu Schritt 2
    $$('[data-job]').forEach(function (a) {
      a.addEventListener('click', function () {
        if (applied) return;
        var r = $('input[name="job"][value="' + a.getAttribute('data-job') + '"]', form);
        if (r) { r.checked = true; setErr('job'); show(2); }
      });
    });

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

      var payload = {
        job: checked('job'),
        erfahrung: checked('erfahrung'),
        vorname: name,
        telefon: tel,
        whatsapp: form.elements.whatsapp.checked,
        quelle: location.href,
        zeitpunkt: new Date().toISOString()
      };

      send(payload).then(function () {
        var ms = stopTimer();
        applied = true;
        card.style.setProperty('--step-p', '1');
        label.textContent = 'Geschafft!';
        form.hidden = true;
        $('[data-success-title]', success).textContent = 'Danke, ' + name + '!';
        $('[data-success-time]', success).textContent = ms ? fmt(ms) : '–';
        success.hidden = false;
        requestAnimationFrame(function () { success.classList.add('is-on'); });
        success.focus({ preventScroll: true });
        var r = card.getBoundingClientRect();
        if (r.top < 60 || r.top > window.innerHeight * 0.5) card.scrollIntoView({ block: 'start', behavior: MOTION ? 'smooth' : 'auto' });
      }).catch(function () {
        submitBtn.removeAttribute('aria-busy');
        submitBtn.textContent = 'Bewerbung abschicken';
        setErr('send', 'Das hat leider nicht geklappt. Bitte versuch es noch einmal.');
      });
    });

    // Sticky-Button ausblenden, solange die Bewerbung im Bild ist
    if ('IntersectionObserver' in window && section) {
      new IntersectionObserver(function (entries) {
        applyInView = entries[0].isIntersecting;
      }, { threshold: 0.15 }).observe(section);
    }
  });
})();
