#!/usr/bin/env bash
#
# refimg.sh — descarga imágenes de referencia para ARG.
#
# Tres modos, autodetectados por argumento:
#   URL de YouTube  → baja el video y extrae un frame por corte de escena
#   otra URL        → raspa la página (carruseles, embebidas, og:image)
#   palabras        → busca en internet
#
# Guarda en docs/referencias/imagenes/<slug>/ junto con _fuentes.tsv, que registra
# de dónde salió cada archivo. Sin ese registro las referencias no sirven: a los
# tres meses nadie sabe de qué juego era esa captura ni de qué minuto del video.
#
# Requiere: curl, perl (macOS los traen).
# Opcionales: jq (búsqueda), sips (filtro por tamaño), shasum (deduplicado),
#             yt-dlp + ffmpeg (modo YouTube).
#
set -euo pipefail

# ------------------------------------------------------------------ defaults
N=15
OUTBASE="docs/referencias/imagenes"
OUTDIR=""
ENGINE="ddg"
MINPX=400
SCENE=0.30
DRYRUN=0
DEBUG=0
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

usage() {
  cat <<'EOF'
refimg.sh — descarga imágenes de referencia

USO
  scripts/refimg.sh [opciones] <url | url de youtube | "palabras clave"> [más...]

OPCIONES
  -n N        cuántas imágenes por argumento (default 15)
  -o DIR      carpeta destino (default docs/referencias/imagenes/<slug>)
  -e MOTOR    buscador: ddg | openverse | commons   (default ddg)
  -m PX       ancho mínimo en píxeles; descarta iconos (default 400, 0 = sin filtro)
  -s UMBRAL   sensibilidad del corte de escena en YouTube, 0.1–0.6 (default 0.30)
              más bajo = más frames y más parecidos; más alto = solo cambios grandes
  --dry-run   lista lo que bajaría y no baja nada
  --debug     guarda _pagina.html y _candidatas.txt en la carpeta destino, para
              poder ver qué devolvió el sitio y qué URLs se extrajeron
  -h          esta ayuda

EJEMPLOS
  # ficha de Steam: carrusel de capturas + header
  scripts/refimg.sh https://store.steampowered.com/app/671430/Jengo/

  # gameplay de YouTube: un frame por cambio de escenario
  scripts/refimg.sh -n 30 "https://www.youtube.com/watch?v=XXXXXXXXXXX"

  # solo cambios de plano grandes, para no llenarse de variaciones del mismo cuarto
  scripts/refimg.sh -s 0.45 -n 20 "https://youtu.be/XXXXXXXXXXX"

  # búsqueda por palabras, directo a la carpeta de una locación del proyecto
  scripts/refimg.sh -n 25 -o docs/referencias/locaciones/esc_la_sede "club social pueblo pampeano"
  scripts/refimg.sh -e commons "iglesia campo pampa argentina"

MOTORES DE BÚSQUEDA
  ddg        DuckDuckGo Images. El que más encuentra y el más frágil: es un endpoint
             no documentado. Si deja de andar, cae solo a openverse.
  openverse  api.openverse.org. Estable, sin API key, solo licencia abierta. Poco
             material de videojuegos, mucho de mundo real.
  commons    Wikimedia Commons. Estable y libre. El mejor para referencias reales:
             lugares, arquitectura, objetos.

NOTA DE USO
  Las capturas de otros juegos y los frames de video son material con derechos.
  Sirven como referencia interna de diseño y arte; no se redistribuyen ni se
  publican con el juego.
EOF
}

# ------------------------------------------------------------------ args
ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    -n) N="$2"; shift 2 ;;
    -o) OUTDIR="$2"; shift 2 ;;
    -e) ENGINE="$2"; shift 2 ;;
    -m) MINPX="$2"; shift 2 ;;
    -s) SCENE="$2"; shift 2 ;;
    --dry-run) DRYRUN=1; shift ;;
    --debug) DEBUG=1; shift ;;
    -h|--help) usage; exit 0 ;;
    -*) echo "opción desconocida: $1" >&2; usage >&2; exit 2 ;;
    *) ARGS+=("$1"); shift ;;
  esac
done

[ ${#ARGS[@]} -eq 0 ] && { usage >&2; exit 2; }
command -v curl >/dev/null || { echo "falta curl" >&2; exit 1; }

HAVE_JQ=0;     command -v jq     >/dev/null && HAVE_JQ=1
HAVE_SIPS=0;   command -v sips   >/dev/null && HAVE_SIPS=1
HAVE_SHASUM=0; command -v shasum >/dev/null && HAVE_SHASUM=1

# ------------------------------------------------------------------ helpers
slugify() {
  printf '%s' "$1" \
    | tr '[:upper:]' '[:lower:]' \
    | perl -pe 's{^https?://}{}; s{[^a-z0-9]+}{_}g; s{^_+|_+$}{}g; s{_{2,}}{_}g' \
    | cut -c1-60
}

steam_slug() {
  printf '%s' "$1" | perl -ne 'if (m{/app/(\d+)/([^/?#]+)}) { print lc("steam_$2") } elsif (m{/app/(\d+)}) { print "steam_app_$1" }'
}

is_youtube() {
  printf '%s' "$1" | grep -qE '^(https?://)?(www\.|m\.)?(youtube\.com/(watch|shorts|live)|youtu\.be/)'
}

# Estado del último fetch, para poder distinguir "no bajé la página" de
# "bajé la página y no tenía imágenes". Sin esto el error es una adivinanza.
LAST_HTTP=""
LAST_BYTES=0
LAST_ERR=""

fetch_html() {
  local tmp code err
  tmp=$(mktemp); err=$(mktemp)
  # Cookies de age gate de Steam: sin esto las fichas +18 devuelven la pantalla de edad.
  code=$(curl -sSL --max-time 45 -A "$UA" \
    -H 'Accept-Language: es-AR,es;q=0.9,en;q=0.8' \
    -b 'birthtime=283996801; lastagecheckage=1-January-1980; mature_content=1; wants_mature_content=1' \
    -o "$tmp" -w '%{http_code}' "$1" 2>"$err") || code="000"
  LAST_HTTP="${code:-000}"
  LAST_BYTES=$(wc -c < "$tmp" | tr -d ' ')
  LAST_ERR=$(head -3 "$err" | tr '\n' ' ')
  cat "$tmp"
  rm -f "$tmp" "$err"
}

# ─────────────────────────────── ArtStation
# Es una SPA: el HTML no trae las imágenes, las pide por API. El endpoint público sí.
is_artstation() {
  printf '%s' "$1" | grep -qE '(^|//|\.)artstation\.com/(projects|artwork)/'
}

artstation_hash() {
  printf '%s' "$1" | perl -ne 'print $1 if m{artstation\.com/(?:projects|artwork)/([A-Za-z0-9_-]+)}'
}

fetch_artstation() {
  local h
  h=$(artstation_hash "$1")
  [ -z "$h" ] && return 0
  echo "  ⚙ ArtStation: uso la API del proyecto $h en vez del HTML" >&2
  fetch_html "https://www.artstation.com/projects/$h.json" \
    | perl -0777 -ne '
        while (m{"image_url"\s*:\s*"([^"]+)"}g) {
          $u = $1; $u =~ s{\\/}{/}g;
          next unless $u =~ m{^https?://};
          print "$u\n";
        }'
}

absolutize() {
  local base="$1" u="$2" origin
  case "$u" in
    http://*|https://*) printf '%s' "$u" ;;
    //*)                printf 'https:%s' "$u" ;;
    /*)                 origin=$(printf '%s' "$base" | perl -pe 's{^(https?://[^/]+).*}{$1}'); printf '%s%s' "$origin" "$u" ;;
    *)                  printf '%s' "$u" ;;
  esac
}

extract_images() {
  perl -0777 -ne '
    # 1) Normalizar el texto ANTES de extraer. Steam mete el carrusel en un JSON
    #    dentro de un atributo HTML, doblemente escapado: las comillas como
    #    &quot; y las barras como \/ . Sin estos dos pasos las capturas son
    #    invisibles y solo se ven los <img src> normales.
    s/&quot;/"/g; s/&#0?34;/"/g; s/&#0?39;/\x27/g; s/&amp;/&/g;
    s{\\/}{/}g;

    my @out;
    while (m{(?:href|src|data-src|data-image|content)\s*=\s*["\x27]([^"\x27]+?\.(?:jpe?g|png|webp|gif))(?:\?[^"\x27]*)?["\x27]}gi) { push @out, $1 }
    while (m{srcset\s*=\s*["\x27]([^"\x27]+)["\x27]}gi) {
      my $s = $1; my @c = split /\s*,\s*/, $s;
      if (@c) { my $last = $c[-1]; $last =~ s/\s+\S+$//; push @out, $last }
    }
    # Steam: SOLO archivos de imagen. Sin la extensión obligatoria esto se traga
    # los .js y .css del CDN, que se bajan con nombre .jpg y no abren.
    while (m{(https://[a-z0-9.\-]*steamstatic\.com/[^"\x27\s<>]+?\.(?:jpe?g|png|webp))}gi) { push @out, $1 }
    # URLs dentro de JSON. El (?:\?...)? es imprescindible: Steam les cuelga
    # ?t=<timestamp> y sin eso la comilla nunca queda pegada a la extensión.
    while (m{"(https?://[^"\s]+?\.(?:jpe?g|png|webp))(?:\?[^"\s]*)?"}gi) { push @out, $1 }

    for (@out) {
      s{\?.*$}{};
      # Excluir el chrome del propio sitio: logos, iconos, botones de UI.
      next if m{/public/(shared/)?images/}i;
      next if m{(header_logo|footerlogo|hamburger|close_btn|ico_|icon_)}i;

      if (m{steamstatic\.com}) {
        # Steam sirve la misma captura en varios tamaños (116x65, 600x338,
        # 1920x1080) y además sin sufijo. Normalizamos todo al grande y el dedup
        # deja una sola por captura.
        s{\.(\d{2,4})x(\d{2,4})\.jpg$}{.1920x1080.jpg}i;
        s{(/ss_[0-9a-f]{16,})\.jpg$}{$1.1920x1080.jpg}i;
      }
      print "$_\n";
    }
  '
}

# En una ficha de Steam el HTML trae, además de las capturas del juego, las
# miniaturas de treinta juegos recomendados. No las descartamos —a veces sirven—
# pero las mandamos al final para que `-n` gaste el presupuesto en lo que importa.
steam_rank() {
  local appid="$1"
  local all; all=$(cat)
  {
    printf '%s\n' "$all" | grep -E "/apps/$appid/ss_"            || true   # capturas del carrusel
    printf '%s\n' "$all" | grep -E "movie\.[0-9]+x[0-9]+\.jpg"   || true   # frames de los trailers
    printf '%s\n' "$all" | grep -E "/apps/$appid/" | grep -v '/ss_' || true # header y capsules del juego
    printf '%s\n' "$all" | grep -vE "/apps/[0-9]+/"              || true   # resto
    printf '%s\n' "$all"                                                    # cualquier sobrante
  } | awk 'NF && !seen[$0]++'
}

# ------------------------------------------------------------------ búsqueda
search_ddg() {
  local q="$1" vqd
  vqd=$(curl -sSL --max-time 30 -A "$UA" --get --data-urlencode "q=$q" "https://duckduckgo.com/" 2>/dev/null \
        | perl -ne 'if (m/vqd="?([\d-]+)"?/) { print $1; exit }')
  [ -z "$vqd" ] && return 1
  curl -sSL --max-time 30 -A "$UA" -H 'Referer: https://duckduckgo.com/' \
    --get --data-urlencode "q=$q" --data "o=json&l=wt-wt&f=,,,&p=1&vqd=$vqd" \
    "https://duckduckgo.com/i.js" 2>/dev/null \
    | { if [ "$HAVE_JQ" = 1 ]; then jq -r '.results[]?.image'; else perl -ne 'while (m/"image":"(.*?)"/g) { my $u=$1; $u=~s{\\/}{/}g; print "$u\n" }'; fi; }
}

search_openverse() {
  curl -sSL --max-time 30 -A "$UA" --get \
    --data-urlencode "q=$1" --data "page_size=$N" \
    "https://api.openverse.org/v1/images/" 2>/dev/null \
    | { if [ "$HAVE_JQ" = 1 ]; then jq -r '.results[]?.url'; else perl -ne 'while (m/"url":"(http.*?)"/g) { print "$1\n" }'; fi; }
}

search_commons() {
  curl -sSL --max-time 30 -A "$UA" --get \
    --data-urlencode "gsrsearch=$1" \
    --data "action=query&generator=search&gsrnamespace=6&gsrlimit=$N&prop=imageinfo&iiprop=url&iiurlwidth=1600&format=json" \
    "https://commons.wikimedia.org/w/api.php" 2>/dev/null \
    | { if [ "$HAVE_JQ" = 1 ]; then jq -r '.query.pages[]? | .imageinfo[]? | (.thumburl // .url)'; else perl -ne 'while (m/"thumburl":"(.*?)"/g) { my $u=$1; $u=~s{\\/}{/}g; print "$u\n" }'; fi; }
}

# ------------------------------------------------------------------ descarga
manifest_init() {
  local m="$1/_fuentes.tsv"
  mkdir -p "$1"
  [ -f "$m" ] || printf 'archivo\tancho x alto\torigen\tdetalle\tfecha\n' > "$m"
}

download_list() {
  local dest="$1" srcref="$2" got=0 tmp ext w h sum name mime
  local manifest="$dest/_fuentes.tsv"
  manifest_init "$dest"

  while IFS= read -r url; do
    [ -z "$url" ] && continue
    [ "$got" -ge "$N" ] && break
    grep -Fq "	$url	" "$manifest" 2>/dev/null && continue

    if [ "$DRYRUN" = 1 ]; then echo "$url" >&2; got=$((got+1)); continue; fi

    tmp=$(mktemp "/tmp/refimg.XXXXXX")
    curl -sSL --max-time 60 -A "$UA" -e "$srcref" -o "$tmp" "$url" 2>/dev/null || { rm -f "$tmp"; continue; }
    [ -s "$tmp" ] || { rm -f "$tmp"; continue; }

    # Validación por CONTENIDO, no por extensión de la URL. Es lo único que
    # descarta páginas de error, JS y CSS que vienen con nombre de imagen.
    mime=$(file -b --mime-type "$tmp" 2>/dev/null || echo "")
    case "$mime" in
      image/jpeg) ext="jpg" ;;
      image/png)  ext="png" ;;
      image/webp) ext="webp" ;;
      image/gif)  ext="gif" ;;
      image/*)    ext="img" ;;
      *)          rm -f "$tmp"; continue ;;
    esac

    # Filtro por ancho real. sips devuelve "<nil>" en archivos raros: hay que
    # comprobar que sea un número antes de compararlo o revienta el test.
    w=""; h=""
    if [ "$HAVE_SIPS" = 1 ]; then
      w=$(sips -g pixelWidth  "$tmp" 2>/dev/null | awk '/pixelWidth/{print $2}')
      h=$(sips -g pixelHeight "$tmp" 2>/dev/null | awk '/pixelHeight/{print $2}')
      case "${w:-}" in ''|*[!0-9]*) w=""; h="" ;; esac
    fi
    if [ -n "$w" ] && [ "$MINPX" -gt 0 ] && [ "$w" -lt "$MINPX" ]; then rm -f "$tmp"; continue; fi
    [ -z "$w" ] && { w="?"; h="?"; }

    if [ "$HAVE_SHASUM" = 1 ]; then
      sum=$(shasum -a 256 "$tmp" | cut -d' ' -f1)
      if [ -f "$dest/.hashes" ] && grep -Fq "$sum" "$dest/.hashes"; then rm -f "$tmp"; continue; fi
      printf '%s\n' "$sum" >> "$dest/.hashes"
    fi

    got=$((got+1))
    name=$(printf '%s_%03d.%s' "$(basename "$dest")" "$got" "$ext")
    mv "$tmp" "$dest/$name"
    printf '%s\t%sx%s\t%s\t%s\t%s\n' "$name" "$w" "$h" "$srcref" "$url" "$(date +%F)" >> "$manifest"
    printf '  ✓ %s  (%sx%s)\n' "$name" "$w" "$h" >&2
  done
  printf '%s' "$got"
}

# ------------------------------------------------------------------ YouTube
youtube_frames() {
  local url="$1" dest="$2"
  command -v yt-dlp >/dev/null || { echo "  ✗ falta yt-dlp  (brew install yt-dlp)" >&2; return 1; }
  command -v ffmpeg >/dev/null || { echo "  ✗ falta ffmpeg  (brew install ffmpeg)" >&2; return 1; }

  local work vid n_cand keep i idx t name w h sum
  work=$(mktemp -d "/tmp/refimg-yt.XXXXXX")
  trap 'rm -rf "$work"' RETURN

  echo "  bajando video…" >&2
  if ! yt-dlp -q --no-warnings --no-playlist \
        -f 'bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]/b' \
        -o "$work/v.%(ext)s" "$url" 2>/dev/null; then
    echo "  ✗ yt-dlp no pudo bajar el video." >&2; return 1
  fi
  vid=$(ls "$work"/v.* 2>/dev/null | head -1)
  [ -z "$vid" ] && { echo "  ✗ no quedó archivo de video." >&2; return 1; }

  # Un frame por corte de escena. Es lo que hace que salgan escenarios distintos
  # en vez de veinte variaciones del mismo plano.
  echo "  detectando cortes de escena (umbral $SCENE)…" >&2
  ffmpeg -hide_banner -loglevel error -i "$vid" \
    -vf "select='gt(scene,$SCENE)',metadata=print:file=$work/times.txt,scale=-2:720" \
    -vsync vfr -q:v 2 "$work/f_%04d.jpg" 2>/dev/null || true

  n_cand=$(ls "$work"/f_*.jpg 2>/dev/null | wc -l | tr -d ' ')

  # Si el video es un plano largo sin cortes, muestreo uniforme.
  if [ "$n_cand" -lt "$N" ]; then
    echo "  solo $n_cand corte(s); completo con muestreo uniforme…" >&2
    rm -f "$work"/f_*.jpg "$work/times.txt"
    local dur fps
    dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$vid" 2>/dev/null | cut -d. -f1)
    [ -z "${dur:-}" ] && dur=60
    fps=$(perl -e "printf '%.6f', $N/($dur>0?$dur:60)")
    ffmpeg -hide_banner -loglevel error -i "$vid" \
      -vf "fps=$fps,scale=-2:720" -q:v 2 "$work/f_%04d.jpg" 2>/dev/null || true
    n_cand=$(ls "$work"/f_*.jpg 2>/dev/null | wc -l | tr -d ' ')
  fi

  [ "$n_cand" -eq 0 ] && { echo "  ✗ no se extrajo ningún frame." >&2; return 1; }

  # Timestamps de cada frame seleccionado, para poder volver al video.
  if [ -f "$work/times.txt" ]; then
    perl -ne 'print "$1\n" if m/pts_time:([\d.]+)/' "$work/times.txt" > "$work/ts.txt" 2>/dev/null || true
  fi
  : > "$work/ts.txt.ok" 2>/dev/null || true

  manifest_init "$dest"
  keep=$(( n_cand / N )); [ "$keep" -lt 1 ] && keep=1

  echo "  $n_cand candidato(s); me quedo con hasta $N repartidos." >&2
  i=0; idx=0
  for f in "$work"/f_*.jpg; do
    i=$((i+1))
    [ $(( (i-1) % keep )) -ne 0 ] && continue
    [ "$idx" -ge "$N" ] && break

    if [ "$HAVE_SHASUM" = 1 ]; then
      sum=$(shasum -a 256 "$f" | cut -d' ' -f1)
      if [ -f "$dest/.hashes" ] && grep -Fq "$sum" "$dest/.hashes"; then continue; fi
      printf '%s\n' "$sum" >> "$dest/.hashes"
    fi

    idx=$((idx+1))
    if [ "$DRYRUN" = 1 ]; then echo "  (dry-run) frame $i" >&2; continue; fi

    t=$(sed -n "${i}p" "$work/ts.txt" 2>/dev/null || true)
    if [ -n "${t:-}" ]; then
      t=$(perl -e 'my $s=shift; printf "%02d:%02d:%02d", int($s/3600), int(($s%3600)/60), int($s%60)' "$t")
    else
      t="?"
    fi
    w=$(sips -g pixelWidth  "$f" 2>/dev/null | awk '/pixelWidth/{print $2}')
    h=$(sips -g pixelHeight "$f" 2>/dev/null | awk '/pixelHeight/{print $2}')
    case "${w:-}" in ''|*[!0-9]*) w="?"; h="?" ;; esac

    name=$(printf '%s_%03d.jpg' "$(basename "$dest")" "$idx")
    cp "$f" "$dest/$name"
    printf '%s\t%sx%s\t%s\tt=%s\t%s\n' "$name" "$w" "$h" "$url" "$t" "$(date +%F)" >> "$dest/_fuentes.tsv"
    printf '  ✓ %s  (%sx%s)  t=%s\n' "$name" "$w" "$h" "$t" >&2
  done

  printf '%s' "$idx"
}

# ------------------------------------------------------------------ main
for arg in "${ARGS[@]}"; do
  if is_youtube "$arg"; then
    slug="yt_$(slugify "$(yt-dlp --no-warnings --print title "$arg" 2>/dev/null | head -1 || true)")"
    [ "$slug" = "yt_" ] && slug="yt_$(slugify "$arg")"
    dest="${OUTDIR:-$OUTBASE/$slug}"
    echo "▸ YouTube: $arg"
    echo "  destino: $dest"
    n=$(youtube_frames "$arg" "$dest" || printf 0)
    echo "  $n frame(s)."

  else
    case "$arg" in
      http://*|https://*)
        slug=$(steam_slug "$arg"); [ -z "$slug" ] && slug=$(slugify "$arg")
        dest="${OUTDIR:-$OUTBASE/$slug}"
        echo "▸ Raspando: $arg"
        echo "  destino: $dest"
        html=$(fetch_html "$arg")
        if [ "$DEBUG" = 1 ]; then
          mkdir -p "$dest"
          printf '%s' "$html" > "$dest/_pagina.html"
          echo "  ⚙ HTML guardado en $dest/_pagina.html ($(printf '%s' "$html" | wc -c | tr -d ' ') bytes)"
        fi
        # `|| true` obligatorio: grep devuelve 1 sin coincidencias y con set -e
        # eso mataría el script en silencio en vez de avisar.
        if is_artstation "$arg"; then
          # La API devuelve las URLs directas ya absolutas: no hay HTML que raspar.
          list=$(fetch_artstation "$arg" || true)
        else
          list=$(printf '%s' "$html" | extract_images \
                 | while IFS= read -r u; do absolutize "$arg" "$u"; echo; done \
                 | grep -E '^https?://' || true)
        fi
        list=$(printf '%s\n' "$list" | awk 'NF && !seen[$0]++')
        appid=$(printf '%s' "$arg" | perl -ne 'print $1 if m{store\.steampowered\.com/app/(\d+)}')
        [ -n "${appid:-}" ] && list=$(printf '%s\n' "$list" | steam_rank "$appid")
        if [ "$DEBUG" = 1 ]; then
          mkdir -p "$dest"
          printf '%s\n' "$list" > "$dest/_candidatas.txt"
          echo "  ⚙ $(printf '%s\n' "$list" | grep -c . || true) URL(s) candidata(s) en $dest/_candidatas.txt"
        fi
        if [ -z "$list" ]; then
          if [ "${LAST_HTTP:-000}" = "000" ]; then
            echo "  ✗ NO LLEGUÉ A LA PÁGINA. curl no pudo conectarse."
            echo "    No es que la página no tenga imágenes: no la bajé."
            [ -n "${LAST_ERR:-}" ] && echo "    curl dijo: $LAST_ERR"
            echo "    Causas típicas: sin internet, dominio bloqueado por un proxy o sandbox,"
            echo "    o DNS. Probá:  curl -sS -o /dev/null -w '%{http_code}\n' \"$arg\""
          elif [ "${LAST_HTTP}" != "200" ]; then
            echo "  ✗ EL SITIO RESPONDIÓ HTTP $LAST_HTTP (${LAST_BYTES} bytes)."
            echo "    403/429 = te bloqueó. 404 = la URL no existe. 5xx = problema del sitio."
          elif [ "${LAST_BYTES:-0}" -lt 2000 ]; then
            echo "  ✗ BAJÉ ALGO PERO ES DEMASIADO CHICO: $LAST_BYTES bytes con HTTP 200."
            echo "    Suele ser una página de consentimiento, un captcha o un redirect vacío."
          else
            echo "  ✗ BAJÉ LA PÁGINA (HTTP $LAST_HTTP, $LAST_BYTES bytes) pero no había imágenes en el HTML."
            echo "    La página carga las imágenes por JavaScript. Opciones:"
            echo "      • Si es ArtStation, Behance o similar, buscá su API JSON."
            echo "      • Abrí la imagen en una pestaña y pasame la URL directa del archivo."
            echo "      • Guardá la página completa y pasame la ruta del .html local."
            echo "    Con --debug te dejo el HTML crudo para mirarlo."
          fi
          continue
        fi
        n=$(printf '%s\n' "$list" | download_list "$dest" "$arg" || true)
        echo "  ${n:-0} imagen(es)."
        ;;
      *)
        slug=$(slugify "$arg")
        dest="${OUTDIR:-$OUTBASE/$slug}"
        echo "▸ Buscando ($ENGINE): $arg"
        echo "  destino: $dest"
        case "$ENGINE" in
          ddg)       list=$(search_ddg "$arg" || true)
                     if [ -z "$list" ]; then
                       echo "  ⚠ DuckDuckGo no respondió; reintento con openverse." >&2
                       list=$(search_openverse "$arg" || true)
                     fi ;;
          openverse) list=$(search_openverse "$arg" || true) ;;
          commons)   list=$(search_commons  "$arg" || true) ;;
          *) echo "motor desconocido: $ENGINE" >&2; exit 2 ;;
        esac
        [ -z "$list" ] && { echo "  ✗ sin resultados."; continue; }
        n=$(printf '%s\n' "$list" | awk '!seen[$0]++' | download_list "$dest" "$arg")
        echo "  ${n:-0} imagen(es)."
        ;;
    esac
  fi
done
