# cin_morgue_despertar — Cristian se despierta en la camilla (Unity, 2026-12-21)

Pedido de Marco: la misma escena que la toma 17 de la intro Mashup, pero dentro del juego, como la llegada a la estación:
la camilla derecha con Cristian tapado (asoman sus zapatos), se saca la sábana, mira desconcertado y se para en la
posición donde arranca el gameplay. La versión para Google Flow quedó ⏸ pendiente (ver la intro mashup).

## Placas (Unity en Play, MainCamera a 4K, sin UI)
- `placas/p_vacia_4k.png`: morgue sin Cristian. `placas/p_fin_cristian_4k.png`: Cristian en el Default PlayerStart (Idle D).
- Recorte 4:3 del área pintada: x=648 y=134 w=2544 h=1908 (`placas/recorte.txt`); fuera de eso la cámara ve negro.
- `placas/p_inicio_tapado_4x3.png`: Seedream 5.0 Pro sobre la placa vacía, **compuesto solo sobre la camilla derecha**
  (el resto es la placa exacta). v01 ⚫: asomaba la cabeza. v02 ✅: tapado entero, solo zapatos negros. USD 0,18.

## Video
- Luma ray-3.2 en mantenimiento en AI/ML API (2026-12-21) → MiniMax H3 Lite, 768P, 6 s, primer y último cuadro.
  Prompt: `prompts/despertar_luma_v01.txt`. Job 01a299d2-7bbc-7aa2-8324-c1c194169c6e, USD 0,168.
  ✅ crudo `crudos/despertar_minimax_v01.mp4`: se destapa, mira el cuerpo de Juan Pérez, baja las piernas al pasillo,
  se para de frente. Cuerpo completo en todos los cuadros (L-011), una sola rotura en la rodilla (lado izquierdo de pantalla).
  Inicio vs placa 3,9; fin vs placa 3,8; salto máximo 1,05. Falla: borronea el texto de las fichas → se reponen desde la placa.
- Montaje `montar.py` → `cin_morgue_despertar_v1.mp4` (1920×1080, 171 cuadros, 7,1 s): 12 cuadros quietos, entrada en
  6 cuadros, fichas repuestas, fundido de 8 cuadros a la placa final exacta.
- ⚫ v1 rechazado por Marco (2026-12-21): «la cara está rara sobre el final» (crudo v01, cuadros ~126-158: un ojo cerrado,
  boca corrida, cabeza ladeada). Cortar antes (v2, corte 132) dejaba doble contorno en el fundido; no había corte limpio.
- ✅ v3 vigente: crudo v02 (`prompts/despertar_v02.txt`, pide cara con las proporciones del último cuadro, ojos abiertos y
  quedarse quieto el último segundo). Job 01a299f1-84f4-7abd-9dab-82dfb5729984, USD 0,168. Se acomoda en el cuadro ~138;
  cara estable. Montaje `cin_morgue_despertar_v3.mp4` (174 cuadros, 7,25 s).
- Total gastado: USD 0,52.
- ⚫ v3 (Marco, 2026-12-21): «se ve como en baja resolución, se nota el cambio cuando empieza el gameplay». El crudo es
  1024×768 escalado.
- ✅ v4 vigente (`montar_v4.py`, sin gasto): salida 3840×2160; el fondo sale siempre de las placas 4K del juego (morgue vacía,
  y la camilla tapada solo mientras sigue tapada); del crudo se toma solo lo que se mueve (máscara por diferencia contra
  las placas), con corrección de color y un poco de nitidez. Primera versión con «fantasma» de Cristian parado (tomaba
  fondo de la placa final) → corregido: el fondo nunca sale de la placa final.

## Integración en Unity
- `Assets/ARG2026/Cinematicas/cin_morgue_despertar.mp4` = `cin_morgue_despertar_v4.mp4`. Cambiar de versión = reemplazar ese archivo.
- Morgue: GameObject `Cinematica_DespertarMorgue` (VideoPlayer CameraNearPlane sobre MainCamera, sin audio, ConstantID).
- `Cutscene: OnStart`: Engine: Play movie clip en el índice 2, dentro de la rama de primera vez (acción 0 = Variable: Check
  `CajonTexto`). No hay variable nueva: se ve solo la primera vez, antes de «¿Qué pasó? ¿Qué es esa música exasperante?».
- Script reproducible e idempotente: `scripts/unity_eval/cin_morgue_despertar.cs`.
- Arranque (Marco: «apenas inicia se ve a Cristian parado, luego desaparece»): el VideoPlayer tarda ~0,6 s en prepararse.
  Rama de primera vez: Fade out instantáneo → Play movie clip (preparar, espera) → Play sin esperar → Pausa 0,25 →
  Fade in instantáneo → Play movie clip (espera el final). «Preparar» solo no alcanza: Play() con waitForFirstFrame
  vuelve a dejar ver la escena. Scripts: `cin_morgue_despertar_arranque.cs` y `cin_morgue_despertar_arranque2.cs`.
  Probado: negro hasta 0,35 s, a 0,70 s video en cuadro 0 con el negro ya quitado; al final, Cristian en el PlayerStart.
- Probado en Play (v1): el video arranca a ~0,5 s, dura 7 s, y sigue la primera línea de Cristian con el juego en su lugar.

## Pendiente
- Sin sonido (sábana, respiración): se puede sumar con un Sound: Play en paralelo.
- Para la intro Mashup, esta misma pieza puede reemplazar la toma 17.
