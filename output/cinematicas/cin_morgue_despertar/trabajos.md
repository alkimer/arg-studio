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

## v5: el haz de la música real (2026-12-21, pedido de Marco)
«Que empiece la escena con un rayo o una luz con notas musicales que cae sobre la camilla, dando la idea de que vuelve
a la vida; de fondo la música de Kelin Duma lejana, con eco, y luego cae el rayo.»
- Notas y no rayos: en el juego los rayos rojos son Kelin y las notas de colores son la música real.
- `efecto_haz.py` (dibujado, sin IA, 4K): 0,4 s quieto, el tubo parpadea, entra un haz dorado desde arriba sobre la camilla
  derecha (0,9 s), caen 14 notas del sprite `item_sonido_animacion_realmusic` que se meten en la sábana con una chispa,
  un pulso de luz recorre el cuerpo de los zapatos a la cabeza (2,4-3 s) y el haz se apaga (3,5 s). Sigue el v4
  (sin 8 de sus 12 cuadros quietos). 250 cuadros, 10,42 s.
- Audio (`audio/despertar_mezcla_v01.wav`): Kelin (`kelin_duma_parlante.mp3` desde 0,7 s, que es cuando arranca el video)
  con pasa-bajos 650 Hz, eco triple y −11 dB, fundido de salida al final; sonido del haz (Stable Audio, USD 0,04,
  `audio/sfx_haz_stable_audio_v01.wav`) a 0,92 s, y otra vez a −9 dB a 2,45 s para el pulso.
- En el juego el parlante sigue sonando seco al 10 % durante el video (`MusicaHackeada.Baja`) y sube solo al terminar:
  Kelin pasa de lejana a presente justo antes de «¿Qué es esa música exasperante?».
- Total gastado en la cinemática: USD 0,56.

## v6: más dramático (2026-12-21)
Marco: «más dramático, que las luces titilen más; el efecto de sonido es horrible, hacelo con ElevenLabs; que el rayo dure
por lo menos 2 s más». ⚫ v5 y su sonido Stable Audio.
- `efecto_haz.py` v2: el tubo titila fuerte de 0,3 a 1,7 s (sala a oscuras al 28 %, fogonazos, chispazos) y sigue titilando
  más suave mientras cae el haz; el haz entra a 1,5 s, también titila, y dura hasta 6 s (antes 0,9 a 3,5 s); caen 30 notas;
  pulso más fuerte a 4,7-5,4 s. 310 cuadros, 12,92 s.
- Sonido: ElevenLabs `eleven_text_to_sound_v3`, 7 s, 2 variantes (24 créditos del plan). Elegida la A (zumbido bajo y golpe
  grande que crece a 1,0-1,4 s). En la mezcla (`audio/despertar_mezcla_v02.wav`): A desde 0,25 s, así el golpe cae con el haz;
  latido = el golpe de A con pasa-bajos 180 Hz a 4,75 s; Kelin lejana con eco como en v5.
- Detalle conocido: durante el negro del arranque (~0,6 s) el parlante suena a volumen normal y recién baja al 10 % cuando
  el video empieza (MusicaHackeada mira VideoPlayer.isPlaying).

## Integración en Unity
- `Assets/ARG2026/Cinematicas/cin_morgue_despertar.mp4` = `cin_morgue_despertar_v8.mp4` desde el 22/12/2026 (antes v6, después v7). Cambiar de versión = reemplazar ese archivo.
- Morgue: GameObject `Cinematica_DespertarMorgue` (VideoPlayer CameraNearPlane sobre MainCamera, ConstantID; desde v5 con audio → AudioSource propio + AC.Sound tipo SFX, `cin_morgue_despertar_audio.cs`).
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

## v7 (21/12/2026) — franjas negras fijas, y a la intro Mashup
La v6 con las franjas negras de los costados y de arriba/abajo pintadas de negro (fuera del recorte 4:3 x=648 y=134 w=2544 h=1908): el destello del tubo las aclaraba a gris y parecía que el cuadro cambiaba de tamaño. Copiada a Unity (`Assets/ARG2026/Cinematicas/cin_morgue_despertar.mp4`). En 1080p es la toma 17 (G1) del borrador 09 de la intro Mashup: `output/intros/mashup/revisiones/toma17-unity-v01/G1-camilla-unity-v02.mp4`. Sin costo.

## v8 (22/12/2026) — el despertar nuevo de la intro Mashup, en el juego
Marco, sobre la toma 17 nueva de la Mashup (`output/intros/mashup/revisiones/toma17-flow-v01/toma17-haz-kling-veo-v03.mp4`): «ok, usala en
el mashup y en el juego». ⚫ v7 (lo que se mueve venía del crudo MiniMax de 1024×768: se veía borroso y la cara rara).
- `montar_v8.py` → `cin_morgue_despertar_v8.mp4`: 3840×2160, 356 cuadros, 14,83 s, franjas negras fijas fuera del 4:3 como la v7.
  El haz (`efecto_haz.py`, 144 cuadros) sale en 4K nativo; después los cuadros de Kling 3 Pro + Veo 3.1 (1080p 16:9, desde el 40)
  escalados a 2544×1431 en las filas 222-1653. Las franjas que el 16:9 no tiene (88 filas arriba, 389 abajo: techo y piso) salen
  de la placa, corridas cuadro a cuadro al color del video (2 a 6 de 255) y con 32 filas de fundido en la costura; Cristian nunca llega ahí.
  Fundido de 6 cuadros entre el haz y el video. El último cuadro es la placa del juego.
- Sonido `audio/despertar_mezcla_v03.wav`: la misma mezcla de la v6 (Kelin lejana con eco, haz A de ElevenLabs, latido), estirada a
  14,83 s; idéntica a la v02 hasta 11,5 s y el fundido de Kelin pasa a 13,5-14,83 s.
- Copiada a Unity e importada: 356 cuadros, 14,83 s, 3840×2160, 1 pista de audio. Mismo asset (mismo .meta), sin tocar la escena.
- Detalles conocidos: la camisa se abre un instante al pararse (~12 s) y la sábana desaparece al levantarla (~8,5 s).
- Sin probar en Play: la escena Morgue tenía cambios sin guardar en el Editor y no se entró en Play.
- Costo: el de la toma 17 de la Mashup (12.993 créditos de ElevenLabs ≈ USD 2,60); el montaje para el juego, sin costo.
