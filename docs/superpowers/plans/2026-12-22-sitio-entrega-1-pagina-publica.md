# Sitio elrenuevo.ar, entrega 1: página pública — Plan

> **For agentic workers:** REQUIRED SUB-SKILL: las tareas 2 y 3 las programa Claude Duet (skill `duet`); las demás, Claude
> Code con superpowers:executing-plans. Pasos con casillas (`- [ ]`).

**Goal:** publicar en un link de prueba la página completa, con logo original, HERO animado y fotos retocadas.

**Architecture:** página única en Next.js, generada estática. Todo el contenido sale de `getSiteContent()`, que hoy lee un
archivo y en la entrega 2 pasa a leer la base sin tocar las secciones. El HERO es una foto fija con capas animadas por
CSS y, si sirve, un video de crecimiento encima.

**Tech Stack:** Next.js 16 (App Router), React 19, TypeScript, CSS propio, `node --test`. Sin librerías de animación ni de UI.

**Spec:** `docs/superpowers/specs/2026-12-22-sitio-elrenuevo-design.md`

## Global Constraints

- Repo nuevo **privado** `pmpeloc/renuevo-web`, carpeta local `C:\Users\pmpel\projects\renuevo-web`. Reemplaza la ruta
  `renuevo_app/sitio/` del diseño: `iglesia_el_renuevo` es público y pesa cerca de 1 GB.
- Español rioplatense con voseo. Nada inventado: si un dato es `null`, su elemento no se muestra.
- HERO y FOOTER a todo el ancho; el resto dentro de `.wrap` (máx. 1240 px).
- Colores `#5DBE2C`, `#48A21D`, `#112F23`. Fraunces (títulos) y DM Sans (texto), alojadas en el repo.
- Reuniones de la noche a las 20:30; clase bíblica para niños, domingo 10:00.
- Hora de Argentina siempre, sin importar el huso del visitante o del servidor.
- Desde 360 px, contraste AA, uso con teclado, `prefers-reduced-motion`. LCP menor a 2,5 s en celular.
- Las secciones de video y transmisiones no se muestran en esta entrega.
- Sin donaciones, formularios ni secretos.

## Review Focus

1. Domingo entre las 10:00 y las 20:30: la próxima es la Reunión General, no la clase de niños (tarea 2).
2. Visitante o servidor en otro huso: muestra la hora de Argentina (tarea 2).
3. Falta el WhatsApp: no queda ningún botón muerto ni un link a `wa.me/` vacío (tarea 2).
4. Celular con movimiento reducido o ahorro de datos: se ve el brote completo, nunca el tronco vacío (tarea 3).
5. JavaScript lento o bloqueado: título, botones, horarios y brote se ven igual (tareas 2 y 3).

## Archivos de `renuevo-web`

| Ruta | Responsabilidad |
|---|---|
| `src/lib/types.ts` | Tipos del contenido |
| `src/content/site.ts` | Contenido inicial |
| `src/lib/content.ts` | `getSiteContent()` |
| `src/lib/meetings.ts` | Próxima reunión |
| `src/lib/links.ts` | Links de WhatsApp y mapa |
| `src/components/*.tsx` | Una sección por archivo |
| `src/components/hero/` | HERO y animación |
| `public/marca/`, `public/fotos/`, `public/hero/` | Logos, fotos, capas del brote |
| `tests/*.test.ts` | Tests unitarios |
| `docs/duet/` | Circuito con Duet |

---

### Tarea 1 (Claude Code): repo, logo y circuito

**Produces:** repo que compila; `public/marca/logo-horizontal.svg`, `logo-apilado-blanco.svg`, `icono.svg`,
`semillitas.png`, `vastagos.png`, `raices.png`; `src/fonts/*.woff2`; `docs/referencia/maqueta.jpg`.

- [ ] Crear el repo privado y la base de Next.js con `npm test`, `npm run lint`, `npm run typecheck` y `npm run build`.
- [ ] Calcar el logo con `potrace` desde `LOGO-EL RENUEVO-PERFIL-7.png` (color, fondo claro) y `PERFIL-5.png` (blanco),
      ampliando ×8 antes del calco y una capa por color. Horizontal: R a la izquierda, nombre a la derecha, mismas curvas.
- [ ] Verificar: SVG apilado convertido a 513 px y restado del original; diferencias solo en el borde suavizado
      (menos del 1 % de los píxeles con diferencia mayor a 64). Mirarlo también ampliado.
- [ ] Copiar logos de redes, fuentes con licencia OFL, maqueta y los íconos de Varones y Mujeres de la maqueta.
- [ ] Escribir `docs/duet/README.md` y las tareas 001 y 002 (tareas 2 y 3 de este plan) y subir a `main`.

### Tarea 2 (Duet 001): contenido y secciones

**Files:** `src/lib/*`, `src/content/site.ts`, `src/components/*`, `src/app/{layout,page,opengraph-image}.tsx`,
`src/app/globals.css`, `tests/meetings.test.ts`, `tests/links.test.ts`, `tests/content.test.ts`

**Interfaces — Produces:**

```ts
// types.ts — weekday: 0 = domingo
type Meeting = { id: string; weekday: number; time: string | null; name: string };
type Network = { id: string; name: string; audience: string; logo: string; note: string | null };
type Photo = { src: string; alt: string; width: number; height: number };
type SiteContent = {
  hero: { place: string; title: string; titleAccent: string; tagline: string };
  meetings: Meeting[]; firstVisit: string[]; networks: Network[];
  about: { paragraphs: string[]; pastors: string[] };
  contact: { address: string; mapUrl: string; email: string; whatsapp: string | null };
  social: { facebook: string; instagram: string; youtube: string | null };
  verse: { text: string; accent: string; ref: string };
  photos: Photo[];
};
// content.ts
getSiteContent(): Promise<SiteContent>
// meetings.ts — MEETING_MINUTES = 90; ignora las reuniones con time null
nextMeeting(meetings: Meeting[], now: Date): { meeting: Meeting; when: 'ahora' | 'hoy' | 'mañana' | 'dia' } | null
// links.ts
waLink(number: string | null, text: string): string | null   // sin número → null
inviteLink(url: string): string                               // https://wa.me/?text=…
// components/hero/HeroArt.tsx — provisorio: <img> de public/hero/final.webp; la tarea 3 lo reemplaza
HeroArt(): JSX.Element
```

- [ ] Tests de `nextMeeting` con la tabla del punto 3 del diseño (hora argentina = UTC−3):

```ts
const at = (iso: string) => nextMeeting(site.meetings, new Date(iso));
assert.equal(at('2026-12-27T14:00:00-03:00')?.meeting.id, 'general');            // domingo a la tarde
assert.equal(at('2026-12-27T09:00:00-03:00')?.meeting.id, 'ninos');
assert.deepEqual(pick(at('2026-12-24T20:45:00-03:00')), ['ensenanza', 'ahora']); // jueves en curso
assert.deepEqual(pick(at('2026-12-24T22:00:00-03:00')), ['jovenes', 'dia']);     // terminó: salta al sábado
assert.deepEqual(pick(at('2026-12-28T12:00:00-03:00')), ['oracion', 'mañana']);
assert.deepEqual(pick(at('2026-12-30T01:00:00Z')), ['casa', 'mañana']);          // en Perico todavía es martes 22:00
assert.equal(nextMeeting([], new Date()), null);
```

- [ ] Correr `npm test`: falla. Implementar `nextMeeting` y correr de nuevo: pasa.
- [ ] Tests de links: `waLink(null, 'x') === null`; `waLink('5493881234567', 'Hola, ¿cómo están?')` codifica acentos y
      signos; `inviteLink` incluye la dirección del sitio. Implementar.
- [ ] Test de contenido: toda reunión con hora de noche dice `20:30`; `ninos` es domingo `10:00`; toda foto tiene `alt`.
- [ ] Cargar `site.ts` con el punto 3 del diseño y los textos de la maqueta. Quedan `null`: `whatsapp`, `youtube` y la
      hora de Vástagos. `pastors` queda vacío hasta que Misael confirme los nombres.
- [ ] Armar las secciones 1 a 5, 7 y 9 a 11 del diseño, fieles a `docs/referencia/maqueta.jpg` en 1440 px y en una
      columna en celular. Fotos en marcos orgánicos con `clip-path`. Menú de celular y visor de fotos con `<dialog>`
      nativo (Escape, flechas, foco que vuelve). El menú solo lista secciones visibles.
- [ ] La próxima reunión se calcula en el navegador; sin JavaScript no aparece y los horarios sí.
- [ ] Título, descripción, Open Graph con foto real, favicon y datos estructurados `Church`.
- [ ] `npm test`, lint, typecheck y build en verde. Commits por paso. Informe en `docs/duet/informes/001-*.md`.

### Tarea 3 (Duet 002, espera a la 001): animación del HERO

**Files:** `src/components/hero/HeroArt.tsx`, `src/components/hero/hero.css`, `src/lib/heroMotion.ts`,
`tests/heroMotion.test.ts`

**Interfaces — Consumes:** de la tarea 4, `public/hero/final.webp`, `tronco.webp` y `capas.json`; mientras no estén, usar
las provisorias que deja la tarea 1 con los mismos nombres. **Produces:**

```ts
// capas.json, medidas en % del cuadro; de abajo hacia arriba
type Layer = { src: string; x: number; y: number; w: number; pivotX: number; pivotY: number };
// heroMotion.ts
heroMode(p: { reducedMotion: boolean; saveData: boolean; slow: boolean }): 'foto' | 'animado'
```

- [ ] Test de `heroMode`: cualquiera de las tres en `true` da `'foto'`; las tres en `false`, `'animado'`. Implementar.
- [ ] El HTML del servidor trae `final.webp` (brote completo, es el LCP). Solo en modo `'animado'` y con todas las capas
      cargadas se cambia a tronco + capas: el tallo se descubre de abajo hacia arriba y cada hoja crece desde su pivote,
      escalonada; 2,8 s en total. Si una capa falla o tarda más de 3 s, queda la foto.
- [ ] Después, balanceo en bucle: ±1,5° por hoja, 5 a 8 s, desfasadas. Solo `transform`, `opacity` y `clip-path`.
      Se pausa fuera de pantalla y con la pestaña oculta.
- [ ] Prop opcional `growthVideo?: string`: si viene, el video reemplaza la etapa de crecimiento y al terminar funde a
      las capas.
- [ ] Tests, lint, typecheck y build en verde. Informe en `docs/duet/informes/002-*.md`.

### Tarea 4 (Claude Code, en paralelo con Duet): brote y fotos

- [ ] Con ChatGPT: brote final sin texto, el mismo tronco sin brote, y tallo y hojas sueltos con fondo transparente;
      encuadre ancho y de celular. Armar `capas.json` y comprobar que las capas encimadas dan `final.webp`.
- [ ] Un intento de crecimiento en Flow (10 créditos, los últimos hasta el 2027-01-05). Se usa solo si la planta no se
      deforma y el cierre coincide con `final.webp`.
- [ ] Elegir 10 a 12 fotos de las ★ y de Renuevo Media. Corregir luz, color y encuadre; completar el piso con ChatGPT.
      Tras cada retoque, volver a poner encima los píxeles originales de las personas: sus caras no pueden cambiar.
- [ ] Sin chicos identificables hasta tener permiso de los padres: la foto de la nena de la maqueta se reemplaza.
- [ ] **Gate de Misael:** página de antes/después de las fotos y vista del brote. Recién aprobadas pasan al sitio.

### Tarea 5 (Claude Code): revisión y link de prueba

- [ ] Revisar las ramas `duet/001-*` y `duet/002-*`: diff, tests y los cinco puntos de Review Focus en Chrome a 360, 768
      y 1440 px, comparando con la maqueta.
- [ ] Mergear, sumar las imágenes finales, medir Lighthouse en celular (LCP menor a 2,5 s, accesibilidad 95 o más).
- [ ] Publicar en Vercel (`renuevo-web.vercel.app`, sin indexar en buscadores hasta conectar el dominio).
- [ ] Actualizar `renuevo_app/README.md` y pasarle a Misael el link y la guía de prueba.
- [ ] Con su aprobación, conectar `elrenuevo.ar` desde Cloudflare sin tocar los registros de mail.
