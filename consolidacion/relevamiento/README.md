# Relevamiento de la congregación

Primer paso de la **consolidación**: tener el listado completo de la iglesia para después armar equipos pequeños, agrupados sobre todo por barrio.

- **Planilla (Google Sheets, Drive de Misael):** Relevamiento de la congregación · Iglesia El Renuevo (sin enlace: este repositorio es público)
- **Creada:** 16/12/2026. Ese mismo día ya tenía 43 personas cargadas (16 varones y 27 mujeres).

## Cómo está armada

| Hoja | Para qué | ¿Se escribe ahí? |
|---|---|---|
| **Buscar** (primera pestaña) | Se escribe un apellido o nombre en el recuadro amarillo (B3) y aparecen las coincidencias de Varones + Mujeres, con la hoja y la fila donde está cargada cada persona. No distingue mayúsculas ni tildes y acepta «nombre apellido» o «apellido nombre». Fórmula `LET` + `FILTER` en A6 (envuelta en `ARRAYFORMULA`, si no la columna «¿Dónde está cargado?» no se arma) | Solo el recuadro B3; el resto está bloqueado |
| **Listado completo** | Junta Varones + Mujeres ordenados por apellido; arriba, el total | No: se arma sola y está bloqueada |
| **Varones** | Carga de varones (filas 4 a 503) | Sí |
| **Mujeres** | Carga de mujeres (filas 4 a 503) | Sí |

Sheets no puede sincronizar en las dos direcciones solo con fórmulas, así que cada dato vive en una sola hoja: la de Varones o la de Mujeres. El listado completo se arma con `FILTER` + `SORT` sobre las dos.

## Columnas

| Col. | Campo | Tipo |
|---|---|---|
| A | Apellido | texto |
| B | Nombre | texto |
| C | Fecha de nacimiento | fecha dd/mm/aaaa (aviso si no es una fecha) |
| D | Edad | **automática** (`DATEDIF`), bloqueada |
| E | Celular (WhatsApp) | texto, para que no se pierdan ceros |
| F | Barrio | desplegable con búsqueda: 104 opciones (ver [barrios_perico.md](barrios_perico.md)); acepta otro escrito, con aviso |
| G | Dirección | texto |
| H | Estado civil | desplegable (SOLTERO/A, CASADO/A, EN PAREJA, VIUDO/A, SEPARADO/A; en Mujeres, en femenino) |
| I | ¿Viene con su familia? | desplegable SÍ / NO |
| J | Asiste desde (año) | desplegable 2026 … 2000 y «ANTES DE 2000» |
| K | ¿Bautizado/a? | desplegable SÍ / NO |
| L | ¿Sirve en algún ministerio? ¿Cuál? | texto |
| M | ¿Qué día podría reunirse? | desplegable de **selección múltiple** (LUNES … SÁBADO, CUALQUIER DÍA) |
| N | Observaciones / pedido de oración | texto |

Quedan afuera a propósito el DNI, el mail y la profesión: para armar equipos no hacen falta.

## Reglas automáticas

- **Duplicados:** si el apellido y el nombre coinciden, la fila se pinta de rojo. Se comparan sin distinguir mayúsculas y sacando espacios, entre Varones y Mujeres (formato condicional con `INDIRECT`). En el listado se marca igual.
- **Mayúsculas y formato:** el script [relevamiento_onEdit.gs](relevamiento_onEdit.gs) está instalado en la planilla (Extensiones → Apps Script). Cada vez que se escribe o se pega algo en Varones o Mujeres, pasa el texto a MAYÚSCULAS y devuelve el formato original: Arial 14, negro, sin negrita y con la alineación de cada columna. Es un disparador simple `onEdit`, que no necesita autorización. No corre si alguien cambia el formato sin escribir nada.
- **Protecciones:** títulos, encabezados, la columna Edad y todo el Listado completo solo los puede editar el dueño (pmpeloc@gmail.com).

## Diseño

Barra negra con el título (Montserrat 22), encabezados verde El Renuevo `#5DBE2C` con letra blanca, cuerpo en Arial 14, filas de 42 px y renglones alternados en gris claro. Está pensado para que carguen personas mayores.

## Para editar por la API (Claude)

- La planilla está en locale **es_AR**: en las fórmulas el separador es `;`, y dentro de las matrices `{}` las columnas van con `\`. Con comas da `#ERROR!`.
- La API no expone la selección múltiple ni el estilo «Chip» de los desplegables. La regla de la columna M se edita desde el navegador (Datos → Validación de datos).
- Las ediciones hechas por la API no disparan el script `onEdit`: si se carga algo así, hay que escribirlo ya en mayúsculas.

## Pendientes

1. Decidir si el script también borra los espacios sobrantes y limpiar los apellidos que ya los tienen («ÁVILA », «BEJARANO »).
2. Corregir a JUAN QUIPILDOR, que quedó con el apellido y el nombre invertidos.
3. Compartir la planilla solo con quienes cargan (permiso de edición), no por enlace público.
4. Sumar al desplegable los barrios que la gente nombre y no estén en la lista.
5. Después del relevamiento: armar los equipos pequeños por barrio y por día disponible.
