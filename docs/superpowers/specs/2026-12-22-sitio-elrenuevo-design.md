# Sitio elrenuevo.ar — diseño

Fecha: 2026-12-22 · Estado: **aprobado por Misael** (2026-12-22).
Marcas: **[Misael]** lo pidió o eligió él · **[Propuesta]** lo propuse yo y no lo objetó · **[Decisión técnica]** la tomé yo.

## 1. Para qué

Un vecino de Perico, o alguien a quien invitaron por WhatsApp, entra desde el celular y en 5 segundos sabe qué es la
iglesia, cuándo se reúne y dónde, y se anima a venir. Segundo público: la congregación, que ve el vivo, las fotos y
comparte la invitación.

**Sería un fracaso si:** parece una plantilla, muestra datos inventados, tarda en cargar en un celular común o Misael
depende de un programador para cambiar un horario.

## 2. Qué se construye

Página única, base visual **maqueta 1 de ChatGPT** (`renuevo_app/chatgpt/propuesta1.jpg`) **[Misael]**. Su HTML está en
`~/Downloads/El-Renuevo-Propuesta-1.html`: es un SVG fijo de 1440 px, sirve para medidas, colores y recortes, no como
código. Tipografías Fraunces (títulos) y DM Sans (texto); verdes `#5DBE2C`, `#48A21D`, `#112F23`.

HERO, sección de video y FOOTER a todo el ancho; el resto dentro de un contenedor **[Misael]**. La franja del versículo
de la maqueta pasa a ser una tarjeta dentro del contenedor.

Orden:

1. **Encabezado:** logo original, menú (Reuniones, Tu primera vez, Redes, Nosotros, En vivo, Fotos), botón de WhatsApp.
2. **HERO.** Título «Renovados para *renovar*», frase, «Cómo llegar» y «Ver reuniones». Al cargar, el brote crece del
   tronco y después las hojas se mueven suave, en bucle **[Misael: opción 1]**. Incluye la línea «Próxima reunión:
   jueves 20:30 · Enseñanza», calculada con hora de Argentina **[Propuesta]**.
   Si hay vivo: miniatura con el video en marcha y sin sonido, botón de sonido y botón de pantalla completa **[Misael]**.
3. **Reuniones** (tabla del punto 3).
4. **Tu primera vez**, con los textos de la maqueta.
5. **Redes:** Semillitas, Vástagos y Raíces con su logo; Varones y Mujeres con el ícono de la maqueta **[Misael]**.
   El título pasa de «Redes por edad» a «Nuestras redes», porque Varones y Mujeres no son edades **[Propuesta]**.
6. **Video** a todo el ancho: arranca al entrar en pantalla, en bucle, y se pausa al salir **[Misael]**. Sin sonido.
7. **Acerca de nosotros:** quiénes somos, MCyM, lema, pastores, dirección y mapa.
8. **Transmisiones:** galería de los últimos vivos de Facebook; se abren en la misma página **[Misael]**.
9. **Galería de fotos** con visor ampliado **[Misael]**.
10. **Job 14:7** (RVR1960; Misael lo coteja en su Biblia antes de publicar).
11. **FOOTER** alto: logo en blanco, Facebook, Instagram, YouTube y WhatsApp **[Misael]**, dirección, horarios, mail,
    «Invitar a alguien» por WhatsApp y «Pedir oración» (abre WhatsApp, no guarda datos) **[Propuesta]**.

## 3. Contenido inicial

| Día | Hora | Reunión |
|---|---|---|
| Martes | 20:30 | Reunión de Oración |
| Miércoles | 20:30 | Casa de Oración |
| Jueves | 20:30 | Reunión de Enseñanza |
| Sábado | a confirmar | Adolescentes (Vástagos) |
| Sábado | 20:30 | Jóvenes (Raíces) |
| Domingo | 10:00 | Clase bíblica para niños (Semillitas) |
| Domingo | 20:30 | Reunión General |

Varones y Mujeres: un sábado por mes, 20:30; va en su red, no en la tabla. Las reuniones sin hora no se muestran.
Resto de los datos: `renuevo_app/BRIEF.md`. **Este documento manda sobre el brief en los horarios.**

**Datos pendientes de Misael.** Si falta uno, ese elemento no se muestra; nunca se inventa:
WhatsApp, YouTube, hora de Vástagos y cómo nombrar a los pastores (Miguel Peloc y Miriam Cisnero firman los diplomas;
el brief nombra a Misael).

## 4. Panel (`/panel`)

- Edita: textos del HERO, reuniones, redes, «Tu primera vez», «Nosotros» y pastores, contacto y redes sociales,
  versículo, fotos (subir, ordenar, ocultar, texto alternativo), video de la sección, transmisiones a ocultar y vivo manual.
- No edita: colores, tipografías ni orden de secciones.
- **Acceso [Misael: un email, dado de alta por script]:** `scripts/alta-admin.mjs <email>`. Para entrar se escribe el
  email y llega un código de 6 dígitos por Brevo desde info@elrenuevo.ar **[Propuesta]**. El código vence a los 10 min,
  sirve una vez, se guarda cifrado con hash y admite 5 intentos; hay límite de pedidos. La respuesta es la misma exista
  o no el email. Sesión de 30 días en cookie httpOnly. Cada acción del panel vuelve a validar la sesión en el servidor.
- Al guardar, la página pública se actualiza en el momento.

## 5. Vivo y transmisiones

- Renuevo Media ya tiene el token de Meta. Suma un endpoint de solo lectura protegido con un secreto compartido, que
  devuelve el vivo actual y los últimos videos en vivo. El token no sale de ahí.
- El sitio lo consulta desde su servidor con caché de 60 s; el navegador pregunta cada 60 s mientras la pestaña está visible.
- Se muestra con el reproductor embebido de Facebook, sin sonido al inicio (los navegadores no permiten otra cosa).
- Los vivos salen de la página de Facebook de El Renuevo **[Misael]**.
- **Riesgo sin verificar:** que `pages_read_engagement` alcance para leer `/{page}/live_videos`. Es la primera prueba
  de la entrega 3. Si no alcanza, se piden permisos o se usa el respaldo.
- **Respaldo:** en el panel se pega el link del vivo y se prende «Estamos en vivo»; se apaga solo a las 3 horas.
  La galería también acepta links pegados a mano.
- Si Meta falla, el HERO queda normal y la galería usa lo último guardado.

## 6. Imágenes y video

- **Logo:** calco a SVG de los originales de 2024 (`logos/LOGO-EL RENUEVO-PERFIL-*` y `PORTADA-*`), comparado encima del
  original. No usar `LOGO-EL RENUEVO-TRANSPARENTE.png`: es una recreación con IA (marca de agua de Gemini). Versiones:
  color para fondo claro y blanca para el FOOTER. Los originales vienen todos apilados (R arriba, nombre abajo). En el
  FOOTER va así. En el encabezado, R a la izquierda y nombre a la derecha, con las mismas formas originales sin
  redibujar **[Misael: aprobado]**. Si aparece el vector del diseñador, lo reemplaza.
- **HERO:** cuadro final = brote de la maqueta; cuadro inicial = el mismo tronco sin brote. Dos piezas: crecimiento
  (una vez) y movimiento de hojas (bucle). En Flow quedan 10 créditos hasta el 2027-01-05, según las notas de Transgol:
  un intento, para el crecimiento. El movimiento de hojas y el respaldo del crecimiento se hacen por capas en el
  navegador. Sin video si la persona pide menos movimiento o ahorra datos: queda la foto. Patrón a reutilizar:
  `HeroVideo.tsx` de Vertientes.
- **Fotos:** Renuevo Media en Drive y `renuevo_app/assets/fotos` (las ★). Se corrige luz, color y encuadre, y se completa
  el piso roto. **Nunca se tocan caras, cuerpos ni ropa, ni se agregan o quitan personas.** Misael aprueba el
  antes/después. Las fotos con chicos identificables se publican solo con permiso de los padres **[Propuesta]**; hasta
  entonces van otras.
- **Video de la iglesia:** 20 a 30 s, fotos reales retocadas con movimiento, hecho en HyperFrames, sin costo.

## 7. Técnica **[Decisión técnica]**

- Next.js en `renuevo_app/sitio/`, desplegado en Vercel. Supabase de Renuevo Media para datos y fotos, con tablas
  prefijo `site_`, RLS activo y sin políticas: solo entra el servidor del sitio. Es obligatorio porque la clave pública
  de ese proyecto puede escribir en otras tablas.
- Las claves las carga Misael en Vercel; Claude no las maneja.
- Todo gratis. Sin botón de donaciones: antes de sumarlo hay que revisar las condiciones del plan gratis de Vercel.
- `elrenuevo.ar` se apunta desde Cloudflare solo con el visto bueno de Misael, sin tocar los registros de mail.
- Celular primero (360 px), contraste AA, teclado, `prefers-reduced-motion`. Meta: LCP menor a 2,5 s en celular.
- Título, descripción, imagen para WhatsApp, favicon y datos estructurados de iglesia.
- Tests: próxima reunión, vencimiento del vivo manual, código de acceso, y que las tablas `site_` rechacen la clave pública.

## 8. Caminos considerados

1. **Next.js + Supabase de Renuevo Media (elegido):** conocido, gratis y reutiliza Meta; queda atado a ese proyecto.
2. **Todo en Cloudflare:** gratis y junto al dominio; rehace lo que ya funciona.
3. **Estático con archivos:** el más simple; panel, fotos y vivo quedan incómodos.

HERO: se eligió crecimiento al cargar (Vertientes) sobre avance con el scroll (Transgol), más pesado en el celular.

## 9. Entregas, cada una con link de prueba y guía para probarla

1. **Página pública** completa con contenido inicial, logo, HERO animado y fotos retocadas.
2. **Panel** con acceso por código.
3. **Vivo y transmisiones.** Hasta acá, esa sección no se muestra.
4. **Video de la iglesia.** Hasta acá, esa sección no se muestra.

El dominio se conecta cuando Misael aprueba la entrega 1.

## 10. Fuera de alcance

Donaciones, blog, inscripciones, varios roles, otros idiomas y transmitir desde el sitio.

## 11. Queda a criterio de quien construye

Librería de animación, estructura de tablas, formato de imágenes, textos de error y detalle visual del panel.
