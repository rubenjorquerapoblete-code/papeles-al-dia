# Genera las guías SEO, sitemap.xml y robots.txt. Uso: python3 tools/guias.py
import json, os, html
BASE = "https://vencemipermiso.cl"
FECHA = "2026-12-17"
FECHA_TXT = "diciembre de 2026"
LOGO = open(os.path.join(os.path.dirname(__file__), "..", "logo.svg")).read().split("\n", 1)[1].rsplit("</svg>", 1)[0]

GUIAS = [
 {"slug": "residencia-definitiva",
  "title": "Residencia definitiva en Chile 2026: requisitos, costo y cómo postular",
  "desc": "Requisitos para la residencia definitiva en Chile: 24 meses con residencia temporal, documentos, costo de $142.726 y cuándo postular. Guía paso a paso.",
  "h1": "Residencia definitiva en Chile: requisitos y cómo postular",
  "lead": "La residencia definitiva te permite vivir en Chile de forma indefinida y hacer cualquier actividad lícita. Aquí tienes los requisitos, los documentos y las fechas, según las fichas del Servicio Nacional de Migraciones (SERMIG).",
  "body": [
   ("¿Quién puede pedir la residencia definitiva?", "<p>Las personas que tienen <b>residencia temporal vigente</b>, cuya subcategoría lo permite, y que han vivido en Chile al menos <b>24 meses (2 años)</b> con ese permiso.</p>"),
   ("¿Cuándo postular?", "<p>Debes postular antes de que venza tu residencia temporal, con <b>no más de 90 días de anticipación</b> a la fecha de vencimiento. Si postulas antes de ese plazo, la solicitud no corresponde todavía; si dejas vencer el permiso, tu situación se complica.</p><p>Usa el <a href=\"/\">cuestionario de Papeles al día</a> para calcular desde qué día puedes postular.</p>"),
   ("Documentos generales", "<ul><li>Certificado de antecedentes de tu país de origen, apostillado o legalizado, traducido si corresponde y vigente (mayores de 18 años).</li><li>Imagen escaneada de la hoja de datos del pasaporte o documento de identidad.</li><li>Imagen escaneada de la cédula de identidad chilena para extranjeros (mayores de 18 años).</li><li>Estampado electrónico de tu residencia temporal (o visa estampada en el pasaporte).</li><li>Fotografía reciente a color, fondo blanco, sin lentes ni gorro, en JPG o PNG.</li></ul>"),
   ("Documentos si trabajas", "<p><b>Trabajador dependiente:</b> contrato de trabajo legalizado ante notario o registrado en el portal de la Dirección del Trabajo, liquidaciones de sueldo, cartola histórica de cotizaciones de tu AFP y certificado de cotizaciones de salud (Fonasa o Isapre).</p><p><b>Trabajador independiente:</b> inicio de actividades en el SII, informe anual de boletas de honorarios, boletas emitidas y carpeta tributaria.</p><p>Si otra persona te mantiene, se pide una declaración jurada de expensas ante notario y los comprobantes de ingresos de esa persona.</p>"),
   ("¿Cuánto cuesta?", "<p>El arancel de la residencia definitiva publicado por SERMIG es de <b>$142.726</b>. Paga solo por los canales oficiales.</p>"),
   ("¿Dónde se hace el trámite?", "<p>En el Portal de Trámites Digitales de SERMIG (tramites.serviciomigraciones.cl), entrando con ClaveÚnica o con la cuenta que creaste para postular. Ahí mismo puedes <b>consultar el estado de tu solicitud</b>.</p>"),
  ],
  "faq": [
   ("¿Cuántos años necesito para la residencia definitiva en Chile?", "Necesitas al menos 24 meses (2 años) con residencia temporal vigente, en una subcategoría que permita pedir la definitiva."),
   ("¿Cuánto cuesta la residencia definitiva en Chile?", "El arancel publicado por SERMIG es de $142.726."),
   ("¿Con cuánta anticipación puedo pedir la residencia definitiva?", "Con no más de 90 días antes del vencimiento de tu residencia temporal."),
   ("¿Cómo consulto mi residencia definitiva con ClaveÚnica?", "Entra al Portal de Trámites Digitales de SERMIG con tu ClaveÚnica y revisa el estado de tu solicitud."),
  ]},
 {"slug": "residencia-temporal",
  "title": "Residencia temporal en Chile 2026: requisitos, prórroga y documentos",
  "desc": "Cómo pedir o prorrogar la residencia temporal (visa temporal) en Chile: requisitos generales, documentos, plazos de 90 días y desde dónde se postula.",
  "h1": "Residencia temporal en Chile: requisitos y prórroga",
  "lead": "La residencia temporal (antes llamada visa temporaria) es el permiso para vivir en Chile por un tiempo limitado. Te explicamos quién la puede pedir, qué documentos necesitas y cómo prorrogarla.",
  "body": [
   ("¿Qué es y cuánto dura?", "<p>Es el permiso que otorga SERMIG a quienes quieren establecerse en Chile por un tiempo limitado. Dura <b>hasta 2 años</b> (los trabajadores de temporada tienen reglas propias) y se puede <b>prorrogar por 2 años</b> de forma sucesiva.</p>"),
   ("¿Desde dónde se pide?", "<p>Por <b>trabajo, estudios o Mercosur</b>, la residencia temporal se pide <b>solo desde el extranjero</b>. La <a href=\"/reunificacion-familiar/\">reunificación familiar</a> se puede pedir estando en Chile o desde afuera. Si estás en Chile como turista, lee <a href=\"/turista-en-chile-cambiar-a-residente/\">qué puedes hacer</a>.</p>"),
   ("Documentos generales", "<ul><li>Pasaporte o documento de identidad escaneado. Si postulas desde el extranjero, pasaporte vigente por al menos un año.</li><li>Certificado de antecedentes penales de tu país (o del país donde viviste los últimos 5 años), con menos de 60 días desde su emisión. Solo mayores de 18 años.</li><li>Fotografía reciente a color, fondo blanco, en JPG o PNG.</li><li>Documentos específicos de tu subcategoría (trabajo, estudios, familia, etc.).</li></ul>"),
   ("Reglas de los documentos", "<ul><li>Todo en PDF.</li><li>Los documentos emitidos en el extranjero deben estar apostillados o legalizados.</li><li>Si no están en español o inglés, necesitan traducción oficial.</li><li>Documentos de entidades privadas: menos de 30 días desde su emisión. Documentos públicos: menos de 60 días.</li></ul>"),
   ("Prórroga de la residencia temporal", "<p>La prórroga se pide en el Portal de Trámites Digitales con <b>no más de 90 días de anticipación</b> al vencimiento. Si ya cumples 24 meses, evalúa pedir directamente la <a href=\"/residencia-definitiva/\">residencia definitiva</a>.</p>"),
   ("¿Desde cuándo cuenta la residencia?", "<p>Si la pediste en Chile, desde el día en que descargas el estampado electrónico. Si la pediste desde el extranjero, tienes 90 días para entrar a Chile y la vigencia cuenta desde tu ingreso.</p>"),
   ("¿Cuánto cuesta?", "<p>El arancel de la residencia temporal depende de tu nacionalidad. Revisa la tabla de aranceles de SERMIG.</p>"),
  ],
  "faq": [
   ("¿Cuánto dura la residencia temporal en Chile?", "Hasta 2 años, y se puede prorrogar por periodos de 2 años."),
   ("¿Puedo pedir la residencia temporal estando en Chile?", "Por trabajo, estudios o Mercosur se pide solo desde el extranjero. La reunificación familiar se puede pedir estando en Chile."),
   ("¿Cuándo pido la prórroga de la residencia temporal?", "Con no más de 90 días de anticipación al vencimiento de tu permiso."),
  ]},
 {"slug": "visa-de-trabajo-chile",
  "title": "Visa de trabajo en Chile 2026: cómo pedirla con oferta laboral",
  "desc": "Cómo obtener la visa de trabajo en Chile (residencia temporal por actividades remuneradas): se pide desde tu país con oferta formal, permiso de 90 días y contrato en 45 días.",
  "h1": "Visa de trabajo en Chile: cómo pedirla",
  "lead": "La visa de trabajo hoy se llama residencia temporal por actividades lícitas remuneradas. Se pide desde tu país, antes de viajar.",
  "body": [
   ("Se pide desde el extranjero", "<p>La residencia temporal por trabajo se solicita <b>solo desde el extranjero</b>, en el Portal de Trámites Digitales de SERMIG. Si ya estás en Chile como turista, no puedes cambiarte a esta residencia sin salir del país. Lee <a href=\"/turista-en-chile-cambiar-a-residente/\">qué hacer si estás como turista</a>.</p>"),
   ("Cómo funciona con una oferta de trabajo", "<ol><li>Consigues una <b>oferta formal de trabajo</b> de una persona o empresa en Chile y la aceptas formalmente.</li><li>Postulas desde tu país. Si te aprueban, recibes un permiso de residencia temporal de <b>90 días</b>.</li><li>Al entrar a Chile tienes <b>45 días</b> para presentar el contrato de trabajo definitivo.</li><li>Con eso obtienes una <b>prórroga de 1 año</b>.</li></ol>"),
   ("Documentos", "<ul><li>Pasaporte vigente por al menos un año.</li><li>Certificado de antecedentes de tu país, apostillado y con menos de 60 días.</li><li>Fotografía reciente a color, fondo blanco.</li><li>Oferta formal de trabajo aceptada.</li></ul>"),
   ("¿Y si pierdo el trabajo?", "<p>Perder el empleo o cambiar de empleador no es por sí solo motivo para quitarte el permiso, salvo en el permiso de 90 días otorgado con la oferta laboral. Tu familia puede pedir residencia como dependiente tuyo.</p>"),
  ],
  "faq": [
   ("¿Puedo pedir la visa de trabajo estando en Chile como turista?", "No. La residencia temporal por trabajo se pide solo desde el extranjero."),
   ("¿Cuánto tiempo tengo para presentar el contrato?", "45 días desde que entras a Chile con el permiso de 90 días."),
  ]},
 {"slug": "turista-en-chile-cambiar-a-residente",
  "title": "Entré a Chile como turista: ¿puedo cambiarme a residente? (2026)",
  "desc": "Si estás en Chile como turista no puedes pedir residencia por trabajo o estudios desde Chile. Solo la reunificación familiar se pide estando aquí. Qué hacer paso a paso.",
  "h1": "Estoy en Chile como turista: ¿puedo quedarme como residente?",
  "lead": "Con la Ley de Migración 21.325, entrar como turista ya no sirve para quedarse a trabajar. Esto es lo que puedes hacer según tu caso.",
  "body": [
   ("La regla general", "<p>Si entraste con permanencia transitoria (turista), <b>no puedes cambiarte a residente por trabajo, estudios ni Mercosur estando en Chile</b>. Esas residencias se piden solo desde el extranjero.</p>"),
   ("La excepción: reunificación familiar", "<p>Si eres cónyuge, conviviente civil, hijo o hija, o padre o madre de una persona <b>chilena</b> o de un <b>residente definitivo</b>, puedes pedir la <a href=\"/reunificacion-familiar/\">residencia temporal por reunificación familiar</a> estando en Chile.</p>"),
   ("Si no tienes familia en Chile", "<ol><li>Revisa cuándo vence tu permiso de turista.</li><li>Sal de Chile antes de esa fecha, para no quedar en situación irregular.</li><li>Postula desde tu país a la residencia temporal que corresponda (por ejemplo, <a href=\"/visa-de-trabajo-chile/\">por trabajo</a>).</li></ol><p>Si necesitas más tiempo como turista, existe la prórroga de permanencia transitoria, con un arancel de US$100.</p>"),
   ("Cuidado con las promesas", "<p>Nadie puede garantizarte que te aprueben un cambio de estatus. Desconfía de quien te cobre por \"arreglar\" tu situación desde Chile o te pida tu ClaveÚnica.</p>"),
  ],
  "faq": [
   ("¿Un turista puede pedir residencia en Chile?", "Solo por reunificación familiar. Por trabajo, estudios o Mercosur hay que postular desde el extranjero."),
   ("¿Qué pasa si se me vence la visa de turista en Chile?", "Quedas en situación migratoria irregular, lo que puede complicar tus futuras solicitudes. Lo recomendable es salir antes del vencimiento o pedir la prórroga de turista."),
  ]},
 {"slug": "reunificacion-familiar",
  "title": "Reunificación familiar en Chile 2026: requisitos y documentos",
  "desc": "Residencia temporal por reunificación familiar en Chile: quiénes pueden pedirla (cónyuge, conviviente civil, hijos, padres), documentos y cómo postular desde Chile o el extranjero.",
  "h1": "Reunificación familiar en Chile: requisitos",
  "lead": "Es la residencia temporal para quienes tienen un vínculo familiar con una persona chilena o con un residente definitivo. Es la única que un turista puede pedir estando en Chile.",
  "body": [
   ("¿Quién puede pedirla?", "<p>Personas extranjeras que sean <b>cónyuge, conviviente civil, hijo o hija, o padre o madre</b> de:</p><ul><li>una persona chilena, o</li><li>una persona extranjera con residencia definitiva en Chile.</li></ul>"),
   ("¿Desde dónde se postula?", "<p>Se puede postular <b>estando en Chile o desde el extranjero</b>, en el Portal de Trámites Digitales de SERMIG.</p>"),
   ("Documentos", "<ul><li>Pasaporte o documento de identidad escaneado.</li><li>Certificado de antecedentes de tu país, apostillado y con menos de 60 días (mayores de 18 años).</li><li>Fotografía reciente a color, fondo blanco.</li><li>Certificado que pruebe el vínculo: matrimonio, acuerdo de unión civil o nacimiento.</li><li>Documento de identidad de tu familiar chileno o residente definitivo.</li></ul><p>Los certificados extranjeros deben estar apostillados y, si no están en español o inglés, traducidos.</p>"),
   ("¿Cuánto cuesta?", "<p>Es una residencia temporal: el arancel depende de tu nacionalidad según la tabla de SERMIG.</p>"),
  ],
  "faq": [
   ("¿Puedo pedir reunificación familiar si entré como turista?", "Sí. Es la residencia que se puede pedir estando en Chile como turista."),
   ("¿Qué familiares califican para la reunificación familiar en Chile?", "Cónyuge, conviviente civil, hijos e hijas, y padres o madres de una persona chilena o de un residente definitivo."),
  ]},
]

CSS = """:root{color-scheme:light dark;--bg:light-dark(#fff,#0b0b0b);--ink:light-dark(#0b0b0b,#f2f2f2);--mint:#b8f5d0;--line:light-dark(#d9d9d9,#333);--soft:light-dark(#f4f4f4,#171717)}
*{box-sizing:border-box}main,footer{overflow-wrap:anywhere}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Inter,system-ui,sans-serif}
a{color:inherit}h1,h2{font-family:"Space Grotesk",Inter,sans-serif;line-height:1.1}h1{font-size:clamp(30px,5vw,44px);margin:0 0 .4em}h2{font-size:24px;margin:1.6em 0 .4em}
.wrap{max-width:760px;margin:0 auto;padding:0 max(5vw,16px)}.top{border-bottom:1px solid var(--line);padding:12px 0}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none}.brand svg{width:40px;height:40px}.brand b{font-family:"Space Grotesk",sans-serif;font-size:20px;display:block;line-height:1.1}.brand small{font-size:13px;opacity:.75}
.notice{background:var(--soft);font-size:14px;padding:10px 0}.lead{font-size:19px}.meta{font-size:14px;opacity:.7}
.cta{background:var(--mint);color:#0b0b0b;border-radius:16px;padding:20px;margin:28px 0}.cta a{display:inline-block;background:#0b0b0b;color:#fff;text-decoration:none;font-weight:600;padding:12px 20px;border-radius:12px;margin-top:8px}
details{border-bottom:1px solid var(--line);padding:12px 0}summary{font-weight:600;cursor:pointer}
.btn{display:inline-block;background:#0b0b0b;color:#fff;text-decoration:none;font-weight:600;padding:12px 20px;border-radius:12px}
footer{border-top:1px solid var(--line);margin-top:48px;padding:24px 0;font-size:14px}footer ul{padding-left:18px}"""

def header():
    return f'''<header class="top"><div class="wrap"><a class="brand" href="/" aria-label="Papeles al día, inicio"><svg viewBox="0 0 64 64" aria-hidden="true">{LOGO}</svg><span><b>Papeles al día</b><small>Trámites migratorios en Chile</small></span></a></div></header>
<div class="notice"><div class="wrap"><b>Información independiente.</b> No somos SERMIG ni un sitio del gobierno. Los trámites oficiales se hacen solo en serviciomigraciones.cl. Confirma siempre los requisitos en la ficha oficial.</div></div>'''

def links(actual):
    return "".join(f'<li><a href="/{g["slug"]}/">{html.escape(g["h1"])}</a></li>' for g in GUIAS[:5] if g["slug"] != actual)

def pagina(g):
    url = f'{BASE}/{g["slug"]}/'
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in g["faq"]]}
    art = {"@context":"https://schema.org","@type":"Article","headline":g["h1"],"description":g["desc"],"dateModified":FECHA,"inLanguage":"es-CL","mainEntityOfPage":url,"publisher":{"@type":"Organization","name":"Papeles al día","url":BASE+"/"}}
    secs = "".join(f"<h2>{h}</h2>{b}" for h,b in g["body"])
    faqs = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q,a in g["faq"])
    return f'''<!DOCTYPE html>
<html lang="es-CL">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(g["title"])}</title>
<meta name="description" content="{html.escape(g["desc"])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{html.escape(g["title"])}"><meta property="og:description" content="{html.escape(g["desc"])}"><meta property="og:url" content="{url}"><meta property="og:locale" content="es_CL">
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Space+Grotesk:wght@700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(art, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq, ensure_ascii=False)}</script>
</head>
<body>
{header()}
<main class="wrap">
<p class="meta"><a href="/">Inicio</a> › Guías</p>
<h1>{html.escape(g["h1"])}</h1>
<p class="lead">{g["lead"]}</p>
<p class="meta">Revisado en {FECHA_TXT} con las fichas del Servicio Nacional de Migraciones.</p>
<div class="cta"><b>¿No sabes qué trámite te toca?</b><br>Responde 5 preguntas y te mostramos tu trámite, la lista de documentos y desde qué fecha puedes postular.<br><a href="/">Hacer el cuestionario gratis</a></div>
{secs}
<h2>Preguntas frecuentes</h2>
{faqs}
<div class="cta"><b>Que no se te venza el permiso.</b><br>Te avisamos por correo 90, 60 y 30 días antes del vencimiento. Gratis.<br><a href="/">Calcular mis fechas</a></div>
</main>
<div class="cta"><b>¿Quieres que te ayudemos a prepararlo?</b><br>Revisamos tus documentos y te acompañamos a llenar la solicitud. Nunca pedimos tu ClaveÚnica.<br><a href="/preparacion-de-tramites/">Ver planes</a></div>
<footer><div class="wrap"><b>Guías principales</b><ul>{links(g["slug"])}</ul><p><a href="/guias/">Ver todas las guías</a> · <a href="/paso-a-paso-residencia-temporal/">Paso a paso hasta la cédula</a> · <a href="/plantillas/">Plantillas gratis</a> · <a href="/revisor-vigencia-documentos/">Revisor de vigencia</a></p><p>Esta guía es orientativa y no reemplaza la información oficial de serviciomigraciones.cl ni la asesoría de un abogado.</p></div></footer>
</body>
</html>
'''


# ---------- Subcategorías y trámites (datos en docs/subcategorias.json) ----------
DATA = json.load(open(os.path.join(os.path.dirname(__file__), "..", "docs", "subcategorias.json")))
YA = {"reunificacion-familiar": "/reunificacion-familiar/", "actividades-remuneradas": "/visa-de-trabajo-chile/"}
TRAM_SLUG = {"prorroga": "prorroga-residencia-temporal", "estampado": "estampado-electronico", "cambio-subcategoria": "cambio-de-subcategoria", "prorroga-turista": "prorroga-visa-turista-chile"}
TITULOS_SUB = {
 "estudiantes": "Visa de estudiante en Chile 2026: requisitos y documentos",
 "trabajadores-de-temporada": "Visa de trabajador de temporada en Chile: requisitos",
 "custodia-de-gendarmeria": "Residencia temporal para personas bajo custodia de Gendarmería",
 "tribunales-de-justicia": "Residencia temporal por orden de un tribunal en Chile",
 "razones-humanitarias": "Visa humanitaria en Chile 2026: quién puede pedirla",
 "acuerdos-internacionales": "Residencia por acuerdos internacionales en Chile (TLC, APEC)",
 "religiosos": "Visa para religiosos en Chile: requisitos y documentos",
 "tratamiento-medico": "Residencia temporal por tratamiento médico en Chile",
 "jubilados-y-rentistas": "Visa de jubilado o rentista en Chile 2026: requisitos",
 "ex-titulares-residencia-definitiva": "Volver a Chile si perdiste la residencia definitiva",
 "inversionistas": "Visa de inversionista en Chile 2026: requisitos",
 "negocios": "Visa de negocios de múltiple entrada en Chile",
 "reciprocidad-internacional": "Visa Mercosur en Chile 2026: requisitos y documentos",
 "embarazadas": "Residencia temporal para mujeres embarazadas en Chile",
}
def corta(t, n):
    t = t.strip()
    if len(t) <= n: return t
    return t[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"
def ul(xs): return "<ul>" + "".join(f"<li>{html.escape(x)}</li>" for x in xs) + "</ul>" if xs else ""
def sub_guias():
    out = []
    for x in DATA["subcategorias"]:
        if x["slug"] in YA: continue
        body = [("¿Para quién es?", f"<p>{html.escape(x['para_quien'])}</p>"),
                ("¿Desde dónde se postula?", f"<p>{html.escape(x['donde_postular'])}</p>")]
        if x["documentos"]: body.append(("Documentos que pide SERMIG", ul(x["documentos"])))
        for c in x.get("casos", []):
            h = f"<p><b>Para quién:</b> {html.escape(c['para_quien'])}</p><p><b>Quién postula:</b> {html.escape(c['quien_postula'])}</p>"
            if c["documentos"]: h += "<p><b>Documentos:</b></p>" + ul(c["documentos"])
            if c["notas"]: h += ul(c["notas"])
            h += f'<p><a href="{html.escape(c["url"])}" rel="nofollow">Ficha oficial: {html.escape(c["nombre"])}</a></p>'
            body.append((c["nombre"], h))
        if x.get("duracion_y_prorroga"): body.append(("Duración y prórroga", f"<p>{html.escape(x['duracion_y_prorroga'])}</p>"))
        if x.get("puede_trabajar"): body.append(("¿Puedo trabajar?", f"<p>{html.escape(x['puede_trabajar'])}</p>"))
        if x["notas"]: body.append(("Datos importantes", ul(x["notas"])))
        body.append(("Fuente oficial", f'<p>Ficha de SERMIG: <a href="{html.escape(x["url"])}" rel="nofollow">{html.escape(x["nombre"])}</a>. Revisa ahí los requisitos antes de postular.</p>'))
        t = TITULOS_SUB.get(x["slug"], x["nombre"] + " en Chile: requisitos")
        out.append({"slug": "residencia-temporal/" + x["slug"], "title": t, "h1": x["nombre"],
            "desc": corta(x["para_quien"], 110) + " Requisitos, documentos y desde dónde postular.",
            "lead": "Subcategoría de residencia temporal. Resumen de la ficha oficial de SERMIG: quién puede pedirla, desde dónde y qué documentos necesitas.",
            "body": body,
            "faq": [(f"¿Desde dónde se pide la residencia por {x['nombre'].lower()}?", x["donde_postular"])] + ([("¿Qué documentos necesito?", "; ".join(d.rstrip(".") for d in x["documentos"][:4]) + ".")] if x["documentos"] else [])})
    for t in DATA["tramites"]:
        body = [("Resumen", f"<p>{html.escape(t['resumen'])}</p>")]
        if t["pasos"]: body.append(("Paso a paso", "<ol>" + "".join(f"<li>{html.escape(p)}</li>" for p in t["pasos"]) + "</ol>"))
        if t["notas"]: body.append(("Datos importantes", ul(t["notas"])))
        body.append(("Fuente oficial", f'<p>Ficha de SERMIG: <a href="{html.escape(t["url"])}" rel="nofollow">{html.escape(t["nombre"])}</a>.</p>'))
        out.append({"slug": TRAM_SLUG.get(t["slug"], t["slug"]), "title": t["nombre"] + " en Chile 2026: paso a paso", "h1": t["nombre"] + ": paso a paso",
            "desc": corta(t["resumen"], 150), "lead": t["resumen"], "body": body, "faq": [(f"¿Cómo se hace la {t['nombre'].lower()}?", " ".join(t["pasos"][:3]) or t["resumen"])]})
    return out
GUIAS += sub_guias()

SERVICIO = {"slug": "preparacion-de-tramites", "title": "Preparación de trámites migratorios en Chile | Papeles al día",
 "h1": "Te ayudamos a preparar tu trámite migratorio",
 "desc": "Revisión de documentos y llenado asistido de tu solicitud a SERMIG: dejamos todo listo y te acompañamos por videollamada mientras postulas. Nunca pedimos tu ClaveÚnica.",
 "lead": "Postular sin errores ahorra meses. Revisamos tus documentos, preparamos cada respuesta de tu solicitud y te acompañamos mientras tú la envías.",
 "body": [
  ("Planes", '<ul><li><b>Revisión de documentos — $14.990.</b> Revisamos que tus documentos cumplan las reglas de SERMIG (vigencia, apostilla, traducción, formato PDF) y te decimos qué falta.</li><li><b>Preparación completa con acompañamiento — $24.990.</b> Incluye la revisión, te entregamos cada respuesta de la solicitud lista para copiar y te acompañamos por videollamada mientras la envías.</li></ul><p>Los precios no incluyen el arancel oficial de SERMIG, que se paga solo por los canales oficiales.</p><p><a class="btn" href="https://tally.so/r/OQPjd8?interes=preparacion">Quiero que me ayuden</a></p>'),
  ("Cómo funciona", "<ol><li>Haces el cuestionario y dejas tus datos.</li><li>Te escribimos por correo para confirmar tu caso y el plan.</li><li>Nos envías los documentos (PDF) por un canal seguro.</li><li>Te devolvemos la revisión y las respuestas preparadas.</li><li>En una videollamada, tú entras al portal con tu ClaveÚnica y envías la solicitud con nuestra guía.</li></ol>"),
  ("Lo que nunca hacemos", "<ul><li>No pedimos tu ClaveÚnica ni tus contraseñas: son personales.</li><li>No prometemos aprobación: la decisión es solo de SERMIG.</li><li>No cobramos aranceles oficiales ni “aceleramos” trámites.</li><li>Para casos con rechazo, expulsión o permiso vencido te derivamos a un abogado.</li></ul>"),
 ],
 "faq": [("¿Necesitan mi ClaveÚnica?", "No. Tú envías la solicitud con tu propia ClaveÚnica; nosotros preparamos todo y te acompañamos."),
         ("¿El precio incluye el arancel de SERMIG?", "No. El arancel oficial se paga directamente a SERMIG.")]}


def plantilla(id_, titulo, para, texto, nota):
    return (titulo, f'<p>{para}</p><textarea id="{id_}" rows="14" style="width:100%;font:15px/1.5 Inter,sans-serif;padding:12px;border-radius:12px;border:1px solid var(--line);background:var(--soft);color:var(--ink)">{html.escape(texto)}</textarea><p><button class="btn" type="button" data-copy="{id_}">Copiar texto</button> <button class="btn" type="button" data-print="{id_}" style="background:var(--soft);color:var(--ink)">Imprimir</button></p><p class="meta">{nota}</p>')
PLANTILLAS = {"slug": "plantillas", "title": "Plantillas gratis para trámites migratorios en Chile | Papeles al día",
 "h1": "Plantillas gratis para tus trámites migratorios",
 "desc": "Modelos gratis de declaración jurada de expensas, carta de oferta de trabajo y declaración de motivos para la prórroga de turista en Chile. Copia, completa e imprime.",
 "lead": "Modelos para copiar, completar e imprimir. <b>Son plantillas propias de Papeles al día, no formularios oficiales:</b> SERMIG no publica modelos de estos documentos. Revisa siempre lo que pide la ficha de tu trámite.",
 "body": [
  plantilla("expensas", "Declaración jurada de expensas",
   "La pide SERMIG cuando otra persona te mantiene económicamente, por ejemplo en reunificación familiar o en la residencia definitiva. Según SERMIG, debe estar <b>firmada ante notario y autorizada con firma electrónica avanzada</b>.",
   "DECLARACIÓN JURADA DE EXPENSAS\n\nYo, [NOMBRE COMPLETO DEL SOSTENEDOR], de nacionalidad [NACIONALIDAD], cédula de identidad o pasaporte N° [NÚMERO], con domicilio en [DIRECCIÓN, COMUNA, CIUDAD], declaro bajo juramento que me hago cargo de los gastos de manutención —alimentación, vivienda, salud y educación— de [NOMBRE COMPLETO DE LA PERSONA], de nacionalidad [NACIONALIDAD], pasaporte N° [NÚMERO], quien es mi [PARENTESCO: cónyuge / hijo / hija / madre / padre / conviviente civil], durante su residencia en Chile.\n\nMis ingresos provienen de [ACTIVIDAD: trabajo dependiente / independiente / pensión / otro] y ascienden a un monto mensual aproximado de $[MONTO]. Adjunto los documentos que acreditan mis ingresos.\n\nFormulo esta declaración para ser presentada ante el Servicio Nacional de Migraciones.\n\n[CIUDAD], [FECHA]\n\n\n______________________________\n[NOMBRE Y FIRMA DEL SOSTENEDOR]",
   "Completa todo lo que está entre corchetes. Adjunta los comprobantes de ingresos del sostenedor que pide la ficha (liquidaciones, cotizaciones, boletas o pensión)."),
  plantilla("oferta", "Carta de oferta formal de trabajo",
   "Para la residencia temporal por actividades remuneradas, SERMIG pide una <b>oferta formal de trabajo</b> de una persona o empresa en Chile, <b>aceptada formalmente</b> por ti. Este modelo lo firma el empleador y luego tú.",
   "OFERTA FORMAL DE TRABAJO\n\n[CIUDAD], [FECHA]\n\nEl empleador [NOMBRE O RAZÓN SOCIAL], RUT [RUT DEL EMPLEADOR], con domicilio en [DIRECCIÓN], representado por [NOMBRE DEL REPRESENTANTE], RUT [RUT], ofrece trabajo a:\n\n[NOMBRE COMPLETO DEL TRABAJADOR], de nacionalidad [NACIONALIDAD], pasaporte N° [NÚMERO].\n\nCargo: [CARGO]\nFunciones principales: [FUNCIONES]\nLugar de trabajo: [DIRECCIÓN, COMUNA]\nJornada: [HORAS SEMANALES]\nRemuneración bruta mensual: $[MONTO]\nTipo de contrato: [PLAZO FIJO / INDEFINIDO]\nFecha estimada de inicio: [FECHA]\n\nEsta oferta queda sujeta a que el trabajador obtenga el permiso de residencia correspondiente.\n\n\n______________________________\n[FIRMA Y NOMBRE DEL EMPLEADOR O REPRESENTANTE]\n\n\nACEPTACIÓN\n\nYo, [NOMBRE COMPLETO DEL TRABAJADOR], acepto formalmente la oferta de trabajo descrita.\n\n[CIUDAD], [FECHA]\n\n______________________________\n[FIRMA DEL TRABAJADOR]",
   "Recuerda: con esta oferta se otorga un permiso de 90 días. Al entrar a Chile tienes 45 días para presentar el contrato definitivo."),
  plantilla("motivos", "Declaración de motivos para la prórroga de turista",
   "Para la prórroga de permanencia transitoria SERMIG pide, entre otros, una <b>declaración escrita de los motivos</b> por los que necesitas quedarte más tiempo y acreditar medios de subsistencia.",
   "DECLARACIÓN DE MOTIVOS\nSolicitud de prórroga de permanencia transitoria\n\nYo, [NOMBRE COMPLETO], de nacionalidad [NACIONALIDAD], pasaporte N° [NÚMERO], ingresé a Chile el [FECHA DE INGRESO] en calidad de turista.\n\nSolicito la prórroga de mi permanencia transitoria por los siguientes motivos:\n[EXPLICA EN 2 O 3 FRASES POR QUÉ NECESITAS MÁS TIEMPO: por ejemplo, visita familiar, tratamiento médico, retraso de un vuelo]\n\nDurante mi estadía cuento con medios para mantenerme: [EXPLICA: ahorros, tarjeta, apoyo de un familiar], y me alojo en [DIRECCIÓN].\n\nMe comprometo a salir de Chile antes del término de la prórroga.\n\n[CIUDAD], [FECHA]\n\n______________________________\n[FIRMA]",
   "La prórroga de turista se otorga una sola vez, por hasta 90 días, y cuesta US$100. No sirve para cambiarte a residente."),
  ("¿Necesitas que alguien las revise?", '<p>Revisamos tus documentos y plantillas completadas antes de que las envíes: <a href="/preparacion-de-tramites/">ver planes</a>.</p>'),
 ],
 "faq": [("¿Estas plantillas son oficiales?", "No. Son modelos propios de Papeles al día. SERMIG no publica modelos de declaración jurada de expensas ni de oferta de trabajo."),
         ("¿La declaración jurada de expensas debe ir ante notario?", "Sí. Según SERMIG debe estar firmada ante notario y autorizada con firma electrónica avanzada.")]}
JS_PLANT = """<script>document.addEventListener('click',e=>{const c=e.target.closest('[data-copy]'),p=e.target.closest('[data-print]');
if(c){const t=document.getElementById(c.dataset.copy);navigator.clipboard.writeText(t.value).then(()=>{c.textContent='¡Copiado!';setTimeout(()=>c.textContent='Copiar texto',1500)},()=>{t.select()})}
if(p){const t=document.getElementById(p.dataset.print).value,w=window.open('');if(!w)return;w.document.write('<pre style="font:15px/1.6 serif;white-space:pre-wrap;margin:40px">'+t.replace(/[&<]/g,x=>x=='&'?'&amp;':'&lt;')+'</pre>');w.document.close();w.print()}})</script>"""


REVISOR = {"slug": "revisor-vigencia-documentos", "title": "¿Mi certificado de antecedentes sigue vigente para SERMIG? Revisor gratis",
 "h1": "Revisor de vigencia de documentos",
 "desc": "Calcula gratis si tu certificado de antecedentes o tus documentos siguen vigentes para SERMIG: 60 días para documentos públicos y antecedentes, 30 días para privados.",
 "lead": "Escribe la fecha de emisión de tu documento y te decimos si todavía sirve para postular en SERMIG y hasta qué día.",
 "body": [
  ("Revisa tu documento", """<div class="cta" style="margin-top:0"><label for="rv-tipo"><b>¿Qué documento es?</b></label><br>
<select id="rv-tipo" style="font:inherit;width:100%;min-height:46px;margin:6px 0 12px;border-radius:10px;border:2px solid #0b0b0b;padding:8px">
<option value="60">Certificado de antecedentes penales (60 días)</option>
<option value="60p">Otro documento de una institución pública: certificado de nacimiento, matrimonio, cotizaciones… (60 días)</option>
<option value="30">Documento de una entidad privada: carta del empleador, banco, Isapre… (30 días)</option>
</select>
<label for="rv-emision"><b>Fecha de emisión</b> (la que aparece impresa en el documento)</label><br>
<input type="date" id="rv-emision" style="font:inherit;width:100%;min-height:46px;margin:6px 0 12px;border-radius:10px;border:2px solid #0b0b0b;padding:8px">
<label for="rv-post"><b>¿Cuándo vas a postular?</b></label><br>
<input type="date" id="rv-post" style="font:inherit;width:100%;min-height:46px;margin:6px 0 12px;border-radius:10px;border:2px solid #0b0b0b;padding:8px">
<button class="btn" type="button" id="rv-btn">Revisar</button>
<p id="rv-out" role="status" style="font-weight:600;margin:14px 0 0"></p></div>"""),
  ("La regla de SERMIG", "<ul><li><b>Certificado de antecedentes penales</b> del país de origen: vigencia no superior a <b>60 días</b> desde su emisión. Solo para mayores de 18 años.</li><li><b>Documentos de instituciones públicas</b>: se adjuntan dentro de <b>60 días</b> desde su emisión, salvo que el documento indique otra vigencia.</li><li><b>Documentos de entidades privadas</b>: dentro de <b>30 días</b> desde su emisión.</li><li>Los documentos emitidos en el extranjero deben estar <b>apostillados o legalizados</b>, y traducidos si no están en español o inglés.</li></ul><p>SERMIG también puede pedir que tus documentos sigan vigentes cuando revisa tu solicitud. Si se demora, ten a mano la forma de pedir uno nuevo.</p>"),
  ("Consejo", "<p>Pide el certificado de antecedentes de último, cuando ya tengas listo todo lo demás. Así no se vence mientras juntas el resto. Si lo pides en tu país y lo tienes que apostillar, calcula también ese tiempo.</p>"),
 ],
 "faq": [("¿Cuántos días dura el certificado de antecedentes para SERMIG?", "60 días desde la fecha de emisión."),
         ("¿Cuánto duran los documentos privados para SERMIG?", "30 días desde su emisión. Los documentos públicos, 60 días, salvo que indiquen otra vigencia.")]}
JS_REV = """<script>{const $=i=>document.getElementById(i),f=d=>d.toLocaleDateString('es-CL',{day:'numeric',month:'long',year:'numeric'}),P=s=>{const[a,b,c]=s.split('-').map(Number);return new Date(a,b-1,c)};
const t=new Date();$('rv-post').value=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0');
$('rv-btn').addEventListener('click',()=>{const o=$('rv-out');if(!$('rv-emision').value){o.textContent='Escribe la fecha de emisión.';return}
const n=parseInt($('rv-tipo').value),e=P($('rv-emision').value),p=P($('rv-post').value||$('rv-emision').value),lim=new Date(e);lim.setDate(lim.getDate()+n);
const usado=Math.round((p-e)/864e5),quedan=Math.round((lim-p)/864e5);
if(usado<0){o.textContent='La fecha de postulación es anterior a la emisión. Revisa las fechas.';return}
o.textContent=quedan>=0?`Sirve: al postular tendrá ${usado} días. Vale hasta el ${f(lim)}${quedan===0?' (hoy es el último día: postula hoy)':quedan<=10?` (te quedan solo ${quedan} días, postula pronto)`:` (te quedan ${quedan} días)`}.`:`Ya no sirve: venció el ${f(lim)}. Pide uno nuevo antes de postular.`;
o.style.color=quedan<0?'#b3261e':quedan<=10?'#8a5a00':'#0b6b3a'})}</script>"""

PASO = {"slug": "paso-a-paso-residencia-temporal", "title": "Residencia temporal en Chile paso a paso: de los documentos a la cédula",
 "h1": "Paso a paso: de los documentos a tu cédula",
 "desc": "Las 7 etapas de la residencia temporal en Chile: juntar documentos, postular en SERMIG, pagar, descargar el estampado electrónico y pedir la cédula en el Registro Civil.",
 "lead": "El camino completo de la residencia temporal, en 7 pasos y en orden. Cada paso dice qué hacer, en qué plazo y dónde.",
 "body": [
  ("1. Averigua qué trámite te toca", '<p>Depende de tu permiso actual, tu motivo y si estás dentro o fuera de Chile. Por ley, la residencia temporal por trabajo, estudios o Mercosur se pide <b>desde el extranjero</b>. Un turista en Chile solo puede pedir desde aquí la reunificación familiar o, en casos humanitarios, la residencia para embarazadas o por razones humanitarias.</p><p><a class="btn" href="/">Hacer el cuestionario (1 minuto)</a></p>'),
  ("2. Junta tus documentos", '<p>Cada subcategoría pide documentos propios, pero casi todas comparten estas reglas de SERMIG:</p><ul><li><b>Pasaporte</b> vigente por al menos un año si postulas desde el extranjero.</li><li><b>Certificado de antecedentes</b> de tu país (mayores de 18 años), con no más de <b>60 días</b> desde su emisión.</li><li>Documentos de <b>instituciones públicas</b>: dentro de <b>60 días</b> desde su emisión. De <b>entidades privadas</b> (empleador, banco): dentro de <b>30 días</b>.</li><li>Documentos extranjeros <b>apostillados o legalizados</b>. Si no están en español o inglés, con <b>traducción oficial</b>.</li><li>Todo escaneado en <b>PDF</b>. La foto, a color con fondo blanco, en <b>JPG o PNG</b>.</li></ul><p>Consejo: pide el certificado de antecedentes de último, para que no se venza mientras juntas el resto. Revisa tus fechas con el <a href="/revisor-vigencia-documentos/">revisor de vigencia</a> y usa nuestras <a href="/plantillas/">plantillas gratis</a> (declaración de expensas, oferta de trabajo).</p>'),
  ("3. Postula en el Portal de Trámites Digitales", '<p>La solicitud se hace en línea, en el <a href="https://tramites.serviciomigraciones.cl/" rel="nofollow">Portal de Trámites Digitales de SERMIG</a>, con tu ClaveÚnica o con una cuenta del portal. Elige “Residencia Temporal en el extranjero” o “en Chile”, según dónde estés, y luego tu subcategoría. Adjunta los PDF y envía.</p><p>Guarda el número (ID) de tu solicitud y usa un correo que revises seguido: por ahí te llegan los avisos.</p>'),
  ("4. Sigue tu solicitud y responde a tiempo", '<p>Revisa el estado en el mismo portal. Si SERMIG te pide un documento más (un “requerimiento”), respóndelo dentro del plazo que te indiquen. SERMIG puede pedir que tus documentos sigan vigentes al revisar tu caso.</p>'),
  ("5. Paga los derechos", '<p>Cuando aprueban tu residencia, pagas el arancel, que SERMIG fija según tu nacionalidad. Si te la otorgaron en Chile, tienes <b>180 días corridos</b> para pagar.</p>'),
  ("6. Descarga tu estampado electrónico", '<p>El estampado electrónico es el documento digital que prueba que eres residente temporal. Reemplaza al timbre en el pasaporte y no tiene costo extra.</p><ul><li><b>Si postulaste desde Chile</b> (desde el 14 de mayo de 2022): después de pagar, te llega activado a tu correo y queda en la bandeja de entrada del portal.</li><li><b>Si postulaste desde el extranjero:</b> entra al portal con la misma cuenta, busca tu trámite por su ID en la bandeja de entrada y descárgalo. Tienes <b>120 días hábiles</b> desde la notificación para descargarlo y luego <b>90 días corridos</b> para entrar a Chile.</li><li>Revisa que tus datos estén bien. Si hay un error, pide una rectificación.</li><li>Los permisos otorgados después del 12 de febrero de 2022 ya <b>no</b> se registran en la PDI.</li></ul><p>Más detalle en la guía del <a href="/estampado-electronico/">estampado electrónico</a>.</p>'),
  ("7. Pide tu cédula en el Registro Civil", '<p>Con el estampado, pide hora en el <a href="https://www.registrocivil.cl/" rel="nofollow">Registro Civil</a> para tu cédula de identidad para extranjeros. El plazo es de <b>30 días</b>:</p><ul><li>desde que <b>entras a Chile</b>, si obtuviste la residencia en el extranjero;</li><li>desde que <b>descargas el estampado</b>, si la obtuviste en Chile.</li></ul><p>Si no cumples el plazo, puedes recibir una sanción (art. 106 de la Ley 21.325).</p>'),
  ("Y después: no dejes que venza", '<p>Puedes pedir la <a href="/prorroga-residencia-temporal/">prórroga</a> o, si llevas al menos 24 meses con residencia temporal, la <a href="/residencia-definitiva/">residencia definitiva</a>. Ambas se piden con no más de <b>90 días</b> de anticipación al vencimiento. Te avisamos gratis por correo 90, 60 y 30 días antes.</p>'),
  ("Fuente oficial", '<p>Fichas de SERMIG: <a href="https://serviciomigraciones.cl/residencia-temporal/" rel="nofollow">residencia temporal</a> y <a href="https://serviciomigraciones.cl/residencia-temporal/estampado-electronico/" rel="nofollow">estampado electrónico</a>. Los requisitos pueden cambiar: confírmalos antes de postular.</p>'),
 ],
 "faq": [("¿Cuánto tiempo tengo para sacar la cédula después de la residencia?", "30 días: desde que entras a Chile si la residencia se otorgó en el extranjero, o desde que descargas el estampado electrónico si se otorgó en Chile."),
         ("¿Qué es el estampado electrónico?", "Es el documento digital que acredita tu residencia temporal en Chile. Reemplaza al estampado en el pasaporte y no tiene costo adicional al pago de los derechos."),
         ("¿Cuánto tiempo tengo para pagar la residencia temporal otorgada en Chile?", "180 días corridos.")]}

root = os.path.join(os.path.dirname(__file__), "..")
for g in GUIAS:
    d = os.path.join(root, g["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(pagina(g))
for g in [SERVICIO, PLANTILLAS, REVISOR, PASO]:
    d = os.path.join(root, g["slug"]); os.makedirs(d, exist_ok=True)
    h = pagina(g)
    if g is PLANTILLAS: h = h.replace("</body>", JS_PLANT + "\n</body>")
    if g is REVISOR: h = h.replace("</body>", JS_REV + "\n</body>")
    open(os.path.join(d, "index.html"), "w").write(h)
# Índice de guías
idx = {"slug": "guias", "title": "Guías de trámites migratorios en Chile 2026 | Papeles al día", "h1": "Todas las guías de trámites migratorios",
 "desc": "Guías de residencia temporal, residencia definitiva, visas de trabajo, estudiante, Mercosur, humanitaria y más trámites de SERMIG en Chile.",
 "lead": "Elige tu trámite. Cada guía resume la ficha oficial de SERMIG.",
 "body": [("Residencia y visas", "<ul>" + "".join(f'<li><a href="/{g["slug"]}/">{html.escape(g["h1"])}</a></li>' for g in GUIAS) + "</ul>")],
 "faq": [("¿Estas guías son oficiales?", "No. Son resúmenes independientes de las fichas de SERMIG. Confirma siempre en serviciomigraciones.cl.")]}
d = os.path.join(root, "guias"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, "index.html"), "w").write(pagina(idx))
urls = [BASE + "/", BASE + "/guias/", BASE + "/plantillas/", BASE + "/revisor-vigencia-documentos/", BASE + "/paso-a-paso-residencia-temporal/", BASE + "/preparacion-de-tramites/"] + [f'{BASE}/{g["slug"]}/' for g in GUIAS]
open(os.path.join(root, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc><lastmod>{FECHA}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(root, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
# Bloque de guías para la portada
open(os.path.join(root, "tools", "_links.html"), "w").write("".join(f'<li><a href="/{g["slug"]}/">{html.escape(g["h1"])}</a></li>' for g in GUIAS[:5]))
print("ok", len(GUIAS))
