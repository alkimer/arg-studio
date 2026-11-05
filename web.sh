#!/usr/bin/env bashla
#
# web.sh — arranca el visor del GDD de ARG.
#
#   ./web.sh              → regenera los índices, levanta el server y abre el navegador
#   ./web.sh -p 9000      → en otro puerto
#   ./web.sh --no-abrir   → sin abrir el navegador
#
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

PUERTO=8777
ABRIR=1

while [ $# -gt 0 ]; do
  case "$1" in
    -p|--puerto) PUERTO="$2"; shift 2 ;;
    --no-abrir)  ABRIR=0; shift ;;
    -h|--help)
      sed -n '3,8p' "$0" | sed 's/^# \{0,1\}//'
      exit 0 ;;
    *) echo "opción desconocida: $1" >&2; exit 2 ;;
  esac
done

command -v python3 >/dev/null || { echo "falta python3" >&2; exit 1; }

# 1) Regenerar RELACIONES.md y ESTADO.md antes de mostrar nada. Si el registro
#    tiene errores el visor igual arranca y los muestra en el panel, así que no
#    abortamos: solo avisamos.
echo "▸ Validando y regenerando índices…"
if ! python3 scripts/validar.py; then
  echo
  echo "  ⚠ El registro tiene errores. El visor arranca igual y te los muestra"
  echo "    en el panel, arriba de todo."
  echo
fi

# 2) Si el puerto está ocupado, buscar el siguiente libre en vez de fallar.
ocupado() { lsof -nP -iTCP:"$1" -sTCP:LISTEN >/dev/null 2>&1; }
if ocupado "$PUERTO"; then
  ORIG="$PUERTO"
  for _ in 1 2 3 4 5 6 7 8 9 10; do
    PUERTO=$((PUERTO + 1))
    ocupado "$PUERTO" || break
  done
  if ocupado "$PUERTO"; then
    echo "no encontré un puerto libre a partir de $ORIG" >&2
    exit 1
  fi
  echo "  el puerto $ORIG estaba ocupado — uso el $PUERTO"
fi

URL="http://127.0.0.1:$PUERTO"

# 3) Abrir el navegador cuando el server ya responda, no antes.
if [ "$ABRIR" = 1 ]; then
  (
    for _ in $(seq 1 40); do
      if curl -s -o /dev/null --max-time 1 "$URL/api/todo" 2>/dev/null; then
        command -v open >/dev/null && open "$URL" || echo "  abrí $URL a mano"
        exit 0
      fi
      sleep 0.25
    done
    echo "  el server tardó en responder: abrí $URL a mano"
  ) &
fi

echo
echo "▸ Visor del GDD en $URL"
echo "  Lo que edites ahí se escribe en los archivos del repo."
echo "  Ctrl+C para parar."
echo
exec python3 scripts/gdd_web.py -p "$PUERTO"
