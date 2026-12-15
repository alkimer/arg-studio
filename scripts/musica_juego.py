#!/usr/bin/env python3
"""
musica_juego.py — los MP3 del reproductor de Cristian: alta, baja, renombre y mudanza.

Lo usa el visor (pestaña Reproductor). Trabaja directo sobre la carpeta que lee el juego:

    <Unity>/Assets/StreamingAssets/Musica/<Carpeta>/<tema>.mp3

El reproductor (ReproductorMP3.cs) muestra una carpeta por artista y los temas en orden alfabético por
nombre de archivo, y relee el disco cada vez que se abre. Por eso acá no hay base de datos: el archivo manda.

  · Cada archivo se mueve con su .meta, para que Unity conserve el GUID.
  · Una carpeta con variable global «MP3 <carpeta>» en AC (hoy: Tangos) está atada a un puzzle: no se
    renombra, no se borra y no se deja vacía.
  · Borrar manda a .papelera/musica/ y se puede restaurar. Nada se pisa.
"""
from __future__ import annotations

import filecmp
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import unicodedata
import zipfile
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qs, urlparse

REPO = Path(__file__).resolve().parent.parent
UNITY = Path(os.environ.get("ARG_UNITY", Path.home() / "UnityProjects" / "ARG2026"))
MUSICA = UNITY / "Assets" / "StreamingAssets" / "Musica"
VARIABLES = UNITY / "Assets" / "ARG2026" / "Managers" / "ARG2026_VariablesManager.asset"
PAPELERA = Path(os.environ.get("ARG_PAPELERA_MUSICA", REPO / ".papelera" / "musica"))
MANIFIESTO = PAPELERA / "papelera.json"

CONVERTIBLES = {".wav", ".m4a", ".aac", ".ogg", ".opus", ".flac", ".aif", ".aiff"}
AUDIO = {".mp3"} | CONVERTIBLES
MAX_SUBIDA = 2 * 1024 ** 3          # un zip con una discografía entra; algo más grande es un error
MAX_DESCOMPRIMIDO = 4 * 1024 ** 3   # contra un zip bomba
RADIO_DEFECTO, RADIO_TOPE = 10, 100   # una radio de YouTube no termina nunca: siempre lleva un máximo
HOSTS_YT = {"youtube.com", "www.youtube.com", "m.youtube.com", "music.youtube.com", "youtu.be"}

CANDADO = threading.RLock()         # el server atiende en hilos: una operación de archivos por vez
DESCARGAS: list[dict] = []          # trabajos de YouTube de esta corrida del visor
_PROCESOS: dict[str, subprocess.Popen] = {}
_DURACIONES: dict[tuple, float] = {}


# ───────────────────────────────────────────── nombres y rutas
def limpiar_nombre(crudo: str) -> str:
    """Nombre válido en Mac y en Windows (el juego se compila para los dos)."""
    s = unicodedata.normalize("NFC", str(crudo or ""))
    # yt-dlp cambia los caracteres prohibidos por sus gemelos anchos, que la fuente del juego puede no tener
    s = s.translate(str.maketrans({"：": "-", "／": "-", "⧸": "-", "＂": "'", "？": "", "｜": "-",
                                   "＊": "", "＜": "(", "＞": ")", "＼": "-", "⧹": "-"}))
    s = s.translate(str.maketrans({":": "-", "/": "-", "\\": "-", '"': "'", "?": "", "|": "-",
                                   "*": "", "<": "(", ">": ")"}))
    s = re.sub(r"[\x00-\x1f\x7f]", "", s)
    s = re.sub(r"\s+", " ", s).strip().strip(".").strip()
    while len(s.encode("utf-8")) > 200:
        s = s[:-1].rstrip(" .")
    if not s:
        raise ValueError("el nombre quedó vacío")
    if re.fullmatch(r"(?i)(con|prn|aux|nul|com\d|lpt\d)(\..*)?", s):
        raise ValueError(f"«{s}» es un nombre reservado en Windows")
    return s


def _parte(nombre: str) -> str:
    """Un nombre que ya existe en disco: se usa tal cual, pero nunca puede salir de la carpeta."""
    n = str(nombre or "")
    if not n or n.startswith(".") or "/" in n or "\\" in n or "\x00" in n:
        raise ValueError(f"nombre inválido: «{n}»")
    return n


def _carpeta(nombre: str) -> Path:
    p = MUSICA / _parte(nombre)
    if not p.is_dir() or p.is_symlink():
        raise ValueError(f"no existe la carpeta «{nombre}»")
    return p


def ruta_tema(carpeta: str, archivo: str) -> Path:
    p = _carpeta(carpeta) / _parte(archivo)
    if p.suffix.lower() != ".mp3" or not p.is_file() or p.is_symlink():
        raise ValueError(f"no existe el tema «{carpeta}/{archivo}»")
    return p


def _meta(p: Path) -> Path:
    return p.with_name(p.name + ".meta")


def _temas(dir_: Path) -> list[Path]:
    return sorted((f for f in dir_.iterdir() if f.is_file() and f.suffix.lower() == ".mp3"
                   and not f.name.startswith(".")), key=lambda f: f.name.upper())


def _mover(origen: Path, destino: Path) -> None:
    """Mueve archivo o carpeta con su .meta. Nunca pisa; permite cambiar solo mayúsculas."""
    if destino.exists() and not destino.samefile(origen):
        raise ValueError(f"ya existe «{destino.name}» en «{destino.parent.name}»")
    m = _meta(origen)
    shutil.move(str(origen), str(destino))
    if m.exists():
        os.replace(m, _meta(destino))


# ───────────────────────────────────────────── carpetas atadas al juego
def llaves() -> set[str]:
    """Carpetas con una variable global «MP3 <carpeta>» en Adventure Creator."""
    try:
        txt = VARIABLES.read_text(encoding="utf-8")
    except OSError:
        return set()
    return {m.strip().strip("'\"").lower() for m in re.findall(r"^\s*-? ?label: MP3 (.+)$", txt, re.M)}


def _exigir_libre(carpeta: str) -> None:
    if carpeta.lower() in llaves():
        raise ValueError(f"«{carpeta}» está atada a la variable «MP3 {carpeta}» del juego: "
                         "si se renombra o se borra, se rompe el puzzle")


# ───────────────────────────────────────────── listado
def duracion(p: Path) -> float:
    st = p.stat()
    clave = (str(p), st.st_mtime_ns, st.st_size)
    if clave not in _DURACIONES:
        try:
            r = subprocess.run(["ffprobe", "-v", "error", "-f", "mp3", "-show_entries", "format=duration",
                                "-of", "csv=p=0", "file:" + str(p)], capture_output=True, text=True, timeout=30)
            _DURACIONES[clave] = round(float(r.stdout.strip()), 1)
        except (OSError, ValueError, subprocess.SubprocessError):
            _DURACIONES[clave] = 0
    return _DURACIONES[clave]


def listar() -> dict:
    if not MUSICA.is_dir():
        raise ValueError(f"no encuentro la carpeta de música del juego: {MUSICA}")
    atadas = llaves()
    out = []
    with CANDADO:
        for d in sorted((d for d in MUSICA.iterdir() if d.is_dir() and not d.name.startswith(".")),
                        key=lambda d: d.name.upper()):
            out.append({"nombre": d.name, "atada": d.name.lower() in atadas,
                        "temas": [{"archivo": f.name, "titulo": f.stem, "bytes": f.stat().st_size,
                                   "segundos": duracion(f)} for f in _temas(d)]})
        papelera = [{k: e[k] for k in ("id", "que", "carpeta", "nombre", "fecha")} for e in _manifiesto()][::-1]
    return {"raiz": str(MUSICA), "carpetas": out, "papelera": papelera,
            "descargas": [dict(d) for d in DESCARGAS[-12:]][::-1]}


# ───────────────────────────────────────────── ABM
def crear_carpeta(nombre: str) -> str:
    n = limpiar_nombre(nombre)
    if n.startswith("."):
        raise ValueError("el nombre no puede empezar con un punto")
    with CANDADO:
        if (MUSICA / n).exists():
            raise ValueError(f"ya existe la carpeta «{n}»")
        (MUSICA / n).mkdir()
    return n


def renombrar_carpeta(carpeta: str, nuevo: str) -> str:
    n = limpiar_nombre(nuevo)
    with CANDADO:
        origen = _carpeta(carpeta)
        if n == carpeta:
            return n
        _exigir_libre(carpeta)
        _mover(origen, MUSICA / n)
    return n


def editar_temas(temas: list[dict], carpeta_nueva: str = "", titulo: str = "") -> int:
    """Mueve uno o varios temas a otra carpeta y, si es uno solo, también lo puede renombrar."""
    if not temas:
        raise ValueError("no hay temas elegidos")
    if titulo and len(temas) != 1:
        raise ValueError("se renombra de a un tema")
    with CANDADO:
        plan = []
        for x in temas:
            origen = ruta_tema(x.get("carpeta", ""), x.get("archivo", ""))
            dir_ = _carpeta(carpeta_nueva) if carpeta_nueva else origen.parent
            # quien escribe el título puede poner «.mp3» de más
            nombre = limpiar_nombre(re.sub(r"(?i)\.mp3$", "", titulo)) + ".mp3" if titulo else origen.name
            destino = dir_ / nombre
            if destino == origen:
                continue
            if destino.exists() and not destino.samefile(origen):
                raise ValueError(f"ya existe «{nombre}» en «{dir_.name}»")
            plan.append((origen, destino))
        if len({str(d).lower() for _, d in plan}) != len(plan):
            raise ValueError("hay dos temas elegidos con el mismo nombre: renombrá uno antes")
        _exigir_que_queden([o for o, d in plan if o.parent != d.parent])
        for origen, destino in plan:
            _mover(origen, destino)
    return len(plan)


def _exigir_que_queden(salen: list[Path]) -> None:
    for dir_ in {p.parent for p in salen}:
        n = sum(p.parent == dir_ for p in salen)
        if dir_.name.lower() in llaves() and n >= len(_temas(dir_)):
            raise ValueError(f"«{dir_.name}» quedaría vacía y un puzzle la necesita: agregá otro tema antes")


# ───────────────────────────────────────────── papelera
def _manifiesto() -> list[dict]:
    try:
        return json.loads(MANIFIESTO.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []


def _guardar_manifiesto(m: list[dict]) -> None:
    PAPELERA.mkdir(parents=True, exist_ok=True)
    tmp = MANIFIESTO.with_suffix(".tmp")
    tmp.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, MANIFIESTO)


def _tirar(p: Path, que: str) -> None:
    ahora = datetime.now()
    pid = ahora.strftime("%Y%m%d_%H%M%S_%f")
    (PAPELERA / pid).mkdir(parents=True)
    carpeta = p.parent.name if que == "tema" else p.name
    _mover(p, PAPELERA / pid / p.name)
    _guardar_manifiesto(_manifiesto() + [{"id": pid, "que": que, "carpeta": carpeta, "nombre": p.name,
                                          "fecha": ahora.isoformat(timespec="seconds")}])


def borrar_temas(temas: list[dict]) -> int:
    with CANDADO:
        rutas = list(dict.fromkeys(ruta_tema(x.get("carpeta", ""), x.get("archivo", "")) for x in temas))
        _exigir_que_queden(rutas)
        for p in rutas:
            _tirar(p, "tema")
    return len(rutas)


def borrar_carpeta(carpeta: str) -> None:
    with CANDADO:
        p = _carpeta(carpeta)
        _exigir_libre(carpeta)
        _tirar(p, "carpeta")


def restaurar(pid: str) -> None:
    with CANDADO:
        man = _manifiesto()
        e = next((x for x in man if x["id"] == pid), None)
        if not e:
            raise ValueError("eso ya no está en la papelera")
        dir_ = MUSICA if e["que"] == "carpeta" else MUSICA / e["carpeta"]
        dir_.mkdir(exist_ok=True)
        _mover(PAPELERA / pid / e["nombre"], dir_ / e["nombre"])
        _guardar_manifiesto([x for x in man if x["id"] != pid])
        shutil.rmtree(PAPELERA / pid, ignore_errors=True)


# ───────────────────────────────────────────── entrada de audio
def _es_mp3(p: Path) -> bool:
    # -f mp3 obligatorio: sin eso ffprobe adivina el formato y un «.mp3» podría ser una lista que apunta a otro lado
    r = subprocess.run(["ffprobe", "-v", "error", "-f", "mp3", "-select_streams", "a:0", "-show_entries",
                        "stream=codec_name,sample_rate", "-of", "csv=p=0", "file:" + str(p)],
                       capture_output=True, text=True, timeout=60)
    return bool(re.match(r"mp3,[1-9]\d*", r.stdout.strip()))


def _a_mp3(origen: Path, destino: Path) -> None:
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-protocol_whitelist", "file", "-i", "file:" + str(origen),
                        "-map", "0:a:0", "-vn", "-c:a", "libmp3lame", "-q:a", "0", "file:" + str(destino)],
                       capture_output=True, text=True, timeout=1800)
    if r.returncode:
        raise ValueError("no pude convertirlo a mp3: " + r.stderr.strip()[-200:])


def incorporar(p: Path, carpeta: str, titulo: str, tmp: Path) -> dict:
    """Mete un audio ya bajado en la carpeta del juego. Devuelve {archivo, repetido}."""
    if p.suffix.lower() in CONVERTIBLES:
        mp3 = Path(tempfile.mkdtemp(dir=tmp)) / "tema.mp3"
        _a_mp3(p, mp3)
        p = mp3
    elif p.suffix.lower() != ".mp3" or not _es_mp3(p):
        raise ValueError("no es un mp3 válido")
    base = limpiar_nombre(titulo)
    with CANDADO:
        dir_ = _carpeta(carpeta)
        destino, n = dir_ / f"{base}.mp3", 2
        while destino.exists():
            if filecmp.cmp(p, destino, shallow=False):
                return {"archivo": destino.name, "repetido": True}
            destino, n = dir_ / f"{base} ({n}).mp3", n + 1
        # copiar al lado con otro nombre y recién ahí renombrar: el juego nunca ve un mp3 a medias
        parcial = dir_ / f".{os.getpid()}_{threading.get_ident()}.parcial"
        try:
            shutil.copyfile(p, parcial)
            os.replace(parcial, destino)
        finally:
            parcial.unlink(missing_ok=True)
    return {"archivo": destino.name, "repetido": False}


def _nombre_zip(i: zipfile.ZipInfo) -> str:
    n = i.filename
    if not i.flag_bits & 0x800:   # zip sin marca UTF-8: el Finder igual los escribe en UTF-8
        try:
            n = n.encode("cp437").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            pass
    return n.replace("\\", "/")


def subir(stream, largo: int, carpeta: str, nombre: str) -> dict:
    """Un audio o un zip que llega crudo por HTTP. Del zip entran los audios de cualquier subcarpeta."""
    nombre = str(nombre or "").replace("\\", "/").rsplit("/", 1)[-1]
    ext = Path(nombre).suffix.lower()
    if ext != ".zip" and ext not in AUDIO:
        raise ValueError(f"«{nombre}» no es un zip ni un audio")
    if not 0 < largo <= MAX_SUBIDA:
        raise ValueError("el archivo está vacío o pasa los 2 GB")
    _carpeta(carpeta)
    agregados, repetidos, fallados = [], [], []
    with tempfile.TemporaryDirectory(prefix="arg_musica_") as t:
        tmp = Path(t)
        crudo = tmp / f"subida{ext}"
        with crudo.open("wb") as fh:
            falta = largo
            while falta:
                b = stream.read(min(1024 * 1024, falta))
                if not b:
                    raise ValueError("la subida se cortó antes de terminar")
                fh.write(b)
                falta -= len(b)

        def meter(p: Path, titulo: str, etiqueta: str):
            try:
                r = incorporar(p, carpeta, titulo, tmp)
                (repetidos if r["repetido"] else agregados).append(r["archivo"])
            except (ValueError, OSError, subprocess.SubprocessError) as e:
                fallados.append({"nombre": etiqueta, "error": str(e)})

        if ext != ".zip":
            meter(crudo, Path(nombre).stem, nombre)
        else:
            try:
                z = zipfile.ZipFile(crudo)
            except zipfile.BadZipFile:
                raise ValueError("el zip está roto") from None
            with z:
                audios = []
                for i in z.infolist():
                    ruta = _nombre_zip(i)
                    hoja = ruta.rsplit("/", 1)[-1]
                    if i.is_dir() or ruta.startswith("__MACOSX/") or hoja.startswith("."):
                        continue
                    if Path(hoja).suffix.lower() in AUDIO:
                        audios.append((i, hoja))
                if not audios:
                    raise ValueError("el zip no trae ningún audio")
                if sum(i.file_size for i, _ in audios) > MAX_DESCOMPRIMIDO:
                    raise ValueError("el zip descomprimido pasa los 4 GB")
                for n, (i, hoja) in enumerate(audios):
                    # nombre propio en disco: el del zip no se usa nunca como ruta
                    p = tmp / f"z{n}{Path(hoja).suffix.lower()}"
                    try:
                        with z.open(i) as src, p.open("wb") as dst:
                            shutil.copyfileobj(src, dst)
                    except (RuntimeError, NotImplementedError, zipfile.BadZipFile) as e:
                        fallados.append({"nombre": hoja, "error": f"no pude descomprimirlo: {e}"})
                    else:
                        meter(p, Path(hoja).stem, hoja)
                    p.unlink(missing_ok=True)
    return {"agregados": agregados, "repetidos": repetidos, "fallados": fallados}


# ───────────────────────────────────────────── YouTube
def es_radio(q: dict) -> bool:
    """Los links con start_radio o una lista «RD…» son mezclas que YouTube va armando sobre la marcha."""
    lista = (q.get("list") or [""])[0]
    return bool(lista) and (lista.startswith("RD") or "start_radio" in q)


def bajar_youtube(url: str, carpeta: str, titulo: str = "", lista: bool = False, maximo=RADIO_DEFECTO) -> dict:
    """Un video, una lista entera, o una radio de YouTube: el video y los que le siguen, hasta `maximo`."""
    url = str(url or "").strip()
    u = urlparse(url)
    if u.scheme not in ("http", "https") or (u.hostname or "").lower() not in HOSTS_YT:
        raise ValueError("eso no es una dirección de YouTube")
    q = parse_qs(u.query)
    radio = es_radio(q)
    if radio:
        try:
            maximo = int(maximo)
        except (TypeError, ValueError):
            maximo = 0
        if not 1 <= maximo <= RADIO_TOPE:
            raise ValueError(f"la cantidad de canciones de la radio va de 1 a {RADIO_TOPE}")
        lista = maximo > 1
    if lista and "list" not in q:
        raise ValueError("esa dirección no tiene una lista de reproducción")
    if u.path.rstrip("/") == "/playlist" and not lista and not radio:
        raise ValueError("es una lista completa: tildá «bajar la lista entera»")
    if not lista and not radio and (u.hostname or "").lower() != "youtu.be" and "v" not in q \
            and not re.match(r"/(shorts|live|embed)/", u.path):
        raise ValueError("la dirección no es de un video")
    _carpeta(carpeta)
    if titulo:
        titulo = limpiar_nombre(re.sub(r"(?i)\.mp3$", "", titulo))
    for prog in ("yt-dlp", "ffmpeg"):
        if not shutil.which(prog):
            raise ValueError(f"falta {prog} en esta Mac")
    j = {"id": datetime.now().strftime("%Y%m%d_%H%M%S_%f"), "url": url, "carpeta": carpeta,
         "estado": "bajando", "progreso": 0, "detalle": "", "item": "", "agregados": [], "repetidos": [], "fallados": []}
    DESCARGAS.append(j)
    threading.Thread(target=_bajar, args=(j, "" if lista else titulo, lista, maximo if radio else 0),
                     daemon=True).start()
    return dict(j)


def _bajar(j: dict, titulo: str, lista: bool, maximo: int = 0) -> None:
    try:
        with tempfile.TemporaryDirectory(prefix="arg_youtube_") as t:
            tmp = Path(t)
            cmd = ["yt-dlp", "--ignore-config", "--no-update", "--newline", "--no-colors",
                   "--yes-playlist" if lista else "--no-playlist", "--ignore-errors",
                   *(["--playlist-items", f"1:{maximo}"] if maximo else []),
                   "-f", "bestaudio/best", "-x", "--audio-format", "mp3", "--audio-quality", "0",
                   "--progress-template", "download:ARG|%(progress._percent_str)s|%(info.title)s",
                   # una subcarpeta por video: dos con el mismo título no se pisan
                   "-o", str(tmp / "%(autonumber)05d_%(id)s" / "%(title).150B.%(ext)s"), "--", j["url"]]
            p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                 encoding="utf-8", errors="replace", start_new_session=True)
            _PROCESOS[j["id"]] = p
            errores = []
            for linea in p.stdout:
                linea = linea.strip()
                if m := re.match(r"\[download\] Downloading item (\d+) of (\d+)", linea):
                    j["item"] = f"{m[1]}/{m[2]}"
                if linea.startswith("ARG|"):
                    _, pct, det = linea.split("|", 2)
                    m = re.search(r"[\d.]+", pct)
                    j["progreso"], j["detalle"] = float(m.group()) if m else 0, det
                elif linea.startswith("[ExtractAudio]"):
                    j["progreso"] = 100
                elif linea.startswith("ERROR: "):
                    errores.append(linea[6:].strip())
            p.wait()
            if j["estado"] == "cancelada":
                return
            j["fallados"] += [{"nombre": "YouTube", "error": e} for e in errores]
            if any("403" in e for e in errores):
                j["fallados"].insert(0, {"nombre": "yt-dlp", "error": "YouTube rechazó la descarga. Casi siempre es "
                                         "porque yt-dlp quedó viejo: corré «brew upgrade yt-dlp» y probá de nuevo"})
            for f in sorted(tmp.glob("*/*.mp3")):
                try:
                    r = incorporar(f, j["carpeta"], titulo or f.stem, tmp)
                    j["repetidos" if r["repetido"] else "agregados"].append(r["archivo"])
                except (ValueError, OSError, subprocess.SubprocessError) as e:
                    j["fallados"].append({"nombre": f.stem, "error": str(e)})
            if not j["agregados"] and not j["repetidos"]:
                if not j["fallados"]:
                    j["fallados"].append({"nombre": "YouTube", "error": "no bajó ningún audio"})
                j["estado"] = "falló"
            else:
                j["estado"] = "lista"
    except Exception as e:  # noqa: BLE001  el hilo no tiene a quién contarle: queda en la ficha del trabajo
        j["fallados"].append({"nombre": "YouTube", "error": str(e)})
        j["estado"] = "falló"
    finally:
        _PROCESOS.pop(j["id"], None)


def cancelar(jid: str) -> None:
    j = next((d for d in DESCARGAS if d["id"] == jid), None)
    p = _PROCESOS.get(jid)
    if not j or not p or p.poll() is not None:
        raise ValueError("esa descarga ya terminó")
    j["estado"] = "cancelada"
    os.killpg(p.pid, 15)   # el grupo entero: yt-dlp y el ffmpeg que haya lanzado


# ───────────────────────────────────────────── entrada única desde el visor
def operar(b: dict) -> dict:
    op = b.get("op")
    if op == "crear_carpeta":
        return {"carpeta": crear_carpeta(b.get("nombre", ""))}
    if op == "renombrar_carpeta":
        return {"carpeta": renombrar_carpeta(b.get("carpeta", ""), b.get("nombre", ""))}
    if op == "borrar_carpeta":
        borrar_carpeta(b.get("carpeta", ""))
        return {"n": 1}
    if op == "editar":
        return {"n": editar_temas(b.get("temas") or [], b.get("carpeta", ""), b.get("titulo", ""))}
    if op == "borrar":
        return {"n": borrar_temas(b.get("temas") or [])}
    if op == "restaurar":
        restaurar(b.get("id", ""))
        return {"n": 1}
    if op == "youtube":
        return {"descarga": bajar_youtube(b.get("url", ""), b.get("carpeta", ""), b.get("titulo", ""),
                                          bool(b.get("lista")), b.get("maximo", RADIO_DEFECTO))}
    if op == "cancelar":
        cancelar(b.get("id", ""))
        return {"n": 1}
    if op == "abrir":
        subprocess.Popen(["open", str(_carpeta(b["carpeta"]) if b.get("carpeta") else MUSICA)])
        return {"n": 1}
    raise ValueError(f"operación desconocida: {op}")
