# Propuesta C: «Amigos, familia y fe»

Dirección sorteada: **The sentence is the layout** (seed 846519891, hoja en `.taste-skill/sentence-as-layout/SHEET.md`). No se volvió a sortear nada.
Archivos: `index.html`, `estilo.css`, `app.js`. Fotos y logos desde `../../assets/`.

## Idea

En esta página, la frase con la que la iglesia se presenta en Facebook («Un lugar donde se unen amigos, familia y fe») se vuelve la composición. El titular es «AMIGOS, [foto] Y FE»: donde iría la palabra «familia» hay una tira con una foto real de la congregación de pie (`congregacion-360`, con `alt="familia"` para que el lector de pantalla diga la frase completa). La gente de El Renuevo completa la frase. La prueba de la competencia: otra iglesia de Perico no tiene esa frase ni esa foto.

Cada sección repite la gramática a menor escala, con una frase corta y su prueba al lado:
- «Casi todas las noches hay luz en Siria 255» + la semana completa en tabla.
- «Tu primera vez»: tres verbos a tamaño afiche (LLEGÁS / CANTAMOS / LEEMOS), cada uno sobre su foto.
- «¿Quién viene?»: lo vivo (ver abajo).
- «Quiénes somos»: un párrafo con el retrato del pastor como letra capital, más Job 14:7.
- «Renovados para renovar»: el lema cruza sobre la foto del púlpito (la segunda línea se escribe dos veces: en tinta sobre el gris y en claro sobre la foto).
- «Gente de Perico»: copias de fotos tiradas alrededor del titular.
- «Cómo llegar»: frase, foto del cartel y los enlaces (mapa, WhatsApp, invitar a alguien, mails).
- Pie verde con «EL RENUEVO» grande, MCyM, redes y mail.

**Lo vivo:** «¿Quién viene?» tiene seis botones grandes para el pulgar (Vengo solo / Con mis hijos / Soy adolescente / Soy joven / Varón / Mujer). Al tocar uno cambian la frase y la foto, y te dice qué noche es la tuya. Con mis hijos muestra el logo de Semillitas y Soy joven el de Raíces. Sin JavaScript se ve la lista completa de las seis respuestas.

## Decisiones y redibujos

- **Titular en 2 renglones (aritmética):** la frase entera son 41 caracteres y no entra en 2 renglones a tamaño afiche en el celular. El h1 quedó en «Amigos, [foto] y fe» (11 caracteres más la tira) y la frase completa va como apoyo, debajo y en claro. En escritorio va a 13vw (187 px): renglón 1 «AMIGOS,» con la tira que llena el resto, renglón 2 «Y FE». En el celular va a 19vw: «AMIGOS,», después la foto 2:1 a todo el ancho, después «Y FE».
- **Paleta:** grafito del sorteo en sus proporciones (grafito unos dos tercios, secciones gris claro `#e6e7e9` alternadas). El acento es el **verde Renuevo #5DBE2C** y no el naranja. El naranja aparece solo dentro de los logos de Raíces y Semillitas. **Las fotos van en blanco y negro** (un solo tratamiento: grayscale + leve contraste), así que el verde es lo único con color en toda la página: los botones, el botón elegido del selector y el pie. Probé mirando las capturas y el blanco y negro unifica fotos de Telegram muy dispares (luz azul, luz cálida, flash).
- **Tipografía:** Zodiak + Hanken Grotesk, como salió. Zodiak a **100** en escritorio (187 px, se lee bien). En celular y tablet, donde el display baja a 60–75 px, subí a **300** porque el trazo de 100 se perdía. Los títulos de sección van a 300 en tamaño de oración.
- **Tamaños:** cinco en escritorio (14 / 21 / 26 / 64 / 187).
- **Primera pantalla:** wordmark con la R arriba a la izquierda y «Reuniones · WhatsApp» arriba a la derecha (en el celular, solo «WhatsApp»). Debajo de la frase dice qué es: «Iglesia El Renuevo es una iglesia evangélica de barrio en Perico, Jujuy…». Al lado van «Domingos 20:00 · República de Siria 255, Perico» y el botón **Cómo llegar** (mapa).
- **Fotos de baja resolución:** ninguna se muestra a más de ~1,1× su tamaño. En «Tu primera vez» los paneles **no** son fotos a pantalla completa como pedía la hoja (las apaisadas de 1280×576 se habrían estirado 1,5×). Las fotos van enmarcadas a su tamaño, centradas, con el verbo encima. En celular y tablet se usan las verticales.
- **Redibujos de bloque (por reglas de la casa, sin volver a sortear):**
  - Verbos de «Tu primera vez»: no quedan fijos (sticky) sobre la foto. El inspector marca como choque un título fijo que se desliza sobre las fotos.
  - Galería: las copias no tapan las letras del titular (el inspector falla si algo cubre un titular). Van en las esquinas libres: arriba a la derecha y abajo a la izquierda. Al pasar el mouse, la copia se endereza y pasa al frente.
  - Se agregaron títulos donde la hoja decía «sin título» («Quiénes somos», «Cómo llegar», «Tu primera vez»): la regla de la casa pide un título en cada sección.
  - Pie: la hoja pedía el mail como línea gigante. El BRIEF pide «nombre grande», así que el nombre va grande y el mail debajo.
  - Orden: «Quiénes somos» va antes que «Renovados para renovar», para que dos secciones claras no queden pegadas.
- **Movimiento:** la tira de la primera pantalla se abre desde el borde, con un efecto de persiana (1,1 s, la foto baja de 1,12 a 1). Después vienen las entradas escalonadas por sección, los verbos que aparecen, las copias que caen y enderezan, la foto del lema que se desplaza con el scroll, el zoom lento de las fotos de los paneles en escritorio y la respuesta del selector. Todo respeta «reducir movimiento», y el contenido se ve aunque falle el script.
- **Sin video (WARN aceptado):** no hay un clip real de la iglesia, y un video de stock no sería El Renuevo. Si Renuevo Media tiene un clip corto de una reunión, iría como loop mudo en el panel CANTAMOS.

## Datos a confirmar por Misael

- Horario de **Adolescentes** (sábado por la tarde): figura «a confirmar».
- Horario de **Semillitas** (niños): figura «horario a confirmar». ¿Es durante la reunión del domingo?
- Qué sábado del mes son los **Encuentros de Varones y de Mujeres**: figura «la fecha de cada mes, a confirmar».
- Las líneas de qué pasa en cada reunión las escribí yo y hay que revisarlas: «Nos juntamos a orar», «Estudiamos la Biblia juntos», «Para toda la familia, con los chicos», «Empezamos con un tiempo de alabanza, todos juntos».
- Frases que conviene confirmar que suenan a ustedes: «Abrimos a las 20:00; si querés, escribinos antes y te esperamos», «Creemos que Jesús renueva la vida de quien se acerca a Él, y que eso se comparte», «Dios nos renueva, y lo que recibimos lo salimos a compartir».
- **Job 14:7** (RVR1960), copiado tal cual del BRIEF: verificarlo en la Biblia antes de publicar.
- La foto del retrato de «Quiénes somos» es `pulpito-385`, que FOTOS.md describe como «Pastor predicando». Confirmar que es Misael.
- `og:image` usa una ruta relativa. Al publicar en elrenuevo.ar hay que pasarla a URL absoluta para que el link se vea con foto en WhatsApp.
- El enlace «Invitá a alguien» arma un mensaje de WhatsApp que termina en `https://elrenuevo.ar`: revisar el texto.

## Crítica final (formato de critique.md)

```
ROUND 3
Seen in one second: «AMIGOS, [gente de la iglesia] Y FE» enorme; abajo, qué es, domingo 20:00, Siria 255 y el botón verde «Cómo llegar».
Idea (one sentence): la frase de Facebook de la iglesia es la composición; la foto de la congregación ocupa el lugar de «familia».
Live thing: «¿Quién viene?», seis botones que cambian frase, foto y logo (Semillitas / Raíces) con la reunión de cada uno.
Layout words by section: hero=frase con tira / reuniones=frase + tabla a la derecha / primera vez=un verbo por foto / quién viene=selector + foto / quiénes somos=retrato como capital + versículo / lema=titular que cruza sobre la foto / fotos=copias alrededor del titular / cómo llegar=frase, foto, enlaces / pie=nombre a todo lo ancho en verde
Scores: design 8 · usability 8 · creativity 8.5 · content 8 → overall 8.1
Caps applied: ninguno (0 FAIL; único WARN: sin video).
Top three problems:
1. desktop-fold: el renglón «Y FE» queda corto y deja vacía la mitad derecha del segundo renglón; la tira sola en el primero carga el peso a la derecha arriba.
2. desktop-page-02: en «¿Quién viene?» la foto cuadrada termina antes que la columna izquierda en algunas respuestas largas, y el bloque claro se siente largo.
3. tablet-page-01: la tabla de reuniones a 768 px baja a 14 px y se lee chica; la foto de la izquierda queda separada de la tabla.
```

## Qué sigue flojo

- El segundo renglón del titular en escritorio («Y FE») es corto. Una opción para probar: «Y FE» alineado a la derecha, bajo la tira.
- Las fotos de Telegram limitan los tamaños. Con fotos de Renuevo Media en resolución completa, los paneles de «Tu primera vez» podrían ir a pantalla completa como pide la hoja.
- Falta un video real (WARN del inspector).
- Las fotos de `congregacion-406` (lema) y `congregacion-biblia-384` (reuniones) son escenas parecidas. Si hay más fotos, convendría cambiar una.

## Inspector

`inspect.mjs` en 1440 / 768 / 390: **0 FAIL, 1 WARN** (`no-footage`). `lint.mjs`: 0 FAIL, 0 WARN.
Capturas en `.taste-skill/sentence-as-layout/inspect/` (desktop-fold.jpg, mobile-fold.jpg, etc.).
