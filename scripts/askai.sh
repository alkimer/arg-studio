#!/usr/bin/env bash
#
# askai.sh — pedir opinión a otras IA sobre el diseño del juego.
#
# Solo para OPINIÓN: la respuesta se guarda en gdd/opiniones/ marcada como
# externa y no aprobada. Nunca entra al canon sin que el autor la apruebe.
#
# Configuración: .claude/ai_providers.json  (proveedores y modelos, sin claves)
# Claves:        .env de la raíz (ignorado por git); 'key_env' dice qué variable usa cada IA
# Plantilla:     .claude/ai_providers.example.json
# Biblia:        .claude/gemini_biblia.md — system prompt fijo con el juego y el
#                tono; va en TODAS las llamadas, antes del rol (-r) si lo hay.
#
# Modos (-m): cada proveedor puede declarar "modos" en el JSON. Gemini usa
#   rapido   → Flash: iterar diálogos, chistes, nombres, variantes en segundos
#   profundo → Pro/Argon: auditar trama, lógica de puzzles, cerrar documentos
#
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONF="$REPO/.claude/ai_providers.json"
ENV_FILE="$REPO/.env"
OUTBASE="$REPO/gdd/opiniones"
BIBLIA="$REPO/.claude/gemini_biblia.md"

PROVIDER=""
QUESTION=""
CONTEXT_FILES=()
TEMA=""
ROL=""
SAVE=1
SHOW_MODELS=0
MODO=""
USAR_BIBLIA=1

usage() {
  cat <<'EOF'
askai.sh — pedir opinión a otras IA

USO
  scripts/askai.sh --list
  scripts/askai.sh --modelos <ia>
  scripts/askai.sh <ia> "pregunta" [-m modo] [-c archivo]... [-t tema] [--no-save]

OPCIONES
  --list            lista las IA configuradas y si tienen clave
  --modelos <ia>    pregunta a la API qué modelos hay disponibles
  -m MODO           rapido | profundo (los define el JSON), o un id de modelo
                    literal. Sin -m usa el "modo_default" del proveedor.
                      rapido   → iterar diálogos, chistes y variantes
                      profundo → auditar coherencia, lógica de puzzles, cerrar docs
  -c ARCHIVO        archivo de contexto (se puede repetir)
  -t TEMA           slug para el nombre del archivo de salida
  -r ARCHIVO        rol: usa ese archivo como system prompt en vez del default.
                    Sirve para reutilizar los críticos: -r .claude/agents/critico-puzzles.md
                    (el frontmatter YAML se descarta solo)
  --no-save         no guarda la respuesta, solo la imprime
  --sin-biblia      no manda .claude/gemini_biblia.md (preguntas técnicas sueltas)
  -h                esta ayuda

EJEMPLOS
  scripts/askai.sh --list
  scripts/askai.sh --modelos gemini
  scripts/askai.sh gemini "¿El puzzle del ritmo se entiende sin tutorial?" \
      -m profundo -c gdd/demo_puzzles.md -t puzzle_ritmo
  scripts/askai.sh gemini "8 respuestas de Tocho al policía del arte" \
      -m rapido -c gdd/personajes/npc_tocho.md -t chistes_policia

NOTA
  Esto pide OPINIÓN, no verdad. La respuesta queda en gdd/opiniones/ marcada
  como 🟡 externa. Que una IA diga algo no lo vuelve canon.
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --list) PROVIDER="__list__"; shift ;;
    --modelos) SHOW_MODELS=1; PROVIDER="$2"; shift 2 ;;
    -c) CONTEXT_FILES+=("$2"); shift 2 ;;
    -t) TEMA="$2"; shift 2 ;;
    -r) ROL="$2"; shift 2 ;;
    -m) MODO="$2"; shift 2 ;;
    --sin-biblia) USAR_BIBLIA=0; shift ;;
    --no-save) SAVE=0; shift ;;
    -h|--help) usage; exit 0 ;;
    -*) echo "opción desconocida: $1" >&2; exit 2 ;;
    *) if [ -z "$PROVIDER" ]; then PROVIDER="$1"; else QUESTION="${QUESTION}${QUESTION:+ }$1"; fi; shift ;;
  esac
done

command -v jq   >/dev/null || { echo "falta jq" >&2; exit 1; }
command -v curl >/dev/null || { echo "falta curl" >&2; exit 1; }

if [ ! -f "$CONF" ]; then
  echo "No existe $CONF" >&2
  echo "Copiá .claude/ai_providers.example.json (las claves van en .env)." >&2
  exit 1
fi

# Lee una clave por nombre: variable de entorno o, si no está, línea NOMBRE=… de .env.
clave_env() {
  local nombre="$1" valor
  [ -z "$nombre" ] && return 0
  valor="$(printenv "$nombre" || true)"
  if [ -z "$valor" ] && [ -f "$ENV_FILE" ]; then
    valor="$(sed -n "s/^${nombre}=//p" "$ENV_FILE" | tail -n 1 | tr -d "\"'\r" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')"
  fi
  printf '%s' "$valor"
}

# ------------------------------------------------------------------ --list
if [ "$PROVIDER" = "__list__" ]; then
  echo "IA configuradas:"
  echo
  printf "  %-12s %-22s %-24s %s\n" "ID" "NOMBRE" "MODELO" "ESTADO"
  printf "  %-12s %-22s %-24s %s\n" "------------" "----------------------" "------------------------" "----------"
  jq -r '.proveedores | to_entries[] | [.key, .value.nombre, (if .value.modos then (.value.modos | to_entries | map(.key + "=" + .value.modelo) | join(" ")) else .value.modelo end), (.value.key_env // "-")] | @tsv' "$CONF" \
    | while IFS=$'\t' read -r id nombre modelo var; do
        estado="sin clave"; k="$(clave_env "$var")"; [ ${#k} -ge 10 ] && estado="disponible"
        printf "  %-12s %-22s %-24s %s\n" "$id" "$nombre" "$modelo" "$estado"
      done
  echo
  echo "Uso: scripts/askai.sh <id> \"tu pregunta\" -c archivo_de_contexto.md"
  exit 0
fi

[ -z "$PROVIDER" ] && { usage >&2; exit 2; }

# ------------------------------------------------------------------ proveedor
P=$(jq -r --arg p "$PROVIDER" '.proveedores[$p] // empty' "$CONF")
[ -z "$P" ] && { echo "IA desconocida: $PROVIDER  (probá --list)" >&2; exit 1; }

NOMBRE=$(printf '%s' "$P" | jq -r '.nombre')
# Modo → modelo + temperatura. -m acepta un modo declarado o un id literal.
[ -z "$MODO" ] && MODO=$(printf '%s' "$P" | jq -r '.modo_default // empty')
TEMP=0.7
if [ -n "$MODO" ] && printf '%s' "$P" | jq -e --arg m "$MODO" '.modos[$m]' >/dev/null 2>&1; then
  MODELO=$(printf '%s' "$P" | jq -r --arg m "$MODO" '.modos[$m].modelo')
  TEMP=$(printf '%s' "$P" | jq -r --arg m "$MODO" '.modos[$m].temperatura // 0.7')
elif [ -n "$MODO" ] && [ "$MODO" != "rapido" ] && [ "$MODO" != "profundo" ]; then
  MODELO="$MODO"; MODO="literal"
else
  MODELO=$(printf '%s' "$P" | jq -r '.modelo'); MODO="${MODO:+$MODO (sin modos en el JSON)}"
fi
BASE=$(printf   '%s' "$P" | jq -r '.base')
FORMATO=$(printf '%s' "$P" | jq -r '.formato')
AUTH=$(printf   '%s' "$P" | jq -r '.auth')
KEY_ENV=$(printf '%s' "$P" | jq -r '.key_env // ""')
KEY=$(clave_env "$KEY_ENV")

[ ${#KEY} -lt 10 ] && { echo "'$PROVIDER' no tiene clave: falta ${KEY_ENV:-key_env} en $ENV_FILE" >&2; exit 1; }

# Arma los argumentos de auth de curl en un ARRAY. No se puede pasar un header
# con espacios por sustitución de comandos: el shell lo parte en palabras y curl
# termina tomando la clave como URL de destino.
AUTH_ARGS=()
build_auth() {
  case "$1" in
    header_key) AUTH_ARGS=(-H "x-goog-api-key: $KEY") ;;
    bearer)     AUTH_ARGS=(-H "Authorization: Bearer $KEY") ;;
    query)      AUTH_ARGS=(-H "X-Auth-Mode: query") ;;
    *)          AUTH_ARGS=(-H "X-Auth-Mode: none") ;;
  esac
}

# ------------------------------------------------------------------ --modelos
if [ "$SHOW_MODELS" = 1 ]; then
  echo "Modelos disponibles en $NOMBRE:"
  case "$FORMATO" in
    gemini) url="$BASE/models" ;;
    openai) url="$BASE/models" ;;
  esac
  for m in "$AUTH" bearer header_key; do
    build_auth "$m"
    resp=$(curl -sS --max-time 30 "${AUTH_ARGS[@]}" "$url" 2>&1 || true)
    if printf '%s' "$resp" | jq -e '.models // .data' >/dev/null 2>&1; then
      printf '%s' "$resp" | jq -r '(.models // .data)[] | (.name // .id)' | sed 's|^models/||' | sort
      exit 0
    fi
  done
  echo "  ✗ no pude listar modelos. Respuesta cruda:" >&2
  printf '%s\n' "${resp:-(vacía)}" | head -20 >&2
  exit 1
fi

[ -z "$QUESTION" ] && { echo "falta la pregunta" >&2; usage >&2; exit 2; }

# ------------------------------------------------------------------ contexto
CTX=""
for f in "${CONTEXT_FILES[@]:-}"; do
  [ -z "$f" ] && continue
  if [ ! -f "$f" ]; then echo "no existe el contexto: $f" >&2; exit 1; fi
  CTX="${CTX}

===== ARCHIVO: $f =====
$(cat "$f")"
done

SYSTEM_DEFAULT='Sos un consultor de diseño de aventuras gráficas Point & Click. Te van a
mostrar material de diseño de un juego en producción y una pregunta concreta.

Reglas de tu respuesta:
- Das OPINIÓN de diseño, no reescribís el juego. No propongas cambiar la premisa.
- Sé concreto y breve. Nada de listas genéricas de buenas prácticas.
- Si algo te parece que no funciona, decilo derecho y explicá por qué falla,
  con el caso concreto en que falla.
- Si te falta información para opinar, decí qué te falta en vez de suponer.
- Respondé en español rioplatense.'
SYSTEM="$SYSTEM_DEFAULT"

# -r permite reutilizar como system prompt cualquier archivo del repo, en
# particular las definiciones de .claude/agents/critico-*.md, para que el criterio
# de crítica viva en un solo lugar y no duplicado. Se descarta el frontmatter YAML.
if [ -n "$ROL" ]; then
  [ -f "$ROL" ] || { echo "no existe el rol: $ROL" >&2; exit 1; }
  SYSTEM=$(perl -0777 -pe 's{\A---.*?\n---\s*\n}{}s' "$ROL")
  SYSTEM="$SYSTEM

Respondé en español rioplatense. Seguí exactamente el formato de salida que pide
tu definición de rol."
fi

# La biblia va siempre primero: el rol (default o -r) se apoya en ella.
if [ "$USAR_BIBLIA" = 1 ] && [ -f "$BIBLIA" ]; then
  SYSTEM="$(perl -0777 -pe 's{\A# .*?\n(?:>.*\n)+\n}{}s' "$BIBLIA")

---

# TU ROL EN ESTE ENCARGO

$SYSTEM"
fi

USER_PROMPT="# PREGUNTA
$QUESTION

# MATERIAL DE DISEÑO$CTX"
FULL_PROMPT="$SYSTEM

# PREGUNTA
$QUESTION

# MATERIAL DE DISEÑO$CTX"

# ------------------------------------------------------------------ request
build_body() {
  case "$FORMATO" in
    gemini)
      jq -n --arg s "$SYSTEM" --arg t "$USER_PROMPT" --argjson temp "$TEMP" \
        '{systemInstruction:{parts:[{text:$s}]},contents:[{role:"user",parts:[{text:$t}]}],generationConfig:{temperature:$temp}}' ;;
    openai)
      jq -n --arg s "$SYSTEM" --arg t "$USER_PROMPT" --arg m "$MODELO" \
        '{model:$m,messages:[{role:"system",content:$s},{role:"user",content:$t}]}' ;;
    anthropic)
      jq -n --arg s "$SYSTEM" --arg t "$USER_PROMPT" --arg m "$MODELO" \
        '{model:$m,max_tokens:4096,system:$s,messages:[{role:"user",content:$t}]}' ;;
  esac
}

endpoint() {
  case "$FORMATO" in
    gemini)    printf '%s/models/%s:generateContent' "$BASE" "$MODELO" ;;
    openai)    printf '%s/chat/completions' "$BASE" ;;
    anthropic) printf '%s/messages' "$BASE" ;;
  esac
}

extract_text() {
  case "$FORMATO" in
    gemini)    jq -r '.candidates[0].content.parts[]? | select(.thought != true) | .text // empty' ;;
    openai)    jq -r '.choices[0].message.content // empty' ;;
    anthropic) jq -r '.content[]?.text // empty' ;;
  esac
}

BODY=$(build_body)
URL=$(endpoint)
BIB_TXT=""; [ "$USAR_BIBLIA" = 1 ] && BIB_TXT=" · con biblia"
echo "▸ $NOMBRE ($MODELO${MODO:+ · modo $MODO} · temp $TEMP$BIB_TXT)" >&2
[ -n "$CTX" ] && echo "  contexto: ${#CONTEXT_FILES[@]} archivo(s), $(printf '%s' "$FULL_PROMPT" | wc -c | tr -d ' ') caracteres" >&2

ANSWER=""
# 429 (cuota) y 503 (demanda alta) son transitorios: vale reintentar con espera
# creciente antes de darse por vencido.
for intento in 1 2 3 4; do
  for m in "$AUTH" bearer header_key; do
    build_auth "$m"
    RESP=$(curl -sS --max-time 180 -X POST "$URL" \
            -H 'Content-Type: application/json' \
            "${AUTH_ARGS[@]}" \
            -d "$BODY" 2>&1 || true)
    ANSWER=$(printf '%s' "$RESP" | extract_text 2>/dev/null || true)
    [ -n "$ANSWER" ] && { USED_AUTH="$m"; break; }
  done
  [ -n "$ANSWER" ] && break
  if printf '%s' "$RESP" | grep -qE '"code": (429|503)|UNAVAILABLE|RESOURCE_EXHAUSTED'; then
    ESPERA=$((intento * 15))
    echo "  ⏳ el modelo está saturado o sin cuota; reintento en ${ESPERA}s (intento $intento/4)" >&2
    sleep "$ESPERA"
  else
    break   # error no transitorio: no tiene sentido insistir
  fi
done

if [ -z "$ANSWER" ]; then
  echo "  ✗ sin respuesta. Crudo:" >&2
  printf '%s\n' "${RESP:-(vacía)}" | head -30 >&2
  echo >&2
  echo "  Pistas: si dice API_KEY_INVALID, la clave no sirve para este endpoint." >&2
  echo "  Si dice model not found, corré: scripts/askai.sh --modelos $PROVIDER" >&2
  exit 1
fi

# ------------------------------------------------------------------ salida
if [ "$SAVE" = 1 ]; then
  mkdir -p "$OUTBASE"
  [ -z "$TEMA" ] && TEMA=$(printf '%s' "$QUESTION" | tr '[:upper:]' '[:lower:]' \
      | perl -pe 's{[^a-z0-9áéíóúñ]+}{_}g; s{^_+|_+$}{}g' | cut -c1-40)
  OUT="$OUTBASE/$(date +%F)_${TEMA}_${PROVIDER}.md"
  {
    echo "# Opinión externa · $NOMBRE"
    echo
    echo "> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a"
    echo "> \`gdd/\` sin que el autor la apruebe explícitamente."
    echo
    echo "| | |"
    echo "|---|---|"
    echo "| **IA** | $NOMBRE |"
    echo "| **Modelo** | \`$MODELO\`${MODO:+ (modo $MODO)} |"
    echo "| **Biblia** | $( [ "$USAR_BIBLIA" = 1 ] && echo 'sí (`.claude/gemini_biblia.md`)' || echo 'no' ) |"
    echo "| **Fecha** | $(date +%F) |"
    echo "| **Contexto enviado** | ${CONTEXT_FILES[*]:-(ninguno)} |"
    echo
    echo "## Pregunta"
    echo
    echo "$QUESTION"
    echo
    echo "## Respuesta"
    echo
    echo "$ANSWER"
  } > "$OUT"
  echo "  ✓ guardado en ${OUT#$REPO/}" >&2
  echo >&2
fi

printf '%s\n' "$ANSWER"
