# Papeles al día

Herramienta gratuita para migrantes en Chile: un cuestionario de 5 preguntas que indica el trámite que probablemente corresponde, la lista de documentos, el costo oficial y las fechas para postular.

## Archivos
- Guías SEO, índice `/guias/`, página de servicio `/preparacion-de-tramites/`, `sitemap.xml` y `robots.txt` se generan con `python3 tools/guias.py`. Las 5 guías principales están en `GUIAS` dentro del script; las de subcategorías (`residencia-temporal/<slug>/`) y trámites salen de `docs/subcategorias.json`. Después de editar, vuelve a ejecutar el script; el bloque de guías de la portada (`id="guias"`) se edita a mano.
- `docs/plan.md`: idea, demanda, ingresos y próximos pasos del negocio.
- `index.html`: la página completa (HTML, CSS y JS en un solo archivo, sin dependencias). Se publica con GitHub Pages desde la rama `main`.

## Datos
- Requisitos y plazos: fichas de SERMIG (serviciomigraciones.cl) revisadas el 17/12/2026 (casos humanitarios y "¿puede trabajar?" el 18/12/2026; nacionalidad, etapas de la definitiva, multas y apostilla el 19/12/2026; cédula para extranjeros en ChileAtiende el 19/12/2026, costo $4.270); detalle por subcategoría en `docs/subcategorias.json`.
- Servicio pagado: por ahora solo revisión de documentos $14.990 (link de pago de Mercado Pago enviado por correo). La preparación completa con videollamada ($24.990) y la derivación a abogados están en pausa y ocultas del sitio desde el 18/12/2026. Nunca pedir la ClaveÚnica.
- Aranceles: residencia definitiva $142.726; carta de nacionalización $39.742; prórroga de permanencia transitoria US$100; residencia temporal según nacionalidad.
- La prórroga y la definitiva se pueden pedir con no más de 90 días de anticipación al vencimiento.
- Residencia temporal por trabajo, estudios y Mercosur: solo desde el extranjero. Un turista en Chile solo puede pedir residencia por reunificación familiar o, en casos humanitarios, la residencia para embarazadas o por razones humanitarias (se piden desde Chile). Con oferta de trabajo: permiso de 90 días; al entrar, 45 días para presentar el contrato y obtener la prórroga de 1 año.
- Residencia definitiva: al menos 24 meses con residencia temporal.
- Al cambiar un dato, actualizar la fecha de revisión que se muestra en la página.

## Formulario
- Los botones abren el formulario de Tally `https://tally.so/r/OQPjd8` (constante `FORM_URL` en `index.html`) con campos ocultos: `interes` (aviso, revision, abogado, preparacion), `permiso`, `vence`, `motivo`, `donde`, `pais`, `email`.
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

## Estado y tareas
**Leer siempre `docs/pendientes.md` antes de empezar**: ahí está lo hecho (no repetir) y lo pendiente, en orden. Actualizarlo al terminar cada tarea.

Dominio vencemipermiso.cl: listo (NIC Chile → Cloudflare, 4 A + 1 CNAME en solo DNS, `CNAME` en el repo, HTTPS activo). Google Search Console verificado (dominio) y sitemap enviado.

## Cómo trabajar con el usuario
- Escribe en español. No sabe programar: dar pasos con clics concretos y pedir capturas.
- Lo que requiere su cuenta (pagos, contraseñas, visibilidad del repo) lo hace él. Las claves nunca se piden por chat.

## Memoria entre sesiones (dueño, 19-12-2026)

- Al iniciar cada sesión se cargan solos `docs/decisiones.md` (lo que el dueño ya respondió), el traspaso y la lista de pendientes del dueño. No volver a preguntar lo que ya está respondido ahí.
- Cada respuesta o decisión nueva del dueño se anota en `docs/decisiones.md` con fecha, en el mismo momento.
- Al terminar, un aviso automático pide actualizar el traspaso, los pendientes y la fila del proyecto en `mis-proyectos` si hubo cambios.
- El dueño solo hace lo que exige pagar, poner una contraseña o iniciar sesión. Todo lo demás lo hace Claude.
- **Guardar directo en `main`** (autorizado por el dueño, 19-12-2026): al terminar, Claude sube los cambios a `main` sin pedir Merge. Excepción: lo que se publica en un sitio público o llega a clientes espera la aprobación del dueño en una solicitud de cambio.
- En este proyecto todo lo que llega a `main` se publica en vencemipermiso.cl: cambios a páginas, guías o textos del sitio esperan aprobación; los de `docs/` y `.claude/` pueden ir directo.

## Ver la pantalla y entender videos del dueño (20-12-2026)
- Si el dueño pide revisar algo de su pantalla o un video, no le pidas que lo describa ni lo copie: conecta la carpeta «Proyectos Claude» de su computador (él aprueba la conexión una vez por sesión) y usa las herramientas de `D:\Proyectos Claude\_herramientas` (guía en su `LEEME.md`):
  - `analizar_video.py`: pasa lo que se habla a texto en su idioma original, sin traducir, con la hora de cada frase, y saca imágenes del video.
  - `captura_pantalla.py`: toma una foto de la pantalla para analizarla.
- Si el computador no está conectado, dilo y pide que te envíe la captura o el video.

## Idioma (dueño, 20-12-2026)
- Responder **siempre en español**, en todos los proyectos: mensajes, resúmenes finales, preguntas y avisos.
