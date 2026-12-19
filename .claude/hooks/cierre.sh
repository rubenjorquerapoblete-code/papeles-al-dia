#!/bin/bash
# Al terminar cada respuesta: si hubo cambios en el proyecto y no se actualizó
# la memoria (traspaso, decisiones o pendientes), le pide a Claude que lo haga.
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
entrada=$(cat)
echo "$entrada" | grep -q '"stop_hook_active"[[:space:]]*:[[:space:]]*true' && exit 0
git rev-parse --git-dir >/dev/null 2>&1 || exit 0

cambios=$( { git status --porcelain 2>/dev/null | cut -c4-; git diff --name-only origin/main...HEAD 2>/dev/null; } | sort -u | grep -v '^$')
[ -z "$cambios" ] && exit 0
echo "$cambios" | grep -qE '^docs/(traspaso|decisiones|pendientes)' && exit 0

cat <<'JSON'
{"decision":"block","reason":"Hubo cambios en el proyecto pero no se actualizó la memoria. Antes de terminar: anota en docs/decisiones.md las respuestas o decisiones nuevas del dueño, actualiza docs/traspaso.md (hecho, pendiente, siguiente) y la lista de pendientes del dueño, guarda y sube los cambios. Si el trabajo terminó, actualiza también la fila del proyecto en mis-proyectos. Si no hubo nada que anotar, escribe una línea con la fecha en docs/traspaso.md."}
JSON
exit 0
