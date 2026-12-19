# Semillitas · Red de Niños

Material impreso de la red de niños de Iglesia El Renuevo. Entrega de fin de año: **domingo 20 de diciembre de 2026**.

## Logos (`logos/`)

Copiados del Drive de Misael (carpeta "SEMILLITAS"): `SEMILLITAS.png` (principal), `SEMILLITAS-A.png` (horizontal con personaje), `SEMILLITAS-B.png` (personaje grande).
Paleta: naranja `#F7763B`, durazno `#FDB863`, combinada con el verde `#5DBE2C` de El Renuevo.
Para pedirle diseños a ChatGPT se adjuntan `diplomas_2026/img/semillitas.png` y `diplomas_2026/img/logo_renuevo.png`.

## Piezas por clase

| Clase | Edades | Maestra | Pieza | Carpeta |
|---|---|---|---|---|
| Clase 1 | los más chicos | Ana Cardozo | 3 diplomas de mención especial: Asistencia (Sal 122:1), Textos Bíblicos (Sal 119:11), Compañerismo (1 Jn 4:7) | `diplomas_2026/` |
| Clase 2 | 6 a 9 años | Rebeca Cardozo | Certificado por completar el año escolar 2026 (Lc 2:52 RVR1960) | `certificados_clase2_2026/` |
| Clase 3 | preadolescentes (10 a 12) | Rosita Quipildor | Certificado por completar el año escolar 2026 (1 Ti 4:12 RVR1960) | `certificados_clase3_2026/` |

Las tres piezas llevan las mismas firmas: **Pr. Miguel Peloc · Pra. Miriam Cisnero · Maestra [de la clase]**. El nombre del chico se completa a mano.
Cada carpeta tiene el **PDF A4 horizontal** (para imprimir en tamaño real, calidad alta) y el **PNG de 3600×2400**.

### Estilo por clase

- **Clase 1:** letra burbuja, naranja y verde, con el personaje Semillitas y nenes chiquitos.
- **Clase 2:** ilustración plana con chicos de primaria (mochila, Biblia, avión de papel, lápiz), en turquesa, naranja y verde.
- **Clase 3:** póster juvenil, formas geométricas y trazos de pincel en turquesa oscuro, naranja y verde, con chicos de 11 o 12 años.

## Cómo se hicieron

Todo el diseño, textos incluidos, lo hizo **ChatGPT 6.3 Astra** en la cuenta abierta en el Chrome de Misael, con los dos logos adjuntos. Se le pasan los textos exactos entre comillas, en un solo mensaje sin saltos de línea, y se le pide PDF A4 + PNG 3600×2400. Después se revisa letra por letra lo descargado.

- Clase 2: chat «Diseñar certificado escolar».
- Clase 3: chat «Diseñar certificado imprimible».
- Clase 1: el chat original se borró.

La versión propia anterior de los diplomas (HTML + `build.py`) fue rechazada y quedó en `diplomas_2026/v1_propia/`.

### Cambio de firmas de la Clase 1 (19/12/2026)

ChatGPT había puesto «Miguel Peloc – Pastor · Miriam Cisnero – Pastora · Ruth Ávila – Maestra». Como el chat ya no existía, se corrigió con scripts (`diplomas_2026/cambio_firmas/`):

- `firmas_png.py`: borra los nombres viejos en los PNG y escribe los nuevos en Nunito Bold (`FirmaSig-Bold.ttf`, una instancia de Nunito con otro nombre interno), con el mismo color y centrados bajo cada línea.
- `firmas_pdf.py`: en el PDF reemplaza los tres textos directamente en el contenido de la página. Las redacciones de pymupdf no sirven porque alteran la fuente embebida y cambian el resto del texto.

Los originales con las firmas anteriores quedaron en `diplomas_2026/v2_firmas_viejas/`. `firmas_pdf.py` lee desde ahí; `firmas_png.py` modifica los PNG en su lugar, así que para volver a correrlo primero hay que copiar los originales a `diplomas_2026/`.
