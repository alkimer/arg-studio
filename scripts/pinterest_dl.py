#!/usr/bin/env python3
"""
Baja todas las imagenes de un board de Pinterest en la maxima resolucion disponible.

Uso:
    python3 scripts/pinterest_dl.py <url del board> [-o DESTINO] [--cookies cookies.txt]

Ejemplos:
    python3 scripts/pinterest_dl.py https://ar.pinterest.com/marcoustarroz/arg-mood-board/
    python3 scripts/pinterest_dl.py <url> --cookies ~/cookies.txt

Todo cae en pint-moodboard-arg/ y se guarda SIEMPRE como .jpg (calidad 95),
convirtiendo png/webp/gif si hace falta. El nombre del archivo es el id del pin,
asi que volver a correrlo no duplica nada: saltea lo que ya bajo.

Solo stdlib. Si el board es secreto, exporta las cookies de Pinterest en formato
Netscape (extension "Get cookies.txt") y pasalas con --cookies.
"""
import argparse, http.cookiejar, io, json, os, re, subprocess, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

try:
    from PIL import Image
except ImportError:
    Image = None

DESTINO = "pint-moodboard-arg"   # todo lo del board va acá, siempre en .jpg

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36")

opener = None
JAR = http.cookiejar.CookieJar()   # captura csrftoken y demas del Set-Cookie
COOKIE_MANUAL = ""                 # lo que vino por --cookie-header


def cookie_actual():
    """Junta la cookie manual con lo que el server nos fue seteando (csrftoken)."""
    partes = [c for c in (COOKIE_MANUAL,) if c]
    manuales = {kv.split("=", 1)[0].strip() for kv in COOKIE_MANUAL.split(";") if "=" in kv}
    partes += [f"{c.name}={c.value}" for c in JAR if c.name not in manuales]
    return "; ".join(partes)


def csrf():
    return next((c.value for c in JAR if c.name == "csrftoken"), None)


def build_opener(cookies_file, cookie_header):
    """cookie_header gana sobre cookies_file. Puede venir de un archivo con --cookie-header @ruta."""
    global opener, COOKIE_MANUAL
    handlers = [urllib.request.HTTPCookieProcessor(JAR)]
    cabecera = None

    if cookie_header:
        cabecera = cookie_header.strip()
        if cabecera.startswith("@"):
            cabecera = open(os.path.expanduser(cabecera[1:])).read().strip()
        # tolera que peguen "Cookie: xxx" o el -H 'cookie: xxx' de un copy as cURL
        cabecera = re.sub(r"^-H\s*['\"]?", "", cabecera).strip()
        cabecera = re.sub(r"^cookie:\s*", "", cabecera, flags=re.I).strip().strip("'\"")
        n = cabecera.count("=")
        print(f"→ cookie header: {n} valores")
        if "_pinterest_sess" not in cabecera:
            print("  ⚠️  no veo _pinterest_sess en la cookie: puede que no alcance")
    elif cookies_file:
        mj = http.cookiejar.MozillaCookieJar()
        mj.load(os.path.expanduser(cookies_file), ignore_discard=True, ignore_expires=True)
        for c in mj:
            JAR.set_cookie(c)
        print(f"→ cookies cargadas del archivo: {len(mj)}")

    COOKIE_MANUAL = cabecera or ""
    opener = urllib.request.build_opener(*handlers)
    opener.addheaders = [("User-Agent", UA), ("Accept-Language", "es-AR,es;q=0.9,en;q=0.8")]


def get(url, referer=None, tries=3):
    for i in range(tries):
        req = urllib.request.Request(url)
        ck = cookie_actual()
        if ck and "pinimg.com" not in url:
            req.add_header("Cookie", ck)
        if referer:
            # pedido de API: Pinterest exige csrftoken y sus headers de app
            req.add_header("Referer", referer)
            req.add_header("X-Requested-With", "XMLHttpRequest")
            req.add_header("Accept", "application/json, text/javascript, */*, q=0.01")
            req.add_header("X-Pinterest-AppState", "active")
            req.add_header("X-Pinterest-PWS-Handler", "www/[username]/[slug].js")
            t = csrf()
            if t:
                req.add_header("X-CSRFToken", t)
        try:
            with opener.open(req, timeout=45) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and i < tries - 1:
                time.sleep(2 * (i + 1)); continue
            raise
        except Exception:
            if i < tries - 1:
                time.sleep(2); continue
            raise


AYUDA_COOKIES = """
🔴 Pinterest no te deja ver el board sin login.

    Tiene activado 'lop_unauth_lockdown_board', asi que a un visitante anonimo le
    manda la pagina vacia: cero pins, cero imagenes. No es un bug del script.

OPCION A — sin instalar NADA (la recomendada):

  1. Abri el board en Chrome, logueado.
  2. F12 -> pestana Network -> recarga la pagina (Cmd+R).
  3. Click derecho sobre el primer pedido de la lista -> Copy -> Copy as cURL.
  4. Pega eso en un archivo, por ejemplo ~/pin_cookie.txt, y borra todo
     MENOS la linea que empieza con  -H 'cookie: ...'
     (o pega directamente el valor de esa cookie: el script tolera las dos formas)
  5. Corre:

     python3 scripts/pinterest_dl.py <url del board> --cookie-header @~/pin_cookie.txt

  Alternativa aun mas corta: F12 -> Application -> Storage -> Cookies ->
  https://ar.pinterest.com, y copia el valor de _pinterest_sess:

     python3 scripts/pinterest_dl.py <url> --cookie-header "_pinterest_sess=PEGA_ACA"

OPCION B — con la extension "Get cookies.txt LOCALLY", si la podes instalar:

     python3 scripts/pinterest_dl.py <url del board> --cookies ~/pinterest_cookies.txt

Las cookies que importan son _pinterest_sess y csrftoken.
"""


def resolver_board(board_url):
    """Devuelve el board_id. Primero por API, y si no, raspando el HTML."""
    base = urllib.parse.urlsplit(board_url)
    partes = [p for p in base.path.split("/") if p]
    if len(partes) >= 2:
        q = urllib.parse.urlencode({
            "source_url": base.path,
            "data": json.dumps({"options": {"username": partes[0], "slug": partes[1],
                                            "field_set_key": "detailed"},
                                "context": {}}, separators=(",", ":")),
        })
        try:
            d = json.loads(get(f"{base.scheme}://{base.netloc}/resource/BoardResource/get/?{q}",
                               referer=board_url))
            bid = (d.get("resource_response", {}).get("data") or {}).get("id")
            if bid:
                return str(bid)
        except Exception:
            pass

    html = get(board_url).decode("utf-8", "replace")
    for pat in (r'"board_id"\s*:\s*"?(\d{6,})',
                r'"id"\s*:\s*"(\d{15,})-\d"\s*,\s*"show_badge"',   # los "board tools"
                r'"type"\s*:\s*"board"\s*,\s*"id"\s*:\s*"(\d{6,})"',
                r'"id"\s*:\s*"(\d{6,})"\s*,\s*"type"\s*:\s*"board"'):
        m = re.search(pat, html)
        if m:
            return m.group(1)

    # ultimo recurso: el id largo que mas se repite en la pagina del board
    cuenta = {}
    for x in re.findall(r'"(\d{15,})(?:-\d)?"', html):
        cuenta[x] = cuenta.get(x, 0) + 1
    if cuenta:
        return max(cuenta.items(), key=lambda kv: kv[1])[0]

    if "lop_unauth_lockdown_board" in html and '"board_id"' not in html:
        raise SystemExit(AYUDA_COOKIES)
    raise SystemExit("No pude resolver el board_id.\n" + AYUDA_COOKIES)


def feed(board_id, board_url):
    """Pagina el BoardFeedResource y devuelve todos los pins."""
    base = urllib.parse.urlsplit(board_url)
    endpoint = f"{base.scheme}://{base.netloc}/resource/BoardFeedResource/get/"
    bookmark, pins, page = None, [], 0
    while True:
        opts = {"board_id": board_id, "page_size": 250, "prepend": False}
        if bookmark:
            opts["bookmarks"] = [bookmark]
        q = urllib.parse.urlencode({
            "source_url": base.path,
            "data": json.dumps({"options": opts, "context": {}}, separators=(",", ":")),
        })
        raw = get(f"{endpoint}?{q}", referer=board_url)
        data = json.loads(raw)
        batch = data.get("resource_response", {}).get("data", []) or []
        pins.extend(p for p in batch if isinstance(p, dict))
        page += 1
        print(f"  página {page}: {len(batch)} pins (total {len(pins)})")
        bookmark = (data.get("resource", {}).get("options", {}) or {}).get("bookmarks", [None])[0]
        if not batch or not bookmark or bookmark == "-end-":
            break
        time.sleep(0.4)
    return pins


def _cosechar(obj, cands, prof=0):
    """Recorre el pin entero juntando cualquier url de imagen con su ancho."""
    if prof > 6:
        return
    if isinstance(obj, dict):
        u = obj.get("url")
        if isinstance(u, str) and re.search(r"\.(jpe?g|png|webp|heic|gif)(\?|$)", u, re.I):
            cands.append((obj.get("width") or 0, u))
        for k in ("cover_image_url", "image_large_url", "image_medium_url", "image_url",
                  "thumbnail_url", "image_signature_url"):
            if isinstance(obj.get(k), str) and obj[k].startswith("http"):
                cands.append((0, obj[k]))
        for v in obj.values():
            _cosechar(v, cands, prof + 1)
    elif isinstance(obj, list):
        for v in obj:
            _cosechar(v, cands, prof + 1)


def best_url(pin):
    """Elige la variante de mayor resolucion y la fuerza a /originals/."""
    cands = []
    imgs = pin.get("images") or {}
    if isinstance(imgs, dict):
        for key, v in imgs.items():
            if isinstance(v, dict) and v.get("url"):
                cands.append((v.get("width") or 0, v["url"]))
    for k in ("image_large_url", "image_medium_url", "image_url"):
        if pin.get(k):
            cands.append((0, pin[k]))
    if not cands:
        # pins de video, story pins y carruseles: la imagen esta mas adentro
        _cosechar(pin, cands)
    if not cands:
        return None
    url = max(cands, key=lambda c: c[0])[1]
    # /236x/, /564x/, /736x/ ... -> /originals/
    return re.sub(r"/\d+x\d*/", "/originals/", url)


def _con_sips(blob, dest):
    """sips viene con macOS y abre lo que Pillow no: HEIC, HEIF, algunos webp."""
    tmp = dest + ".orig"
    with open(tmp, "wb") as f:
        f.write(blob)
    r = subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "95",
                        tmp, "--out", dest],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(tmp)
    return r.returncode == 0 and os.path.exists(dest) and os.path.getsize(dest) > 0


def a_jpg(blob, dest):
    """Guarda como JPEG de calidad alta, venga en el formato que venga."""
    if Image is not None:
        try:
            im = Image.open(io.BytesIO(blob))
            if im.mode in ("RGBA", "LA", "P"):
                fondo = Image.new("RGB", im.size, (255, 255, 255))
                im = im.convert("RGBA")
                fondo.paste(im, mask=im.split()[-1])
                im = fondo
            elif im.mode != "RGB":
                im = im.convert("RGB")
            im.save(dest, "JPEG", quality=95, subsampling=0, optimize=True)
            return True
        except Exception:
            pass   # HEIC y compania: que lo intente sips
    return _con_sips(blob, dest)


def download(pin, outdir):
    url = best_url(pin)
    if not url:
        return ("sin imagen", None)
    dest = os.path.join(outdir, f"{pin.get('id','sinid')}.jpg")
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return ("ya estaba", dest)
    # primero la original; si 404 o viene rota, se cae a la variante grande
    for candidate in (url,
                      re.sub(r"/originals/", "/1200x/", url),
                      re.sub(r"/originals/", "/736x/", url)):
        try:
            blob = get(candidate, tries=2)
            if len(blob) < 1024:
                continue
            if a_jpg(blob, dest):
                return ("ok", dest)
        except Exception:
            continue
    return ("falló", url)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("-o", "--out", default=DESTINO,
                    help=f"carpeta destino (por defecto {DESTINO}/)")
    ap.add_argument("--cookies", default=None, help="cookies.txt en formato Netscape")
    ap.add_argument("--cookie-header", default=None,
                    help="la cookie cruda de DevTools, o @ruta a un archivo que la contenga. "
                         "No necesita ninguna extension de Chrome.")
    ap.add_argument("-j", "--jobs", type=int, default=6)
    a = ap.parse_args()

    build_opener(a.cookies, a.cookie_header)
    board_url = a.url if a.url.endswith("/") else a.url + "/"
    outdir = a.out
    os.makedirs(outdir, exist_ok=True)

    print(f"→ board: {board_url}")
    bid = resolver_board(board_url)
    print(f"→ board_id: {bid}")
    pins = feed(bid, board_url)
    if not pins:
        raise SystemExit("El board resolvió pero no devolvió pins.\n" + AYUDA_COOKIES)
    print(f"→ {len(pins)} pins. Bajando a {outdir}/ con {a.jobs} hilos…")

    stats = {}
    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        for status, _ in ex.map(lambda p: download(p, outdir), pins):
            stats[status] = stats.get(status, 0) + 1
            done = sum(stats.values())
            if done % 25 == 0:
                print(f"  {done}/{len(pins)}")

    with open(os.path.join(outdir, "_pins.json"), "w") as f:
        json.dump([{"id": p.get("id"), "url": best_url(p),
                    "descripcion": p.get("grid_title") or p.get("description"),
                    "link": p.get("link")} for p in pins], f, ensure_ascii=False, indent=1)

    print("\n" + "  ".join(f"{k}: {v}" for k, v in sorted(stats.items())))
    print(f"metadatos → {outdir}/_pins.json")


if __name__ == "__main__":
    main()
