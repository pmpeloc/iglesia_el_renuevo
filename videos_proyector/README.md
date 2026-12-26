# Videos para el proyector (diciembre 2026)

| Video | Archivo | Largo |
|---|---|---|
| Nueva web, con todas sus secciones | `nueva_web_1920x1080.mp4` | 73,9 s, en loop |
| Bienvenida, con actividades y horarios | `bienvenida_1920x1080.mp4` | 82,3 s, en loop |

16:9, 1920×1080, 30 cuadros por segundo. Terminan en el mismo verde en que empiezan y la música está cortada en
compases enteros: se ponen en repetición y no se nota el salto. Poner **un solo video en repetición**, sin fundido entre vueltas.

## Cambiar un horario

Todo está en `herramientas/armar.py` (los horarios aparecen en la escena de cada red y en la lista `FILAS`). Después:

    python herramientas/armar.py
    cd bienvenida && npx hyperframes check && npx hyperframes render -q high -o ../bienvenida_1920x1080.mp4

**Cuando Semillitas vuelva de vacaciones**, cambiar «De vacaciones por ahora» en los dos lugares, y sacar otra vez
las capturas del sitio (`herramientas/capturar.cjs`), porque el celular del video de la web también lo muestra.

## Música

HoliznaCC0, «Bubbles» (nueva web) y «Projector Screen» (bienvenida), del álbum Public Domain Lofi, Free Music Archive.
Licencia CC0 1.0 (dominio público): se puede proyectar, transmitir y subir a redes, sin pago ni mención obligatoria.
https://freemusicarchive.org/music/holiznacc0/public-domain-lofi/

## Fotos

Hay fotos de chicos, con permiso de los padres para usarlas (dicho por Misael). Esta carpeta no se sube a ningún lado sin su OK.
