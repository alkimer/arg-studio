# cin_llegada_estacion — trabajos de video (AI/ML API, google/veo-3.1-first-last-image-to-video-fast, 1080p, sin audio, 0,10 USD/s)

Placas (Unity en Play, cámara del juego, sin UI): placas/ (4K) y placas/1080/ (las subidas).
- p1 = https://d2ol7oe51mr4n9.cloudfront.net/user_3J8t48YttVw8E2TycFD3bp1FKu9/62c6ac73-b10f-48be-b63d-d93067469782.png
- p2 = https://d2ol7oe51mr4n9.cloudfront.net/user_3J8t48YttVw8E2TycFD3bp1FKu9/8fa0e438-0cf9-40ef-9eca-631af52a2710.png
- p3 = https://d2ol7oe51mr4n9.cloudfront.net/user_3J8t48YttVw8E2TycFD3bp1FKu9/4e6461aa-005a-4cc1-8ee0-b9fa095a125c.png

| clip | job | inicio → fin | dur |
|---|---|---|---|
| 0 ambulancia se va marcha atrás (se invierte) | 01a276f5-13c0-7ecf-8dff-1a881785acdb | p1 → libre | 6 s |
| 1 chofer carga nafta | 01a276f5-1fb9-7913-b45a-3872d4278a99 | p1 → libre | 8 s |
| 3 Cristian se baja | 01a276f5-258b-7121-a38d-15dda4f09769 | p2 → p3 | 8 s |

## Ronda 1 (0,60 + 0,80 + 0,80 USD) — resultados
- c0 v1 `crudos/c0_ambulancia_se_va_v1.mp4`: se va bien (al invertir llega), pero inventa una puerta verde y una ventana en la pared que tapa la ambulancia. ⚫ reintento.
- c1 v1 `crudos/c1_chofer_carga_v1.mp4`: ✅ se baja, agarra la manguera del surtidor recogido, la pone en el tanque.
- c3 v1 `crudos/c3_cristian_baja_v1.mp4`: ⚫ la ambulancia se deforma, las puertas traseras se abren como laterales y Cristian baja por el costado. El final sí coincide con p3.

## Ronda 2
| clip | job | inicio → fin | dur |
|---|---|---|---|
| 2 chofer entra por la puerta verde | 01a276f8-7d66-78cc-b96e-224442866ecb | último cuadro c1 v1 → p2 | 6 s |
| 3 v2 (prompt de puertas traseras rígidas) | 01a276f8-8aeb-75c2-9f3f-7e6dce7b1409 | p2 → p3 | 8 s |
| 0 v2 (pared lisa detrás) | 01a276f8-920a-7e0d-9c9f-4019be590f82 | p1 → libre | 6 s |
c1 último cuadro = https://d2ol7oe51mr4n9.cloudfront.net/user_3J8t48YttVw8E2TycFD3bp1FKu9/4950d837-136b-4b2c-a4f9-c83f54c6e365.png

## Ronda 2 — resultados (0,60 + 0,80 + 0,60 USD). Total gastado: 4,20 USD
- c2 v1 ✅ (converge a p2 recién en los últimos cuadros: no recortar la cola).
- c3 v2 ✅ (ambulancia rígida + dos puertas traseras con bisagras).
- c0 v2 ✅ pared lisa; se usa invertido.

## Montaje v1 → `cin_llegada_estacion_v1.mp4` (28,25 s, 1080p, 24 fps)
c0 v2 invertido (sin los 12 primeros cuadros quietos) + c1 + c2 (completo) → fundido 8 cuadros → c3 v2 → fundido 8 cuadros → p3 exacta (1,2 s).
Salto máximo entre cuadros 2,5 (mediana 1,0); último cuadro vs p3: 2,15.

## ⚫ Montaje v1 rechazado por el autor (2026-12-14)
"Quedó horrible": el chofer no se parece al del juego, alucinaciones, deformaciones, Cristian sale por la puerta del costado y por la de atrás a la vez.
Nuevo encargo: UN solo clip de Cristian bajando SOLO por las puertas traseras, sobre la escena con la manguera puesta (p2 → p3). El chofer no aparece nunca. Modelo mejor que Veo 3.1 Fast.

## Ronda 3 — cristian_baja_v3 (prompt en prompts/cristian_baja_v3.txt), p2 → p3, 8 s
| modelo | job | costo |
|---|---|---|
| google/veo-3.1-first-last-image-to-video (1080p) | 01a27702-7bc6-7870-8f85-19b53931f015 | 1,60 USD |
| aimlapi/seedance-2.5-uncensored (720p) | 01a27702-888a-7e05-adb2-7b64f78cb2bc | ~1,96 USD |

## Ronda 3 — resultados
- ⚫ Veo 3.1 completo `crudos/cristian_baja_v3_veo31.mp4` (1,60 USD): vuelve a abrir una puerta en el costado; pelo de Cristian puntiagudo.
- ✅ Seedance 2.5 `crudos/cristian_baja_v3_seedance25.mp4` (1,97 USD, 720p): solo las puertas traseras, ambulancia rígida, Cristian parecido. Inicio vs p2 2,8; fin vs p3 2,6; salto máx 0,9.

## Montaje v2 → `cin_llegada_estacion_v2.mp4` (8,5 s): Seedance escalado a 1080p + fundido de 6 cuadros a p3 exacta.
Total gastado en la cinemática: 7,77 USD.

## ⚫ v2 (Seedance) rechazada por el autor (2026-12-14)
Faltan las roturas del traje: tajo en la espalda (omóplato derecho) y rodilla derecha. Pide el modelo de los clips del chofer y el teléfono = luma/ray-3.2 (720p).
Luma con cuadro inicial/final solo admite 5 s → se parte en dos clips encadenados:
- A: p2 → libre (abre puertas, espía, baja). Dos variantes:
  - A1 job 01a2770a-0b62-70d6-897d-f00181636050 (0,30 USD)
  - A2 job 01a2770a-2041-7dcd-8d75-a20629b57bfd (0,30 USD)
- B: último cuadro de la mejor A → p3 (se da vuelta mostrando el tajo, cierra las puertas, queda en su lugar).
Referencias de las roturas: output/personajes/npc_tocho/idle_v2/cris_idle_U_verde.png (espalda) y cris_idle_D_verde.png (rodilla).
- ⚫ A1 `crudos/cristian_A1_luma.mp4`: Cristian sale fotorrealista (persona real), se aleja hacia la izquierda.
- ⚫ A2 `crudos/cristian_A2_luma.mp4`: zoom de cámara + fotorrealista.
  Hipótesis: en los clips del chofer el personaje ya estaba en el cuadro de entrada; acá Cristian no está en p2 y Luma inventa uno real.
- Ronda AB (p2 → p3, 5 s, Cristian pintado en el cuadro final):
  - AB1 job 01a2770d-c4ed-7626-b84e-7f829310aaf2 (0,30 USD)
  - AB2 job 01a2770d-d630-7334-ae60-ab29415bdc0d (0,30 USD)
- AB1 `crudos/cristian_AB1_luma.mp4`: animación y estilo bien, pero de espaldas el saco sale sano (sin tajo). AB2 ⚫: las puertas se cierran solas.
- Nueva placa p4 = Cristian de espaldas (Idle_U cuadro 0, con el tajo del sprite) en el PlayerStart:
  https://d2ol7oe51mr4n9.cloudfront.net/user_3J8t48YttVw8E2TycFD3bp1FKu9/efc81bd2-872b-4b63-932a-d19de5c02e75.png
  Plan: el clip termina de espaldas (p4); el juego toma el control con el sprite U y AC lo gira a D (Character: Face direction).
- Ronda v5 (p2 → p4, 5 s, Luma 720p): job 01a27711-49a1-717e-8170-2d55cb3e2045 y 01a27711-5e82-7a5a-86e6-05570f8e1370 (0,30 USD c/u)
- ✅ v5a `crudos/cristian_v5a_luma.mp4`: puertas traseras solamente, rodilla rota al bajar, tajo en la espalda al final; la puerta derecha cierra rápido (~4 cuadros). ⚫ v5b: sin rodilla rota, las puertas se cierran solas.
## Montaje v3 → `cin_llegada_estacion_v3.mp4` (5,5 s): v5a escalado a 1080p + fundido 6 cuadros a p4 (de espaldas). En el juego: arranca con Cristian Idle_U y AC lo gira a D.

## ⚫ v3 rechazada por el autor (2026-12-14)
Cristian tiene rota SOLO la rodilla derecha (desde su perspectiva = lado izquierdo de la pantalla cuando mira a cámara). El video tiene que terminar DE FRENTE (p3) para fundir con el gameplay. No mencionar la rotura de la espalda (no se ve).
- AB1 tampoco sirve: al bajar muestra rota la rodilla izquierda.
## Ronda v6 (p2 → p3, Luma 720p 5 s, prompts/cristian_v6_luma.txt), 3 variantes del mismo prompt (0,30 USD c/u)
- 01a27716-c6ec-7dfd-aee1-97f88f148fca
- 01a27716-d8d3-7ef3-abf0-1fa7eece162a
- 01a27716-e7e5-7dac-94db-0793e433d79b
- v6 resultados: las 3 con un solo agujero en la rodilla derecha (lado izq. de pantalla), cierran las puertas con las manos y terminan de frente.
  v6_2 elegida (fin vs p3 2,78) → `cin_llegada_estacion_v4.mp4`; v6_1 y v6_3 → `alternativas/`.
  Total gastado en la cinemática: 10,47 USD.

## Integración en Unity (2026-12-15)
- `Assets/ARG2026/Cinematicas/cin_llegada_estacion.mp4` = `cin_llegada_estacion_v4.mp4` (v6_2). Cambiar de variante = reemplazar ese archivo.
- `EstacionFelipeSola`: GameObject `Cinematica_LlegadaEstacion` (VideoPlayer CameraNearPlane sobre MainCamera, sin audio, ConstantID).
- Global Boolean 64 `VioLlegadaEstacion`. OnStart arranca con Variable: Check (true → sigue) → Engine: Play movie clip (espera, no se saltea) → Variable: Set true.
- Toggle en DebugVariables (Var64); en los hitos 3, 4 y 5 queda en true (`scripts/unity_eval/debug_hitos.cs`).
- Script reproducible: `scripts/unity_eval/cin_llegada_estacion.cs` (idempotente).
- Probado en Play: el video arranca ~0,45 s después de cargar la escena, dura 5,5 s; al terminar var=true, estado Normal, Cristian en el PlayerStart.
