# Cómo armar el taller del sábado (Casa de Oración)

Checklist para cada taller. Armado el 12/12/2026 con el Taller 4 ("Cantar la oración"). El turno del miércoles está en `COMO_ARMAR_EL_MIERCOLES.md`.

## 1. Orden de prioridad

1. **Bosquejo HTML** para predicar: `sitio/taller-N/index.html`. Usar como plantilla el del taller anterior (fondo oscuro, nav fija, base 22px y 17px en celular).
2. **Placas PPTX**: `sitio/taller-N/casas_de_oracion_taller_N_placas.pptx`.
3. **El resto**: apunte A4 y celular, guía del miércoles, hoja de músicos, hojas de grupo, índice y página de los chicos (`sitio/tN/`), y deploy.

## 2. Bosquejo

- Taller de 30 minutos: intro, 3 puntos con subpuntos a/b, conclusión y llamado. Cada punto termina con una aplicación que se practica esa misma noche.
- Versículos completos en RVR1960, resaltados. Cuando algo es una inferencia (por ejemplo, qué himno cantó Jesús en Mt 26:30), se aclara.
- Griego siempre con la palabra en español: "More → enoikéō".
- Las oraciones de ejemplo son **frases que puede decir todo el grupo** ("Te pedimos sanidad sobre lo imposible"), no pedidos con un nombre propio.

## 3. Placas (REGLA FIJA)

**Una placa por punto y una placa por cada subpunto a/b/c.** Si solo están los puntos, Misael pierde el relato y el orden mientras predica.

Orden: portada con QR → punto 1 → 1a → 1b → punto 2 → 2a → 2b → punto 3 → 3a → 3b → título de la guía que se practica → un bloque por placa (Grupo 1/2/3). En el Taller 4 fueron 14 placas.

- **Placa de subpunto**: arriba en chico "N · Título del punto", la letra grande, el título del subpunto y las citas.
- **Notas**: el contenido de ese bloque en el bosquejo, con las mismas palabras. La aplicación va en las notas del último subpunto del punto.
- **Imágenes**: ChatGPT (modo Work), estilo plano minimalista, 16:9, con la mitad izquierda vacía en azul petróleo `#063847`. Se adjuntan 2 imágenes del taller anterior como referencia y se pide una imagen por mensaje en el mismo chat. **No se reemplazan por dibujos propios.**
- **Proceso**: `placas/placas.html` (cada placa en `#N`) → Chrome headless a PNG de 1920×1080 → PPTX con python-pptx. Los scripts del Taller 4 están en `4_Cantar_la_oracion/scripts/`.

## 4. Práctica del sábado: trabajo en 3 grupos

Propuesta de Misael para el Taller 4. Funciona mejor que los ciclos dirigidos por un solo líder.

| Hora | Momento |
|---|---|
| 21:45 · 5' | Entrada, todos juntos |
| 21:50 · 2' | Nos dividimos en 3 grupos iguales (contamos 1-2-3). Cada grupo tiene un líder de alabanza y un bloque de la guía. |
| 21:52 · 12' | Trabajo en grupo: leer los versículos (3'), elegir UNA frase para todos y prepararla (6'), ensayar y repartir quién lee y quién explica (3') |
| 22:04 · 15' | Puesta en común, 5' por grupo: leen los versículos, explican en una frase, lo hacen, todos se suman y cierran con oraciones cortas |
| 22:19 · 1' | Cierre y ministración |

- **Hoja de grupo** (`sitio/tN/hojas_de_grupo_A4.pdf`): una página por grupo con el bloque, los dos versículos, los pasos con tiempos, las formas posibles, ideas y una línea para "Nuestra frase". Se enlaza en la página de los chicos (QR) y en la sección Práctica del bosquejo.
- **Músicos**: todos los grupos en el mismo tono (Re) para que la banda acompañe sin cambiar. Fondo suave mientras trabajan los grupos.

## 5. Publicación

- `node build_pdfs.mjs <carpeta> <slug> "<título>" <n> <slug-guia> "<título guía>"` genera el apunte y la guía, en A4 y celular.
- Activar la tarjeta del taller en `sitio/index.html` y completar `sitio/tN/index.html`.
- Deploy: ver `COMO_ARMAR_EL_MIERCOLES.md` §4.
- Revisar que `flyers/copys.md` use el mismo título y el mismo enlace de la guía.
