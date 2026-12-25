# cin_casa_reencuentro — primer ingreso a la casa de los padres (Unity, en tiempo real, 2026-12-23)

✅ v05 aprobada por Marco sobre el video (25/12/2026).

Pedido de Marco (23/12/2026): «una animación más larga que se va a usar en el juego la primera vez que entra a la casa de
sus padres: entra, saluda a su papá que está sentado (ya intenté hacer este video con Flow pero quedó mal, así que hacelo
con animación en Unity como hiciste este último abrazo) y luego se acerca a Wipi, Wipi le hace su reclamo y finalmente el
"No hard feelings" y el abrazo (el mismo que en el mashup)».

Decisiones de Marco (23/12):
- Saludo simple a Papá: «Hey, Dad!» y Papá contesta sin sacar la vista de la tele. Sin abrazo, sin clip de Kling.
- Van todas las líneas, también «This time, I'm coming with you».
- ~~Final: fundido a negro con la última línea encima.~~ Desde el 25/12 (v05): la cámara se acerca, se separan, Wipi lo dice mirándolo y recién ahí funde a negro.
- Cutscene en tiempo real, no video.
- La versión del mashup es el corte corto: `reencuentro-juego-corto-v07.mp4` (antes v06), ver `output/intros/mashup/`.

## Qué pasa (≈ 44,6 s, v05)

| t | Cristian | Papá | Wipi |
|---|---|---|---|
| 0 | fundido desde negro; recién entrado, al lado de la puerta («Marker charla Papá»), mirando a Papá | en el sillón | girada hacia Cristian, boca cerrada |
| 2,0 | «Hey, Dad!» con su lipsync (`HablaHeyDad_DL`) | | |
| 3,7 | | «Hey, son! Good to see you...» levantando la cabeza hacia Cristian, con una sonrisa; «Shh. Kelin's on.» vuelve a la tele y la señala; termina en su pose de siempre (`PapaMiraSenala`) | |
| 8,6 | camina hasta Wipi y se agacha | | |
| 16,7 | levanta la cabeza hacia ella | | (v04: el cuerpo se mueve de corrido y solo se sincroniza la boca) arranca el reclamo: «You moved to Bahía Blanca. You took your guitars. You even took the extension cord. And you left me here.» |
| 26,2 | la mira | | «No hard feelings! All green, bro!» |
| 29,1 | el abrazo, 0,3 s después de la voz | | |
| 31,0 | la cámara se acerca a los dos, 6 s, hasta 2,2× | | |
| 34,6 | se separan (el abrazo al revés, cuadros 73→0) y quedan mirándose | | |
| 37,7 | en cuclillas, la mira | | «This time, I'm coming with you.», mirándolo, con la boca sincronizada (`WipiMeVoyConVos`) |
| 40,6 | le sostiene la mirada 0,9 s | | |
| 41,5 | funde a negro, ya sin voz | | |
| 43,1 | vuelve el juego con la cámara general: Cristian parado al lado de Wipi | | Wipi normal; arranca su bucle de fumar |

## En Unity
- Cutscene «Reencuentro en casa: primera vez» en `_Cutscenes` de CasaPadresCristianInterior. La arma
  `scripts/unity_eval/cin_casa_reencuentro_v01.cs`, que se puede volver a correr.
- Se dispara desde el `Cutscene: OnStart` si `CasaPadresReencuentroVisto` (global 12) está en false, antes de
  «Wipi: fumar cada 10 s». La variable ya tenía su botón en DebugVariables y la prenden los hitos 2 a 5.
- La puerta de calle (`CasaPadresCristianFrente/Puerta: Abrir`) ya no pasa el video viejo `cin_casa_padres_reencuentro.mp4`:
  ver `scripts/unity_eval/cin_casa_reencuentro_puerta_v01.cs`. Las acciones del video quedaron en la lista, sin uso.
- **No prende `WipiSaludado`.** La primera charla con Wipi da `ServilletaPaso1` y La Tapera.
- Voces con subtítulos de AC (EN/ES), líneas 1270–1274. Audio en `Assets/ARG2026/Resources/Speech/<dueño><id>.wav`, el
  mismo en los dos idiomas (`translateAudio` apagado en el Speech Manager).
  - Las voces de Cristian, Papá y Wipi salen en 2D (`scripts/unity_eval/voces_audio_2d_v01.cs`).
  - Hasta acá el juego no tenía ninguna línea con audio.
- Lipsync del reclamo: `WipiTeFuiste`, armado con `scripts/unity_eval/importar_lipsync_wipi_te_fuiste_v01.cs` a partir de
  `output/intros/mashup/arte/reencuentro-wipi-juego-v02/lipsync/wipi-1-te-fuiste.json`. Ese JSON sale de
  `lipsync_wipi_v02.py`, con correlación boca-voz 0,94.
- Para que el abrazo caiga en el cuadro 0 del bucle en cuclillas, desde que arranca `Cuclillas_DR` pasan 2 vueltas
  (10,667 s): el resto del reclamo (174/24), medio segundo y «No hard feelings» (69/24). El reclamo arranca con
  `CuclillasMira_DR`, 41 cuadros antes.
- Lipsync de Cristian y de Papá: `scripts/unity_eval/importar_lipsync_casa_v01.cs`, a partir de `lipsync/*.json`, que
  salen de `output/intros/mashup/scripts/lipsync_personaje_v01.py`. Las animaciones de hablar de AC se quedaban clavadas en
  el primer cuadro durante la cutscene: las dos líneas van con «noAnimation» y su clip propio, a 12 fps como los originales.
- Papá mira a Cristian y señala la tele: `PapaMiraSenala` (61 cuadros a 12 fps, 5,08 s) en `Papa.controller`, hojas
  `Characters/Papa/Sprites/papa_mira_senala_a/b.png` (528×584 como su habla, PPU 44,04 = tamaño del idle, pivote abajo al
  centro). Lo importa `scripts/unity_eval/importar_papa_mira_senala_v01.cs`. `PapaHeySon` queda en el controller, sin uso.
- En tiempo real AC sigue frenando a Cristian después del teleport. Por eso hay un segundo teleport antes de agacharse,
  para que quede en 1,7468, como en la v06.

## Voces (`voces/`)
- `cristian-hey-dad-v01.wav`: Gemini TTS Orus (`gemini-2.5-pro-preview-tts`), convertida con Seed-VC hacia
  CRISTIAN_01–03. Es la misma receta que su «I'm so sorry» y la de `output/audio/voces.json`.
- `papa-hey-son-v01.wav`: la toma aprobada de Michael Moody, `papa_en_michael_moody.mp3` del 21/12, normalizada.
- `wipi-1/2/3`: la voz de Flow aislada (`output/intros/mashup/arte/reencuentro-wipi-juego-v01/voces/`).
- Todas a −16 LUFS, aprox.

## Revisión

### v05, 25/12/2026: `grabacion/reencuentro-casa-v05.mp4` (44,6 s) · ✅ aprobada por Marco (25/12)
Marco: «luego de abrazar a Wipi se pone la pantalla en negro y le dice "This time I am coming with you", ¿no es mejor que
se acerque a ellos la cámara y le diga eso mirándolo?».
- Cámara `Cam reencuentro cerca` (GameCamera2D fija, copia de NavCam) a 2,2×; la cara de Kelin en la tele queda fuera. Con
  1,6× la tele competía con ellos.
- Separación sin gasto: `Abrazo_DR_Soltar` y `WipiMacetaSoltar`, cuadros 73→0 del abrazo. Boca: `lipsync_wipi_v03.py`
  (70 cuadros). Los importa `scripts/unity_eval/importar_final_reencuentro_v01.cs`.
- Sprites limpiados para verlos de cerca, sobre los mismos archivos: borde violeta del abrazo
  (`borde_violeta_abrazo_v01.py`) y puntitos claros por alfa casi nulo (`borde_transparente_v01.py`), los dos en
  `output/intros/mashup/scripts/`.
- `verificar_bocas_v01.py`: 0 problemas; la línea nueva, 0,86. Lo anterior al abrazo no cambió.
- Sin subtítulos en la grabación: los pone AC en el juego.

### v04 (superada por la v05), 23/12/2026: `grabacion/reencuentro-casa-v04.mp4` (39,0 s)
Corrección de Marco a la v03: «Wipi al hablar hace como unos movimientos epilépticos con las manos ramas… ¿no podés
sincronizar la boca nomás, pero que el cuerpo se mueva natural?».
- **Causa:** el lipsync v02 (`output/intros/mashup/scripts/lipsync_wipi_v02.py`) elegía cuadros enteros del bucle de
  hablar según la boca, y para eso iba y volvía (45-46-45-46, 4-5-6-5-4): en el reclamo, 32 vueltas de sentido, 24 de
  ellas a menos de 6 cuadros de la anterior, y 11 saltos. Las ramas temblaban con la boca.
- **Arreglo, sin gasto:** `output/intros/mashup/scripts/lipsync_wipi_v03.py`. El cuerpo recorre el bucle
  `wipi_girada_izq_habla` de corrido, de a un cuadro, entre los cuadros 0 y 72 (el 73-75 son fundidos del empalme del
  bucle y el 72→0 es un salto de pose; se evitan). Da la vuelta solo en las puntas o, muy pocas veces, donde el cuerpo
  casi no se mueve. Solo la boca se pega encima, sacada de otro cuadro del bucle (±6) alineado sobre la cara con ECC
  (≥ 0,8; si no alinea, queda la boca propia del cuadro). La máscara tapa las dos bocas enteras, la de abajo y la que se
  pega, para que no queden dientes dobles. Arranque y final elegidos contra la pose del idle girado, medida con los
  sprites ubicados por su pivote, como en el juego.
- Reclamo: 215 cuadros, 4 vueltas, 0 saltos, 0 quietos; boca pegada en 111. «No hard feelings»: 66 cuadros, 1 vuelta,
  0 saltos; boca pegada en 44. Correlación boca-voz del clip: 0,94 y 0,94.
- En Unity: `scripts/unity_eval/importar_lipsync_wipi_v03.cs` importa `Characters/Wipi/Sprites/wipi_te_fuiste_v03/` y
  `wipi_no_hard_feelings_v03/` con los ajustes de `wipi_girada_izq_habla` (248×384, pivote y PPU 191 iguales) y rearma
  los clips de los estados `WipiTeFuiste` y `WipiNoHardFeelings`, con la misma duración: la cutscene no cambia de tiempos.
- Revisado: verificar_bocas 0 problemas (Cristian 0,91, Papá 0,56, reclamo 0,78, «No hard feelings» 0,72); cada clip
  arranca en el mismo cuadro que su voz, sin deriva (±0,02 s); empalmes idle↔hablar y hablar→abrazo mirados a tamaño
  completo; tira de cuadros seguidos del juego sin temblor de ramas.
- Ojo: `WipiNoHardFeelings` también lo usa el reencuentro corto del mashup. El `reencuentro-juego-corto-v07.mp4` ya
  renderizado no cambia; si se vuelve a grabar, sale con el cuerpo nuevo.

### v03 (superada por la v04), 23/12/2026: `grabacion/reencuentro-casa-v03.mp4` (39,0 s)
Corrección de Marco a la v02: «el papá lo mira a Cristian, y luego señala la tele cuando dice lo de Kelin».
- Video `videos/papa-mira-y-senala-kling-v01.mp4`: Kling 3 Pro por ElevenLabs, 5 s, con `papa_idle_00` del juego sobre
  verde como cuadro inicial y final (`claves/papa_inicio_verde.png/.json`). Prompt `prompts/papa-mira-y-senala-kling-v01.txt`,
  negativo `prompts/papa-negativo-v01.txt`. 3.394 créditos (USD 0,68). Salió bien a la primera: cara igual en todo el clip.
- Boca: HeyGen Lipsync por AI/ML API no corrió (saldo insuficiente) y el lipsync de ElevenLabs costaba USD 0,42-0,81.
  Se hizo acá, gratis, con las bocas del mismo clip: `lipsync/papa_kling_seguir_v01.py` estabiliza la cabeza (ECC sobre
  frente, ojo y nariz) y mide la apertura; `lipsync/papa_kling_boca_v01.py` elige por Viterbi, para cada cuadro, un cuadro
  con pose parecida y la apertura que pide la voz (volumen relativo a cada frase; boca casi cerrada en los siseos de
  «son», «see», «Shh», «Kelin's») y pega su boca y mentón alineados, debajo de la nariz, con borde difuminado. No funde
  cuadros enteros. Informe en `lipsync/papa-mira-senala-boca-v01.json`.
- Sprites: `sprites_papa_mira_senala_v01.py` (verde fuera, escala del idle, color igualado al idle). El cuadro 0 calza con
  `papa_idle_00` (IoU de silueta 0,99) y el último vuelve a la misma pose: entra y sale sin salto, y ya no cambia el tono
  como pasaba con `papa_hablar_full`.

Verificado antes de entregar:
- `verificar_bocas_v01.py` (ahora mide también `papa_mira_senala_*`): 0 problemas. Correlación boca-voz: Cristian 0,91,
  Papá 0,56, reclamo 0,80, «No hard feelings» 0,78. Lo de Papá baja por los siseos, donde la boca va casi cerrada con
  volumen alto a propósito; sin esos 11 cuadros da 0,93.
- Tiempos: el clip arranca en el mismo cuadro que la voz (3,74 s) y cada sprite cae a ±0,02 s de su lugar. Pasa
  `papa_idle_00` → `papa_mira_senala_00` … `_60` → `papa_idle_00`.
- A tamaño completo en la grabación: mira hacia arriba a la derecha, a Cristian, mientras lo saluda; vuelve a la tele;
  señala a la derecha con el índice; mano con cinco dedos y sin restos de verde.
- ⚠ Desde el sillón, la tele queda casi en la misma línea que Cristian (la tele está más a la derecha, detrás). El dedo
  pasa a la altura de la cintura de Cristian: se entiende por la cabeza girada a la tele y por la frase.


### v02 (superada por la v03), 23/12/2026: `grabacion/reencuentro-casa-v02.mp4` (38,5 s)
Correcciones de Marco a la v01: «cuando habla con el padre ni Cristian ni el padre mueven la boca»; «se agacha y están los
dos un rato quietos, Wipi abre la boca pero no habla… sacar toda esa parte»; «verificá que todo esté bien: continuidad,
que si hablan se mueva la boca sincronizada, que miren al lugar correcto».
- Cristian y Papá con su lipsync. Correlación boca-voz: Cristian 0,91, Papá 0,85.
- Sin el rato agachados en silencio: el reclamo arranca cuando Cristian levanta la cabeza.
- Wipi ya no pela los dientes en su idle girado: tenía la boca abierta en los cuadros 10-12 y 48-50, y se veía en todo el
  tramo en que no hablaba. Esos cuadros llevan pintada la boca cerrada del vecino, los ojos siguen igual
  (`output/intros/mashup/scripts/boca_idle_girada_v01.py`).
- Tampoco la abre al empezar el abrazo: cuadros 3-11 del abrazo de Kling, `output/intros/mashup/scripts/boca_abrazo_v01.py`.
- El reclamo tenía tres cuadros sueltos con la boca entreabierta en silencio: retocados en el JSON (campo `retoques`).
- El fundido final arranca en el último 1,2 s del abrazo; así no queda el último cuadro congelado mientras habla.
- La grabación ahora guarda la opacidad del fundido de AC, y el mezclador la aplica: la v01 se veía sin fundidos.

Verificado antes de entregar:
- `verificar_bocas_v01.py` sobre la grabación: 0 problemas. Ningún cuadro con boca abierta sin voz, ni voz con un sprite
  que no sea de habla. «This time…» suena con la pantalla a oscuras y la cara de Wipi tapada por el abrazo.
- Continuidad: la posición de Cristian solo avanza de a pasos de caminata, sin saltos. Cada cambio de clip cae donde
  corresponde, y el abrazo entra en el cuadro 127 → 000 del bucle.
- Mirada, a tamaño completo: Cristian mira a Papá al saludarlo y a Wipi en cuclillas; Papá contesta mirando la tele.
- ⚠ Ya estaba antes: el habla de Papá (`papa_hablar_full`) es más gris que su idle (`papa_idle`, más anaranjado), y al
  empezar y terminar de hablar se nota el cambio de tono. Pasa igual en todas sus charlas. No se tocó.

### v01 (superada)
- `grabacion/reencuentro-casa-v01.mp4` (44 s). Marco encontró bocas que no se movían, un silencio agachados y a Wipi
  abriendo la boca sin hablar. La revisión de la v01 no midió las bocas: por eso existe `verificar_bocas_v01.py`.

## Pendiente
- Ver en Play los subtítulos con la cámara cerca.
- ✅ 25/12: la primera charla con Wipi («Wipi: Hablar») ya no abre con «Mirá quién volvió…» (línea 372), que repetía la
  cinemática. Arranca por el traje roto (`scripts/unity_eval/wipi_primera_charla_sin_saludo_v01.cs`).
