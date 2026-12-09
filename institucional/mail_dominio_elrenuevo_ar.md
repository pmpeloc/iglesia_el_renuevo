# Correo con el dominio elrenuevo.ar

Configurado el 8 y 9 de diciembre de 2026. **Costo: $0** (todo en planes gratuitos).

## Resumen

| Pieza | Servicio | Plan | Para qué |
|---|---|---|---|
| Dominio `elrenuevo.ar` | DonWeb (cuenta de Misael) | Registro .AR, vence 19/06/2027 | Es el dueño del nombre |
| DNS | Cloudflare (cuenta "Pmpeloc@gmail.com's Account") | Free | Dice a dónde va cada cosa del dominio |
| Recibir mails | Cloudflare Email Routing | Free (hasta 200 direcciones) | Reenvía cada casilla a un Gmail |
| Enviar mails | Brevo (cuenta "Iglesia El Renuevo") | Free (300 mails/día en total) | Servidor SMTP para "Enviar como" en Gmail |

Las casillas **no son buzones propios**: son reenvíos. Los mails quedan guardados en el Gmail de destino.

## Casillas activas

| Dirección | Llega a | Remitente en Brevo |
|---|---|---|
| info@elrenuevo.ar | pmpeloc@gmail.com | Iglesia El Renuevo — verificado |
| pastor@elrenuevo.ar | pmpeloc@gmail.com | Pastor Misael Peloc - Iglesia El Renuevo — verificado |

## Cómo está armado

### DonWeb
- Panel: micuenta.donweb.com → Dominios → elrenuevo.ar → **Nameservers y Zona DNS**.
- Nameservers cargados: `bruce.ns.cloudflare.com` y `gloria.ns.cloudflare.com`.
- Los NS se cambian desde DonWeb, **no hace falta entrar a NIC.ar**.
- No hay zona DNS en DonWeb (todo se administra en Cloudflare). DNSSEC apagado.

### Cloudflare
- Zona `elrenuevo.ar` en la cuenta personal de Misael. No se pudo crear una cuenta separada "Iglesia El Renuevo": el usuario llegó al máximo de cuentas permitidas.
- Email Routing → Routing rules: una regla por casilla, acción "Send to an email".
- Destino verificado: pmpeloc@gmail.com.

Registros DNS:

| Tipo | Nombre | Valor | Origen |
|---|---|---|---|
| MX | @ | route1/route2/route3.mx.cloudflare.net (prioridad 21/26/39) | Email Routing |
| TXT | @ | `v=spf1 include:_spf.mx.cloudflare.net ~all` | Email Routing |
| TXT | cf2024-1._domainkey | DKIM de Cloudflare | Email Routing |
| TXT | @ | `brevo-code:…` | Verificación Brevo |
| CNAME | brevo1._domainkey | b1.elrenuevo-ar.dkim.brevo.com (solo DNS) | DKIM Brevo |
| CNAME | brevo2._domainkey | b2.elrenuevo-ar.dkim.brevo.com (solo DNS) | DKIM Brevo |
| TXT | _dmarc | `v=DMARC1; p=none; rua=mailto:rua@dmarc.brevo.com` | DMARC |

### Brevo
- Configuración → Remitentes, dominio, IP → Dominios: `elrenuevo.ar` **autenticado**.
- Configuración → SMTP y API:
  - Servidor: `smtp-relay.brevo.com`
  - Puerto: `587` (TLS)
  - Usuario: `c77295001@smtp-brevo.com`
  - Contraseña: la **clave SMTP** que genera Misael (no se guarda en este repo).

## Enviar como @elrenuevo.ar desde Gmail

Gmail → Configuración → Ver toda la configuración → **Cuentas e importación** → "Enviar como" → **Agregar otra dirección de correo electrónico**:

1. Nombre visible y dirección (ej. `info@elrenuevo.ar`). Destildar **"Tratar como un alias"**.
2. SMTP `smtp-relay.brevo.com`, puerto `587`, usuario `c77295001@smtp-brevo.com`, contraseña = clave SMTP de Brevo, TLS.
3. Gmail manda un código a la casilla nueva → llega al Gmail por el reenvío → pegarlo.

Después, en "Redactar" se elige la dirección en el campo **De:**. Opcional: marcarla como predeterminada y activar "Responder desde la misma dirección a la que se envió el mensaje".

## Agregar una casilla nueva (ej. jovenes@)

1. Si va a otra persona: Cloudflare → Email Routing → **Destination addresses** → agregar su Gmail (le llega un mail para verificar).
2. Cloudflare → Email Routing → **Routing rules** → Create routing rule → `jovenes` @ elrenuevo.ar → Send to an email → su Gmail.
3. Brevo → Remitentes → **Agregar remitente** con `jovenes@elrenuevo.ar` (se verifica solo porque el dominio está autenticado).
4. Esa persona configura "Enviar como" en su Gmail (puede usar la misma clave SMTP o una propia generada en Brevo).

## Límites a tener en cuenta
- Brevo: 300 mails por día **entre todas las casillas**. No sirve para boletines masivos a toda la congregación.
- Los mails reenviados quedan en el Gmail de destino; si alguien deja el servicio, se cambia el destino en Cloudflare.
- Renovar el dominio en DonWeb antes del **19/06/2027**.
