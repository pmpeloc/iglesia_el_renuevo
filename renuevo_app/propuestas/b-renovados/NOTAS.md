# Propuesta B · «Renovados para renovar»

Dirección: **Type and nothing else** (tasteskill v2, seed 950960424, hoja en `.taste-skill/type-only-statement/SHEET.md`). No se volvió a sortear.
Archivos: `index.html`, `estilo.css`, `vivo.js`. Fotos y logos desde `../../assets/`.

## Idea

En esta página, el nombre (un renuevo es el brote que sale del tronco cortado, Job 14:7) y el lema «Renovados para renovar» se vuelven el monumento tipográfico: EL RENUEVO de lado a lado en Barlow Condensed, y el lema hace el doble movimiento de la página. Primero lo que recibimos («Renovados.»: el significado del nombre, los dos versículos, tu primera vez) y después lo que damos («…para renovar.»: cada edad, invitar a alguien, contacto). El pie cierra con el lema entero y el nombre otra vez a todo el ancho, invertido, como un paréntesis.

Prueba del competidor: con otra iglesia en la frase, el nombre ya no significa «brote del tronco cortado», no hay Raíces ni Semillitas y el lema no es suyo. La idea es de El Renuevo.

**Lo vivo:** «La próxima reunión». Calcula la hora real de Jujuy (`America/Argentina/Jujuy`) y dice cuál es la próxima reunión y cuánto falta («Hoy, martes, a las 20:00: Reunión de Oración. Faltan 2 h 12 min.»). Durante la reunión (1 h 30) dice «Ahora mismo estamos reunidos». Aparece en la primera pantalla (renglón en verde) y en la sección de la semana, donde también se pinta de verde la fila que toca. El botón «Agendarla en el calendario» genera un `.ics` en el navegador (repetición semanal y aviso 1 h antes). Al lado está «Cómo llegar». Sin JS se lee la semana fija y el botón del calendario no aparece. Para probar otro momento: `index.html?ahora=2026-12-22T20:40`.

## Orden de la página

1. Primera pantalla: EL RENUEVO de margen a margen. Arriba a la izquierda, qué es («Iglesia evangélica en Perico, Jujuy…») con el botón Cómo llegar. Abajo, la próxima reunión en vivo y la dirección. En el celular asoma abajo la primera foto real (las músicas bajo el cartel azul).
2. «Una iglesia de barrio»: línea de entrada sobre cuatro columnas (quiénes, qué hacemos, dónde, cómo hablarnos).
3. «Nuestras reuniones»: la semana en filas de dos puntas, con la próxima reunión en vivo a la derecha (fija al hacer scroll).
4. Foto a sangre: el pastor bajo el cartel azul.
5. «Renovados.»: dos columnas con palabras resaltadas (Job 14:7, 2 Corintios 5:17, Raíces, Semillitas). La última frase es un link a «Tu primera vez».
6. «Tu primera vez»: la escalera en la sección invertida negra (llegás → cantamos → la Biblia → venís como estás, en verde).
7. «…para renovar.»: muro de palabras con los logos de Semillitas y Raíces, 4 fotos y una baldosa «Invitá» que abre WhatsApp con la invitación ya escrita.
8. «Así nos reunimos»: dos fotos grandes.
9. «Cómo llegar»: la dirección en filas display con el mapa de Google a la derecha, y «Escribinos» con botón redondo (mailto).
10. Pie en campo verde: «Renovados para renovar.», el mail info@elrenuevo.ar como titular y, al final, EL RENUEVO en blanco sobre negro.

## Decisiones y redibujos

- **Paleta redibujada por marca.** «Frost and slate» era demasiado tibia para la iglesia. Se mantuvieron sus proporciones (papel y tinta, una sección invertida, una sección en campo de acento) con los colores de la iglesia: papel blanco frío `#f5f8f9`, tinta casi negra `#0c120f`, y **verde Renuevo `#5DBE2C` como campo entero** (pie) y como color de la página (botón al pasar el mouse, la próxima reunión, el resaltado, la última línea de la escalera). Sobre el verde siempre va tinta negra: contraste 8,6:1 (el blanco sobre ese verde no llega a 2,5:1 y no se usa).
- **Tipografía:** la que tocó, Barlow Condensed 700 para display y Barlow 400/500 para texto. Cinco tamaños (14 / 19 / 26 / 76 px y el display ajustado al ancho).
- **Fotos:** todas en blanco y negro con grano, el mismo tratamiento para todas, porque vienen de Telegram en baja resolución y una va a sangre. Ninguna se agranda más de ~1,15× en 1440 px. No se usaron `comunion-calle-exterior.jpg` ni `renuevo-transparente.png`. No se usaron fotos de picsum ni de colecciones abiertas: hay fotos propias suficientes (8 en la página).
- **El nombre se ajusta al ancho con JS** (`vivo.js`, `ajustar()`), y CSS deja un tamaño aproximado por si falta el script.
- **Hero vs. pie:** la hoja pide que el pie lleve el contacto como titular y que el nombre vuelva invertido a todo el ancho. Se hicieron las dos cosas, en ese orden.
- **Sin video:** el inspector avisa que no hay video. No existe un clip propio de la iglesia y un clip de archivo de otra iglesia la mostraría como algo que no es. Lo que se mueve en su lugar es el desplazamiento lento de las fotos grandes al hacer scroll.
- **Muro de baldosas:** el inspector avisa que hay «filas de tarjetas iguales». Es la composición de la hoja (pliego de muestras), con colores rotando y fotos intercaladas. Se dejó así.
- **Movimiento:** la firma es el nombre que se achica un poco al irse la primera pantalla y crece de 0,94 a 1 al llegar el pie (línea de tiempo atada al scroll, con `@supports`). Además: entrada escalonada de títulos y textos por sección, respuesta al pasar el mouse en botones, filas de contacto y baldosas, y el desplazamiento lento de las fotos. Con `prefers-reduced-motion` todo queda quieto y visible.

## Datos a confirmar por Misael

- **Horario de Adolescentes** (sábado por la tarde): figura «a confirmar».
- **Horario de Semillitas (niños):** figura «a confirmar». ¿Es durante la reunión del domingo?
- **Encuentros de Varones y Mujeres:** «un sábado por mes, 20:30». ¿Se agrega qué sábado (por ejemplo, el tercero)?
- **Duración de 1 h 30:** la cuenta «Ahora mismo estamos reunidos» la usa para todas las reuniones.
- **Versículos (RVR1960):** Job 14:7 y 2 Corintios 5:17, copiados del BRIEF. Verificar.
- **Frase de inferencia** en «Renovados.»: «Creemos que eso hace Dios con una vida». No es cita, es la lectura de la iglesia sobre Job 14:7.
- **Textos breves por reunión** («Nos juntamos a orar», «La noche de los jóvenes», «Su propia reunión, por la tarde», etc.): están escritos para la página. Revisar que suenen a la iglesia.
- **«Con la banda»** (Tu primera vez): sale de las fotos. Confirmar que siempre hay banda.
- **Link de invitación** de la baldosa «Invitá»: el texto apunta a `https://elrenuevo.ar`. Ajustar si la dirección final es otra.
- **Open Graph:** la imagen usa ruta relativa (`../../assets/fotos/pulpito-385.jpg`). Al publicar hay que poner la URL absoluta para que WhatsApp la muestre.
- El mapa es un iframe de Google Maps sin clave, en blanco y negro.

## Crítica (references/critique.md)

```
ROUND 1
Seen in one second: EL RENUEVO, de lado a lado.
Idea (one sentence): el nombre y el lema como monumento tipográfico; la página va de «Renovados.» a «…para renovar.».
Live thing: la próxima reunión con la hora de Jujuy + .ics.
Layout words by section: hero=statement / intro=columns / semana=list+panel / foto=full-bleed / renovados=two-column statement / primera vez=staircase / para renovar=tile wall / fotos=zig-zag / contacto=display rows / pie=colour field
Scores: design 7 · usability 7 · creativity 8 · content 8 → 7.3
Caps applied: FAIL presente (covered-text en tablet) → tope 6.0
Top three problems:
1. La palabra «ADOLESCENTES» quedaba tapada por su epígrafe en la baldosa (tablet-page-02): el epígrafe pasó a ser una fila propia de la baldosa.
2. «Cómo llegar» dejaba 730 px vacíos a la derecha (desktop-page-03): se agregó el mapa a la derecha de las filas.
3. En el celular la página medía 549 px de ancho por el h2 de la semana, que heredaba la columna de desktop, y había 10 tamaños de letra: columna corregida y tamaños unificados (5 pasos).

ROUND 2 (final)
Seen in one second: EL RENUEVO; debajo, en verde, cuándo es la próxima reunión.
Idea (one sentence): igual; el lema parte la página en dos y vuelve entero en el pie.
Live thing: la próxima reunión (probada a las 17:48 del martes, 20:40 del martes, 22:00 del domingo y 23:30 del miércoles: los cuatro textos dan bien).
Layout words by section: igual que en la ronda 1, sin repeticiones seguidas.
Scores: design 7.5 · usability 8 · creativity 8 · content 8 → 7.8
Caps applied: ninguno (0 FAIL; 2 WARN defendidos: muro de baldosas y sin video).
Top three problems (most visible first):
1. Semana en desktop (desktop-page-01): las descripciones de cada fila van a 14 px en tinta suave y el panel fijo de la derecha deja aire debajo de los botones. Se lee bien, pero es la parte más chica de la página.
2. Fotos de baja resolución en blanco y negro (desktop-page-01, foto a sangre): el grano lo disimula, pero con fotos nuevas de 2000 px se podría mostrar el azul del telón, que es la luz de la iglesia.
3. En el pie hay dos monumentos seguidos (mail gigante + nombre gigante, desktop-page-03). Cierra el paréntesis, pero un juez podría pedir que se quede solo uno.
```

**Puntaje final: 7,8** (design 7,5 · usability 8 · creativity 8 · content 8).

## Qué sigue flojo

- No hay video propio. Si Renuevo Media tiene un clip corto de alabanza (10 a 15 s, sin cerros), puede entrar como loop mudo en lugar de la foto a sangre.
- Fotos de mayor resolución permitirían sacar el blanco y negro y mostrar el telón azul real.
- La semana en desktop podría tener las filas más grandes (cuerpo a 19 px también en la descripción).
- Faltan los horarios de Adolescentes y Semillitas.
- Inspector: 0 FAIL, 2 WARN (`card-rows`, `no-footage`), a 1440, 768 y 390. Capturas en `.taste-skill/type-only-statement/inspect/`.
