# INTRO-12 OYENTES · Mapa local

**Abrí esta carpeta como proyecto** para trabajar en la intro de La Babosa en ARG — A Rock Game, `doce_oyentes` (también «12 oyentes» o «propuesta A»). Los cuatro archivos de relevo se mantienen juntos en `/Users/marcoustarroz/PycharmProjects/arg-studio/output/intros/doce_oyentes/continuidad`. Los originales de producción conservan sus rutas.

| En esta raíz | Para qué sirve |
| --- | --- |
| `ESTRUCTURA.md` | Este mapa. Leelo primero. |
| `ESTADO_ACTUAL.md` | Última conversación, aprobaciones, descartes y siguiente acción. Leelo segundo. |
| `CLAUDE.md` y `AGENTS.md` | Protocolo idéntico para Claude Code y Antigravity. Aplicalo una sola vez por sesión. |

## Rutas de trabajo

Los nombres de la izquierda son abreviaturas de este mapa. Para usarlas en una terminal de esta Mac, ejecutá este bloque en la misma sesión.

```sh
INICIO="/Users/marcoustarroz/PycharmProjects/arg-studio/output/intros/doce_oyentes/continuidad"
REPO="/Users/marcoustarroz/PycharmProjects/arg-studio"
INTRO="$REPO/output/intros/doce_oyentes"
BLENDER="/Users/marcoustarroz/Documents/BlenderProjects"
MONTAJE="$BLENDER/intros/doce_oyentes"
EXPORTS="$BLENDER/exports/doce_oyentes"
UNITY="/Users/marcoustarroz/UnityProjects/ARG2026"
```

**Para retomar 01C**, alcanza con el estado y las referencias de instrumentos y mapa de abajo. Abrí solo lo que necesites. El HTML tiene imágenes incrustadas. Para leer texto, usá el Markdown.

## Producción dentro de `$INTRO`

| Ruta relativa | Contenido y uso |
| --- | --- |
| `seguimiento/Doce-Oyentes-Tablero-de-produccion-v01.md` | Paso activo, tareas, decisiones, referencias e historial. Empezá por «Para retomar». El HTML del mismo nombre es la vista para Marco. |
| `plan_produccion_07.md` | Borrador de trabajo. Secciones 03–05 identidad y arte, 06–08 planos, 09–10 diálogo EN/ES, 11 alternativas y sonido, 12–13 proveedores y costos, 14–15 ejecución y control. |
| `Doce-Oyentes-07-Planos.csv` | 27 planos. B = composición en Blender, I = video generado, G = captura de juego. Buscar por ID. Cuadros desde cero, salida excluida. Incluye tomas, intentos y costos. |
| `guion.md` | Traslado al Bar 27 aprobado y antecedentes de los cortes. Para el orden propuesto del 07 usá el plan y el CSV. |
| `README.md` | Índice, decisiones anteriores, montaje y mezcla. `plan_produccion_06.md` es histórico. `Doce-Oyentes-07-Plan.pdf` es anterior a las últimas decisiones de arte. |
| `arte/C-CINE/01B-Cristian-44-B2-frente-tres-cuartos-perfil-v01.png` | Hoja aprobada del presente. |
| `arte/C-GIRA/v05/01C-Cristian-rockero-poses-y-expresiones-v05.png` | Hoja aprobada de gira. Las carpetas v01 a v04 documentan pruebas anteriores. |
| `arte/C-GIRA/instrumentos/01C-Stratocaster-roja-y-Telecaster-negra-relic-v02.png` | Referencia de ambas guitarras. Strato arriba, Tele abajo. |
| `arte/C-GIRA/instrumentos/01C-Guitarra-Les-Paul-roja-y-pua-naranja-v01.png` | Solo antecedente de la púa. Descartar la guitarra de esta imagen. |
| `revisiones/Doce-Oyentes-Maqueta-06.mp4` | Último video de prueba. `scripts/maqueta06.py` documenta cómo se armó. |
| `scripts/` | Mezclas, montajes y revisiones históricas. `quitar_skip_05b.py` registra el cambio de 05 a 05b. Los scripts de reconstrucción pueden borrar el secuenciador. |

## Recursos compartidos dentro de `$REPO`

- **Prompts.** Primero abrí el archivo `<imagen>.png.prompt.json` junto al PNG y leé el campo `prompt`. El historial está en `gdd/prompts.json` y las asociaciones en `gdd/imagenes.json`. Buscá por nombre exacto de imagen. Registrá las nuevas generaciones con `scripts/prompts_registro.py`.
- **Púa.** Mirá `output/ui/mapa/pin-guitarra-punk.png` y, si hace falta, `output/ui/mapa/pin-guitarra-punk-prompt.txt`. Referencia para el naranja y el rayo.
- **Arte y sonido.** `output/personajes/`, `output/escenarios/`, `output/items/`, `output/mapas/`, `output/ui/`, `output/canciones/` y `output/sonidos/`. Consultá `output/audio/voces.json` antes de tocar voces. Wipi está en `output/personajes/npc_wip/voz_pruebas/Wipi-Andre-teasing-B.mp3`.
- **Canon del juego.** Si afecta al juego, contrastá Unity y `gdd/DIALOGOS.md`, luego `gdd/historia_macro.md` y el paso a paso del tramo. Consultá `gdd/terminos_vetados.json`. Una propuesta del tráiler no cambia el canon.
- **Registro.** `output/intros/intros.json` identifica el montaje vigente. Antes de editar en el repositorio leé sus propias reglas `AGENTS.md`, `CLAUDE.md`, el manual `output/intros/README.md` y la ficha de esta intro.

## Montaje, capturas y entregas

| Ruta | Uso |
| --- | --- |
| `$MONTAJE/doce_oyentes - corte 05b.blend` | Escena `Edit` al preparar este mapa. Verificá la variante en el registro antes de editar. Leé también las reglas de BlenderProjects e intros. |
| `$MONTAJE/media/` | Medios propios, incluidos `corte03/` y `corte05/`. El plan prevé crear `media/corte07/` al producir. `$BLENDER/intro_media/` es compartida y de solo lectura. |
| `$UNITY/Assets/ARG2026/Scenes/` | Escenas para G1–G7. En `Visuals/` están los recursos por escena. Grabar desde Play. |
| `$EXPORTS/ARG intro doce_oyentes corte 05b_EN_subES_2026-12-16.mp4` | Export del 05b. Los nuevos exports llevan variante, idioma y fecha. Conservar cada versión. |

### Consultas de solo lectura desde la terminal

```sh
(cd "$REPO" && python3 scripts/intro.py info doce_oyentes)
(cd "$REPO" && /opt/anaconda3/bin/python3 scripts/tablero_intro_v01.py doce_oyentes --resumen)
```

Tras editar el tablero o CSV, regenerá el HTML con el segundo comando sin `--resumen`. Para modificar el montaje, creá una variante con `python3 scripts/intro.py variante doce_oyentes "nombre nuevo"` desde el repositorio. Esto cambia la variante vigente. Exportá con `python3 scripts/intro.py export doce_oyentes` solo cuando corresponda.

**Al cambiar de máquina**, trasladá también los originales y comprobá los enlaces. Al preparar este mapa, Git todavía no seguía `arte/`, `seguimiento/` ni `scripts/tablero_intro_v01.py` del repositorio. Un clon por sí solo puede quedar incompleto.
