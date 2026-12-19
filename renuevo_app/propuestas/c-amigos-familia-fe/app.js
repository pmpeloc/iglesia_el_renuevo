// Propuesta C: script mínimo: entradas al aparecer y el selector "¿Quién viene?".
// Sin script, todo el contenido se ve (la lista completa reemplaza a los botones).

// ---------- entradas al aparecer (una sola vez) ----------
(() => {
  const targets = document.querySelectorAll('[data-reveal], .panel, .print');
  const show = (el) => el.classList.add('is-in');
  if (!('IntersectionObserver' in window)) { targets.forEach(show); return; }
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) { show(e.target); io.unobserve(e.target); }
  }, { rootMargin: '0px 0px -10% 0px', threshold: 0.12 });
  targets.forEach((el) => io.observe(el));
  // red de seguridad: lo que esté en pantalla y no haya aparecido, aparece
  const net = () => targets.forEach((el) => { const r = el.getBoundingClientRect(); if (r.top < innerHeight && r.bottom > 0) show(el); });
  addEventListener('load', () => setTimeout(net, 2200));
  addEventListener('scroll', () => { clearTimeout(net.t); net.t = setTimeout(net, 600); }, { passive: true });
})();

// ---------- ¿Quién viene? ----------
(() => {
  const items = [...document.querySelectorAll('.quien-list li')];
  const chips = document.querySelector('.chips');
  const out = document.querySelector('.quien-out');
  const photo = document.querySelector('.quien-photo');
  const logo = document.querySelector('.quien-logo');
  if (!items.length || !chips || !out) return;

  // precarga para que el cambio de foto sea inmediato
  items.forEach((li) => { const i = new Image(); i.src = li.dataset.photo; if (li.dataset.logo) { const l = new Image(); l.src = li.dataset.logo; } });

  const buttons = items.map((li) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'chip';
    b.textContent = li.dataset.chip;
    b.setAttribute('aria-pressed', 'false');
    b.addEventListener('click', () => pick(li, b, true));
    chips.appendChild(b);
    return b;
  });

  function pick(li, btn, animate) {
    buttons.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
    out.innerHTML = li.innerHTML;
    if (animate) { out.classList.remove('is-swap'); void out.offsetWidth; out.classList.add('is-swap'); }
    const swap = () => {
      photo.src = li.dataset.photo;
      photo.alt = li.dataset.alt || '';
      if (li.dataset.logo) { logo.src = li.dataset.logo; logo.alt = li.dataset.logoAlt || ''; logo.hidden = false; }
      else { logo.hidden = true; logo.removeAttribute('src'); }
      photo.classList.remove('is-out');
    };
    if (animate && !matchMedia('(prefers-reduced-motion: reduce)').matches) { photo.classList.add('is-out'); setTimeout(swap, 200); }
    else swap();
  }

  pick(items[0], buttons[0], false);
})();

// ---------- la tira de la primera pantalla se abre al cargar ----------
// (el observador no la ve mientras está recortada por clip-path, así que se abre a mano)
(() => {
  const strip = document.querySelector('.strip');
  if (!strip) return;
  const open = () => requestAnimationFrame(() => requestAnimationFrame(() => strip.classList.add('is-in')));
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(open); else open();
  setTimeout(() => strip.classList.add('is-in'), 900);
})();
