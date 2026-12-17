# Animar personajes con IA (AI/ML API · MiniMax · Luma) — guía para cualquier IA

> Escrita el 2026-12-14 a partir de lo que ya se hizo con Cristian (`npc_tocho`) y los NPCs.
> Si sos una IA nueva en el proyecto: leé esto entero, después `CLAUDE.md` y `docs/ADVENTURE_CREATOR.md`.
> El asistente interactivo de Claude Code para esto es `/animate` (`.claude/skills/animate/`).

**Cristian (autor, 2026-12-17).** El ajuste de cabeza del 15 % se aplica al preparar los sprites para Unity. El gameplay real ya lo incluye. Para un plano de video generado con IA, tomar como referencia al Cristian de los videos compartidos por el autor y conservar su cabeza sin agrandar desde el primer fotograma.

## 1. Acceso y clave

- **Proveedor:** AI/ML API (`aimlapi.com`). Un solo saldo en USD para todos los modelos de abajo.
- **Claude Code** entra por el servidor MCP `aimlapi` (`https://mcp.aimlapi.com/mcp`, http) con **OAuth**:
  `/mcp` → `aimlapi` → *Authenticate*. Por eso **no hay ninguna clave guardada en el repo ni en la Mac**.
- **Otra IA (Codex, Gemini CLI, Cursor…)**: dos caminos.
  1. **Con MCP:** agregar el mismo servidor (`https://mcp.aimlapi.com/mcp`) con su API key como
     `Authorization: Bearer <clave>`. Docs: `https://docs.aimlapi.com/quickstart/mcp.md`.
  2. **Por REST, sin MCP:** `scripts/aimlapi_video.py` (abajo).
- **La clave** se crea en `https://aimlapi.com/app/keys`. Se pone en el `.env` de la raíz del repo
  (ignorado por git) como `AIMLAPI_KEY=…`, o en la variable de entorno `AIMLAPI_KEY`.
  **Nunca en un archivo versionado, en un prompt registrado ni en `gdd/`.**

## 2. Modelos que se usan y cuánto cuestan

| Para qué | Modelo (id exacto) | Parámetros que funcionaron | Costo por intento |
|---|---|---|---|
| **Imagen quieta** del personaje (pose de cada dirección, sobre verde) | `openai/gpt-image-2` | `size: 1024x1536`, `quality: high`, imagen de referencia | ~USD 0,18–0,24 |
| **Cristian**: caminar, idle, hablar (sobre verde) | `minimax/h3-lite` | `image_url` = `last_image_url` = la imagen quieta · `resolution: 768P` · `duration: 6` · `ratio: adaptive` | USD 0,168 (0,028/s a 768P; 0,0175/s a 480P) |
| **NPCs** hablando (Papá, Jim, Frames, chofer) sobre gris | `luma/ray-3.2` | 720p · 5 s · `aspect_ratio: 3:4` · primer y último cuadro = la misma pose | USD 0,30 |

Antes de gastar, confirmá precio y saldo (MCP: `model_get`, `account_balance`). Cada intento cuesta;
**guardá el id del trabajo** y, si hay timeout, consultá su estado antes de relanzar (relanzar = pagar dos veces).

## 3. Órdenes

### Por MCP (Claude Code u otra IA con el servidor aimlapi)
```
video_generate(model="minimax/h3-lite", prompt="…",
               params={"image_url": URL, "last_image_url": URL, "resolution": "768P", "duration": 6, "ratio": "adaptive"})
job_status(job_id)   → cada ~20 s hasta "complete"
job_result(job_id)   → URL del .mp4, bajarlo con curl
```

### Por REST
```bash
python3 scripts/aimlapi_video.py --modelo minimax/h3-lite \
  --imagen "https://…/cris_idle_D_verde.png" \
  --prompt-archivo /ruta/prompt.txt \
  --salida ~/Documents/BlenderProjects/cris_walk_media/cris_v2_talk_X_minimax.mp4
# retomar un trabajo sin volver a pagar:
python3 scripts/aimlapi_video.py --estado <generation_id> --salida …mp4
```
Endpoint: `POST https://api.aimlapi.com/v2/video/generations` (JSON con `model`, `prompt` y los campos del
modelo) y `GET …/v2/video/generations?generation_id=<id>` para el estado. Header `Authorization: Bearer <clave>`.

### La imagen tiene que ser una URL pública
MiniMax y Luma reciben `image_url`, no un archivo local. Hasta ahora se subió a **Higgsfield** con
`media_upload` (MCP) y se usó la URL de cloudfront que devuelve. Cualquier hosting público sirve.

## 4. El método que funciona (Cristian)

1. **Imagen quieta por dirección** (D, DL, L, UL, U, UR, R, DR), personaje entero, centrado, **fondo
   verde plano `#00FF00`**, misma altura en el cuadro en todas (pelo-suela ≈ 88% del alto, suela a ~5% del
   borde de abajo). Están en `output/personajes/npc_tocho/idle_v2/cris_idle_<D>_verde.png`.
2. **Video** MiniMax H3 Lite, 6 s, que **empieza y termina en esa misma imagen** (`image_url` =
   `last_image_url`). Así el clip empalma con el idle sin salto.
3. **Videos crudos** van a `~/Documents/BlenderProjects/cris_walk_media/`, con nombre
   `cris_v2_<acción>_<D>_minimax.mp4`. Nunca se borran: los descartados se tachan en el código.
4. **Corte a sprites:** `scripts/sprites_v2.py`. Diccionarios `CICLOS` (caminar) y `HABLA` (hablar):
   `"talk_D": ("D", "video.mp4", primer_cuadro, último_cuadro, paso)` — paso 2 = 12 fps (pesa la mitad).
   Verde → alfa, escala a `ALTO = 1120` px, pivote en la suela, lados múltiplos de 4.
5. **Cabeza +15%:** `python3 scripts/cabeza_grande.py talk_<D> --cuello N` con el N del `info.json` del idle
   `cab115` de esa dirección (DL = 148). Si no se fija, la cabeza cambia de tamaño al hablar.
   Necesita OpenCV: si no está, usá un venv temporal.
6. **Unity:** `scripts/unity_eval/importar_habla.cs` (con la llamada `Habla(...)` al final), por `unity-cli`
   (ver `docs/UNITY_CLI_PARA_IAS.md`). `Talk_<D>` queda como Blend Tree con `HablaVariante` y
   `HablaAlAzar.cs` elige un clip distinto al terminar cada uno.
7. **Probar en Play** y correr `python3 scripts/validar.py`.
8. **Registrar el prompt** en el visor: `python3 scripts/prompts_registro.py imagen <id> <ruta> --herramienta aimlapi --modelo minimax/h3-lite --job <id>` (ver `--help`). Con fecha, costo y ruta del video en la nota.

## 5. Consejos que salieron caros aprenderlos

- **Fondo verde en TODOS los cuadros, al principio del prompt.** Dos videos (talk_DL_a, talk_U) salieron con
  el fondo negro en la mitad de los cuadros y no se pudieron recortar. Desde entonces el prompt arranca así:
  > *The background is a perfectly flat solid bright chroma green (#00FF00) for the WHOLE video, every single frame, never black, never dark, never changing.*
- **Caminar en el lugar:** *walking in place as if on a treadmill: he does NOT move forward, he stays centered
  and keeps exactly the same size*. Pedir ~8 pasos y que termine en la pose del primer cuadro. Del video se
  toma un ciclo de 2 pasos que empalme.
- **Cerrar el clip:** *At the end he closes his mouth and returns to exactly the same standing pose and the
  same closed-mouth half-smile as the first frame.* Cortar donde la cara vuelve a la pose quieta con la boca
  cerrada. Los primeros ~30 cuadros suelen estar quietos.
- **Cuerpo quieto:** *His body stays planted: feet do not move, he does not walk, he does not turn.*
  Y siempre *Locked static camera, no zoom, no pan. No floor, no shadow, no other people, no text.*
- **De espaldas (U, UR):** *seen completely from BEHIND… never his face. He does NOT turn around.* Solo
  cabeza y hombros se mueven.
- **Gestos:** uno por clip y concreto (asiente / palma arriba a la altura del pecho / se encoge de hombros).
  Lado de la mano por **lado de la pantalla** ("his hand on the left side of the picture"), no izquierda/derecha
  del personaje: el modelo los confunde.
- **Repetir el vestuario** en cada prompt: *Same clothes, same torn trouser knee, same colors and soft even
  lighting as the first frame.*
- **Color:** igualarlo contra `cris2_idle_<D>_cab115_00.png`, medido solo sobre el primer cuadro.
  Si la cara del final no vuelve exacta, `HABLA` acepta un 6.º valor: cuadros de fundido al primero.
- **NPCs con Luma:** fondo gris plano en vez de verde; *legs and feet do not move at all*; *ends in exactly
  the starting pose*; *Keep the hand-painted illustration style*.
- **Sprites:** PNG con lados múltiplos de 4 y compresión CompressedHQ, o Unity no comprime y el juego anda lento.
- **No escribir scripts encima de Adventure Creator** para animar: AC pide `Talk_<D>` / `Walk_<D>` por nombre.
  `HablaAlAzar.cs` es la única excepción y está avisada.
- **Unity fuera de Play** antes de cambiar nada, y no abrir escenas con `OpenScene` Single (descarta lo no guardado).

## 6. Prompt modelo (hablar de frente, el que quedó)

```
2D hand-painted game character animation. The background is a perfectly flat solid chroma green (#00FF00)
for the WHOLE video, every single frame, never black, never dark, never changing. The man stands facing the
viewer and TALKS calmly to someone in front of him, looking toward the camera. His mouth opens and closes
clearly as he speaks several short words, natural lip movement, one or two small relaxed nods of the head,
subtle eyebrow movement, a slight friendly expression. His body stays planted: feet do not move, he does not
walk, he does not turn, his arms hang relaxed at his sides and his hands stay almost still. At the end he
closes his mouth and returns to exactly the same standing pose and the same closed-mouth half-smile as the
first frame. Same clothes, same torn trouser knee, same colors and soft even lighting as the first frame.
Locked static camera, no zoom, no pan. No floor, no shadow, no other people, no text.
```
Todos los prompts usados (y los descartados, con el motivo) están en `gdd/prompts.json`: buscá
`"modelo": "minimax/h3-lite"` o `"luma/ray-3.2"`.

## 7. Qué falta (al 2026-12-14)

- Cristian hablando: **faltan R, DR y L** (hoy muestran el Idle). D tiene 2 clips, DL 3, U y UR 1; UL es el espejo de UR.
