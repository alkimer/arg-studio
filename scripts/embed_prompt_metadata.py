#!/usr/bin/env python3
"""Embebe (y lee) el prompt de Midjourney dentro del propio fichero de imagen.

Sin dependencias: sólo biblioteca estándar de Python 3.

- PNG  -> chunks de texto `tEXt` (latin-1) o `iTXt` (UTF-8) = lo que los visores
          muestran como "PNG Info". Es el caso principal: Midjourney entrega PNG.
- JPEG -> segmento de comentario `COM` (legible por casi cualquier herramienta).
          Si `exiftool` está instalado, además se escribe EXIF real
          (ImageDescription / Software / UserComment).
- WEBP -> no se embebe con stdlib. Se avisa y se deja sólo el sidecar
          (conviértelo a PNG si necesitas metadatos dentro del fichero).

Siempre se escribe además un *sidecar* `<imagen>.prompt.json` con los mismos datos.

Uso:
    python3 scripts/embed_prompt_metadata.py embed IMAGEN --from-json metadata.json
    python3 scripts/embed_prompt_metadata.py embed IMAGEN --prompt "un faro roto --ar 16:9"
    python3 scripts/embed_prompt_metadata.py embed IMAGEN --from-json m.json --set variante=noche
    python3 scripts/embed_prompt_metadata.py read  IMAGEN
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

PNG_SIG = b"\x89PNG\r\n\x1a\n"
JPEG_SOI = b"\xff\xd8"
COM_PREFIX = b"arg-studio:"
SOFTWARE = "Midjourney (prompt: arg-studio agents)"
TEXT_CHUNKS = (b"tEXt", b"iTXt", b"zTXt")
JPEG_STANDALONE = {0x01, 0xD8, 0xD9} | set(range(0xD0, 0xD8))


# ---------------------------------------------------------------- utilidades

def _fail(msg: str) -> "NoReturn":  # type: ignore[valid-type]
    print(f"ERROR: {msg}", file=sys.stderr)
    raise SystemExit(1)


def _atomic_write(path: Path, data: bytes) -> None:
    mode = path.stat().st_mode & 0o7777 if path.exists() else None
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=path.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        if mode is not None:
            os.chmod(tmp, mode)  # mkstemp crea 0600: conserva los permisos originales
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def _kind(data: bytes) -> str:
    if data.startswith(PNG_SIG):
        return "png"
    if data.startswith(JPEG_SOI):
        return "jpeg"
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "webp"
    return "desconocido"


# ---------------------------------------------------------------------- PNG

def _png_chunks(data: bytes) -> list[tuple[bytes, bytes]]:
    if not data.startswith(PNG_SIG):
        raise ValueError("no es un PNG válido")
    chunks: list[tuple[bytes, bytes]] = []
    pos = len(PNG_SIG)
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("PNG truncado (cabecera de chunk incompleta)")
        (length,) = struct.unpack(">I", data[pos : pos + 4])
        ctype = data[pos + 4 : pos + 8]
        start, end = pos + 8, pos + 8 + length
        if end + 4 > len(data):
            raise ValueError(f"PNG truncado en el chunk {ctype!r}")
        chunks.append((ctype, data[start:end]))
        pos = end + 4
        if ctype == b"IEND":
            break
    return chunks


def _png_keyword(cdata: bytes) -> str:
    return cdata.split(b"\x00", 1)[0].decode("latin-1", "replace")


def _png_make_text(key: str, value: str) -> tuple[bytes, bytes]:
    kb = key.encode("latin-1")
    if not 1 <= len(kb) <= 79:
        raise ValueError(f"clave PNG inválida (1-79 bytes): {key!r}")
    try:
        return b"tEXt", kb + b"\x00" + value.encode("latin-1")
    except UnicodeEncodeError:
        # iTXt: keyword \0 flag método lang \0 keyword_traducida \0 texto(UTF-8)
        return b"iTXt", kb + b"\x00\x00\x00" + b"\x00" + b"\x00" + value.encode("utf-8")


def _png_serialize(chunks: list[tuple[bytes, bytes]]) -> bytes:
    out = bytearray(PNG_SIG)
    for ctype, cdata in chunks:
        out += struct.pack(">I", len(cdata)) + ctype + cdata
        out += struct.pack(">I", zlib.crc32(ctype + cdata) & 0xFFFFFFFF)
    return bytes(out)


def _png_embed(data: bytes, fields: dict[str, str]) -> bytes:
    chunks = _png_chunks(data)
    kept = [
        c for c in chunks
        if not (c[0] in TEXT_CHUNKS and _png_keyword(c[1]) in fields)
    ]
    new = [_png_make_text(k, v) for k, v in fields.items()]
    anchor = next(
        (i for i, (t, _) in enumerate(kept) if t == b"IDAT"),
        next((i for i, (t, _) in enumerate(kept) if t == b"IEND"), len(kept)),
    )
    return _png_serialize(kept[:anchor] + new + kept[anchor:])


def _png_read(data: bytes) -> dict[str, str]:
    found: dict[str, str] = {}
    for ctype, cdata in _png_chunks(data):
        if ctype not in TEXT_CHUNKS:
            continue
        key = _png_keyword(cdata)
        rest = cdata.split(b"\x00", 1)[1] if b"\x00" in cdata else b""
        try:
            if ctype == b"tEXt":
                found[key] = rest.decode("latin-1")
            elif ctype == b"zTXt":
                found[key] = zlib.decompress(rest[1:]).decode("latin-1")
            else:  # iTXt
                flag, rest = rest[0], rest[2:]  # salta flag + método
                _lang, rest = rest.split(b"\x00", 1)
                _trans, rest = rest.split(b"\x00", 1)
                raw = zlib.decompress(rest) if flag else rest
                found[key] = raw.decode("utf-8", "replace")
        except Exception as exc:  # chunk corrupto: no rompas el resto
            found[key] = f"<ilegible: {exc}>"
    return found


# --------------------------------------------------------------------- JPEG

def _jpeg_split(data: bytes) -> tuple[list[tuple[int, bytes]], bytes]:
    """Devuelve (segmentos_de_cabecera, resto) partiendo en SOS."""
    if not data.startswith(JPEG_SOI):
        raise ValueError("no es un JPEG válido")
    segments: list[tuple[int, bytes]] = []
    pos = 2
    while pos + 1 < len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"marcador JPEG inesperado en offset {pos}")
        marker = data[pos + 1]
        if marker in JPEG_STANDALONE:
            pos += 2
            continue
        if marker == 0xDA:  # SOS: a partir de aquí van los datos comprimidos
            return segments, data[pos:]
        if pos + 4 > len(data):
            raise ValueError("JPEG truncado")
        (length,) = struct.unpack(">H", data[pos + 2 : pos + 4])
        end = pos + 2 + length
        if end > len(data):
            raise ValueError("JPEG truncado en segmento")
        segments.append((marker, data[pos + 4 : end]))
        pos = end
    return segments, b""


def _jpeg_embed(data: bytes, fields: dict[str, str]) -> bytes:
    segments, tail = _jpeg_split(data)
    payload = COM_PREFIX + json.dumps(fields, ensure_ascii=False).encode("utf-8")
    if len(payload) > 65533:  # cabe menos: reintenta sin el JSON completo
        slim = {k: v for k, v in fields.items() if k != "arg_studio"}
        payload = COM_PREFIX + json.dumps(slim, ensure_ascii=False).encode("utf-8")
        if len(payload) > 65533:
            raise ValueError("metadatos demasiado grandes para un segmento COM de JPEG")

    kept = [s for s in segments if not (s[0] == 0xFE and s[1].startswith(COM_PREFIX))]
    # Inserta tras la tanda inicial de APPn (para no desplazar JFIF/EXIF).
    idx = 0
    while idx < len(kept) and 0xE0 <= kept[idx][0] <= 0xEF:
        idx += 1
    kept.insert(idx, (0xFE, payload))

    out = bytearray(JPEG_SOI)
    for marker, seg in kept:
        out += bytes((0xFF, marker)) + struct.pack(">H", len(seg) + 2) + seg
    out += tail
    return bytes(out)


def _jpeg_read(data: bytes) -> dict[str, str]:
    segments, _ = _jpeg_split(data)
    found: dict[str, str] = {}
    for marker, seg in segments:
        if marker == 0xFE and seg.startswith(COM_PREFIX):
            try:
                found.update(json.loads(seg[len(COM_PREFIX) :].decode("utf-8")))
            except Exception as exc:
                found["COM"] = f"<ilegible: {exc}>"
        elif marker == 0xFE:
            found.setdefault("COM", seg.decode("utf-8", "replace"))
        elif marker == 0xE1 and seg.startswith(b"Exif\x00\x00"):
            found.setdefault("_exif", "presente (usa `exiftool` para leerlo completo)")
    return found


def _exiftool_write(path: Path, fields: dict[str, str]) -> bool:
    exe = shutil.which("exiftool")
    if not exe:
        return False
    cmd = [
        exe, "-overwrite_original", "-charset", "utf8",
        f"-ImageDescription={fields.get('prompt', '')}",
        f"-Software={fields.get('Software', SOFTWARE)}",
        f"-UserComment={fields.get('arg_studio', '')}",
        str(path),
    ]
    return subprocess.run(cmd, capture_output=True).returncode == 0


# ------------------------------------------------------------------ comandos

def _build_fields(args: argparse.Namespace) -> tuple[dict[str, str], dict]:
    meta: dict = {}
    if args.from_json:
        src = Path(args.from_json)
        if not src.is_file():
            _fail(f"no existe {src}")
        try:
            meta = json.loads(src.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            _fail(f"{src} no es JSON válido: {exc}")
        if not isinstance(meta, dict):
            _fail(f"{src} debe contener un objeto JSON")
    for pair in args.set or []:
        if "=" not in pair:
            _fail(f"--set espera clave=valor, recibido {pair!r}")
        k, v = pair.split("=", 1)
        meta[k] = v
    if args.prompt:
        meta["prompt"] = args.prompt

    prompt = str(meta.get("prompt") or "").strip()
    if not prompt:
        _fail("falta el prompt: usa --prompt o un --from-json con la clave \"prompt\"")

    params = prompt
    if meta.get("seed") not in (None, ""):
        params += f"\nSeed: {meta['seed']}"
    if meta.get("parametros"):
        params += "\nParams: " + json.dumps(meta["parametros"], ensure_ascii=False)

    fields = {
        "prompt": prompt,
        "parameters": params,          # clave que leen los visores tipo A1111
        "Description": prompt,
        "Software": SOFTWARE,
        "arg_studio": json.dumps(meta, ensure_ascii=False, sort_keys=True),
    }
    return fields, meta


def cmd_embed(args: argparse.Namespace) -> int:
    path = Path(args.image)
    if not path.is_file():
        _fail(f"no existe la imagen {path}")
    fields, meta = _build_fields(args)
    data = path.read_bytes()
    kind = _kind(data)
    if kind == "desconocido":
        _fail(f"formato no reconocido ({path.suffix or 'sin extensión'}): se esperaba PNG, JPEG o WEBP")

    if not args.no_sidecar:
        sidecar = path.with_suffix(path.suffix + ".prompt.json")
        sidecar.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"sidecar : {sidecar}")

    try:
        if kind == "png":
            _atomic_write(path, _png_embed(data, fields))
            print(f"embebido: {path} (PNG tEXt/iTXt: {', '.join(fields)})")
        elif kind == "jpeg":
            _atomic_write(path, _jpeg_embed(data, fields))
            extra = " + EXIF vía exiftool" if _exiftool_write(path, fields) else ""
            print(f"embebido: {path} (JPEG COM{extra})")
        elif kind == "webp":
            if _exiftool_write(path, fields):
                print(f"embebido: {path} (WEBP EXIF vía exiftool)")
            else:
                print(
                    f"AVISO: {path} es WEBP y no hay exiftool: SIN EMBEBER, sólo sidecar.\n"
                    "       Conviértelo a PNG si necesitas el prompt dentro del fichero.",
                    file=sys.stderr,
                )
    except ValueError as exc:
        _fail(f"{path}: {exc}")
    return 0


def cmd_read(args: argparse.Namespace) -> int:
    path = Path(args.image)
    if not path.is_file():
        _fail(f"no existe la imagen {path}")
    data = path.read_bytes()
    kind = _kind(data)
    try:
        if kind == "png":
            found = _png_read(data)
        elif kind == "jpeg":
            found = _jpeg_read(data)
        else:
            found = {}
            print(f"AVISO: formato {kind}: lectura no soportada por este script.", file=sys.stderr)
    except ValueError as exc:
        _fail(f"{path}: {exc}")

    sidecar = path.with_suffix(path.suffix + ".prompt.json")
    if not found:
        print(f"{path}: sin metadatos de texto embebidos.")
    for key, value in found.items():
        print(f"--- {key} ---\n{value}")
    if sidecar.is_file():
        print(f"\n(sidecar disponible: {sidecar})")
    return 0 if found else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="embed_prompt_metadata.py",
        description="Embebe/lee el prompt de Midjourney en los metadatos de la imagen (PNG Info / EXIF).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_embed = sub.add_parser("embed", help="escribe el prompt dentro de la imagen")
    p_embed.add_argument("image")
    p_embed.add_argument("--from-json", help="metadata.json del asset (usa su clave \"prompt\")")
    p_embed.add_argument("--prompt", help="prompt literal (tiene prioridad sobre --from-json)")
    p_embed.add_argument("--set", action="append", metavar="CLAVE=VALOR",
                         help="añade/sobrescribe un campo de metadatos (repetible)")
    p_embed.add_argument("--no-sidecar", action="store_true", help="no escribir <imagen>.prompt.json")
    p_embed.set_defaults(func=cmd_embed)

    p_read = sub.add_parser("read", help="muestra los metadatos embebidos")
    p_read.add_argument("image")
    p_read.set_defaults(func=cmd_read)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
