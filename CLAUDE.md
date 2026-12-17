# Papeles al día

Herramienta gratuita para migrantes en Chile: un cuestionario de 5 preguntas que indica el trámite que probablemente corresponde, la lista de documentos, el costo oficial y las fechas para postular.

## Archivos
- Guías SEO (`residencia-definitiva/`, `residencia-temporal/`, `visa-de-trabajo-chile/`, `turista-en-chile-cambiar-a-residente/`, `reunificacion-familiar/`), `sitemap.xml` y `robots.txt` se generan con `python3 tools/guias.py`. Para cambiar una guía, edita `GUIAS` en ese archivo y vuelve a ejecutarlo; el bloque de guías de la portada (`id="guias"`) se edita a mano.
- `docs/plan.md`: idea, demanda, ingresos y próximos pasos del negocio.
- `index.html`: la página completa (HTML, CSS y JS en un solo archivo, sin dependencias). Se publica con GitHub Pages desde la rama `main`.

## Datos
- Requisitos y plazos: fichas de SERMIG de residencia temporal y definitiva (serviciomigraciones.cl), revisadas en diciembre de 2026.
- Aranceles: residencia definitiva $142.726; carta de nacionalización $39.742; prórroga de permanencia transitoria US$100; residencia temporal según nacionalidad.
- La prórroga y la definitiva se pueden pedir con no más de 90 días de anticipación al vencimiento.
- Residencia temporal por trabajo, estudios y Mercosur: solo desde el extranjero. Un turista en Chile solo puede pedir residencia por reunificación familiar. Con oferta de trabajo: permiso de 90 días; al entrar, 45 días para presentar el contrato y obtener la prórroga de 1 año.
- Residencia definitiva: al menos 24 meses con residencia temporal.
- Al cambiar un dato, actualizar la fecha de revisión que se muestra en la página.

## Formulario
- Los botones abren el formulario de Tally `https://tally.so/r/OQPjd8` (constante `FORM_URL` en `index.html`) con campos ocultos: `interes` (aviso, revision, abogado), `permiso`, `vence`, `motivo`, `donde`, `pais`, `email`.
- Las respuestas se ven en Tally, en Submissions. No guardar correos ni datos personales en este repositorio.

## Reglas
- No es un sitio del gobierno: no usar nombres, logos ni colores de SERMIG o gob.cl.
- No prometer aprobación de ningún trámite. Remitir siempre a la ficha oficial.
- No pedir RUT, pasaporte ni Clave Única.
- Datos personales: cumplir la Ley 21.719 de protección de datos de Chile.
- Todo el texto en español, simple y cercano.

## Publicación
- GitHub Pages activo desde `main`, carpeta raíz, con dominio propio https://vencemipermiso.cl (antes https://rubenjorquerapoblete-code.github.io/papeles-al-dia/).
- Formulario Tally `OQPjd8` publicado con correo, casilla de autorización, 7 campos ocultos y página de agradecimiento en español.

## Pendiente: dominio vencemipermiso.cl
Comprado en NIC Chile (vence 17/12/2027). El 17/12/2026 se cambiaron los servidores DNS en NIC Chile a `nataly.ns.cloudflare.com` y `abdullah.ns.cloudflare.com`, y el usuario importó en Cloudflare los registros de `dns/vencemipermiso.cl.txt` (comprobar que tengan la nube gris). Zona activa en Cloudflare con los 5 registros (DNS only). El archivo `CNAME` ya está en el repositorio. HTTPS activo (Enforce HTTPS marcado). Siguiente: el punto 4.

1. Cloudflare: la zona `vencemipermiso.cl` ya está creada (plan Free) pero sin registros. Cargar los de `dns/vencemipermiso.cl.txt` con la API (`api.cloudflare.com`, token "Edit zone DNS" solo para esa zona, guardado como network secret), todos con `proxied: false`:
   - 4 registros A en `@`: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - CNAME `www` → `rubenjorquerapoblete-code.github.io`
2. Leer los 2 nameservers de la zona y dárselos al usuario para que, en NIC Chile (Mis dominios → engranaje → Configuración Técnica), cambie a "Servidores DNS" y los agregue.
3. Solo cuando el DNS ya apunte a GitHub (comprobar con `dig vencemipermiso.cl`), agregar el archivo `CNAME` con `vencemipermiso.cl` y pedir al usuario que lo escriba en Settings → Pages → Custom domain y active "Enforce HTTPS". No hacerlo antes: con la redirección de NIC todavía activa, la página quedaría saltando entre las dos direcciones y no cargaría.
4. Después: registrar el dominio en Google Search Console (verificación por archivo HTML), agregar `sitemap.xml` y `robots.txt`.

## Cómo trabajar con el usuario
- Escribe en español. No sabe programar: dar pasos con clics concretos y pedir capturas.
- Lo que requiere su cuenta (pagos, contraseñas, visibilidad del repo) lo hace él. Las claves nunca se piden por chat.
