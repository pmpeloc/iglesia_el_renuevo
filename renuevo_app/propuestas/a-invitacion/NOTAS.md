# Propuesta A · La invitación

Archivos: `index.html`, `style.css`, `app.js`. No usa build: se abre desde cualquier servidor estático que sirva la raíz de `renuevo_app/`, porque las fotos se piden con `../../assets/...`.

## Idea

En esta página, la invitación que un hermano de El Renuevo le pasa a un vecino es el objeto. La primera pantalla es una tarjeta impresa 5:7 (papel sobre fondo verde) con el logo R, «Te invitamos», el nombre, «el domingo a las 20:00» y «República de Siria 255, Perico». Las demás secciones son papelería de la misma invitación:

| Sección | Pieza de papelería |
|---|---|
| Primera pantalla | Tarjeta 5:7 con franja impresa arriba; al lado, la sala (foto fija que se funde entre 4 fotos reales) |
| Invitá a alguien | El talón de la tarjeta, unido por una línea perforada |
| Reuniones | El talón de horarios: palabra gigante y una barra por reunión que se abre |
| Para cada edad | Fotos pegadas con su etiqueta (8 fotos reales) |
| Quiénes somos | Carta del pastor en una hoja con borde festoneado y una tira para cortar con el mail |
| Tu primera vez | El itinerario impreso en un ticket con corte en zigzag |
| Cómo llegar | La tarjeta de visita apoyada sobre una foto de la sala |
| Pie | El dorso de la tarjeta: festones arriba, estampilla con una foto real y las direcciones |

Prueba del competidor: si se cambia el nombre por otra iglesia de Perico, la idea se cae, porque la tarjeta lleva la dirección, la hora, el logo de esta iglesia, sus redes (Raíces, Semillitas) y la invitación de verdad que pasan sus hermanos.

**Lo vivo:** en «Invitá a alguien» se escribe un nombre y se elige la reunión (martes Oración, miércoles Casa de Oración, jueves Enseñanza, sábado Raíces, domingo General). La tarjeta de la primera pantalla se reescribe en vivo («Ana, te invito / el jueves a las 20:00 / Reunión de Enseñanza»), se ve el texto exacto que va a llegar, y el botón «Mandarla por WhatsApp» abre `https://wa.me/?text=` con ese texto y el link https://elrenuevo.ar. Lo probé en Chrome headless a 390 px: la tarjeta y el link cambian bien. Los botones de reunión miden 48 px de alto, para usarlos con el pulgar. Sin JavaScript, el formulario se oculta, la tarjeta muestra la invitación genérica del domingo y el botón de WhatsApp manda esa invitación genérica.

## Decisiones

- **Dirección:** «The page is the object», seed 2041582486 (no se volvió a sortear). Hero «Striped card beside the room», tipografía Hanken Grotesk, movimiento «Slow crossfade».
- **Paleta:** de «Cobalt on sand» me quedé con las proporciones (papel + una sola tinta, como una impresión a dos colores) y tomé los colores del logo:
  - Papel `#f1f0ed`: blanco cálido, apenas tostado. Lo bajé de `#f4f1ea` porque el inspector lo leía como crema amarillento.
  - Papel tostado `#e4e0d8`.
  - Tinta `#173d12`, verde muy oscuro, con contraste 10:1 sobre el papel.
  - Tramas de la misma tinta: `#2d5a25` y `#d6dfcb`.
  - Verde lima `#5DBE2C` **solo** en el botón principal («Cómo llegar» / «Abrir el mapa») y en el logo.
  - Me quedé con el verde: en las capturas funciona bien. El cobalto no hizo falta.
- **Fotos:** todas con el mismo duotono de dos tintas (las sombras en verde tinta, las luces en papel), hecho en CSS (`.duo`). Ninguna se agranda más de ~1.1×:
  - Las fotos del hero son verticales de 960×1280 y se muestran a ~0.7×.
  - Cómo llegar muestra `pulpito-385` a lo ancho de la página con su proporción original: 1.09× a 1440 px.
  - No usé `comunion-calle-exterior.jpg` ni `renuevo-transparente.png`.
- **Un solo radio (0, todo recto)** y una sola forma de botón (rectángulo de 52–56 px de alto). Las formas de papel salen de rellenos: la franja de barras, la línea perforada de puntos, el festón de semicírculos y el zigzag con `clip-path`.
- **Tipografía:** cinco tamaños (14 / 19 / 31 / 81 / 354 px a 1440). El texto corrido va a 19 px en tinta plena.
- **Movimiento:**
  - La sala del hero se funde lento entre 4 fotos (1,6 s de fundido, 5,6 s cada una). Se pausa si la pestaña no está visible y con movimiento reducido queda solo la primera.
  - Las partes de cada sección entran escalonadas.
  - Hay respuesta al pasar y al tocar en botones, links, barras y botones de reunión.
  - Las fotos de la grilla se acercan un poco al pasar el mouse y la foto de Cómo llegar se acomoda despacio al aparecer.
  - Los campos de la invitación nunca quedan ocultos esperando una animación.

### Redibujos y ajustes respecto de la hoja (sin volver a sortear)

- **Saqué la sección «intro» (título + fila de datos).** La tarjeta del hero y el talón ya dan qué, cuándo y dónde: una fila de datos los repetía.
- **Hero:** la tarjeta es 5:7 (pedido de la idea) en vez de llenar toda la mitad izquierda. Las esquinas son rectas (un solo radio). El título está en Hanken 500 y no en una serif liviana.
- **Reuniones:** la palabra gigante «Reuniones» va en minúscula inicial, con Hanken, porque el sistema tipográfico no usa mayúsculas ni fuente condensada. Las barras ocupan todo el ancho en vez de una columna de 520–640 px, para que la pantalla no quede vacía a los costados. La primera barra abierta es el Domingo.
- **Cómo llegar:** la foto no es de 100vw × 100svh. A ese tamaño `pulpito-385` (1280×576) se estiraba 2,5×. Va a lo ancho de la página con su proporción original y la tarjeta encima, arriba a la izquierda, donde la foto está más tranquila. En celu y tablet la tarjeta baja y se monta sobre el borde de la foto.
- **Pie:** la franja de arriba del pie mide 20 px en vez de 8: a 8 px se leía como una línea punteada.
- **Carta:** lleva el título «Quiénes somos» (regla de la casa: cada sección con título). El retrato redondo es el logo R monocromo, porque no hay una foto confirmada del pastor.

## Datos a confirmar por Misael

1. **La carta del pastor es un BORRADOR para que Misael la reescriba.** Hay frases que son inferencias mías: «creemos que en Cristo nadie está terminado», «Somos familias del barrio, en sillas de plástico», «casi siempre a las ocho de la noche» (el miércoles y el sábado son a las 20:30).
2. **Job 14:7 (RV60):** copiado del BRIEF, falta verificarlo en la Biblia.
3. **Horario de Adolescentes** (sábado por la tarde): figura como «horario a confirmar».
4. **Horario de Semillitas** (niños): figura como «horario a confirmar».
5. **Encuentros de Varones y de Mujeres:** puse «un sábado por mes, 20:30» y «la fecha la avisamos en Instagram y Facebook». Falta confirmar dónde se avisa la fecha.
6. **Itinerario de la primera vez:**
   - «antes de las 20», «al empezar» y «después» son aproximados.
   - «Cantamos y alabamos a Dios» está escrito por mí.
   - El orden alabanza → enseñanza y «1 h 30 aprox.» vienen del BRIEF.
7. **WhatsApp para escribir a la iglesia:** solo hay link al grupo. Si hay un número para «Escribinos por WhatsApp», conviene sumarlo a la tarjeta de Cómo llegar.
8. **Fotos:**
   - `pulpito-385` (Cómo llegar) dice «el pastor predica» en el texto alternativo, según `FOTOS.md`: confirmar quién es.
   - La foto de «Varones» (`grupo-401`) es un grupo mixto: ideal reemplazarla por una del Encuentro de Varones.
   - `mujeres-287` y `musicos-307` aparecen dos veces (en el fundido del hero y en la grilla).
9. **Texto que se manda por WhatsApp:** «Hola Ana, te invito el jueves a las 20:00 a la Reunión de Enseñanza de la Iglesia El Renuevo. Es en República de Siria 255, Perico. Te espero en la puerta. https://elrenuevo.ar». Revisar el tono.
10. **Imagen para compartir (Open Graph):** apunta a `https://elrenuevo.ar/assets/fotos/pulpito-385.jpg`. Hay que ajustar la ruta cuando se publique.
11. **Idea opcional (no hecha):** que el link que se manda lleve el nombre (`?para=Ana&dia=jueves`), para que quien lo abre vea su propia tarjeta. Hoy se manda el link limpio, como se pidió.

## Inspector y crítica

- `lint.mjs`: 0 FAIL, 0 WARN.
- `inspect.mjs`, versión final, a 1440, 768 y 390: **0 FAIL, 2 WARN**, que defiendo así:
  - `statement-length`: el versículo de Job 14:7 ocupa 4 líneas a 30 px. Un versículo no se corta ni se resume.
  - `no-footage`: no hay ningún video real de la iglesia. Un video de banco de imágenes mentiría sobre el lugar.
- Capturas: `.taste-skill/page-is-the-object/` (desktop-fold.jpg, mobile-fold.jpg, desktop-page-0N.jpg, tablet-page-0N.jpg, mobile-page-0N.jpg).

**Ronda 1.** Fallas encontradas y arreglo:
1. La foto de la sala quedaba de 260 px de ancho: la franja de barras ensanchaba la columna. Lo arreglé con `minmax(0,1fr)`.
2. En el celu la tarjeta se salía de la pantalla, por la misma causa.
3. Había dos espacios vacíos de ~400 px. Achiqué los márgenes entre secciones.

**Ronda 2.** Fallas encontradas y arreglo:
1. El título era chico (64 px). Lo subí a 81 px, que entra en dos líneas en la tarjeta.
2. En el celu el botón «Cómo llegar» quedaba abajo del primer pantallazo. Ajusté la foto a 42svh y los espacios de la tarjeta.
3. En el celu las filas del ticket se partían y el valor quedaba debajo de los puntos. Ahora queda todo en una línea.

**Ronda 3.** Fallas encontradas y arreglo:
1. En tablet, la grilla de 4 columnas y el ticket quedaban apretados. Pasé a 2 columnas y a una sola columna.
2. En tablet la tarjeta de Cómo llegar se salía de la foto.
3. El botón de WhatsApp aparecía tarde (entrada animada). Ahora está siempre visible.

```
ROUND 3 (final)
Seen in one second: una tarjeta de invitación sobre verde, al lado de la foto del escenario con el cartel «Renuevo».
Idea: la invitación que un hermano le pasa a un vecino es el objeto; cada sección es otra pieza de esa papelería.
Live thing: escribir el nombre y la reunión, ver la tarjeta reescrita y mandarla por WhatsApp.
Layout words: hero=tarjeta+foto fija / invitar=talón / reuniones=lista de barras / edades=grilla de fotos con etiqueta / quiénes=carta / primera vez=ticket / cómo llegar=tarjeta sobre foto / pie=dorso con festones
Scores: design 7.5 · usability 8 · creativity 8 · content 7.5 → overall 7.8
Caps applied: ninguno (0 FAIL, 17 fotos reales, se mueve, hay algo vivo, botón principal en la primera pantalla)
```

## Qué sigue flojo

- En el escritorio las barras de Reuniones son muy anchas: el día queda lejos de la hora. Se podría probar una columna centrada de 640 px con una foto al costado.
- El duotono oscurece las fotos más negras del escenario (por ejemplo la de Cómo llegar). Se podría aclarar la foto antes del duotono, o pasar ese tramo a blanco y negro con grano.
- Las etiquetas de la grilla tienen texto de 14 px. Se leen, pero son el texto más chico de la página.
- Los bordes izquierdos del texto no se alinean entre secciones: son objetos centrados, a propósito, pero el ritmo se siente menos ordenado que una grilla.
- No hay video. Si aparece un clip corto real (por ejemplo, la alabanza de un domingo), iría en lugar de una de las fotos del fundido del hero.
- En el celu, mientras se completa el formulario, la tarjeta reescrita queda arriba, fuera de la pantalla. Para verla está el link «Ver la tarjeta» y el texto de «Así le llega» muestra lo mismo.
