#!/usr/bin/env python3
"""Construye el grafo de dependencias de los puzzles y lo dibuja en Mermaid.

Sin dependencias: sólo biblioteca estándar de Python 3.

Lee `output/capitulo_XX/puzzles/*.json` y escribe un Markdown con:

- el grafo de dependencias en un bloque ```mermaid``` (se ve en PyCharm, en GitHub
  y en cualquier visor de Markdown, y su diff se lee como texto),
- la tabla de puzzles y la cadena de inventario (quién otorga y quién consume cada item),
- un informe de validación: ciclos, referencias rotas, items sin origen, aristas
  asimétricas, variables muertas y assets sin arte generado.

De dónde salen las aristas:

- `dependencias.requiere` / `dependencias.desbloquea`  -> dependencia declarada
- `items_otorgados` -> `items_requeridos`              -> cadena de inventario
- `logica_ac[].acciones` (escribe `var_*`) -> `logica_ac[].condiciones` (lee `var_*`)

Uso:
    python3 scripts/grafo_puzzles.py                      # todos los capítulos
    python3 scripts/grafo_puzzles.py --capitulo 03        # un capítulo (+ sus vecinos externos)
    python3 scripts/grafo_puzzles.py --con-escenarios --con-variables
    python3 scripts/grafo_puzzles.py --check              # sólo valida, no escribe
    python3 scripts/grafo_puzzles.py --stdout             # imprime el Markdown

Códigos de salida: 0 correcto · 1 hay errores · 2 hay avisos y se pidió --strict.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "output"
DESTINO = ROOT / "gdd" / "capitulos"

CAMPOS_OBLIGATORIOS = (
    "puzzle_id",
    "titulo",
    "escenario_principal",
    "dificultad",
    "descripcion_narrativa",
    "items_requeridos",
    "escenarios_requeridos",
    "pasos_solucion",
)
DIFICULTADES = ("Fácil", "Media", "Difícil")
EXT_IMAGEN = (".png", ".jpg", ".jpeg", ".webp")

RE_VAR = re.compile(r"\bvar_[0-9a-zA-Z_]+")
RE_CAP = re.compile(r"capitulo[_-]?([0-9A-Za-z]+)")
RE_ID = re.compile(r"[^0-9A-Za-z_]")

DIRS_ARTE = {"esc": OUTPUT / "escenarios", "item": OUTPUT / "items", "npc": OUTPUT / "personajes"}

CLASES_MERMAID = (
    "classDef aprobado fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1b5e20",
    "classDef propuesta fill:#fff8e1,stroke:#f9a825,color:#6d4c41",
    "classDef externo fill:#f5f5f5,stroke:#bdbdbd,stroke-dasharray:4 3,color:#616161",
    "classDef falta fill:#ffebee,stroke:#c62828,stroke-width:2px,color:#b71c1c",
    "classDef huerfano fill:#eceff1,stroke:#90a4ae,color:#455a64",
    "classDef escenario fill:#e3f2fd,stroke:#1565c0,color:#0d47a1",
)


# ---------------------------------------------------------------- utilidades

def _textos(valor) -> list[str]:
    """Normaliza a lista de strings lo que puede venir como string, lista o None."""
    if valor is None:
        return []
    if isinstance(valor, str):
        return [valor]
    if isinstance(valor, dict):
        return [str(v) for v in valor.values()]
    if isinstance(valor, (list, tuple)):
        out: list[str] = []
        for elem in valor:
            out.extend(_textos(elem))
        return out
    return [str(valor)]


def _ids(valor, clave: str) -> list[str]:
    """Extrae ids de una lista que puede ser de dicts (`{clave: id}`) o de strings."""
    if isinstance(valor, (str, dict)):
        valor = [valor]
    if not isinstance(valor, (list, tuple)):
        return []
    out: list[str] = []
    for elem in valor:
        if isinstance(elem, str):
            candidato = elem
        elif isinstance(elem, dict):
            candidato = elem.get(clave) or elem.get("id") or elem.get("nombre") or ""
        else:
            continue
        candidato = str(candidato).strip()
        if candidato and candidato not in out:
            out.append(candidato)
    return out


def _capitulo_de_path(path: Path) -> str:
    for parte in path.parts:
        m = RE_CAP.fullmatch(parte)
        if m:
            return m.group(1)
    return ""


def _norm_cap(cap: str) -> str:
    cap = str(cap).strip()
    return cap.zfill(2) if cap.isdigit() else cap


def _nid(valor: str) -> str:
    """Id seguro para Mermaid (sólo alfanuméricos y guión bajo)."""
    return RE_ID.sub("_", valor) or "n"


def _label(texto: str) -> str:
    """Escapa un texto para usarlo como etiqueta de nodo o arista en Mermaid."""
    return str(texto).replace('"', "#quot;").replace("\n", "<br/>").strip()


def _arte(asset_id: str) -> str:
    """Estado del arte de un asset en `output/` (para la tabla de producción)."""
    base = DIRS_ARTE.get(asset_id.split("_", 1)[0])
    if base is None:
        return "—"
    carpeta = base / asset_id
    if not carpeta.is_dir():
        return "pendiente"
    imagenes = [p for p in carpeta.iterdir() if p.suffix.lower() in EXT_IMAGEN]
    if imagenes:
        return f"{len(imagenes)} img"
    if (carpeta / "prompt.md").exists() or (carpeta / "metadata.json").exists():
        return "sólo prompt"
    return "carpeta vacía"


# ---------------------------------------------------------------- modelo

@dataclass
class Puzzle:
    pid: str
    titulo: str
    capitulo: str
    dificultad: str
    estado: str
    path: Path
    requiere: list[str] = field(default_factory=list)
    desbloquea: list[str] = field(default_factory=list)
    items_req: list[str] = field(default_factory=list)
    items_otorga: list[str] = field(default_factory=list)
    esc_principal: str = ""
    escenarios: list[str] = field(default_factory=list)
    esc_desbloquea: list[str] = field(default_factory=list)
    npcs: list[str] = field(default_factory=list)
    vars_decl: list[str] = field(default_factory=list)
    vars_set: list[str] = field(default_factory=list)
    vars_read: list[str] = field(default_factory=list)
    n_pistas: int = 0
    faltantes: list[str] = field(default_factory=list)

    @classmethod
    def desde_json(cls, data: dict, path: Path) -> "Puzzle":
        dep = data.get("dependencias") or {}
        dep = dep if isinstance(dep, dict) else {}
        logica = data.get("logica_ac") or []
        vars_set: list[str] = []
        vars_read: list[str] = []
        for regla in logica if isinstance(logica, list) else []:
            if not isinstance(regla, dict):
                continue
            vars_read += RE_VAR.findall(" ".join(_textos(regla.get("condiciones"))))
            vars_set += RE_VAR.findall(" ".join(_textos(regla.get("acciones"))))

        return cls(
            pid=str(data.get("puzzle_id") or path.stem).strip(),
            titulo=str(data.get("titulo") or path.stem).strip(),
            capitulo=_norm_cap(data.get("capitulo") or _capitulo_de_path(path) or "??"),
            dificultad=str(data.get("dificultad") or "").strip(),
            estado=str(data.get("estado") or "propuesta").strip().lower(),
            path=path,
            requiere=_ids(dep.get("requiere"), "puzzle_id"),
            desbloquea=_ids(dep.get("desbloquea"), "puzzle_id"),
            items_req=_ids(data.get("items_requeridos"), "item_id"),
            items_otorga=_ids(data.get("items_otorgados"), "item_id"),
            esc_principal=str(data.get("escenario_principal") or "").strip(),
            escenarios=_ids(data.get("escenarios_requeridos"), "escenario_id"),
            esc_desbloquea=_ids(data.get("escenarios_desbloqueados"), "escenario_id"),
            npcs=_ids(data.get("npcs_requeridos"), "npc_id"),
            vars_decl=_ids(data.get("variables_ac"), "nombre"),
            vars_set=sorted(set(vars_set)),
            vars_read=sorted(set(vars_read)),
            n_pistas=len(data.get("pistas") or []) if isinstance(data.get("pistas"), list) else 0,
            faltantes=[c for c in CAMPOS_OBLIGATORIOS if c not in data],
        )

    @property
    def rel(self) -> str:
        try:
            return str(self.path.relative_to(ROOT))
        except ValueError:
            return str(self.path)


@dataclass
class Arista:
    """Una relación de orden entre dos puzzles: `src` debe resolverse antes de `dst`."""
    src: str
    dst: str
    etiquetas: list[str] = field(default_factory=list)
    declarada: bool = False


@dataclass
class Grafo:
    puzzles: dict[str, Puzzle] = field(default_factory=dict)
    aristas: dict[tuple[str, str], Arista] = field(default_factory=dict)
    otorgantes: dict[str, list[str]] = field(default_factory=dict)
    consumidores: dict[str, list[str]] = field(default_factory=dict)
    errores: list[str] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)
    notas: list[str] = field(default_factory=list)

    def arista(self, src: str, dst: str, etiqueta: str = "", declarada: bool = False) -> None:
        if src == dst:
            return
        a = self.aristas.setdefault((src, dst), Arista(src, dst))
        a.declarada = a.declarada or declarada
        if etiqueta and etiqueta not in a.etiquetas:
            a.etiquetas.append(etiqueta)


# ---------------------------------------------------------------- carga

def descubrir() -> list[Path]:
    return sorted(OUTPUT.glob("capitulo_*/puzzles/*.json"))


def cargar(paths: list[Path], g: Grafo) -> None:
    for path in paths:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            g.errores.append(f"`{path.name}`: JSON ilegible — {exc}")
            continue
        if not isinstance(data, dict):
            g.errores.append(f"`{path.name}`: la raíz del JSON debe ser un objeto")
            continue
        p = Puzzle.desde_json(data, path)
        if p.pid in g.puzzles:
            g.errores.append(
                f"`{p.pid}` duplicado: `{g.puzzles[p.pid].rel}` y `{p.rel}`. Un id, un puzzle."
            )
            continue
        g.puzzles[p.pid] = p


# ---------------------------------------------------------------- grafo + validación

def construir(g: Grafo) -> None:
    puzzles = g.puzzles

    # --- aristas declaradas
    for p in puzzles.values():
        for otro in p.requiere:
            if otro in puzzles:
                g.arista(otro, p.pid, declarada=True)
            else:
                g.errores.append(f"`{p.pid}`.requiere apunta a `{otro}`, que no existe.")
        for otro in p.desbloquea:
            if otro in puzzles:
                g.arista(p.pid, otro, declarada=True)
            else:
                g.errores.append(f"`{p.pid}`.desbloquea apunta a `{otro}`, que no existe.")

    # --- aristas de inventario
    for p in puzzles.values():
        for item in p.items_otorga:
            g.otorgantes.setdefault(item, []).append(p.pid)
        for item in p.items_req:
            g.consumidores.setdefault(item, []).append(p.pid)
    for item, consumidores in sorted(g.consumidores.items()):
        for origen in g.otorgantes.get(item, []):
            for destino in consumidores:
                if origen == destino:
                    continue
                declarada = (origen, destino) in g.aristas and g.aristas[(origen, destino)].declarada
                g.arista(origen, destino, etiqueta=item)
                if not declarada:
                    g.notas.append(
                        f"`{origen}` → `{destino}`: orden impuesto por `{item}` "
                        f"pero no declarado en `dependencias`."
                    )

    # --- aristas de variables de estado
    escritores: dict[str, list[str]] = {}
    lectores: dict[str, list[str]] = {}
    for p in puzzles.values():
        for var in p.vars_set:
            escritores.setdefault(var, []).append(p.pid)
        for var in p.vars_read:
            lectores.setdefault(var, []).append(p.pid)
    for var, lee in sorted(lectores.items()):
        for origen in escritores.get(var, []):
            for destino in lee:
                g.arista(origen, destino, etiqueta=var)

    # --- validación por puzzle
    for p in sorted(puzzles.values(), key=lambda x: x.pid):
        if p.faltantes:
            g.errores.append(f"`{p.pid}`: faltan campos obligatorios: {', '.join(p.faltantes)}.")
        if p.dificultad not in DIFICULTADES:
            g.errores.append(
                f"`{p.pid}`: dificultad `{p.dificultad or '(vacía)'}` no válida "
                f"(usa {' / '.join(DIFICULTADES)})."
            )
        if p.esc_principal and p.esc_principal not in p.escenarios:
            g.avisos.append(
                f"`{p.pid}`: `escenario_principal` (`{p.esc_principal}`) no está en "
                f"`escenarios_requeridos`."
            )
        if p.n_pistas < 2:
            g.avisos.append(
                f"`{p.pid}`: {p.n_pistas} pista(s). La regla de fair play pide **dos** vías "
                f"de descubrir la solución."
            )
        for var in p.vars_read:
            if var not in escritores and var not in p.vars_decl:
                g.avisos.append(
                    f"`{p.pid}`: la condición lee `{var}`, que ningún puzzle escribe ni declara."
                )
        for var in p.vars_decl:
            if var not in p.vars_read and var not in p.vars_set:
                g.notas.append(f"`{p.pid}`: declara `{var}` y no la usa en `logica_ac`.")

    # --- aristas asimétricas
    for p in puzzles.values():
        for otro in p.desbloquea:
            if otro in puzzles and p.pid not in puzzles[otro].requiere:
                g.avisos.append(
                    f"asimetría: `{p.pid}`.desbloquea incluye `{otro}`, "
                    f"pero `{otro}`.requiere no incluye `{p.pid}`."
                )
        for otro in p.requiere:
            if otro in puzzles and p.pid not in puzzles[otro].desbloquea:
                g.avisos.append(
                    f"asimetría: `{p.pid}`.requiere incluye `{otro}`, "
                    f"pero `{otro}`.desbloquea no incluye `{p.pid}`."
                )

    # --- cadena de inventario
    for item, consumidores in sorted(g.consumidores.items()):
        if item not in g.otorgantes:
            g.avisos.append(
                f"`{item}` lo pide {', '.join('`%s`' % c for c in consumidores)} y **nadie lo otorga**. "
                f"Declara `items_otorgados` en el puzzle que lo da, o documéntalo como "
                f"inventario inicial del capítulo."
            )
        elif len(g.otorgantes[item]) > 1:
            g.notas.append(
                f"`{item}` lo otorgan {len(g.otorgantes[item])} puzzles: "
                f"{', '.join('`%s`' % o for o in g.otorgantes[item])}."
            )
    for item, origenes in sorted(g.otorgantes.items()):
        if item not in g.consumidores:
            g.avisos.append(
                f"`{item}` lo otorga {', '.join('`%s`' % o for o in origenes)} y nadie lo usa. "
                f"O es un item de sabor (dale una línea de examen memorable) o falta un puzzle."
            )

    # --- ciclos y punto de entrada
    for ciclo in _ciclos(g):
        g.errores.append("ciclo de dependencias: " + " → ".join(f"`{n}`" for n in ciclo))
    if puzzles and not [p for p in puzzles if not any(a.dst == p for a in g.aristas.values())]:
        g.errores.append(
            "el grafo no tiene punto de entrada: todos los puzzles dependen de otro."
        )


def _ciclos(g: Grafo) -> list[list[str]]:
    """DFS con marcas: devuelve un camino por cada ciclo detectado."""
    adj: dict[str, list[str]] = {pid: [] for pid in g.puzzles}
    for (src, dst) in g.aristas:
        if src in adj and dst in g.puzzles:
            adj[src].append(dst)

    BLANCO, GRIS, NEGRO = 0, 1, 2
    color = {pid: BLANCO for pid in adj}
    encontrados: list[list[str]] = []
    vistos: set[tuple[str, ...]] = set()

    def visita(nodo: str, camino: list[str]) -> None:
        color[nodo] = GRIS
        camino.append(nodo)
        for vecino in sorted(adj[nodo]):
            if color[vecino] == GRIS:
                ciclo = camino[camino.index(vecino):] + [vecino]
                clave = tuple(sorted(ciclo))
                if clave not in vistos:
                    vistos.add(clave)
                    encontrados.append(ciclo)
            elif color[vecino] == BLANCO:
                visita(vecino, camino)
        camino.pop()
        color[nodo] = NEGRO

    for pid in sorted(adj):
        if color[pid] == BLANCO:
            visita(pid, [])
    return encontrados


# ---------------------------------------------------------------- render

def _mermaid(g: Grafo, foco: set[str], con_escenarios: bool, con_variables: bool) -> list[str]:
    # Una arista se dibuja si toca el foco y sigue diciendo algo: o es una dependencia
    # declarada, o le queda alguna etiqueta visible (las `var_*` sólo con --con-variables).
    aristas: dict[tuple[str, str], list[str]] = {}
    for (src, dst), a in g.aristas.items():
        if src not in foco and dst not in foco:
            continue
        etiquetas = [e for e in a.etiquetas if con_variables or not e.startswith("var_")]
        if etiquetas or a.declarada or not a.etiquetas:
            aristas[(src, dst)] = etiquetas
    dibujados = set(foco)
    for src, dst in aristas:
        dibujados.update((src, dst))

    lineas = ["```mermaid", "flowchart LR"]
    clases: dict[str, list[str]] = {}

    def nodo(nid: str, etiqueta: str, clase: str, forma: str = "[]", sangria: str = "  ") -> None:
        abre, cierra = forma[: len(forma) // 2], forma[len(forma) // 2:]
        lineas.append(f'{sangria}{nid}{abre}"{etiqueta}"{cierra}')
        clases.setdefault(clase, []).append(nid)

    # --- puzzles, agrupados por capítulo si hay más de uno a la vista
    por_cap: dict[str, list[Puzzle]] = {}
    for pid in sorted(dibujados):
        p = g.puzzles.get(pid)
        if p:
            por_cap.setdefault(p.capitulo, []).append(p)
    agrupar = len(por_cap) > 1

    for cap, lista in sorted(por_cap.items()):
        sangria = "  "
        if agrupar:
            lineas.append(f'  subgraph cap_{_nid(cap)}["Capítulo {_label(cap)}"]')
            lineas.append("    direction LR")
            sangria = "    "
        for p in lista:
            externo = p.pid not in foco
            etiqueta = f"{_label(p.titulo)}<br/>{_label(p.pid)} · {_label(p.dificultad or '?')}"
            clase = "externo" if externo else ("aprobado" if p.estado == "aprobado" else "propuesta")
            nodo(_nid(p.pid), etiqueta, clase, sangria=sangria)
        if agrupar:
            lineas.append("  end")

    # --- items con la cadena abierta: sin origen (rojo) o sin uso (gris)
    for item in sorted(set(g.consumidores) | set(g.otorgantes)):
        consumidores = [c for c in g.consumidores.get(item, []) if c in foco]
        origenes = [o for o in g.otorgantes.get(item, []) if o in foco]
        if consumidores and item not in g.otorgantes:
            nodo(_nid(item), _label(item), "falta", forma="([])")
            for c in consumidores:
                lineas.append(f"  {_nid(item)} -.-> {_nid(c)}")
        elif origenes and item not in g.consumidores:
            nodo(_nid(item), _label(item), "huerfano", forma="([])")
            for o in origenes:
                lineas.append(f"  {_nid(o)} -.-> {_nid(item)}")

    # --- escenarios (opcional)
    if con_escenarios:
        usos: dict[str, list[str]] = {}
        for pid in sorted(foco):
            p = g.puzzles[pid]
            for esc in sorted(set(p.escenarios) | ({p.esc_principal} if p.esc_principal else set())):
                usos.setdefault(esc, []).append(pid)
        for esc, pids in sorted(usos.items()):
            nodo(_nid(esc), _label(esc), "escenario", forma="{{}}")
            for pid in pids:
                lineas.append(f"  {_nid(esc)} -.-> {_nid(pid)}")

    # --- aristas de orden
    for (src, dst), etiquetas in sorted(aristas.items()):
        etiqueta = f'|"{_label(", ".join(etiquetas))}"|' if etiquetas else ""
        lineas.append(f"  {_nid(src)} -->{etiqueta} {_nid(dst)}")

    lineas.extend(f"  {c}" for c in CLASES_MERMAID)
    for clase, nodos in sorted(clases.items()):
        lineas.append(f"  class {','.join(sorted(set(nodos)))} {clase}")
    lineas.append("```")
    return lineas


def _tabla(cabeceras: list[str], filas: list[list[str]]) -> list[str]:
    if not filas:
        return ["_(vacío)_"]
    return (
        ["| " + " | ".join(cabeceras) + " |", "|" + "|".join(["---"] * len(cabeceras)) + "|"]
        + ["| " + " | ".join(f.replace("|", "\\|") for f in fila) + " |" for fila in filas]
    )


def render(g: Grafo, foco: set[str], titulo: str, fuente: str, opts) -> str:
    pz = [g.puzzles[p] for p in sorted(foco)]
    items = sorted({i for p in pz for i in p.items_req + p.items_otorga})
    escenarios = sorted({e for p in pz for e in p.escenarios + ([p.esc_principal] if p.esc_principal else [])})
    npcs = sorted({n for p in pz for n in p.npcs})

    out = [
        "<!-- GENERADO por scripts/grafo_puzzles.py — NO EDITAR A MANO. -->",
        "<!-- Regenerar: python3 scripts/grafo_puzzles.py -->",
        "",
        f"# Grafo de puzzles — {titulo}",
        "",
        f"Fuente: `{fuente}` · **{len(pz)}** puzzles · {len(items)} items · "
        f"{len(escenarios)} escenarios · {len(npcs)} NPCs",
        "",
        "## Cadena de dependencias",
        "",
    ]
    out += _mermaid(g, foco, opts.con_escenarios, opts.con_variables)
    out += [
        "",
        "**Leyenda** — verde: puzzle aprobado · ámbar: propuesta · gris punteado: puzzle de otro "
        "capítulo · rojo: item que nadie otorga · gris: item que nadie usa"
        + (" · azul: escenario" if opts.con_escenarios else "")
        + ".  ",
        "Las flechas van de lo que hay que resolver antes a lo que se desbloquea después; "
        "la etiqueta dice qué lo encadena (item o variable de estado).",
        "",
        "## Puzzles",
        "",
    ]
    out += _tabla(
        ["id", "Título", "Dif.", "Estado", "Requiere", "Desbloquea", "Fichero"],
        [
            [
                f"`{p.pid}`",
                p.titulo,
                p.dificultad or "—",
                p.estado,
                ", ".join(f"`{r}`" for r in p.requiere) or "—",
                ", ".join(f"`{d}`" for d in p.desbloquea) or "—",
                f"`{p.rel}`",
            ]
            for p in pz
        ],
    )
    out += ["", "## Cadena de inventario", ""]
    out += _tabla(
        ["item", "Lo otorga", "Lo consume", "Arte"],
        [
            [
                f"`{item}`",
                ", ".join(f"`{o}`" for o in g.otorgantes.get(item, [])) or "**nadie**",
                ", ".join(f"`{c}`" for c in g.consumidores.get(item, [])) or "nadie",
                _arte(item),
            ]
            for item in items
        ],
    )
    out += ["", "## Assets a producir", ""]
    assets = [(e, "escenario") for e in escenarios] + [(n, "personaje") for n in npcs]
    out += _tabla(
        ["asset", "Tipo", "Aparece en", "Arte"],
        [
            [
                f"`{asset}`",
                tipo,
                ", ".join(
                    f"`{p.pid}`" for p in pz
                    if asset in (p.npcs if tipo == "personaje" else p.escenarios + [p.esc_principal])
                ) or "—",
                _arte(asset),
            ]
            for asset, tipo in assets
        ],
    )

    out += ["", "## Validación", ""]
    for encabezado, entradas, vacio in (
        ("Errores", g.errores, "sin errores"),
        ("Avisos", g.avisos, "sin avisos"),
        ("Notas", g.notas, "sin notas"),
    ):
        out.append(f"### {encabezado} ({len(entradas)})")
        out.append("")
        out += [f"- {e}" for e in dict.fromkeys(entradas)] or [f"_{vacio}_"]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------- cli

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Dibuja en Mermaid el grafo de dependencias de los puzzles y lo valida.",
    )
    ap.add_argument("--capitulo", "-c", help="capítulo a dibujar (p. ej. 03). Por defecto, todos.")
    ap.add_argument("--con-escenarios", action="store_true", help="añade los escenarios al grafo")
    ap.add_argument("--con-variables", action="store_true", help="añade las variables de estado")
    ap.add_argument("--check", action="store_true", help="sólo valida, no escribe el Markdown")
    ap.add_argument("--stdout", action="store_true", help="imprime el Markdown en vez de escribirlo")
    ap.add_argument("--strict", action="store_true", help="los avisos también fallan (exit 2)")
    ap.add_argument("-o", "--salida", type=Path, help="ruta del Markdown de salida")
    opts = ap.parse_args(argv)

    paths = descubrir()
    if not paths:
        print(f"No hay puzzles todavía en {OUTPUT.relative_to(ROOT)}/capitulo_*/puzzles/*.json.")
        print("El grafo se generará en cuanto agente-puzzles escriba el primero.")
        return 0

    g = Grafo()
    cargar(paths, g)          # siempre se cargan todos: las dependencias cruzan capítulos
    construir(g)

    if opts.capitulo:
        cap = _norm_cap(opts.capitulo)
        foco = {p.pid for p in g.puzzles.values() if p.capitulo == cap}
        if not foco:
            print(f"ERROR: no hay puzzles del capítulo {cap}.", file=sys.stderr)
            print("Capítulos con puzzles: "
                  + ", ".join(sorted({p.capitulo for p in g.puzzles.values()})), file=sys.stderr)
            return 1
        titulo, nombre = f"Capítulo {cap}", f"grafo_capitulo_{cap}.md"
        fuente = f"output/capitulo_{cap}/puzzles/*.json"
    else:
        foco = set(g.puzzles)
        titulo, nombre = "todos los capítulos", "grafo_puzzles.md"
        fuente = "output/capitulo_*/puzzles/*.json"

    md = render(g, foco, titulo, fuente, opts)

    if opts.stdout:
        print(md, end="")
    elif not opts.check:
        destino = opts.salida or (DESTINO / nombre)
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(md, encoding="utf-8")
        print(f"Escrito {destino.relative_to(ROOT)} — {len(foco)} puzzles, {len(g.aristas)} aristas.")

    for encabezado, entradas in (("ERROR", g.errores), ("aviso", g.avisos)):
        for entrada in dict.fromkeys(entradas):
            print(f"{encabezado}: {re.sub(r'[`*]', '', entrada)}", file=sys.stderr)
    print(
        f"{len(g.errores)} errores · {len(g.avisos)} avisos · {len(g.notas)} notas",
        file=sys.stderr,
    )

    if g.errores:
        return 1
    if opts.strict and g.avisos:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
