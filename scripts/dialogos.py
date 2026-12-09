#!/usr/bin/env python3
"""
dialogos.py — Mapa de diálogos y saberes de ARG, leído directo de Unity.

Lee las escenas (`Assets/ARG2026/Scenes/*.unity`) y los ActionList asset del proyecto
de Unity **como texto** (no abre Unity, no toca nada) y arma:

  - `gdd/DIALOGOS.md` (generado, NO se edita a mano). Para cada conversación muestra:
    cada opción, qué hace falta para que aparezca y qué activa al elegirla. Además
    tiene un registro de variables con quién las activa y quién las lee.
  - avisos para `validar.py`:
      · una opción que nadie prende (apagada de arranque y sin ActionDialogOption que la active);
      · una variable que se consulta pero que ninguna lista activa;
      · un SABER de `gdd/saberes.json` usado antes de tiempo: Cristian menciona
        algo (texto de opción o línea suya) por un camino donde no está garantizada
        la variable que dice que ya lo sabe. Es el caso del tango (2026-11-27).

Uso suelto:  python3 scripts/dialogos.py           (genera y muestra avisos)
Lo llama `validar.py` en cada corrida. Si el proyecto de Unity no está en la
máquina, no hace nada (no es error).

El proyecto de Unity se busca en $ARG_UNITY o en ~/UnityProjects/ARG2026.
"""
from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
UNITY = Path(os.environ.get("ARG_UNITY", Path.home() / "UnityProjects" / "ARG2026"))
ASSETS = UNITY / "Assets"
SCENES_DIR = ASSETS / "ARG2026" / "Scenes"
VARS_ASSET = ASSETS / "ARG2026" / "Managers" / "ARG2026_VariablesManager.asset"
INV_ASSET = ASSETS / "ARG2026" / "Managers" / "ARG2026_InventoryManager.asset"
SABERES = REPO / "gdd" / "saberes.json"
SALIDA = REPO / "gdd" / "DIALOGOS.md"

LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
DOC_RE = re.compile(r"^--- !u!(\d+) &(-?\d+)[^\n]*\n", re.M)
LISTAS = {"Interaction", "Cutscene", "DialogueOption", "AC_Trigger", "ActionListAsset"}
TIPO_LISTA = {"Interaction": "interacción", "Cutscene": "cutscene", "DialogueOption": "opción",
              "AC_Trigger": "trigger", "ActionListAsset": "asset"}
MAX_CAMINOS = 400


# ─────────────────────────────────────────────── lectura de YAML de Unity
def leer_docs(path: Path) -> dict[int, tuple[int, str]]:
    """{fileID: (classID, texto)} de un archivo YAML de Unity."""
    t = path.read_text(encoding="utf-8", errors="replace")
    ms = list(DOC_RE.finditer(t))
    out = {}
    for i, m in enumerate(ms):
        fin = ms[i + 1].start() if i + 1 < len(ms) else len(t)
        out[int(m.group(2))] = (int(m.group(1)), t[m.end():fin])
    return out


def cargar(texto: str) -> dict:
    d = yaml.load(texto, Loader=LOADER) or {}
    return next(iter(d.values())) if isinstance(d, dict) and len(d) == 1 else d


def clase(body: dict) -> str:
    ident = body.get("m_EditorClassIdentifier") or ""
    return ident.split(".")[-1] if "AC.AC." in ident.replace("::", ".") else ""


def fid(ref) -> int:
    return int(ref.get("fileID", 0)) if isinstance(ref, dict) else 0


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


# ─────────────────────────────────────────────── modelo
@dataclass
class Lista:
    escena: str
    nombre: str
    tipo: str
    acciones: list[dict]
    key: tuple = ()


@dataclass
class Opcion:
    id: int
    label: str
    is_on: bool
    lista: Lista | None
    prendida_por: list[tuple[Lista, tuple]] = field(default_factory=list)  # (lista, condiciones)
    apagada_por: list[tuple[Lista, tuple]] = field(default_factory=list)
    sigue_en: tuple = ()  # (escena, fileID) de la conversación que arranca al terminar (conversationAction 2)


@dataclass
class Conversacion:
    escena: str
    nombre: str
    opciones: list[Opcion]


class Proyecto:
    def __init__(self) -> None:
        self.vars = self._leer_vars()
        self.items = self._leer_items()
        self.listas: list[Lista] = []
        self.convs: list[Conversacion] = []
        self._conv_por_fid: dict[tuple, Conversacion] = {}
        self._pend_dialog: list[tuple[Lista, dict, tuple]] = []
        self.lista_por_key: dict[tuple, Lista] = {}

    # nombres ---------------------------------------------------------------
    def _leer_vars(self) -> dict[int, str]:
        t = VARS_ASSET.read_text(encoding="utf-8")
        out = {}
        self.tipos: dict[int, int] = {}
        for m in re.finditer(r"- label: (.*)\n\s+id: (\d+)\n\s+type: (\d+)\n", t):
            lab = m.group(1).strip()
            if lab.startswith('"'):
                lab = yaml.load(lab, Loader=LOADER)
            out[int(m.group(2))] = lab
            self.tipos[int(m.group(2))] = int(m.group(3))
        return out

    def _leer_items(self) -> dict[int, str]:
        if not INV_ASSET.exists():
            return {}
        t = INV_ASSET.read_text(encoding="utf-8")
        out = {}
        for m in re.finditer(r"\n  - label: (.*)\n    id: (\d+)\n", t):
            lab = m.group(1).strip()
            if lab[:1] in "\"'":
                lab = yaml.load(lab, Loader=LOADER)
            out[int(m.group(2))] = lab
        return out

    def var(self, i) -> str:
        return self.vars.get(int(i), f"var{i}")

    # lectura ---------------------------------------------------------------
    def leer_archivo(self, path: Path, escena: str) -> None:
        docs = leer_docs(path)
        gonames: dict[int, str] = {}
        for k, (cid, txt) in docs.items():
            if cid == 1:
                m = re.search(r"\n  m_Name: (.*)\n", txt)
                if m:
                    n = m.group(1).strip()
                    gonames[k] = yaml.load(n, Loader=LOADER) if n[:1] in "\"'" else n
        bodies: dict[int, dict] = {}
        for k, (cid, txt) in docs.items():
            if cid == 114 and "AC::AC." in txt:
                bodies[k] = cargar(txt)

        def nombre_de(k: int) -> str:
            b = bodies.get(k, {})
            n = gonames.get(fid(b.get("m_GameObject")), "")
            return n or b.get("m_Name") or path.stem

        listas_por_fid: dict[int, Lista] = {}
        for k, b in bodies.items():
            c = clase(b)
            if c in LISTAS and isinstance(b.get("actions"), list):
                acc = [dict(bodies.get(fid(r), {}), _clase=clase(bodies.get(fid(r), {})))
                       for r in b["actions"]]
                nombre = path.stem if c == "ActionListAsset" else nombre_de(k)
                L = Lista(escena, nombre, TIPO_LISTA[c], acc, (escena, k))
                listas_por_fid[k] = L
                self.lista_por_key[(escena, k)] = L
                self.listas.append(L)
                for a in acc:
                    if a["_clase"] == "ActionRunActionList" and a.get("listSource", 0) == 0:
                        a["_lista"] = (escena, fid(a.get("actionList")))

        for k, b in bodies.items():
            if clase(b) == "Conversation":
                ops = []
                for o in b.get("options") or []:
                    op = Opcion(int(o.get("ID", 0)), str(o.get("label", "")), bool(o.get("isOn", 1)),
                                listas_por_fid.get(fid(o.get("dialogueOption"))))
                    if int(o.get("conversationAction", 0)) == 2 and fid(o.get("newConversation")):
                        op.sigue_en = (escena, fid(o.get("newConversation")))
                    ops.append(op)
                C = Conversacion(escena, nombre_de(k), ops)
                self.convs.append(C)
                self._conv_por_fid[(escena, k)] = C

        for L in listas_por_fid.values():
            for a, conds in self.recorrer(L):
                if a["_clase"] == "ActionDialogOption":
                    self._pend_dialog.append((L, a, conds))

    def cerrar(self) -> None:
        for L, a, conds in self._pend_dialog:
            C = self._conv_por_fid.get((L.escena, fid(a.get("linkedConversation"))))
            if not C:
                continue
            oid = int(a.get("optionNumber", 0)) + 1
            for o in C.opciones:
                if o.id == oid:
                    (o.prendida_por if int(a.get("switchType", 0)) in (0, 2) else o.apagada_por).append((L, conds))

    # caminos ---------------------------------------------------------------
    def cond_de(self, a: dict, rama: int) -> tuple | None:
        """Condición que implica tomar la salida `rama` de una acción de chequeo."""
        c = a["_clase"]
        if c == "ActionVarCheck" and a.get("location", 0) == 0 and a.get("parameterID", -1) == -1 \
                and a.get("getVarMethod", 0) == 0:
            v = self.var(a.get("variableID"))
            if self.tipos.get(int(a.get("variableID", -1)), 0) == 1:  # entera: se describe con su valor
                ops = {0: "=", 1: "≠", 2: "<", 3: ">"}
                op = ops.get(int(a.get("intCondition", 0)), "?")
                return ("var", f"{v} {op} {a.get('intValue', 0)}", rama == 0)
            if self.tipos.get(int(a.get("variableID", -1)), 0) == 2:  # texto: se describe con su valor
                op = {0: "=", 1: "≠", 2: "contiene", 3: "no contiene"}.get(int(a.get("stringCondition", 0) or 0), "?")
                return ("var", f"{v} {op} «{a.get('stringValue', '') or ''}»", rama == 0)
            bv = a.get("boolValue", 1) == 1
            igual = a.get("boolCondition", 0) == 0
            # Solo se interpreta como booleano; para ints/strings se describe tal cual.
            pos = (bv if igual else not bv)
            val = pos if rama == 0 else not pos
            return ("var", v, val)
        if c == "ActionInventoryCheck":
            it = self.items.get(int(a.get("invID", -1)), f"ítem {a.get('invID')}")
            return ("item", it, rama == 0)
        return None

    def recorrer(self, L: Lista, inicio: int = 0, seguir: bool = False, _prof: int = 0, _base: tuple = ()):
        """Genera (acción, condiciones) para cada acción alcanzable, por cada camino.
        Con `seguir`, entra también en las listas de la escena que se ejecutan (Run ActionList)."""
        acc = L.acciones
        vistos = 0
        pila = [(inicio, _base, frozenset())]
        while pila and vistos < MAX_CAMINOS * 20:
            i, conds, path = pila.pop()
            vistos += 1
            if i < 0 or i >= len(acc) or i in path or acc[i].get("isEnabled", 1) == 0:
                continue
            a = acc[i]
            yield a, conds
            # Después de un Variable: Set booleano, en el resto del camino la variable vale eso.
            if a["_clase"] == "ActionVarSet" and a.get("location", 0) == 0 and a.get("setVarMethod", 0) == 0 \
                    and self.tipos.get(int(a.get("variableID", -1)), 0) == 0 and a.get("parameterID", -1) == -1:
                v = self.var(a.get("variableID"))
                conds = tuple(c for c in conds if not (c[0] == "var" and c[1] == v)) + (("var", v, a.get("boolValue", 1) == 1),)
            if seguir and _prof < 4 and a["_clase"] == "ActionRunActionList" and a.get("_lista") in self.lista_por_key:
                sub = self.lista_por_key[a["_lista"]]
                ini = 0 if a.get("runFromStart", 1) else int(a.get("jumpToAction", 0))
                yield from self.recorrer(sub, ini, True, _prof + 1, conds)
            ends = a.get("endings") or [{"resultAction": 0}]
            for r, e in enumerate(ends):
                ra = e.get("resultAction", 0)
                if ra == 0:
                    nxt = i + 1
                elif ra == 2:
                    nxt = int(e.get("skipAction", -1))
                else:
                    continue
                c = self.cond_de(a, r) if len(ends) > 1 else None
                pila.append((nxt, conds + ((c,) if c else ()), path | {i}))


# ─────────────────────────────────────────────── utilidades de condiciones
def txt_cond(c: tuple) -> str:
    kind, n, val = c
    if kind == "item":
        return f"tiene «{n}»" if val else f"NO tiene «{n}»"
    return f"`{n}`" if val else f"NO `{n}`"


def txt_conds(conds) -> str:
    conds = list(dict.fromkeys(conds))
    return " y ".join(txt_cond(c) for c in conds) if conds else "siempre"


def simplificar(sets: list[tuple]) -> list[tuple]:
    """Simplifica una disyunción de conjunciones a su forma canónica: todos los implicantes primos
    (consenso iterado: A·x + B·¬x ⇒ A·B, y se quitan las absorbidas).

    Antes se fusionaba de a pares (A·x + A·¬x = A) borrando los originales, recorriendo un `set`:
    el resultado dependía del orden de iteración, que cambia con la semilla de hash de Python, y
    cada corrida de validar.py reescribía DIALOGOS.md con una forma distinta (2026-12-09)."""
    S = {frozenset(c) for c in sets if not contradictorias(c)}
    S = {x for x in S if not any(y < x for y in S)}
    cambio = True
    while cambio:
        cambio = False
        for a in list(S):
            for b in list(S):
                opuestas = [(k, n) for (k, n, v) in a if (k, n, not v) in b]
                if len(opuestas) != 1:
                    continue
                k, n = opuestas[0]
                c = frozenset(x for x in a | b if (x[0], x[1]) != (k, n))
                if contradictorias(c) or any(y <= c for y in S):
                    continue
                S = {x for x in S if not c <= x}
                S.add(c)
                cambio = True
    clave_lit = lambda c: (c[1], not c[2], c[0])
    terminos = [tuple(sorted(x, key=clave_lit)) for x in S]
    return sorted(terminos, key=lambda t: (len(t), [clave_lit(c) for c in t]))


def contradictorias(conds) -> bool:
    s = {}
    for k, n, v in conds:
        if s.get((k, n), v) != v:
            return True
        s[(k, n)] = v
    return False


def efectos(P: Proyecto, L: Lista) -> list[str]:
    out = []
    for a, conds in P.recorrer(L, seguir=True):
        c = a["_clase"]
        e = None
        if c == "ActionVarSet" and a.get("location", 0) == 0:
            vid = int(a.get("variableID", -1))
            v = P.var(vid)
            tipo = P.tipos.get(vid, 0)
            if a.get("setVarMethod", 0) != 0:
                e = f"`{v}` cambia"
            elif tipo == 0:
                e = f"`{v}` = {'sí' if a.get('boolValue', 1) == 1 else 'no'}"
            elif tipo == 1:
                e = f"`{v}` = {a.get('intValue')}"
            else:
                e = f"`{v}` = «{a.get('stringValue', '')}»"
        elif c == "ActionInventorySet":
            it = P.items.get(int(a.get("invID", -1)), f"ítem {a.get('invID')}")
            e = ("+ " if a.get("invAction", 0) == 0 else "− ") + f"«{it}»"
        elif c == "ActionDialogOption":
            e = ("prende" if int(a.get("switchType", 0)) in (0, 2) else "apaga") + f" opción {int(a.get('optionNumber', 0)) + 1}"
        if e:
            cc = [x for x in conds if x]
            out.append(e + (f" *(si {txt_conds(cc)})*" if cc else ""))
    return list(dict.fromkeys(out))


# ─────────────────────────────────────────────── análisis
def analizar() -> tuple[Proyecto, list[str]] | None:
    if not SCENES_DIR.exists():
        return None
    P = Proyecto()
    for sc in sorted(SCENES_DIR.glob("*.unity")):
        P.leer_archivo(sc, sc.stem)
    for asset in sorted((ASSETS / "ARG2026").rglob("*.asset")):
        if "Managers" in asset.parts:
            continue
        # Todo el archivo: en un asset grande el objeto ActionListAsset queda al final.
        head = asset.read_text(encoding="utf-8", errors="replace")
        if "AC::AC.ActionListAsset" in head or "AC.ActionListAsset" in head:
            P.leer_archivo(asset, "assets")
    P.cerrar()
    return P, validar(P)


def condiciones_de_opcion(o: Opcion) -> list[tuple]:
    """Lista de conjuntos de condiciones bajo los cuales la opción puede estar visible."""
    alts = ([()] if o.is_on else []) + [c for _, c in o.prendida_por]
    alts = simplificar(alts)
    # Cada camino que la apaga resta: visible solo donde NO se cumplen sus condiciones.
    # (Aproximación: no mira el orden prender/apagar dentro de una misma lista.)
    for _, off in o.apagada_por:
        off = tuple(dict.fromkeys(off))
        if contradictorias(off):
            continue
        if not off:
            if o.is_on and not o.prendida_por:
                return []
            continue
        neg = [((k, n, not v),) for k, n, v in off]
        alts = simplificar([a + b for a in alts for b in neg])
    return alts


def validar(P: Proyecto) -> list[str]:
    avisos: list[str] = []
    # 1. opciones que nadie prende
    for C in P.convs:
        for o in C.opciones:
            if not o.is_on and not o.prendida_por:
                avisos.append(f"Diálogos: «{C.nombre}» ({C.escena}) — la opción {o.id} «{o.label[:50]}» "
                              f"arranca apagada y nada la prende")
    # 2. variables leídas que nadie activa
    escriben, leen = registro_vars(P)
    externas = set(cargar_saberes().get("variables_externas", []))
    for v in sorted(leen):
        if v not in escriben and v not in externas and not v.startswith("⚠"):
            donde = ", ".join(sorted({f"{l.escena}/{l.nombre}" for l in leen[v]})[:3])
            avisos.append(f"Diálogos: la variable `{v}` se consulta ({donde}) pero ninguna lista la activa")
    # 3. saberes usados antes de tiempo
    avisos += validar_saberes(P)
    return avisos


def registro_vars(P: Proyecto):
    escriben: dict[str, set] = {}
    leen: dict[str, set] = {}
    for L in P.listas:
        for a in L.acciones:
            if a.get("location", 0) != 0:
                continue
            if a["_clase"] == "ActionVarSet":
                escriben.setdefault(P.var(a.get("variableID")), set()).add(L)
            elif a["_clase"] == "ActionVarCheck":
                leen.setdefault(P.var(a.get("variableID")), set()).add(L)
    # Lista no es hashable por defecto con dataclass(eq) → usamos id
    return escriben, leen


Lista.__hash__ = lambda self: id(self)  # type: ignore[assignment]


def cargar_saberes() -> dict:
    if not SABERES.exists():
        return {}
    return json.loads(SABERES.read_text(encoding="utf-8"))


def combinar(a: list[tuple], b: list[tuple]) -> list[tuple]:
    """AND de dos disyunciones de condiciones."""
    return simplificar([x + y for x in a for y in b])


def accesibilidad(P: Proyecto) -> tuple[dict, dict]:
    """Condiciones bajo las que se puede llegar a cada conversación y a cada opción.
    Una conversación se alcanza desde las listas que la arrancan (Dialogue: Start conversation);
    si la arranca una opción de otra conversación, hereda las condiciones de esa opción."""
    opcion_de_lista = {id(o.lista): (C, o) for C in P.convs for o in C.opciones if o.lista}
    arranques: dict[int, list[tuple[Lista, tuple]]] = {}
    for L in P.listas:
        for a, conds in P.recorrer(L):
            if a["_clase"] == "ActionConversation":
                C = P._conv_por_fid.get((L.escena, fid(a.get("conversation"))))
                if C:
                    arranques.setdefault(id(C), []).append((L, conds))
    sigue: dict[int, list] = {}  # conv destino -> [(conv origen, opción)]
    for C in P.convs:
        for o in C.opciones:
            D = P._conv_por_fid.get(o.sigue_en) if o.sigue_en else None
            if D:
                sigue.setdefault(id(D), []).append((C, o))
    entrada = {id(C): [()] for C in P.convs}
    vis: dict[int, list[tuple]] = {}
    for _ in range(30):  # hasta que no cambie nada (cadenas de conversaciones)
        antes = dict(entrada)
        for C in P.convs:
            for o in C.opciones:
                vis[id(o)] = combinar(entrada[id(C)], condiciones_de_opcion(o))
        for C in P.convs:
            if id(C) not in arranques and id(C) not in sigue:
                continue
            alts = []
            for C0, o0 in sigue.get(id(C), []):
                if C0 is not C:
                    alts += vis.get(id(o0), [()])
            for L, conds in arranques.get(id(C), []):
                co = opcion_de_lista.get(id(L))
                base = vis.get(id(co[1]), [()]) if co and co[0] is not C else [()]
                alts += combinar(base, [conds])
            entrada[id(C)] = simplificar(alts) or [()]
        if entrada == antes:
            break
    for C in P.convs:
        for o in C.opciones:
            vis[id(o)] = combinar(entrada[id(C)], condiciones_de_opcion(o))
    base_lista = {id(o.lista): vis[id(o)] for C in P.convs for o in C.opciones if o.lista}
    return vis, base_lista


def validar_saberes(P: Proyecto) -> list[str]:
    sab = cargar_saberes().get("saberes", [])
    if not sab:
        return []
    avisos = []
    # Qué listas activan cada variable: ahí se aprende, no se chequea.
    escriben, _ = registro_vars(P)
    vis, vis_de_lista = accesibilidad(P)

    for s in sab:
        vale = {s["var"], *s.get("tambien_vale", [])}
        palabras = [norm(p) for p in s.get("palabras", [])]  # expresiones regulares, sin tildes
        aprende = set().union(*(escriben.get(v, set()) for v in vale))
        exentas = {e["lista"] for e in s.get("exentas", [])}

        def cubre(conds) -> bool:
            return any(k == "var" and n in vale and v for k, n, v in conds)

        def menciona(t: str) -> str | None:
            nt = norm(t)
            m = next((re.search(p, nt) for p in palabras if re.search(p, nt)), None)
            return m.group(0) if m else None

        # (a) textos de opción
        for C in P.convs:
            for o in C.opciones:
                p = menciona(o.label)
                if not p or (o.lista in aprende) or (o.lista and o.lista.nombre in exentas):
                    continue
                malos = [c for c in vis[id(o)] if not cubre(c)]
                if malos:
                    avisos.append(f"Saberes: «{C.nombre}» ({C.escena}) ofrece «{o.label[:60]}» "
                                  f"(menciona «{p}») sin exigir `{s['var']}` — visible si {txt_conds(malos[0])}")
        # (b) líneas de Cristian
        for L in P.listas:
            if L in aprende or L.nombre in exentas:
                continue
            base = vis_de_lista.get(id(L), [()])
            for a, conds in P.recorrer(L):
                if a["_clase"] != "ActionSpeech" or not a.get("isPlayer"):
                    continue
                p = menciona(str(a.get("messageText", "")))
                if not p or cubre(conds):
                    continue
                if base and all(cubre(b) for b in base):
                    continue
                avisos.append(f"Saberes: Cristian dice «{str(a.get('messageText'))[:60]}» (menciona «{p}») en "
                              f"{L.escena}/{L.nombre} sin que esté garantizado `{s['var']}`")
                break
    return list(dict.fromkeys(avisos))


# ─────────────────────────────────────────────── markdown
def generar_md(P: Proyecto, avisos: list[str]) -> str:
    out = ["# DIÁLOGOS — mapa generado desde Unity", "",
           "> **Generado por `scripts/dialogos.py` (lo corre `validar.py`). NO editar a mano.**",
           "> Se lee de las escenas de `ARG2026/Assets/ARG2026/Scenes` y de los ActionList asset.",
           "> **Aparece cuando** = lo que tiene que ser cierto para que la opción esté en el menú (incluye lo que",
           ">   hace falta para llegar a la conversación; las interacciones de hotspots se suponen siempre alcanzables).",
           "> **Al elegirla** = variables, inventario y opciones que cambia (lo que pasa dentro de la opción).",
           "> Los saberes de Cristian se registran en `gdd/saberes.json`.", ""]
    if avisos:
        out += ["## ⚠️ Avisos", ""] + [f"- {a}" for a in avisos] + [""]

    vis, _ = accesibilidad(P)
    escenas = sorted({c.escena for c in P.convs})
    for esc in escenas:
        out += [f"## {esc}", ""]
        for C in sorted((c for c in P.convs if c.escena == esc), key=lambda c: c.nombre):
            out += [f"### {C.nombre}", "", "| # | Opción | Aparece cuando | Al elegirla |", "|---|---|---|---|"]
            for o in C.opciones:
                if o.is_on and not o.apagada_por:
                    ap = " · o · ".join(txt_conds(c) for c in vis[id(o)]) or "⚠️ nunca"
                elif o.is_on and not o.prendida_por:
                    cs = vis[id(o)]
                    donde = ", ".join(sorted({l.nombre for l, _ in o.apagada_por}))
                    ap = (" · o · ".join(txt_conds(c) for c in cs) if cs else "⚠️ nunca") + f" (de arranque; la apaga *{donde}*)"
                elif o.prendida_por:
                    donde = ", ".join(sorted({l.nombre for l, _ in o.prendida_por}))
                    cs = vis[id(o)]
                    if cs == [()]:
                        ap = f"después de pasar por *{donde}*"
                    else:
                        ap = " · o · ".join(txt_conds(c) for c in cs) + f" (lo prende *{donde}*)"
                    if o.apagada_por:
                        ap += "; se apaga en " + ", ".join(sorted({l.nombre for l, _ in o.apagada_por}))
                else:
                    ap = "⚠️ nunca (nada la prende)"
                ef = "; ".join(efectos(P, o.lista)) if o.lista else ""
                lab = o.label.replace("|", "\\|")
                out.append(f"| {o.id} | {lab} | {ap} | {ef or '—'} |")
            out.append("")

    escriben, leen = registro_vars(P)
    sab = {s["var"]: s for s in cargar_saberes().get("saberes", [])}
    out += ["## Variables globales", "", "| id | Variable | La activan | La consultan | Saber |", "|---|---|---|---|---|"]
    for i, v in sorted(P.vars.items()):
        es = ", ".join(sorted({f"{l.escena}/{l.nombre}" for l in escriben.get(v, ())}))
        le = ", ".join(sorted({f"{l.escena}/{l.nombre}" for l in leen.get(v, ())}))
        s = sab.get(v)
        out.append(f"| {i} | `{v}` | {es or '—'} | {le or '—'} | {s['que_sabe'] if s else ''} |")
    out.append("")
    return "\n".join(out)


def main() -> int:
    r = analizar()
    if r is None:
        print(f"No encuentro el proyecto de Unity en {UNITY} (definí $ARG_UNITY).")
        return 0
    P, avisos = r
    SALIDA.write_text(generar_md(P, avisos), encoding="utf-8")
    print(f"⚙️  {SALIDA.relative_to(REPO)}: {len(P.convs)} conversaciones, {len(P.listas)} listas")
    for a in avisos:
        print(f"  ⚠️  {a}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
