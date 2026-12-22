# elrenuevo.ar — landing de Iglesia El Renuevo

Estado al 22/12/2026: **Misael eligió la maqueta 1 y aprobó el diseño.** Mandan sobre este archivo:
`docs/superpowers/specs/2026-12-22-sitio-elrenuevo-design.md` y el plan de la entrega 1 en `docs/superpowers/plans/`.
Horarios confirmados: 20:30 todas las noches; niños, domingo 10:00.

Comparador privado (pestañas con las 3 maquetas): https://claude.ai/artifact/6XSLw9MLyin2L3Nms1sEBu
(se publica desde `elegir.html`; republicar con el mismo archivo mantiene el link).

## Qué hay en esta carpeta

| Ruta | Qué es |
|---|---|
| `BRIEF.md` | Datos reales de la iglesia, inventario, versículos RVR1960, tono, lo prohibido inventar. Base de cualquier versión. |
| `chatgpt/propuesta1.jpg` … `propuesta3.jpg` | **Las maquetas vigentes**, hechas por ChatGPT (página completa, escritorio, 2:3). Los PNG originales 2880×4320 están en la misma carpeta pero fuera de git. |
| `elegir.html` | Página comparadora que se publica como artifact privado. |
| `assets/fotos/` | 32 fotos reales de Renuevo Media (Drive), JPG ≤1800 px. Ver `FOTOS.md` (descripción y ★ las mejores). Son de Telegram: máx. 1280 px. |
| `assets/logos/` | Logos El Renuevo R-1…R-6, Raíces, Semillitas. Ver `LOGOS.md`. |
| `assets/fuentes/` | Zodiak (Fontshare) alojada localmente. |
| `propuestas/a-invitacion`, `b-renovados`, `c-amigos-familia-fe` | Primer intento, hecho por Claude con la skill design-taste-frontend. **Misael los rechazó** («no me gustó ninguno, te dije que usaras ChatGPT»). Quedan solo como historial; no retomar. |

## Las 3 maquetas de ChatGPT

Chat de ChatGPT: «Diseño de landing page» (cuenta del Chrome de Misael, modelo 6.3 Astra Alta).
Ahí ChatGPT también guardó **El-Renuevo-Propuesta-1.html** y **El-Renuevo-Propuesta-2.html** (con imágenes y fuentes embebidas). Descargarlos con el botón «Descargar archivo» del chat; por script (`click()`) no bajaron. Si elige la 3, pedirle a ChatGPT su HTML en el mismo chat.

1. **El renuevo que brota**: luminosa, verde lima, brote saliendo de tronco cortado (Job 14:7), fotos en formas orgánicas.
2. **Una luz encendida en Perico**: oscura, cinematográfica, luz azul del escenario, «RENOVADOS PARA RENOVAR» gigante, horarios como reloj LED.
3. **Familia de barrio**: álbum familiar, polaroids, cinta, dibujos a mano, varios colores cálidos.

## Cómo seguir

1. Misael elige (o mezcla).
2. Bajar el HTML de ChatGPT de esa propuesta, guardarlo en `sitio/` y ajustar: versión celular (la maqueta es solo escritorio), fotos desde `assets/fotos` en vez de embebidas, número de WhatsApp, Open Graph con URL absoluta, favicon.
3. Mostrarle la página armada (artifact privado) antes de publicar.
4. Publicar gratis (Netlify o Cloudflare Pages) y apuntar `elrenuevo.ar` desde Cloudflare DNS (ya gestiona el dominio; ver `institucional/mail_dominio_elrenuevo_ar.md`, sin romper los registros MX/DKIM del mail).

## Datos pendientes de Misael

- **Horarios**: bio de Instagram dice martes, jueves y domingo **20:00**; varios flyers recientes dicen **20:30**. Las maquetas usan 20:00 (miércoles y sábado 20:30).
- **Número de WhatsApp** para «Escribinos» (hoy solo está el link del grupo `chat.whatsapp.com/KXWWuFHvLpR8gsYQAJ7REh`).
- Horarios de Adolescentes y de Semillitas; qué sábado del mes son Varones y Mujeres.
- Verificar Job 14:7 (RVR1960) en su Biblia.
- Fotos originales en buena resolución (8–10, incluida la fachada de Siria 255) para reemplazar las de Telegram.

## Notas

- `logos/LOGO-EL RENUEVO-TRANSPARENTE.png` no es transparente (damero dibujado). La tabla de logos del CLAUDE.md raíz no coincide con los archivos: R-4 y R-6 tienen círculo blanco (ver `assets/logos/LOGOS.md`).
- Redes: Instagram y Facebook `@iglesiaelrenuevo.ok`. Lema «Renovados para renovar». Frase de Facebook «Un lugar donde se unen amigos, familia y fe.»
