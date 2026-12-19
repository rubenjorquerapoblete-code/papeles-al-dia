#!/bin/bash
# Al empezar cada sesión: carga en la conversación lo que el dueño ya respondió,
# dónde quedamos y lo que le toca hacer. Así no se le vuelve a preguntar lo mismo.
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0

mostrar() { # archivo, título, máximo de caracteres
  [ -f "$1" ] || return 0
  echo "===== $2 ($1) ====="
  head -c "$3" "$1"
  [ "$(wc -c < "$1")" -gt "$3" ] && echo && echo "[… recortado: leer el archivo completo si hace falta]"
  echo
}
primero() { for f in "$@"; do [ -f "$f" ] && { echo "$f"; return; }; done; }

echo "MEMORIA DEL PROYECTO (cargada automáticamente al iniciar la sesión)."
echo "Reglas: 1) Antes de preguntarle algo al dueño, búscalo en docs/decisiones.md y en los documentos de abajo; si ya está respondido, no lo preguntes. 2) Cada respuesta o decisión nueva del dueño se anota en docs/decisiones.md con fecha, en el mismo momento. 3) Al terminar: actualizar docs/traspaso.md, la lista de pendientes del dueño y la fila del proyecto en el repositorio mis-proyectos (README.md y tablero.html). 4) Partir desde la versión más reciente de main y dejar el trabajo en main."
echo

mostrar docs/decisiones.md "Lo que el dueño ya decidió o respondió" 20000
tr=$(primero docs/traspaso.md); [ -z "$tr" ] && tr=$(ls -1 docs/traspaso-conversacion-*.md 2>/dev/null | sort | tail -1)
[ -n "$tr" ] && mostrar "$tr" "Dónde quedamos" 12000
pe=$(primero docs/pendientes.md docs/pendientes-del-dueno.md)
[ -n "$pe" ] && mostrar "$pe" "Lo que le toca al dueño" 8000

rama=$(git branch --show-current 2>/dev/null)
timeout 15 git fetch -q origin main 2>/dev/null
atras=$(git rev-list --count HEAD..origin/main 2>/dev/null || echo 0)
echo "Rama de esta sesión: ${rama:-desconocida}."
[ "${atras:-0}" -gt 0 ] && echo "AVISO: main tiene $atras cambios que esta rama no tiene. Trae main antes de trabajar (git merge origin/main)."
exit 0
