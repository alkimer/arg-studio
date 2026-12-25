# Intros del juego: cómo se organizan

El autor trabaja varias intros en paralelo (la V2, una para redes…) para después elegir una. Cada
intro va **por separado**, para que el trabajo en una no pise a otra. Este documento es la regla
para cualquier IA que trabaje sobre arg-studio.

## Dónde vive cada cosa

| Qué | Dónde | Quién manda |
|---|---|---|
| **Registro de intros** | `output/intros/intros.json` | id, nombre, alias, .blend vigente, escena, carpetas |
| **Documentos y scripts** | `output/intros/<id>/` (`README.md` = ficha, guion, `scripts/`) | el repo |
| **Proyecto de Blender** | `~/Documents/BlenderProjects/intros/<id>/` (con su `media/`) | Fuente del montaje cuando el motor es Blender |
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
2. **Leé su ficha** (`output/intros/<id>/README.md`) y los `docs` que lista el registro. Si tiene `tablero`, para retomar basta con el encabezado de la ficha y «Para retomar» del tablero. Consultá el detalle correspondiente al paso activo.
3. **Trabajá solo sobre su .blend vigente** (campo `blend_vigente`) y sus carpetas. Nada de otra intro.

## Seguimiento por intro

- Marco pide rutas absolutas copiables en todas las entregas. Reservá README para índices internos. Usá nombres descriptivos como `01-Propuesta-de-caras-de-Cristian-v01.png`. No pises entregas. Una revisión es v02, v03… aunque vuelva a una idea anterior.
- Cada intro tiene en su propia carpeta `seguimiento/` (tablero), `arte/` (por personaje o escenario), `revisiones/` y `scripts/`. Separá también sus medios de Blender y exports. Si el autor encarga otro tráiler, creá una intro independiente por el registro. Si revisa una decisión del mismo tráiler, versioná el elemento dentro de esa intro.
- Para otra intro, creá un tablero vacío `seguimiento/<Nombre>-Tablero-de-produccion-v01.md` con título y secciones «Para retomar», «Tareas» (paso, estado, resultado), «Decisiones vigentes», «Material de trabajo» e «Historial de cambios». Registralo en `tablero` relativo a su carpeta y en `docs` relativo al repo. Agregá `planos` cuando tenga su CSV. Compartí el formato y el generador, nunca tareas, decisiones ni enlaces a medios de otra intro.
- Al retomar usá `python3 scripts/intro.py info "<nombre>"` y el encabezado del tablero indicado. Presentá una sola decisión a Marco. Al cerrar actualizá fecha, responsable, próximo paso, tareas y decisiones. Estados: Pendiente, En curso, En revisión, Hecho, Aprobado, Bloqueado y Reabierto. Solo Marco aprueba. Registrá el detalle por plano en su CSV.
- Al revisar una decisión conservá la entrega anterior. Anotá fecha, paso, versión anterior y nueva, motivo y tareas o planos afectados en el historial, con lo reciente primero. Marcá Reabierto lo que necesite revisión. Mantené la última aprobación identificada hasta que Marco la sustituya. No vuelvas a aprobar por inferencia.
- El tablero mantiene una ruta estable. Su versión indica el formato. Para actualizar la vista de navegador tras editar el tablero o el CSV ejecutá `/opt/anaconda3/bin/python3 scripts/tablero_intro_v01.py "<nombre>"`. No edites el HTML a mano. El comando con `--resumen` imprime solo el paso vigente y las rutas completas.

## Revisiones con otros motores

Todos los videos de montaje completos (Blender, FFmpeg u otro motor) y los fragmentos de revisión que se entregan al autor se registran en Intros al cerrar cada sesión. No confundir la fecha del último render de Blender con la última revisión de una pieza. Actualizar `historial_exports` en el registro con ruta, motor, origen y documento/script, e incluir el MP4 en `exports_anteriores` cuando esté fuera de la carpeta de exports. Si la intro tiene varias piezas, actualizar `piezas` con versión, EN/ES, motor, estado, planos, scripts y próximo paso. Una revisión posterior no implica aprobación.

Registrar los insumos exactos (incluidos archivos externos, voz, música, fuentes tipográficas y capturas), parámetros y versión de herramientas. Conservar los originales y reconstruir en una carpeta nueva, comparar SHA-256 y documentar si coinciden. Para Mashup, consultar su [guía de reconstrucción](mashup/continuidad/REPRODUCCION.md) y el manifiesto. No usar el .blend histórico para reconstruir una edición de FFmpeg.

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
