// Propuesta A · La invitación — Iglesia El Renuevo

// ---------- Invitá a alguien: la tarjeta se reescribe en vivo ----------
(() => {
  const REUNIONES = {
    martes:    { when: 'el martes a las 20:00',    card: 'Reunión de Oración',                          msg: 'a la Reunión de Oración' },
    miercoles: { when: 'el miércoles a las 20:30', card: 'Casa de Oración: oración y adoración guiada', msg: 'a la Casa de Oración' },
    jueves:    { when: 'el jueves a las 20:00',    card: 'Reunión de Enseñanza',                        msg: 'a la Reunión de Enseñanza' },
    sabado:    { when: 'el sábado a las 20:30',    card: 'Raíces, la reunión de jóvenes',               msg: 'a Raíces, la reunión de jóvenes' },
    domingo:   { when: 'el domingo a las 20:00',   card: 'Reunión General, para toda la familia',       msg: 'a la Reunión General' },
  };
  const form = document.getElementById('invite-form');
  if (!form) return;
  const nameInput = document.getElementById('invite-name');
  const preview = document.getElementById('invite-preview');
  const send = document.getElementById('invite-send');
  const slots = {
    to: document.querySelector('[data-card="to"]'),
    when: document.querySelector('[data-card="when"]'),
    what: document.querySelector('[data-card="what"]'),
  };
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const cleanName = (s) => s.replace(/\s+/g, ' ').trim().slice(0, 40);

  function swap(el, text) {
    if (!el || el.textContent === text) return;
    if (reduce) { el.textContent = text; return; }
    el.classList.add('is-swapping');
    setTimeout(() => { el.textContent = text; el.classList.remove('is-swapping'); }, 160);
  }

  function update() {
    const name = cleanName(nameInput.value);
    const key = (form.querySelector('input[name="reunion"]:checked') || {}).value || 'domingo';
    const r = REUNIONES[key];
    swap(slots.to, name ? `${name}, te invito` : 'Te invitamos');
    swap(slots.when, r.when);
    swap(slots.what, r.card);
    const text = `Hola${name ? ' ' + name : ''}, te invito ${r.when} ${r.msg} de la Iglesia El Renuevo. Es en República de Siria 255, Perico. Te espero en la puerta. https://elrenuevo.ar`;
    preview.textContent = text;
    send.href = 'https://wa.me/?text=' + encodeURIComponent(text);
  }

  form.addEventListener('input', update);
  form.addEventListener('change', update);
  nameInput.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); nameInput.blur(); } });
  update();
})();

// ---------- La sala: fundido lento entre cuatro fotos ----------
(() => {
  const imgs = [...document.querySelectorAll('.room img')];
  if (imgs.length < 2 || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  let i = 0, timer = null;
  const step = () => {
    imgs[i].classList.remove('is-on');
    i = (i + 1) % imgs.length;
    imgs[i].classList.add('is-on');
  };
  const start = () => { if (!timer) timer = setInterval(step, 5600); };
  const stop = () => { clearInterval(timer); timer = null; };
  // las otras fotos se cargan después de la primera
  imgs.slice(1).forEach((img) => { img.loading = 'eager'; });
  document.addEventListener('visibilitychange', () => (document.hidden ? stop() : start()));
  start();
})();

// ---------- Entradas al aparecer (una vez) ----------
(() => {
  const targets = document.querySelectorAll('[data-reveal], .visit-photo');
  const show = (el) => el.classList.add('is-in');
  if (!('IntersectionObserver' in window)) { targets.forEach(show); return; }
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) { show(e.target); io.unobserve(e.target); }
  }, { rootMargin: '0px 0px -10% 0px', threshold: 0.08 });
  targets.forEach((el) => io.observe(el));
  addEventListener('load', () => setTimeout(() => {
    targets.forEach((el) => { const r = el.getBoundingClientRect(); if (r.top < innerHeight && r.bottom > 0) show(el); });
  }, 2500));
})();
