/* Propuesta B · lo vivo: la próxima reunión con la hora real de Jujuy, el .ics y el ajuste del nombre */
(function () {
  'use strict';
  var TZ = 'America/Argentina/Jujuy';
  var DUR = 90; // minutos, aprox. 1 h 30
  var DIAS = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
  // Solo las reuniones con día y hora confirmados en el BRIEF
  var SEMANA = [
    { d: 2, h: 20, m: 0,  nombre: 'Reunión de Oración' },
    { d: 3, h: 20, m: 30, nombre: 'Casa de Oración' },
    { d: 4, h: 20, m: 0,  nombre: 'Reunión de Enseñanza' },
    { d: 6, h: 20, m: 30, nombre: 'Jóvenes, red Raíces' },
    { d: 0, h: 20, m: 0,  nombre: 'Reunión General' }
  ];
  var WD = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };

  // ?ahora=2026-12-22T17:48 permite probar cualquier momento (hora de Jujuy)
  var prueba = (location.search.match(/[?&]ahora=([^&]+)/) || [])[1];

  function ahoraJujuy() {
    if (prueba) {
      var m = decodeURIComponent(prueba).match(/(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})/);
      if (m) {
        var dt = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
        return { dow: dt.getUTCDay(), y: +m[1], mo: +m[2], d: +m[3], h: +m[4], mi: +m[5] };
      }
    }
    var parts = {};
    new Intl.DateTimeFormat('en-US', { timeZone: TZ, weekday: 'short', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
      .formatToParts(new Date()).forEach(function (p) { parts[p.type] = p.value; });
    return { dow: WD[parts.weekday], y: +parts.year, mo: +parts.month, d: +parts.day, h: +parts.hour % 24, mi: +parts.minute };
  }
  function hhmm(h, m) { return h + ':' + (m < 10 ? '0' : '') + m; }

  function calcular() {
    var n = ahoraJujuy();
    var now = n.dow * 1440 + n.h * 60 + n.mi;
    var live = null, next = null;
    SEMANA.forEach(function (e) {
      var start = e.d * 1440 + e.h * 60 + e.m;
      var since = (now - start + 10080) % 10080;
      if (since < DUR) live = { e: e, live: true, delta: 0 };
      var delta = (start - now + 10080) % 10080;
      if (delta > 0 && (!next || delta < next.delta)) next = { e: e, live: false, delta: delta };
    });
    var r = live || next;
    r.n = n;
    r.daysAhead = r.live ? 0 : Math.floor((n.h * 60 + n.mi + r.delta) / 1440);
    return r;
  }

  function textos(r) {
    var e = r.e, hora = hhmm(e.h, e.m), dia = DIAS[e.d];
    if (r.live) {
      var fin = e.h * 60 + e.m + DUR;
      return {
        line: 'Ahora mismo estamos reunidos: ' + e.nombre + '.',
        count: 'Hasta las ' + hhmm(Math.floor(fin / 60) % 24, fin % 60),
        short: 'Ahora mismo estamos reunidos: ' + e.nombre + '. Todavía estás a tiempo.'
      };
    }
    var cuando = r.daysAhead === 0 ? 'Hoy, ' + dia + ',' : r.daysAhead === 1 ? 'Mañana, ' + dia + ',' : 'El ' + dia;
    var line = cuando + ' a las ' + hora + ': ' + e.nombre + '.';
    var mins = r.delta, d = Math.floor(mins / 1440), h = Math.floor((mins % 1440) / 60), m = mins % 60, count;
    if (mins >= 1440) count = 'Faltan ' + d + (d === 1 ? ' día' : ' días') + (h ? ' y ' + h + ' h' : '');
    else if (mins >= 60) count = 'Faltan ' + h + ' h ' + m + ' min';
    else count = 'Faltan ' + m + ' min';
    return { line: line, count: count, short: 'Próxima reunión: ' + line.charAt(0).toLowerCase() + line.slice(1) + ' ' + count + '.' };
  }

  var ultimo = null;
  function pintar() {
    var r = calcular(), t = textos(r);
    ultimo = r;
    document.querySelectorAll('[data-next-line]').forEach(function (el) { el.textContent = t.line; });
    document.querySelectorAll('[data-next-count]').forEach(function (el) { el.textContent = t.count + (r.live ? '' : '.'); });
    var hs = document.querySelector('[data-next-short]');
    if (hs) { hs.textContent = ''; var mk = document.createElement('mark'); mk.textContent = t.short; hs.appendChild(mk); }
    document.querySelectorAll('.row[data-day]').forEach(function (row) {
      var on = +row.dataset.day === r.e.d && row.querySelector('.row__val').textContent === hhmm(r.e.h, r.e.m);
      row.classList.toggle('is-next', on);
    });
  }

  function pad(x) { return (x < 10 ? '0' : '') + x; }
  function ics() {
    var r = ultimo || calcular(), e = r.e, n = r.n;
    // Argentina: UTC-3 todo el año, sin horario de verano
    var start = new Date(Date.UTC(n.y, n.mo - 1, n.d + r.daysAhead, e.h + 3, e.m));
    var end = new Date(start.getTime() + DUR * 60000);
    var f = function (dt) { return dt.getUTCFullYear() + pad(dt.getUTCMonth() + 1) + pad(dt.getUTCDate()) + 'T' + pad(dt.getUTCHours()) + pad(dt.getUTCMinutes()) + '00Z'; };
    var body = [
      'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Iglesia El Renuevo//elrenuevo.ar//ES', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
      'BEGIN:VEVENT',
      'UID:' + f(start) + '-' + e.d + '@elrenuevo.ar',
      'DTSTAMP:' + f(new Date()),
      'DTSTART:' + f(start), 'DTEND:' + f(end),
      'RRULE:FREQ=WEEKLY',
      'SUMMARY:' + e.nombre + ' · Iglesia El Renuevo',
      'LOCATION:República de Siria 255\\, Perico\\, Jujuy',
      'DESCRIPTION:Te esperamos en la puerta. Dura aprox. 1 h 30. No se cobra nada.',
      'BEGIN:VALARM', 'TRIGGER:-PT1H', 'ACTION:DISPLAY', 'DESCRIPTION:' + e.nombre, 'END:VALARM',
      'END:VEVENT', 'END:VCALENDAR'
    ].join('\r\n');
    var url = URL.createObjectURL(new Blob([body], { type: 'text/calendar;charset=utf-8' }));
    var a = document.createElement('a');
    a.href = url;
    a.download = 'el-renuevo-' + e.nombre.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/-+$/, '') + '.ics';
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
  }

  function anchoUtil(el) {
    var cs = getComputedStyle(el);
    return el.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
  }
  function anchoTexto(el) { var r = document.createRange(); r.selectNodeContents(el); return r.getBoundingClientRect().width; }

  // El nombre de lado a lado: ajusta el tamaño al ancho exacto (sin scale de scroll)
  function ajustar() {
    document.querySelectorAll('[data-fit]').forEach(function (box) {
      var inner = box.querySelector('.hero__inner');
      var target = anchoUtil(box.parentElement);
      var fs = parseFloat(getComputedStyle(box).fontSize);
      var w = inner.offsetWidth;
      if (w > 0) box.style.fontSize = (fs * target / w * 0.995).toFixed(2) + 'px';
    });
    var mail = document.querySelector('[data-fit-mail]');
    if (mail) {
      var link = mail.parentElement, tw = anchoUtil(link.parentElement);
      var lfs = parseFloat(getComputedStyle(link).fontSize), mw = 0;
      var parts = mail.querySelectorAll('.ml');
      if (getComputedStyle(parts[0]).display === 'block') parts.forEach(function (s) { mw = Math.max(mw, anchoTexto(s)); });
      else mw = mail.offsetWidth;
      if (mw > 0) link.style.fontSize = (lfs * tw / mw * 0.99).toFixed(2) + 'px';
    }
  }

  // Entradas escalonadas por sección
  function reveal() {
    var els = document.querySelectorAll('[data-reveal]');
    if (!('IntersectionObserver' in window)) { els.forEach(function (el) { el.classList.add('in'); }); return; }
    document.querySelectorAll('section, footer').forEach(function (sec) {
      sec.querySelectorAll('[data-reveal]').forEach(function (el, i) { el.style.setProperty('--stagger', Math.min(i * 60, 300) + 'ms'); });
    });
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.01 });
    els.forEach(function (el) { io.observe(el); });
  }

  pintar();
  setInterval(pintar, 30000);
  var b = document.querySelector('[data-ics]');
  if (b) { b.hidden = false; b.addEventListener('click', ics); }
  reveal();
  ajustar();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(ajustar);
  var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(ajustar, 120); });
})();
