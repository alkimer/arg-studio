"""Vista local y resumen breve de una única intro registrada."""
import argparse
import base64
import csv
import mimetypes
import re
from collections import Counter
from html import escape
from pathlib import Path

import intro


def local(base, path, root):
    target = (base / path).resolve()
    if not target.is_relative_to(root) or not target.is_file():
        raise ValueError(f"Archivo ausente o ajeno a la intro: {target}")
    return target


def links(text, folder, root):
    def replace(m):
        path = local(folder, m[3], root)
        name, full = escape(m[2]), escape(str(path))
        if m[1]:
            # El visor puede recibir solo el HTML, sin acceso a la carpeta de arte.
            mime = mimetypes.guess_type(path.name)[0]
            if mime not in {"image/png", "image/jpeg", "image/webp", "image/gif", "image/avif"}:
                raise ValueError(f"Formato de imagen no admitido en el tablero: {path}")
            data = base64.b64encode(path.read_bytes()).decode("ascii")
            item = f'<img src="data:{mime};base64,{data}" alt="{name}">'
        else:
            item = f'<a href="{path.as_uri()}">{name}</a>'
        return f'{item}<code title="Seleccioná y copiá la ruta">{full}</code>'
    return re.sub(r'(!?)\[([^\]]+)\]\(([^)]+)\)', replace, text)


def shots(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if len({r["ID"] for r in rows}) != len(rows):
        raise ValueError("Hay planos con el mismo ID")
    totals = Counter(r["Estado"] for r in rows)
    summary = " · ".join(f"{n} {status.lower()}" for status, n in totals.items())
    columns = ("ID", "Origen", "IN", "OUT exclusivo", "Estado", "Acción")
    head = "".join(f"<th>{c}</th>" for c in columns)
    body = "".join("<tr>" + "".join(f"<td>{escape(r[c])}</td>" for c in columns)
                   + "</tr>" for r in rows)
    return (f'<details id="planos"><summary>Planos de rodaje · {len(rows)}</summary>'
            f'<p>{escape(summary)}</p><table><thead><tr>{head}</tr></thead>'
            f'<tbody>{body}</tbody></table></details>')


STYLE = """
*{box-sizing:border-box}html{background:#0d1e20;color:#eee9d9;font:17px/1.48 -apple-system,BlinkMacSystemFont,sans-serif}
body{margin:auto;max-width:1040px;padding:30px 5% 90px}h1{font-size:clamp(36px,5vw,62px);letter-spacing:-.04em;margin:0}
header,small{font-size:13px;color:#99cabe;letter-spacing:.1em;text-transform:uppercase}
h2,summary{font-size:23px;color:#ffbf86;cursor:pointer;font-weight:650}h2{cursor:auto;margin:8px 0}
section,details{padding:20px 0;border-bottom:1px solid #395456;overflow:auto}
p{margin:10px 0 16px}section p:first-of-type{color:#90dbcb}
a{color:#ffca9d;text-underline-offset:4px}a:hover{color:white}
img{display:block;width:100%;max-width:800px;height:auto;margin:12px auto}
code{display:block;font:13px/1.45 Menlo,monospace;overflow-wrap:anywhere;color:#bbd4cc;user-select:all;margin:6px 0 16px}
table{width:100%;border-collapse:collapse;font-size:15px;margin-top:16px}
td,th{padding:10px 12px;text-align:left;vertical-align:top;border-bottom:1px solid #355152}
th{color:#9cbfba}td:first-child,td:nth-child(2){white-space:nowrap}
tr:has(.active){background:#264441;color:#ffc68c}tr:has(.finished){color:#93dbc6}
footer{font-size:14px;margin-top:28px;color:#b6cbc6}li{margin-bottom:10px}
@media(max-width:600px){body{padding:18px}td,th{padding:6px}table{font-size:14px}code{font-size:12px}}
"""


def render(it, root, source, text):
    import markdown
    sections = re.split(r"^## (.+)$", text, flags=re.M)
    if sections[1] != "Para retomar" or sections[3] != "Tareas":
        raise ValueError("Revisar las secciones iniciales del tablero")
    html = [f'<!doctype html><html lang="es"><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(it["nombre"])} · Tablero de producción</title><style>{STYLE}</style>'
            f'<body><header>La Babosa &nbsp; / &nbsp; Producción de tráiler</header>'
            f'<h1>{escape(it["nombre"])}</h1>'
            f'<small>Montaje vigente en Blender · {escape(it["blend_vigente"])}</small>']
    for title, content in zip(sections[1::2], sections[2::2]):
        body = markdown.markdown(links(content, source.parent, root), extensions=["tables"])
        if title == "Para retomar":
            html.append(f'<section><h2>{title}</h2>{body}</section>')
            continue
        if title == "Tareas":
            body = re.sub(r'<td>(En revisión|Reabierto|En curso|Bloqueado)</td>',
                          r'<td class="active">\1</td>', body)
            body = re.sub(r'<td>(Hecho|Aprobado)</td>', r'<td class="finished">\1</td>', body)
        opened = " open" if title == "Tareas" else ""
        html.append(f'<details{opened}><summary>{escape(title)}</summary>{body}</details>')
        if title == "Tareas" and it.get("planos"):
            html.append(shots(local(root, it["planos"], root)))
    html.append('<footer>Para abrir un archivo en Finder, copiá la ruta y usá ⇧⌘G. '
                'Para ver la última revisión, recargá esta página.</footer></body></html>')
    return "\n".join(html)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nombre")
    parser.add_argument("--resumen", action="store_true")
    args = parser.parse_args()
    it = intro.buscar(args.nombre)
    if not it.get("tablero"):
        parser.error(f'{it["nombre"]} todavía no tiene tablero propio')
    root = (intro.REPO / it["carpeta"]).resolve()
    if root != (intro.REGISTRO.parent / it["id"]).resolve():
        parser.error("La carpeta no coincide con el identificador de la intro")
    source = local(root, it["tablero"], root / "seguimiento")
    dest = source.with_suffix(".html")
    text = source.read_text(encoding="utf-8")
    if args.resumen:
        header = text.split("\n## Tareas", 1)[0]
        print(re.sub(r'!?\[[^\]]*\]\(([^)]+)\)',
                     lambda m: str(local(source.parent, m[1], root)), header))
    else:
        page = render(it, root, source, text)
        temp = dest.with_suffix(".html.tmp")
        temp.write_text(page, encoding="utf-8")
        temp.replace(dest)
    print(dest)


if __name__ == "__main__":
    main()
