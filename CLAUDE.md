# Papeles al día

Herramienta gratuita para migrantes en Chile: un cuestionario de 5 preguntas que indica el trámite que probablemente corresponde, la lista de documentos, el costo oficial y las fechas para postular.

## Archivos
- `index.html`: la página completa (HTML, CSS y JS en un solo archivo, sin dependencias). Se publica con GitHub Pages desde la rama `main`.

## Datos
- Requisitos y plazos: fichas de SERMIG de residencia temporal y definitiva (serviciomigraciones.cl), revisadas en diciembre de 2026.
- Aranceles: residencia definitiva $142.726; carta de nacionalización $39.742; prórroga de permanencia transitoria US$100; residencia temporal según nacionalidad.
- La prórroga y la definitiva se pueden pedir con no más de 90 días de anticipación al vencimiento.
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
