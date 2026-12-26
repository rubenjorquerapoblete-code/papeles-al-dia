# Lista de tareas: Papeles al día (vencemipermiso.cl)

Actualizar este archivo cada vez que se termine algo. Antes de empezar una tarea, revisar aquí que no esté hecha.

## Hecho (no repetir)

### Investigación
- [x] Ideas de negocio comparadas; elegida: herramienta de trámites migratorios en Chile (ver `docs/plan.md`).
- [x] Demanda en Google Trends para Chile y Perú, y competencia revisada.
- [x] Fichas de SERMIG leídas el 17/12/2026: residencia temporal, definitiva, las 16 subcategorías, prórroga, estampado electrónico, cambio de subcategoría y prórroga de turista. Datos en `docs/subcategorias.json`.
- [x] Regla vigente confirmada: trabajo, estudios y Mercosur se piden solo desde el extranjero; un turista en Chile solo puede pedir reunificación familiar.
- [x] Formularios oficiales buscados: casi todo se hace en línea en el Portal de Trámites Digitales. SERMIG no publica plantilla de declaración jurada de expensas ni de poder.

### Página y dominio
- [x] Cuestionario de 5 preguntas con resultado, lista de documentos, costo y fechas de aviso (`index.html`).
- [x] Formulario Tally `OQPjd8` conectado (correo, autorización, 7 campos ocultos, agradecimiento en español).
- [x] Repositorio GitHub `papeles-al-dia` con GitHub Pages.
- [x] Dominio vencemipermiso.cl comprado en NIC Chile (vence 17/12/2027), DNS en Cloudflare (4 registros A y 1 CNAME, solo DNS), HTTPS activo.
- [x] Logo (`logo.svg`) y aviso definitivo de sitio independiente.

### Google (SEO)
- [x] Palabras clave investigadas (residencia definitiva chile, requisitos, visa de trabajo, visa temporal, visa turista, consulta con ClaveÚnica, visa humanitaria).
- [x] 5 guías principales + 14 guías de subcategorías + 4 guías de trámites + índice `/guias/` + página de servicio `/preparacion-de-tramites/`. Se generan con `python3 tools/guias.py`.
- [x] Título, descripción, canonical, datos estructurados (Article, FAQPage, WebSite), `sitemap.xml` y `robots.txt`.
- [x] Google Search Console: propiedad de dominio verificada con Cloudflare y sitemap enviado (`https://vencemipermiso.cl/sitemap.xml`).

### Parte gratis
- [x] Lista de documentos imprimible o en PDF desde el resultado del cuestionario (botón "Imprimir o guardar en PDF").
- [x] Página `/plantillas/` con 3 modelos propios (no oficiales): declaración jurada de expensas, oferta formal de trabajo con aceptación y declaración de motivos para la prórroga de turista. Con botones para copiar e imprimir.
- [x] Revisor de vigencia `/revisor-vigencia-documentos/`: antecedentes y documentos públicos 60 días, privados 30 días; enlazado desde el resultado del cuestionario, la portada y el pie de las guías.

- [x] Resultado del cuestionario simplificado (18/12/2026): resumen en 3 pasos, lista y fechas plegables, un solo bloque de ayuda. Portada con 4 accesos (guías, plantillas, revisor, ayuda pagada).
- [x] Portada simplificada otra vez (18/12/2026): sin franja gris; título, una frase, etiquetas (Gratis, 1 minuto, Sin registro, Sin ClaveÚnica), aviso de sitio independiente en una línea, cuestionario y 4 accesos.

- [x] Cuestionario con subcategorías nuevas (18/12/2026): Mercosur y embarazo a la vista; temporada, humanitaria, tratamiento médico, jubilado/rentista, inversionista y religioso en "Ver más motivos". Cada una con su resultado, documentos, enlace a su guía y a la ficha oficial. Brasil, Paraguay y Uruguay sumados a la nacionalidad.

- [x] Cuestionario completo (18/12/2026): sumadas en "Ver más motivos" negocios de múltiple entrada, acuerdos internacionales (Working Holiday y TLC) y ex titulares de residencia definitiva, con documentos, nota y enlace a su guía. Quedan fuera a propósito Gendarmería y tribunales (las gestiona la institución).

- [x] Datos completados (18/12/2026): los 5 casos de razones humanitarias (NNA, embarazadas, trata, tráfico, VIF) con quién postula, documentos y notas; "¿puede trabajar?" y prórroga en las subcategorías que faltaban (donde la ficha no lo dice, se indica así). Guías regeneradas.

- [x] Guía `/paso-a-paso-residencia-temporal/` (18/12/2026): 7 pasos desde averiguar el trámite hasta la cédula en el Registro Civil, con plazos de las fichas (pago 180 días, estampado 120 días hábiles + 90 para entrar, cédula 30 días). Enlazada desde el resultado del cuestionario, "Más buscadas" de la portada y el pie de todas las guías. Está en `PASO` dentro de `tools/guias.py`.

- [x] Política de privacidad `/privacidad/` y términos `/terminos/` publicados (19/12/2026): responsable Ruben Jorquera Poblete (persona natural), contacto contacto@vencemipermiso.cl. Están en `PRIVACIDAD` y `TERMINOS` de `tools/guias.py`; enlazados en el pie de la portada y de las guías.
- [x] Correo contacto@vencemipermiso.cl con Email Routing de Cloudflare (19/12/2026), probado.

- [x] Tally `OQPjd8` actualizado por API (19/12/2026): casilla de autorización ampliada (avisos y contacto si pidió ayuda, con baja cuando quiera), texto con enlace a `/privacidad/` debajo, y agradecimiento sin mención a abogados.

- [x] Avisos automáticos por correo (19/12/2026): `tools/avisos.py` + `.github/workflows/avisos.yml`, diario 12:17 UTC (~9:00 Chile). Bienvenida el día siguiente a inscribirse y recordatorios a los 90, 60 y 30 días, solo a quien pidió `interes=aviso`. Envía Brevo desde contacto@vencemipermiso.cl (dominio autenticado: DKIM, DMARC). Muestra probada: llegó a la bandeja principal. Prueba manual: Actions → "Avisos de vencimiento" → Run workflow (casillas "Solo probar" y "muestra"). Bajas: quien responde BAJA se agrega a mano como contacto bloqueado en Brevo (Transaccional); el programa los omite. Los registros de Actions son públicos: nunca imprimir datos personales.

- [x] 3 guías nuevas (19/12/2026), con fichas de SERMIG leídas ese día: `/nacionalidad-chilena/`, `/consultar-estado-solicitud-sermig/` y `/multas-migratorias/` (tabla en UTM con 50% de rebaja). En `tools/guias.py` (lista después de `sub_guias()`). El resultado del cuestionario enlaza a ellas: definitiva → nacionalidad, en trámite → estado, vencido → multas.

- [x] 2 guías más (19/12/2026): `/cedula-de-identidad-extranjeros/` (ficha 3337 de ChileAtiende: 30 días, $4.270, ~20 días hábiles, dura lo mismo que el permiso o 5 años con definitiva) y `/certificado-de-antecedentes-apostillado/` (guía N°4 de SERMIG sobre apostilla y legalización). Enlazadas desde el paso a paso. Con esto, la tarea de más guías SEO queda completa.

### Servicio pagado
- [x] Modelo elegido por defecto: llenado asistido. Revisión de documentos $14.990; preparación completa con videollamada $24.990. Nunca se pide la ClaveÚnica. Precios confirmados por el usuario el 18/12/2026.
- [x] Ocultos del sitio (18/12/2026): botón "Hablar con un abogado" del cuestionario y plan de $24.990. La página `/preparacion-de-tramites/` ahora ofrece solo la revisión de $14.990.

## Pendiente (en orden)

1. [ ] **Indexación:** solicitada el 18/12/2026 para la portada y las 5 guías principales. Ya estaban en Google: portada, residencia temporal, turista a residente y reunificación familiar. Aún no: residencia definitiva ("rastreada, sin indexar") y visa de trabajo ("Google no reconoce esta URL"; está en el sitemap y enlazada desde 28 páginas). **Revisar hacia el 1/1/2027** el informe "Páginas" y volver a inspeccionar esas 2.
2. [ ] **Más herramientas gratis:** simulador de la solicitud (necesita capturas del portal de SERMIG sin datos personales). Poder simple: solo si se confirma que SERMIG acepta trámites por apoderado (las fichas no lo dicen). Carta de patrocinio: descartada, la única que piden las fichas es la de InvestChile y se pide en línea en su sitio.
3. [ ] **Cobro:** elegido link de pago de Mercado Pago, enviado por correo tras confirmar el caso. El usuario crea por ahora solo el de $14.990 (revisión); el de $24.990 queda para después. Inicio de actividades en el SII: ya hecho (confirmado por el usuario el 18/12/2026).
5. [ ] **Revisión legal:** que un abogado revise `/privacidad/` y `/terminos/` cuando se pueda.
6. [ ] **Difusión (en curso, 19/12/2026):** campaña Meta (FB + IG) de $10.000 en total por 3 días, objetivo Tráfico sin píxel (la privacidad dice que no hay herramientas de publicidad), UTM `?utm_source=meta&utm_medium=paid&utm_campaign=avisos-2026-12`. Videos listos (no van al repo): video 1 con IA en vidIQ (studio_a58787e4…, 110 créditos) + tarjeta final; video 2 = grabación del cuestionario real (gratis, sin precios). Página de Facebook creada (tipo Empresa). **Detalle y lo que falta en `docs/campana-meta.md`.** **Al 24/12/2026 no está armada:** hay que hacerlo en una conversación en modo Local en el PC del usuario (necesita su Chrome con Facebook; desde la nube no se puede) y antes descargar los 2 videos a Descargas. Pasos en `docs/traspaso.md`. Meta puede tratarlo como tema social (migración). Meta grupos: 100 correos en Tally.
7. [ ] **Abogados aliados (en pausa, decisión del usuario 18/12/2026):** acordar derivación de casos complejos ($10.000–25.000 por contacto).
9. [ ] **Fase 2 Perú:** carné de extranjería, CPP, cambio de calidad migratoria (tasas Banco de la Nación).

## Datos útiles
- Tally: formulario `OQPjd8`; respuestas en Submissions.
- Correo de contacto: contacto@vencemipermiso.cl (Email Routing de Cloudflare, reenvía al correo del usuario).
- Brevo: clave API `avisos-github` (restringida a emails transaccionales) guardada en GitHub como `BREVO_API_KEY`. **Vence el 19/12/2027** (o tras 90 días sin uso): renovarla antes.
- Cloudflare: zona vencemipermiso.cl, servidores `abdullah.ns.cloudflare.com` y `nataly.ns.cloudflare.com`. No borrar el registro TXT de Google.
- Claves guardadas en la configuración de Claude: Tally (api.tally.so). No hay token de Cloudflare guardado.

## Redes sociales (19-12-2026)
- **Instagram de Papeles al día:** revisar si ya existe y conectarlo a la página de Facebook. Usted solo inicia sesión; Claude prepara textos, imágenes y la programación de publicaciones.

## Revisiones diarias automáticas
Registro corto de cada revisión diaria (tarea programada). La siguiente revisión mira las respuestas de Tally posteriores a la fecha de la última línea.
- 20/12/2026 13:25 UTC: Tally `OQPjd8` con 2 respuestas en total, ambas pruebas del dueño del 17/12 (nadie nuevo). Sitio y las 36 URL del sitemap responden 200. SERMIG sin cambios: ninguna ficha usada fue modificada después del 17/12/2026 (aranceles modificada el 01/12/2026); definitiva $142.726, carta de nacionalización $39.742 y prórroga de transitoria USD 100 siguen iguales; plazo de 90 días y 24 meses sin cambio.
- 21/12/2026 11:15 UTC: Tally `OQPjd8` sigue con 2 respuestas (pruebas del 17/12), nadie nuevo. Sitio y las 36 URL del sitemap responden 200. SERMIG sin cambios: ninguna ficha usada fue modificada después del 17/12/2026 (aranceles 01/12/2026); definitiva $142.726, carta de nacionalización $39.742 y prórroga de transitoria USD 100 siguen iguales.

- 22/12/2026 11:14 UTC: Tally `OQPjd8` sigue con 2 respuestas (pruebas del 17/12), nadie nuevo. Sitio y las 36 URL del sitemap responden 200. SERMIG sin cambios: ninguna ficha usada fue modificada después del 17/12/2026 (aranceles 01/12/2026); definitiva $142.726, carta de nacionalización $39.742 y prórroga de transitoria USD 100 siguen iguales.
- 23/12/2026 11:20 UTC: Tally `OQPjd8` sigue con 2 respuestas (pruebas del 17/12), nadie nuevo. Sitio y las 36 URL del sitemap responden 200. SERMIG sin cambios: ninguna ficha usada fue modificada después del 17/12/2026 (aranceles 01/12/2026); definitiva $142.726, carta de nacionalización $39.742 y prórroga de transitoria USD 100 siguen iguales; 24 meses para la definitiva sin cambio. Nota: el servidor de SERMIG marca varios PDF con fecha 22/12/2026, pero su fecha interna es antigua (2004–2026/10): no cambió el contenido.
- 24/12/2026 11:20 UTC: Tally `OQPjd8` sigue con 2 respuestas (pruebas del 17/12), nadie nuevo. Sitio y las 36 URL del sitemap responden 200. SERMIG sin cambios: en su sitemap solo cambiaron después del 17/12 «estimaciones de extranjeros» (17/12) y «COSOC» (21/12), ninguna usada por el sitio; definitiva $142.726, carta de nacionalización $39.742, prórroga de transitoria USD 100, 24 meses y prórroga «dentro de los últimos 90 días» siguen iguales.
- 25/12/2026 11:15 UTC: Tally `OQPjd8` sigue con 2 respuestas (pruebas del 17/12), nadie nuevo. Sitio y las 36 URL del sitemap responden 200. SERMIG sin cambios: su sitemap no tiene páginas modificadas después del 21/12 (solo noticias, «estimaciones de extranjeros» y «COSOC», ninguna usada por el sitio); definitiva $142.726, carta de nacionalización $39.742, prórroga de transitoria USD 100, 24 meses y 90 días siguen iguales.
- 26/12/2026 11:15 UTC: Tally `OQPjd8` sigue con 2 respuestas (pruebas del 17/12), nadie nuevo. Sitio y las 36 URL del sitemap responden 200. SERMIG sin cambios: su sitemap no tiene páginas modificadas después del 21/12; aranceles (modificada 01/12/2026) con definitiva $142.726, carta de nacionalización $39.742 y prórroga de transitoria USD 100; 24 meses y 90 días siguen iguales.
