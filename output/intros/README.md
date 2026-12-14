# Intros del juego: cómo se organizan

El autor trabaja varias intros en paralelo (la V2, una para redes…) para después elegir una. Cada
intro va **por separado**, para que el trabajo en una no pise a otra. Este documento es la regla
para cualquier IA que trabaje sobre arg-studio.

## Dónde vive cada cosa

| Qué | Dónde | Quién manda |
|---|---|---|
| **Registro de intros** | `output/intros/intros.json` | id, nombre, alias, .blend vigente, escena, carpetas |
| **Documentos y scripts** | `output/intros/<id>/` (`README.md` = ficha, guion, `scripts/`) | el repo |
| **Proyecto de Blender** | `~/Documents/BlenderProjects/intros/<id>/` (con su `media/`) | **Blender es la fuente de verdad** del texto en pantalla y del montaje |
| **Exports** | `~/Documents/BlenderProjects/exports/<id>/` | nunca se pisan: llevan variante, idioma y fecha |

Una IA que entra directo por `~/Documents/BlenderProjects/` no ve este repo: por eso ahí (y en su `intros/`) hay un
`AGENTS.md`, con un `CLAUDE.md` que lo importa, que la manda a este registro y a este manual (2026-12-14).

**Excepción: la V2.** Sus .blend siguen sueltos en `BlenderProjects/` (`INTRO VERSION 2 - *.blend`)
y sus scripts en `output/cinematicas/`. No se mueven: 72 tiras apuntan a `intro_media/` con rutas
relativas y moverlos las rompe. El registro apunta a donde están.

## Cuando el autor nombra una intro

"Haceme el export de la intro social media", "cambiá la placa de la V2"…:

1. **Buscala en el registro**, por id, nombre o alias: `python3 scripts/intro.py info "<lo que dijo>"`.
   Si no aparece, **preguntá**; no adivines por la fecha de los archivos.
2. **Leé su ficha** (`output/intros/<id>/README.md`) y los `docs` que lista el registro.
3. **Trabajá solo sobre su .blend vigente** (campo `blend_vigente`) y sus carpetas. Nada de otra intro.

## Operaciones

Todo se puede hacer desde el visor (`./web.sh`, pestaña **Intros**) o por consola:

```bash
python3 scripts/intro.py lista
python3 scripts/intro.py info v2
python3 scripts/intro.py export v2                     # el .blend vigente; --variante X para otro
python3 scripts/intro.py export v2 --fondo             # y después: intro.py estado v2
python3 scripts/intro.py variante v2 "placas nuevas"   # copia la vigente, la nueva queda vigente
python3 scripts/intro.py vigente v2 "INTRO VERSION 2 - parpadeos.blend"
python3 scripts/intro.py nueva social_media "Intro social media" --desde v2 --alias "intro redes"
```

- **Export.** Renderiza la escena del montaje sin abrir la interfaz y **verifica** duración, resolución y
  audio. El sufijo de idioma (`EN_subES`) sale de las tiras `SUB_xx` activas en el .blend: si el nombre
  no es el que esperabas, el .blend no está como creías. Avisa si algún clip tiene la ruta rota.
- **Variante nueva.** Antes de un cambio grande, en vez de sobrescribir: `intro.py variante`. Copia el
  vigente en la misma carpeta (las rutas siguen valiendo) y marca la copia como vigente. **Nunca se
  sobrescribe el .blend de una variante anterior.**
- **Intro nueva.** `intro.py nueva` crea la carpeta del repo con su ficha y su guion, la de Blender y la
  de exports, y la anota en el registro. Con `--desde <otra>` arranca de una copia de su .blend vigente,
  con las rutas reescritas para la carpeta nueva (Blender `relative_remap`); el original no se toca.
  Los medios nuevos de esa intro van en su `media/`. Los de `intro_media/` se comparten y **no se
  modifican**: si una intro necesita cambiar un clip, lo copia a su `media/`.

## Estados de una intro

`activa` · `en pausa` · `elegida` · `descartada`. Para descartar, escribí el motivo en `nota`: es lo
que evita que se vuelva a proponer. Elegir la intro final es decisión del autor.

## Reglas que siguen valiendo

- Todo el texto en pantalla va en **inglés americano** y el audio también. La versión en castellano
  es el mismo audio con subtítulos `SUB_ES`.
- **Una IA por vez sobre la misma intro.** Dos IA pueden trabajar en dos intros distintas a la vez.
- Lo que se documenta del texto en pantalla se copia del .blend, no de memoria ni de docs viejos.
