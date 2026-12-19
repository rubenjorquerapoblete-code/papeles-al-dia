"""Avisos de vencimiento por correo (Papeles al día).

Corre una vez al día (GitHub Actions, ver .github/workflows/avisos.yml):
1. Lee las respuestas del formulario de Tally.
2. A quien pidió el aviso le manda un correo de bienvenida el día después de inscribirse.
3. Le manda un recordatorio cuando faltan 90, 60 y 30 días para que venza su permiso.

Claves (secretos de GitHub, nunca en el código): TALLY_API_KEY y BREVO_API_KEY.
Con DRY_RUN=1 no envía nada: solo cuenta lo que mandaría.

El repositorio es público: este programa NUNCA escribe correos ni datos personales en los registros.
"""
import datetime as dt
import html
import json
import os
import sys
import urllib.request
from zoneinfo import ZoneInfo

FORM_ID = "OQPjd8"
SITE = "https://vencemipermiso.cl"
REMITENTE = {"name": "Papeles al día", "email": "contacto@vencemipermiso.cl"}
HITOS = (90, 60, 30)
TZ = ZoneInfo("America/Santiago")
DRY = os.environ.get("DRY_RUN") == "1"

GUIAS = {  # igual que SUB en index.html
    "trabajo": ("trabajo", "/visa-de-trabajo-chile/"),
    "familia": ("reunificación familiar", "/reunificacion-familiar/"),
    "estudios": ("estudios", "/residencia-temporal/estudiantes/"),
    "mercosur": ("Mercosur", "/residencia-temporal/reciprocidad-internacional/"),
    "embarazo": ("embarazo", "/residencia-temporal/embarazadas/"),
    "temporada": ("trabajo de temporada", "/residencia-temporal/trabajadores-de-temporada/"),
    "humanitaria": ("razones humanitarias", "/residencia-temporal/razones-humanitarias/"),
    "medico": ("tratamiento médico", "/residencia-temporal/tratamiento-medico/"),
    "jubilado": ("jubilación o rentas", "/residencia-temporal/jubilados-y-rentistas/"),
    "inversion": ("inversión", "/residencia-temporal/inversionistas/"),
    "religioso": ("labor religiosa", "/residencia-temporal/religiosos/"),
    "negocios": ("negocios de múltiple entrada", "/residencia-temporal/negocios/"),
    "acuerdo": ("acuerdo internacional", "/residencia-temporal/acuerdos-internacionales/"),
    "exdefinitiva": ("haber tenido residencia definitiva", "/residencia-temporal/ex-titulares-residencia-definitiva/"),
}
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def fecha(d):
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def pedir(url, key, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None,
                                 method="POST" if body is not None else "GET")
    if "brevo" in url:
        req.add_header("api-key", key)
        req.add_header("accept", "application/json")
    else:
        req.add_header("Authorization", "Bearer " + key)
    if body is not None:
        req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=60) as r:
        t = r.read()
        return json.loads(t) if t else {}


def respuestas(key):
    """Una entrada por correo (la inscripción más reciente), solo de quienes pidieron el aviso."""
    personas, page = {}, 1
    while True:
        d = pedir(f"https://api.tally.so/forms/{FORM_ID}/submissions?page={page}", key)
        tipos = {q["id"]: q["type"] for q in d.get("questions", [])}
        for s in d.get("submissions", []):
            if not s.get("isCompleted"):
                continue
            correo, ocultos, acepta = "", {}, False
            for r in s.get("responses", []):
                t, a = tipos.get(r.get("questionId")), r.get("answer")
                if t == "INPUT_EMAIL":
                    correo = (a or "").strip().lower()
                elif t == "HIDDEN_FIELDS" and isinstance(a, dict):
                    ocultos = a
                elif t == "CHECKBOXES" and a:
                    acepta = True
            correo = correo or str(ocultos.get("email") or "").strip().lower()
            if not correo or not acepta or ocultos.get("interes") != "aviso":
                continue
            enviado = dt.datetime.fromisoformat(s["submittedAt"].replace("Z", "+00:00")).astimezone(TZ)
            p = {"correo": correo, "inscrito": enviado.date(), "permiso": ocultos.get("permiso") or "",
                 "motivo": ocultos.get("motivo") or "", "vence": None}
            try:
                p["vence"] = dt.date.fromisoformat(str(ocultos.get("vence") or ""))
            except ValueError:
                pass
            if correo not in personas or enviado.date() >= personas[correo]["inscrito"]:
                personas[correo] = p
        if not d.get("hasMore"):
            return list(personas.values())
        page += 1


def bloqueados(key):
    """Correos que se dieron de baja (contactos bloqueados en Brevo, sección Transaccional)."""
    out, offset = set(), 0
    while True:
        d = pedir(f"https://api.brevo.com/v3/smtp/blockedContacts?limit=100&offset={offset}", key)
        cs = d.get("contacts", [])
        out |= {c["email"].lower() for c in cs}
        if len(cs) < 100:
            return out
        offset += 100


def que_hacer(p):
    perm, nombre_guia = p["permiso"], GUIAS.get(p["motivo"], ("", "/residencia-temporal/"))
    if perm == "temporal":
        return ("Puedes pedir la prórroga de tu residencia temporal o, si llevas al menos 24 meses con residencia temporal, "
                "la residencia definitiva. SERMIG recibe la solicitud desde 90 días antes del vencimiento, en el Portal de Trámites Digitales.",
                [("Prórroga de residencia temporal", "/prorroga-residencia-temporal/"), ("Residencia definitiva", "/residencia-definitiva/")])
    if perm == "transitoria":
        return ("Si necesitas quedarte más tiempo como turista, la prórroga se pide una sola vez y antes de que venza tu permiso. "
                "Recuerda que estando en Chile como turista solo puedes pedir algunas residencias (por ejemplo, reunificación familiar).",
                [("Prórroga de turista", "/prorroga-visa-turista-chile/"), ("Soy turista y quiero quedarme", "/turista-en-chile-cambiar-a-residente/")])
    guias = [("Guía de tu trámite", nombre_guia[1])] if nombre_guia[0] else []
    return ("Revisa con tiempo qué trámite te corresponde y junta tus documentos antes de la fecha.",
            guias + [("Paso a paso hasta la cédula", "/paso-a-paso-residencia-temporal/")])


def correo_html(titulo, parrafos, enlaces):
    ps = "".join(f'<p style="margin:0 0 14px">{x}</p>' for x in parrafos)
    ls = "".join(f'<li><a href="{SITE}{u}" style="color:#0b0b0b">{html.escape(t)}</a></li>' for t, u in enlaces)
    return f"""<div style="font:16px/1.6 Arial,sans-serif;color:#0b0b0b;max-width:560px">
<p style="background:#b8f5d0;padding:10px 14px;border-radius:10px;margin:0 0 18px"><b>Papeles al día</b> · vencemipermiso.cl</p>
<h1 style="font-size:22px;margin:0 0 14px">{html.escape(titulo)}</h1>{ps}
<ul style="padding-left:20px;margin:0 0 18px">{ls}</ul>
<p style="margin:0 0 14px">Confirma siempre los requisitos en la ficha oficial de serviciomigraciones.cl. Nunca te pediremos tu ClaveÚnica.</p>
<p style="font-size:13px;color:#555;margin:24px 0 0">Recibes este correo porque pediste avisos en vencemipermiso.cl. Papeles al día es un sitio independiente: no somos SERMIG.
Para no recibir más avisos, responde este correo con la palabra BAJA. <a href="{SITE}/privacidad/" style="color:#555">Política de privacidad</a>.</p></div>"""


def armar(p, hoy):
    texto, enlaces = que_hacer(p)
    v = p["vence"]
    if p["inscrito"] == hoy - dt.timedelta(days=1):
        if v and v >= hoy:
            prox = [fecha(v - dt.timedelta(days=n)) for n in HITOS if v - dt.timedelta(days=n) > hoy]
            plan = ("Te escribiremos el " + ", el ".join(prox) + "." if prox else "Ya estás a menos de 30 días: conviene empezar ahora.")
            return ("Listo: te avisaremos antes de que venza tu permiso",
                    [f"Tu permiso vence el <b>{fecha(v)}</b>. {plan}", html.escape(texto)], enlaces)
        if v:
            return ("Tu permiso ya venció: pide orientación",
                    ["La fecha que nos diste ya pasó. Con el permiso vencido cada caso es distinto: pide orientación gratuita antes de hacer cualquier trámite."],
                    [("Hacer el cuestionario otra vez", "/")])
        return ("Nos falta la fecha de vencimiento",
                ["No nos llegó la fecha en que vence tu permiso, así que no podemos calcular tus avisos. Haz el cuestionario otra vez y completa la pregunta 2."],
                [("Hacer el cuestionario", "/")])
    if v:
        n = (v - hoy).days
        if n in HITOS:
            return (f"Faltan {n} días para que venza tu permiso",
                    [f"Tu permiso vence el <b>{fecha(v)}</b>.", html.escape(texto),
                     "Antes de postular, revisa que tus documentos estén vigentes: el certificado de antecedentes y los documentos públicos, 60 días; los privados, 30 días."],
                    enlaces + [("Revisor de vigencia de documentos", "/revisor-vigencia-documentos/")])
    return None


def enviar(brevo, para, titulo, parrafos, enlaces):
    pedir("https://api.brevo.com/v3/smtp/email", brevo, {
        "sender": REMITENTE, "replyTo": REMITENTE, "to": [{"email": para}],
        "subject": titulo, "htmlContent": correo_html(titulo, parrafos, enlaces),
        "headers": {"List-Unsubscribe": "<mailto:contacto@vencemipermiso.cl?subject=BAJA>"},
        "tags": ["aviso"]})


def main():
    tally, brevo = os.environ.get("TALLY_API_KEY"), os.environ.get("BREVO_API_KEY")
    if os.environ.get("MUESTRA") == "1":  # un correo de ejemplo a nuestra propia casilla
        if not brevo:
            sys.exit("Falta la clave BREVO_API_KEY.")
        hoy = dt.datetime.now(TZ).date()
        ej = {"correo": REMITENTE["email"], "inscrito": hoy - dt.timedelta(days=1), "permiso": "temporal",
              "motivo": "trabajo", "vence": hoy + dt.timedelta(days=90)}
        t, ps, ls = armar({**ej, "inscrito": dt.date(2000, 1, 1)}, hoy)
        enviar(brevo, REMITENTE["email"], "[Muestra] " + t, ps, ls)
        print("Correo de muestra enviado a la casilla de Papeles al día.")
        return
    if not tally or (not brevo and not DRY):
        sys.exit("Faltan las claves TALLY_API_KEY o BREVO_API_KEY.")
    hoy = dt.datetime.now(TZ).date()
    personas = respuestas(tally)
    fuera = bloqueados(brevo) if brevo else set()
    enviados = errores = bajas = 0
    for p in personas:
        m = armar(p, hoy)
        if not m:
            continue
        if p["correo"] in fuera:
            bajas += 1
            continue
        titulo, parrafos, enlaces = m
        if DRY:
            enviados += 1
            continue
        try:
            enviar(brevo, p["correo"], titulo, parrafos, enlaces)
            enviados += 1
        except Exception as e:  # sin datos personales en el registro
            errores += 1
            print("Error al enviar un aviso:", type(e).__name__, getattr(e, "code", ""))
    print(f"{hoy}: {len(personas)} inscritos, {enviados} avisos {'por enviar (prueba)' if DRY else 'enviados'}, {bajas} omitidos por baja, {errores} errores.")
    if errores:
        sys.exit(1)


if __name__ == "__main__":
    main()
