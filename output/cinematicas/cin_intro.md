# `cin_intro` — Cinemática de intro: la mañana de Tocho y el piano

| | |
|---|---|
| **Estado** | 🟡 **propuesto** — en iteración, no es canon |
| **Guion fuente** | `docs/original/ARG-INTRO.pdf` · transcripción en `docs/transcritos/inicio-cinematica.md` |
| **Personajes** | `npc_tocho` |
| **Duración** | parte 1 (la mañana y el piano): **~26 s** tal como quedó montada · parte 2 (el cielo): **~40 s** objetivo · total ~66 s, dentro de los 60-90 s del demo |
| **Voces** | se generan **sin diálogo** y las voces se graban aparte y se montan en edición (decisión del autor, 2026-09-30): así Cristian suena igual en todas las tomas |
| **Alcance del corto** | desde que suena el despertador hasta que el piano, bajando la colina, lo choca de atrás (el cielo queda afuera: es la parte 2) |

> 📝 **Decisiones del autor, 2026-09-30:**
> - **El piano rueda calle abajo y choca a Cristian de atrás.** Reemplaza al "el piano cae, no rueda"
>   de la idea (R1, R4), que ya se actualizó.
> - **Quedan afuera, a propósito, dos cosas que el guion marca 📗:** el hombre con camisa de fuerza
>   que se llevan los médicos, y el "Oh oh". Cristian nunca se entera de lo que le viene encima.

## Cómo se produce

Dos pasos, cada uno con su propio prompt y su propia herramienta:

1. **Storyboard** — una grilla 3x2 de 6 planos, generada como imagen.
2. **Video** — v2 generado con Wan 3.0 en Higgsfield, a partir del storyboard v9.

**Cada versión registra con qué herramienta se generó** (Midjourney, GPT Image, Veo, Kling, etc.) y
sus límites, porque un mismo prompt no rinde igual en todas. Las imágenes van en
`cin_intro/storyboard/` y los videos en `cin_intro/video/`, nombrados con la versión del prompt
(`sb_v4.jpg`, `video_v1.mp4`).

**Referencias a adjuntar en la interfaz** (no viven en el prompt): `tocho-pijama-sheet.png` y
`tocho-oficinista-sheet.png` de `output/personajes/npc_tocho/`, como referencia de personaje.


## Placas de apertura (texto antes del video)

> 📌 **La fuente de verdad es el montaje en Blender** (`INTRO PARTE 1.blend`, escena `Edit`, tiras
> `PLACA_EN_…` / `PLACA_ES_…`). Esta tabla se copió de ahí el 2026-10-09. Si cambia el texto, se
> cambia en `output/cinematicas/placas_apertura_blender.py`, se vuelve a correr en Blender y se
> vuelve a copiar acá.

**11 placas**, antes de las partes 1 y 2. El video de fundraising va en inglés; la versión en
castellano vive en el mismo montaje. Cada `/` es un renglón tal como sale en pantalla.

| # | Inglés (va en el video) | Castellano |
|---|---|---|
| 1 | One day, real music stopped existing. / What was left had no harmony, / no melody, no poetry. | Un día, la música real dejó de existir. / Lo que quedó no tenía armonía, / ni melodía, ni poesía. |
| 2 | They called it the Event. | Lo llamaron el Evento. |
| 3 | Almost everyone forgot it. / Only a few still remember it. | Casi todos la olvidaron. / Solo unos pocos todavía la recuerdan. |
| 4 | The Art Police are hunting them down, / seizing records and instruments / to destroy them. | La Policía del Arte los persigue / y confisca discos e instrumentos / para destruirlos. |
| 5 | Every morning at 7:30, / Cristian wakes up / to the plastic songs of… | Todas las mañanas, a las 7:30, / Cristian se despierta / con las canciones de plástico de… |
| 6 | **KELIN DUMA** (con glitch) | **KELIN DUMA** |
| 7 | The only voice left in the world. | La única voz que suena en el mundo. |
| 8 | Before the Event, / Cristian sang in a rock band / called La Babosa. / He forgot that too. | Antes del Evento, / Cristian cantaba en una banda de rock / llamada La Babosa. / También lo olvidó. |
| 9 | Today, he's going to die. / Only then will he remember / what the world was like before. | Hoy se va a morir. / Y recién ahí va a recordar / cómo era el mundo antes. |
| 10 | He'll get a second chance at life / in exchange for one mission: / **save the music.** | Le van a dar una segunda oportunidad / de vivir, a cambio de una misión: / **salvar la música.** |
| 11 | **#SAVETHEMUSIC** | **#SAVETHEMUSIC** (el mismo en los dos idiomas) |

**Cómo están armadas en el montaje (24 fps):**

- **Tiempos:** sobre negro desde el cuadro 0. Las placas 1 a 10 van del cuadro 12 al 936 (~38,5 s), con
  fundidos de 8 cuadros y 4 de negro entre placas. El #SAVETHEMUSIC va del 940 al 1149 (~8,7 s): se
  estira hasta 6 cuadros antes de que entre `intro-1.mp4` y aparece justo cuando arranca la canción
  (pedido del autor). El primer clip entra a los ~48 s.
- **Letra:** Chalkduster, color hueso `#E4DCC8`, para todas las placas. Tamaños: 77 px; 72 px en las
  placas 4, 8 y 10, que tienen líneas largas y se achican lo justo para no pasar del 88 % del ancho;
  115 px "save the music."; 144 px el hashtag; 180 px Kelin Duma.
- **Kelin Duma** entra con un glitch de autotune: dos copias en rojo y cian que tiemblan.
- **Dos idiomas en el mismo montaje:** cada idioma tiene sus tiras (`PLACA_EN_…`/`PLACA_ES_…`,
  `SUB_EN_…`/`SUB_ES_…`), con las mismas duraciones. `output/cinematicas/idioma_blender.py` silencia
  el idioma que no va y exporta `…_EN.mp4` / `…_ES.mp4`. Hoy está activo el inglés.
- **Transiciones entre clips:** `output/cinematicas/transiciones_blender.py` (parpadeos en la mañana,
  corte seco en la combi, negro → blanco → cielo, disolvencia en la puerta, despertar desde negro en
  el bar, parpadeo al ver a los del bar, final a negro). Respeta los fundidos hechos a mano.
- **El desmayo (2026-10-07, pedido del autor):** del batazo de `intro-7.2` (segundo 9,0 del clip) al
  despertar en `intro-7.6`. Sobre una foto fija del cuadro del impacto (`~/Downloads/intro-7.2_golpe.png`,
  porque el clip corta a negro enseguida): destello, sacudón, la imagen se inclina y se acerca, pierde
  color, se desenfoca y los párpados se cierran a los tumbos; la canción se aleja al 20 %. Negro. Y el
  despertar al revés: los ojos se abren a los tumbos, desenfocado, y la canción vuelve. ~3,5 s en total.
- **Canon:** "Only a few still remember it" (un puñado de rememorantes) amplía el original, que
  hablaba de un solo rememorante (Palito). Aprobado por el autor al elegir este texto.

### Versiones anteriores del texto

- **2026-10-07 → 2026-10-08:** 10 placas. Se cayó porque el autor reescribió el texto: la música que
  quedó no tiene armonía, Kelin entra solo como un golpe al final de la frase de las 7:30, la banda
  tiene nombre (La Babosa) y Cristian muere para recordar cómo era el mundo antes. También salieron
  "They're the Amnesiacs" y "A handful were spared", y la Policía del Arte pasó a confiscar discos e
  instrumentos.
- **Antes, el mismo 2026-10-07:** salieron la placa "On the radio. On TV. On social media. 24/7." y la
  de "The same voice. The same beat. The same pasteurized product. No life. No soul.", y Kelin Duma
  dejó la letra DIN ("de plástico") para usar la misma que el resto.

---

# Storyboard

## Prompt vigente — v12 · 2026-09-29

**Igual que la v11, con los paneles 4 y 5 ajustados.** Mismos parámetros, misma continuidad (piano,
policías, eje de la calle, luz); los paneles 1 y 3 son los de la v10.

- **Panel 4:** Cristian **se ve de espaldas, bajando** por el medio de la calle, en el camino del
  piano: chico pero legible, no un punto perdido.
- **Panel 5:** **la misma escena desde otro plano.** El piano viene **a toda velocidad** contra su
  espalda, a unos metros, con líneas de velocidad, chispas y polvo; él sigue con los ojos cerrados.
- **Orden de generación:** primero el 4; al 5 se le adjunta el 4 elegido como image prompt, más
  `tocho-oficinista-sheet.png`.
- **Resultado:** ✅ los cinco paneles en orden narrativo: `cin_intro/panel-1-v2.png` … `panel-5-v2.png`
  (2, 4 y 5 de esta versión; 1 y 3 de la v10) · **Prompts sueltos:** `cin_intro/storyboard/mj_v12_prompts.txt`

```
PANEL 2 — Espejo (sin espuma)
Small shabby bathroom, early morning. Hand painted 2D game cinematic frame, low angle close-up beside a mirror. Cracked mirror in a crooked wooden frame. A tired man with messy shaggy dark brown hair, stubble, dark circles, bloodshot half closed eyes, a toothbrush sticking out of his mouth, clean chin, completely destroyed expression, stares at his reflection. Blue grey plaid pajamas. Smartphone on the sink edge playing music. Flickering fluorescent tube above, sickly teal light. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 4 — Seized
Top of a steep narrow city street at dawn. Hand painted 2D game cinematic frame, wide shot, high angle from the top of the hill looking down the street. On the left side of the street, a white and blue police van reading "POLICE", rear doors open, metal ramp down. Police officers load red electric guitars and red drums wrapped in yellow barricade tape reading "SEIZED". Two cops, one short and fat, one tall and skinny, navy blue uniforms and peaked caps, lose their grip on a battered red upright piano with yellow "SEIZED" tape crossed in an X over its front; its little brass casters slip off the edge of the ramp and it tilts, about to roll downhill. Ambulance behind the van, flashing lights. The street drops steeply away from the viewer between crooked old buildings, tangled power cables overhead, cars parked on the right. Down the middle of the street, in the middle distance, a man seen from behind walks downhill away from us, directly in the piano's path: messy shaggy dark brown hair, black suit, white earbud cables, briefcase in hand, small but clearly readable. Low dawn sun behind the viewer, harsh saturated orange sky, long graphic shadows stretching downhill. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 5 — A toda velocidad
The same steep narrow city street at dawn, the same moment, seen from another angle. Hand painted 2D game cinematic frame, dynamic low angle from the asphalt downhill, looking up the street, wide lens. Foreground: a tired man with messy shaggy dark brown hair, stubble, black suit, thin black tie, white wired earbuds, briefcase in hand, walking toward the viewer, eyes closed, blissful smile, humming, totally unaware. A few meters behind him, the battered red upright piano with yellow "SEIZED" tape crossed in an X over its front hurtles down the slope at full speed straight at his back, tilted forward on its little brass casters, speed lines and motion blur, sparks and a trail of dust, torn tape flapping, loose keys flying. Up the hill in the background, on the right side of the street, the white and blue "POLICE" van with open rear doors and ramp, the ambulance with flashing lights, and the same two cops, one short and fat, one tall and skinny, navy blue uniforms and peaked caps, running downhill after the piano, screaming, arms waving. Crooked old buildings, tangled power cables overhead, cars parked on the left. Low dawn sun at the top of the hill behind the van, harsh saturated orange sky, backlit figures, long graphic shadows stretching toward the viewer. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2
```

## Versiones anteriores

### v11 · 2026-09-29 — espejo sin espuma, paneles 4 y 5 como par, sin panel 6

**Por qué se cae:** nunca se generó. En el 4, Cristian quedaba como un punto perdido colina abajo, y
el autor lo quiere de espaldas y bien visible bajando. En el 5, el piano ya estaba pegado a él; el
autor quiere la misma escena desde otro plano, con el piano yendo a toda velocidad hacia él.


**Cambian tres paneles y sale el 6.** Los paneles 1 y 3 son los de la v10.

- **Herramienta:** Midjourney V8.2 (web), con los mismos parámetros que la v10, salvo **`--ar 16:9`**:
  el video se hace en Google Flow, que trabaja en 16:9, y los paneles cuadrados perdían los bordes.
- **Resultado:** — *todavía no generado*
- **Prompts sueltos:** `cin_intro/storyboard/mj_v11_prompts.txt`

**Qué cambia:**
- **Panel 2:** sin la espuma que le chorrea. Lo pidió el autor.
- **Paneles 4 y 5, pensados como un par para que la animación no pierda continuidad.** Los dos
  prompts repiten al pie de la letra lo que tiene que coincidir:
  - **el piano:** rojo, vertical, golpeado, con la cinta amarilla "SEIZED" cruzada en X y rueditas de
    bronce;
  - **los dos policías:** uno bajo y gordo y otro alto y flaco, de uniforme azul marino y gorra con
    visera. Así se reconocen de un plano al otro;
  - **la geografía:** son contraplanos sobre el mismo eje. El 4 mira colina abajo desde la combi, con
    la combi a la izquierda y los autos a la derecha; el 5 mira colina arriba, así que la combi queda
    a la derecha y los autos a la izquierda;
  - **la luz:** el sol sale desde lo alto de la colina. En el 4 queda detrás de cámara y las sombras
    bajan; en el 5 viene de frente y las figuras quedan a contraluz;
  - **Cristian:** en el 4 ya está plantado, chiquito colina abajo y de espaldas, en el camino del
    piano.
- **Panel 5:** es el instante previo al choque, con el piano a un centímetro de la espalda. Congelar
  el impacto dejaría a Flow sin nada que animar.
- **Panel 6:** sale. El corto termina con el choque del 5.
- **Orden de generación:** primero el 4. Al 5 se le adjunta el 4 elegido como image prompt, más
  `tocho-oficinista-sheet.png`.

```
PANEL 2 — Espejo (sin espuma)
Small shabby bathroom, early morning. Hand painted 2D game cinematic frame, low angle close-up beside a mirror. Cracked mirror in a crooked wooden frame. A tired man with messy shaggy dark brown hair, stubble, dark circles, bloodshot half closed eyes, a toothbrush sticking out of his mouth, clean chin, completely destroyed expression, stares at his reflection. Blue grey plaid pajamas. Smartphone on the sink edge playing music. Flickering fluorescent tube above, sickly teal light. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 4 — Seized
Top of a steep narrow city street at dawn. Hand painted 2D game cinematic frame, wide shot, high angle from the top of the hill looking down the street. On the left side of the street, a white and blue police van reading "POLICE", rear doors open, metal ramp down. Police officers load red electric guitars and red drums wrapped in yellow barricade tape reading "SEIZED". Two cops, one short and fat, one tall and skinny, navy blue uniforms and peaked caps, lose their grip on a battered red upright piano with yellow "SEIZED" tape crossed in an X over its front; its little brass casters slip off the edge of the ramp and it tilts, about to roll downhill. Ambulance behind the van, flashing lights. The street drops steeply away from the viewer between crooked old buildings, tangled power cables overhead, cars parked on the right. Far down the hill, tiny, a man in a black suit walks away downhill with his back to us. Low dawn sun behind the viewer, harsh saturated orange sky, long graphic shadows stretching downhill. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 5 — El choque
The same steep narrow city street at dawn, halfway down. Hand painted 2D game cinematic frame, medium wide shot, low angle from downhill looking up the street. Foreground center: a tired man with messy shaggy dark brown hair, stubble, black suit, thin black tie, white wired earbuds, briefcase in hand, walking toward the viewer, eyes closed, blissful smile, humming, totally unaware. Right behind him, the battered red upright piano with yellow "SEIZED" tape crossed in an X over its front bounces down the slope on its little brass casters, its corner an inch from his back, sparks from the casters, loose keys flying. Up the hill in the background, on the right side of the street, the white and blue "POLICE" van with open rear doors and ramp, the ambulance with flashing lights, and the same two cops, one short and fat, one tall and skinny, navy blue uniforms and peaked caps, running downhill after the piano, screaming, arms waving. Crooked old buildings, tangled power cables overhead, cars parked on the left. Low dawn sun at the top of the hill behind the van, harsh saturated orange sky, backlit figures, long graphic shadows stretching toward the viewer. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2
```


### v10 · 2026-09-24 — la v9 rehecha panel por panel en Midjourney

**Por qué se cae:** el autor pidió sacar la espuma del panel 2, y rehacer el 4 y el 5 para que sean
continuos (mismos policías, misma pendiente, mismo piano), con el choque en el 5. El 6 sale.


**Misma secuencia que la v9**, rehecha panel por panel en Midjourney con los parámetros de estilo de
los escenarios aprobados. La grilla se arma después con `armar_grilla.py`.

- **Herramienta:** Midjourney V8.2 (web). Se descartó el MCP `Lala-0x3f/mj-mcp`: usa las cookies de
  sesión de la cuenta (`TOKEN_R` / `TOKEN_I`), cosa que los términos de Midjourney prohíben, y fija
  `--v 6.1` sin soporte de referencias.
- **Resultado:** — *todavía no generado*. Los renders elegidos van a `cin_intro/storyboard/mj/` como
  `p1.png` … `p6.png`.
- **Prompts sueltos:** `cin_intro/storyboard/mj_v10_prompts.txt`

**Parámetros — los mismos que el playón (`esc_playon_penna.md`):**

| Parámetro | Por qué |
|---|---|
| `--sref https://s.mj.run/QmCG63hvKM4` | la referencia de estilo del playón: pincel, materia, color y luz |
| `--profile 5klhcy6` | el perfil que ata la morgue y el playón; es canon visual del juego |
| `--chaos 5` | como el playón: poco ruido, para que los seis paneles se parezcan entre sí |
| `--ar 4:3` | la proporción de cada casillero de la grilla, así no se recorta nada |
| `--v 8.2` | la versión del resto del proyecto |

**Tocho no va en el prompt: se arrastra.** En cada panel donde aparece, se adjunta en la interfaz la
hoja que corresponde como referencia de personaje: `tocho-pijama-sheet.png` en los paneles 1 a 3 y
`tocho-oficinista-sheet.png` en el 5 y el 6. El prompt solo repite los rasgos que no pueden faltar
(pelo desgreñado castaño oscuro, barba de días, ojeras).

**Dos cambios deliberados respecto de la v9:**
- **La luz de la calle pasa a ser de amanecer**, no de atardecer: el corto transcurre después de las
  7:30. Es la misma luz del playón (sol rasante, cielo naranja saturado, sombras largas), y ata la
  cinemática al primer exterior del juego.
- **El "Oh oh" sale del panel 6**: los globos de texto son el punto flojo de Midjourney. Lo lleva el
  epígrafe de la grilla, y si hace falta se dibuja en el armado.

```
PANEL 1 — 7:30
Cramped bedroom, early morning. Hand painted 2D game cinematic frame, extreme close-up from above. Crooked bedside table: glowing smartphone, screen reads "7:30 Buen día CRISTIAN" over a pulsing sound wave. Behind it, a tired man with messy shaggy dark brown hair and stubble lies face squashed into the pillow, one bloodshot eye half open. Blue grey plaid pajamas. Phone is the only light, cold toxic green glow. Leaning walls, no straight lines. Muted gouache texture, soft outlines. --ar 4:3 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 2 — Espejo
Small shabby bathroom, early morning. Hand painted 2D game cinematic frame, close-up over the shoulder into a mirror. Cracked mirror in a crooked wooden frame. Reflection: tired man with messy shaggy dark brown hair, stubble, dark circles, bloodshot half closed eyes, toothbrush in mouth, foam dripping down chin, completely destroyed expression. Blue grey plaid pajamas. Smartphone on the sink edge playing music. Flickering fluorescent tube above, sickly teal light. Muted gouache texture, soft outlines. --ar 4:3 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 3 — Desayuno
Dark small kitchen, early morning. Hand painted 2D game cinematic frame, over the shoulder shot. Foreground: back and profile of a tired man with messy shaggy dark brown hair, blue grey plaid pajamas, cereal spoon frozen in mid air, milk dripping into the bowl, blank stare. Background: small old TV on the counter, a flashy pop star in sunglasses on screen, news ticker reads "KELIN DUMA ANUNCIA SU NUEVO SINGLE". TV is the only light, cold toxic green glow on his face. Crooked cabinets, leaning walls. Muted gouache texture, soft outlines. --ar 4:3 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 4 — Confiscado
Top of a steep city street, early morning. Hand painted 2D game cinematic frame, wide shot, high angle. White and blue police van reading "POLICÍA", rear doors open, metal ramp down. Police officers load red electric guitars and red drums wrapped in yellow tape reading "CONFISCADO". Two cops push a red upright piano wrapped in the same tape up the ramp, its casters slipping off the edge. Ambulance behind, flashing lights. Street drops steeply downhill toward the viewer. Low raking dawn sun, harsh saturated orange sky, long graphic shadows. Muted gouache texture, soft outlines. --ar 4:3 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 5 — No escucha
Steep city street, early morning. Hand painted 2D game cinematic frame, medium shot, eye level. Foreground: tired man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds, walking toward camera, eyes closed, humming blissfully. Far behind him up the hill: a red upright piano rolling down the street, two police officers screaming and waving their arms. Low raking dawn sun, harsh saturated orange sky, long graphic shadows. Muted gouache texture, soft outlines. --ar 4:3 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 6 — Oh oh
Steep city street, early morning. Hand painted 2D game cinematic frame, extreme low angle from the asphalt looking uphill, wide lens. A red upright piano wrapped in torn yellow "CONFISCADO" tape rolls straight down the slope toward camera, huge in frame, sparks from its casters, loose keys flying. Bottom foreground: tired man with messy shaggy dark brown hair, black suit, turning back in terror, eyes wide, mouth open, earbuds popping out, briefcase slipping. Tiny police officers far up the hill. Low raking dawn sun, harsh saturated orange sky. Muted gouache texture, soft outlines. --ar 4:3 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2
```


### v9 · 2026-09-23 — secuencia nueva con el espejo y la combi, en Higgsfield

**Secuencia nueva** (sigue en 6 paneles, 3x2):

| # | Epígrafe | Plano | Origen |
|---|----------|-------|--------|
| 1 | 7:30 | celular en la mesa de luz, un ojo que se abre | v6 |
| 2 | Espejo | **nuevo** — se cepilla los dientes frente al espejo roto, cara de destruido | `p2_v9.png` |
| 3 | Desayuno | por encima del hombro, la TV con Kelin Duma | `p2_v8.png` |
| 4 | Confiscado | **nuevo** — cargan los instrumentos en la combi, cinta "CONFISCADO"; el piano en la rampa | `p4_v9.png` |
| 5 | No escucha | tararea con los ojos cerrados; atrás, los policías y el piano que baja | v6 (panel 4) |
| 6 | Oh oh | **nuevo** — el piano baja rodando la colina hacia él; se da vuelta. **Fin** | `p6_v9.png` |

- **Herramienta:** Higgsfield (MCP) · `nano_banana_pro` (el job reporta `nano_banana_2`) · 16:9 · 2k ·
  2 créditos por panel
- **Referencias adjuntas:** el storyboard v6 (job `283b5040-…`) más la hoja del vestuario que toca
  (`tocho-pijama-sheet.png` para el 2, `tocho-oficinista-sheet.png` para el 6; el 4 solo la v6)
- **Resultado:** `cin_intro/storyboard/sb_v9.png`, armado con `cin_intro/storyboard/armar_grilla.py`
  (reusa el lienzo de la v6 y vuelve a dibujar números y epígrafes)
- **Jobs:** panel 2 `165cdc45-92cb-49b9-8100-c19e69092aa1` · panel 4 `8f581a31-9f4f-47b4-9e4c-fa21e507d52f` ·
  panel 6 `068e0bf8-d088-4298-a2e2-1619d52cbb71`
- ⚠️ **Un job falló:** el primer intento del panel 6 (`02c3f9eb-…`) quedó más de 20 minutos "en
  proceso" y terminó en *failed*; el saldo sugiere que se cobró igual. El reintento salió en unos 5
  minutos. En el plan free, Higgsfield procesa los jobs de a uno.

**Qué funcionó:** el piano ahora baja rodando la colina, sin volar, y es consistente del 4 al 6. La
cinta "CONFISCADO" se lee en el piano y en la batería. El espejo muestra bien la cara de destruido.

**Por qué se cae:** el autor pidió rehacer el storyboard en Midjourney para que siga el mismo estilo
que los escenarios del juego (el `--profile 5klhcy6` y el `--sref` del playón). La v9 queda como
referencia de planos y encuadres: la secuencia no cambia. Pendientes que tenía: un policía del panel 4
sostiene la guitarra como si la tocara, y el ticker del panel 3 queda chico.

#### Panel 2 — prompt

```
Storyboard panel, single frame. Tight close-up of a bathroom mirror, early morning. In the mirror, Cristian brushes his teeth: toothbrush sticking out of his mouth, foam dripping down his stubbly chin, hair a wrecked shaggy mess, heavy bags under bloodshot half-closed eyes, a completely destroyed, lifeless expression. The mirror is cracked in one corner and has a crooked frame; a single cold, flickering fluorescent tube above it casts a sickly blue-green light. On the sink edge in the foreground: a tube of toothpaste squeezed flat and his phone still playing, with little cold-green reggaeton notes floating out of it.

CHARACTER: Cristian "Tocho" exactly as in the attached pajama character sheet: messy shaggy dark-brown hair, tired heavy-lidded eyes with dark circles, stubble, blue-grey plaid pajamas.
STYLE: match the attached storyboard image exactly (same hand-drawn inked look, thick irregular outlines, flat two-tone cel shading, dry-brush texture, saturated palette, hard high-contrast light). Crooked, leaning shapes, no straight lines, strong fisheye distortion. Single 16:9 illustration, no borders, no captions, no panel numbers.
```

#### Panel 4 — prompt

```
Storyboard panel, single frame. Wide shot at the top of a very steep street at sunset. A police van (a white-and-blue police minibus labeled "POLICÍA") is parked with its back doors wide open and a metal ramp down. Police officers are loading confiscated musical instruments into it: one carries a red electric guitar, another a stack of red drums and cymbals, another a red amplifier. Every instrument is wrapped with yellow-and-black barricade tape printed "CONFISCADO" in bold letters. Two cops strain to push a red upright piano, also wrapped in "CONFISCADO" tape, up the ramp; its casters are right at the edge of the slope and it is starting to tip backwards. A police car and an ambulance with flashing lights behind them; two medics lead a man in a straitjacket. The street drops away steeply downhill toward the viewer.

STYLE: match the attached storyboard image exactly (same hand-drawn inked look, thick irregular outlines, flat two-tone cel shading, dry-brush texture, saturated palette, hard high-contrast light). Crooked, leaning shapes, no straight lines, strong fisheye distortion. Single 16:9 illustration, no borders, no captions, no panel numbers.
```

#### Panel 6 — prompt

```
Storyboard panel, single frame. Extremely low camera on the asphalt of a very steep street, looking UPHILL. The red upright piano, wrapped in torn yellow "CONFISCADO" tape, comes rolling and bouncing straight down the hill toward the camera at full speed, huge in the fisheye frame, sparks flying from its casters, keys rattling loose, the tape flapping behind it. It stays on the ground: it is rolling down the slope, not falling from the sky. In the foreground at the bottom of the frame, Cristian has just turned around: his face in profile-three-quarter, eyes wide in terror, mouth open, earbuds popping out of his ears, briefcase slipping from his hand. A comic speech bubble near his face reads "Oh oh". Far up the hill behind the piano, tiny cops wave their arms in panic next to the police van.

CHARACTER: Cristian "Tocho" exactly as in the attached office character sheet: messy shaggy dark-brown hair, tired heavy-lidded eyes with dark circles, black suit, white shirt, thin black tie, black briefcase, white wired earbuds.
STYLE: match the attached storyboard image exactly (same hand-drawn inked look, thick irregular outlines, flat two-tone cel shading, dry-brush texture, saturated palette, hard high-contrast light). Crooked, leaning shapes, no straight lines, strong fisheye distortion. Single 16:9 illustration, no borders, no captions, no panel numbers.
```



### v8 · 2026-09-23 — panel 2 como plano por encima del hombro

**Era un compuesto:** la grilla de la v7 con el **panel 2 reemplazado**. Se abandona el contraplano desde
adentro de la TV (falló dos veces, en la v4 y la v6) y pasa a ser un plano por encima del hombro: Tocho
de espaldas y de perfil en primer plano, la TV al fondo como única luz. Paneles 1, 4 y 6 de la v6;
3 y 5 de la v7.

- **Herramienta:** Higgsfield (MCP) · `nano_banana_pro` (el job reporta `nano_banana_2`) · 16:9 · 2k · 2 créditos
- **Referencias adjuntas:** el storyboard v6 (job `283b5040-…`) y `tocho-pijama-sheet.png`
- **Resultado:** `cin_intro/storyboard/sb_v8.png` · panel suelto `p2_v8.png` · job `5fda089f-fe91-4666-b354-f368fce8f959`

**Qué funcionó:** Kelin Duma en la TV con anteojos y campera de cuero, el ticker exacto, la TV como
única luz verde fría que le pega en la cara, el ojo vacío, la cuchara congelada con la leche cayendo.

**Por qué se cayó:** el autor repensó el final. Panel 3: tenían que estar **cargando** los instrumentos
en una combi de la policía, con una cinta de "confiscado". Panel 5: el piano **no puede caer del
cielo**, es inconsistente con el panel 4, donde viene por la colina; tiene que bajar por la colina, y
ahí termina el corto. Panel 6 (PLONK): sale. Además pidió un plano nuevo entre el 1 y el 2: Tocho
cepillándose los dientes frente al espejo con cara de destruido.

#### Panel 2 — prompt

```
Storyboard panel, single frame. Over-the-shoulder shot from behind Cristian at a crooked kitchen table, early morning. In the foreground, huge and slightly out of the light: the back of his messy shaggy dark-brown head and slumped shoulders in blue-grey plaid pajamas, one hand holding a cereal spoon frozen in mid-air, milk dripping into the bowl. In the background, a small old TV on the kitchen counter glows cold toxic green and lights his hair from the front: on screen, a glossy Latin pop star in sunglasses poses in a flashy music video, and a news ticker along the bottom of the screen reads "KELIN DUMA ANUNCIA SU NUEVO SINGLE". The TV is the only light source; the rest of the kitchen is dark, empty and repetitive, with cold blue-green shadows. His half-visible profile shows one blank, lifeless eye reflecting the TV glow.

STYLE: match the attached storyboard image exactly (same hand-drawn inked look, thick irregular outlines, flat two-tone cel shading, dry-brush texture, saturated palette, hard high-contrast light). CHARACTER: Cristian "Tocho" exactly as in the attached pajama character sheet: messy shaggy dark-brown hair, tired heavy-lidded eyes with dark circles, blue-grey plaid pajamas. Crooked leaning cabinets and table, no straight lines, strong fisheye distortion. Single 16:9 illustration, no borders, no captions, no panel numbers.
```



### v7 · 2026-09-23 — paneles 3 y 5 regenerados sueltos

**Era un compuesto, no una grilla generada de una vez:** la grilla de la v6 con los paneles 3 y 5
regenerados sueltos y pegados en su lugar (script de PIL, recortados a 4:3; los números 3 y 5 se
restituyeron desde la v6). Los paneles 1, 2, 4 y 6 son los de la v6, y su prompt está en la v6.

- **Herramienta:** Higgsfield (MCP) · `nano_banana_pro` (el job reporta `nano_banana_2`) · 16:9 · 2k ·
  2 créditos por panel
- **Referencias adjuntas:** el storyboard v6 (job `283b5040-…`) como referencia de estilo, más
  `tocho-oficinista-sheet.png`
- **Resultado:** `cin_intro/storyboard/sb_v7.png` · paneles sueltos `p3_v7.png` y `p5_v7.png`

**Qué funcionó:**
- **Panel 5:** por fin sale el plano desde el piso: la panza del piano cayendo encima, con pedales y
  rueditas, y Tocho visto desde abajo. Lo que lo destrabó fue describir la cámara ("lies flat on the
  asphalt pointing straight up") y qué parte del piano se ve ("the UNDERSIDE"), en vez de nombrar el
  plano.
- **Panel 3:** los policías llevan los instrumentos con etiqueta de evidencia hacia un furgón, los
  médicos arrastran al de la camisa de fuerza, y el piano baja con chispas. Lo destrabó decir
  "CONFISCATED… as evidence" y "Nobody is playing any instrument".

**Por qué se cayó:** el panel 2 seguía leyéndose como una TV que muestra a Tocho, no como un plano
desde adentro de la TV. El autor pidió cambiarlo por Tocho mirando la TV desde otro plano.

#### Panel 3 — prompt

```
Storyboard panel, single frame. Extreme wide fisheye shot of a very steep street plunging downhill toward the viewer at sunset. At the top of the hill, police cars and an ambulance with flashing lights beside a police van with open back doors. Police officers carry CONFISCATED musical instruments as evidence toward the van: one hugs a red electric guitar with an evidence tag, another carries a red snare drum and cymbals stacked in his arms, two medics drag a man in a straitjacket. Nobody is playing any instrument. Two cops have just lost their grip on a red upright piano: they stumble, arms outstretched in panic, while the piano rolls fast down the slope on its casters, sparks flying from the wheels, motion lines behind it. In the foreground, at the bottom of the hill, Cristian walks toward the camera, facing us, head down, briefcase in hand, earbuds in, completely unaware of the piano rolling down behind his back.

STYLE: match the attached storyboard image exactly (same hand-drawn inked look, thick irregular outlines, flat two-tone cel shading, dry-brush texture, saturated purple/orange sunset palette with cold teal shadows, rock-red instruments). CHARACTER: Cristian "Tocho" exactly as in the attached office character sheet: messy shaggy dark-brown hair, tired heavy-lidded eyes with dark circles, black suit, white shirt, thin black tie, black briefcase, white wired earbuds. Crooked, leaning buildings, no straight lines, strong fisheye distortion. Single 16:9 illustration, no borders, no captions, no panel numbers.
```

#### Panel 5 — prompt

```
Storyboard panel, single frame. Worm's-eye view: the camera lies flat on the asphalt pointing straight up at the sky. At the very bottom of the frame, Cristian is seen from below: his chin, nostrils and terrified wide eyes looking up, mouth open, earbuds dangling. The rest of the frame is sky, and filling the upper two thirds is the UNDERSIDE of a red upright piano falling straight down onto him from above, tilted, its wooden base, pedals and little caster wheels facing the camera, a few keys and sheet music flying off it, motion lines showing it plunging. The piano's hard triangular shadow darkens his face. The leaning buildings of the street converge toward the sky at the frame edges. A comic speech bubble near his face reads "Oh oh".

STYLE: match the attached storyboard image exactly (same hand-drawn inked look, thick irregular outlines, flat two-tone cel shading, dry-brush texture, saturated purple/orange sunset palette with cold teal shadows, rock-red instruments). CHARACTER: Cristian "Tocho" exactly as in the attached office character sheet: messy shaggy dark-brown hair, tired heavy-lidded eyes with dark circles, black suit, white shirt, thin black tie, black briefcase, white wired earbuds. Crooked, leaning buildings, no straight lines, strong fisheye distortion. Single 16:9 illustration, no borders, no captions, no panel numbers.
```



### v6 · 2026-09-23 — primera grilla con Higgsfield

- **Herramienta:** Higgsfield (MCP) · modelo `nano_banana_pro` · 16:9 · 2k · 2 créditos
  - ⚠️ El job lo reportó como `nano_banana_2`, aunque se pidió `nano_banana_pro`.
  - Plan free: `gpt_image_2_5` en calidad alta devolvió "Requires basic plan or higher".
- **Referencias adjuntas (`image_references`):** `tocho-pijama-sheet.png` y `tocho-oficinista-sheet.png`
- **Largo:** 3.484 caracteres (sin límite práctico)
- **Resultado:** `cin_intro/storyboard/sb_v6.png` (2752×1536) · job `283b5040-e761-4b1f-a5d5-494e45e76727`
- **Prompt suelto:** `cin_intro/storyboard/sb_v6_prompt.txt`

**Qué funcionó:** los textos salieron exactos (celular, ticker, epígrafes, "Oh oh"). Tocho es el mismo en
los seis paneles y respeta las hojas: pijama a cuadros con pantuflas de perro, traje negro con
maletín. La paleta saturada y el trazo sucio están mucho más cerca de la Guía de arte que la v4.

**Por qué se cayó (qué falló):**
- **Panel 5:** el piano no está en el aire sobre él: está parado en el piso detrás, y la cámara
  quedó a la altura del pecho, no desde el piso. Es el segundo intento en que falla este plano.
- **Panel 3:** los policías **tocan** las guitarras y la batería como una banda, en vez de llevarlas
  confiscadas.
- **Panel 2:** se lee como una TV que muestra a Tocho, no como un plano desde adentro de la TV.
- **Rectas:** todavía hay muebles y marcos bastante rectos (cocina del panel 2).

```
A single 16:9 image: a 3x2 storyboard grid (6 frames), thin black borders, off-white gutters. Each panel has a bold sans-serif number (1-6) in its top-left corner and a short caption in a white strip below, spelled exactly as given.

CHARACTER (use the two attached character sheets as the exact design reference): Cristian "Tocho", a tired 44-year-old man with messy shaggy dark-brown hair, heavy-lidded lifeless eyes with dark circles, slumped shoulders. Frames 1-2: the blue-grey plaid pajamas and dog-face slippers from the pajama sheet. Frames 3-6: the black suit, white shirt, thin black tie and briefcase from the office sheet, plus white earbuds. Same face and hair in every panel.

STYLE: 2D hand-drawn point-and-click adventure game art, LucasArts "Day of the Tentacle" crossed with a gritty inked graphic novel. Flat color with two-tone cel shading, thick irregular dark ink outlines, dry-brush texture, scratches and ink splatters. Absolutely no straight lines or right angles: walls lean inward, doors and windows are crooked, furniture tapers aggressively. Strong fisheye wide-angle distortion: foregrounds huge, backgrounds shrink fast. Shapes are wacky but solid, with real weight, never melted. Shadows are hard-edged triangles and sharp pools. Saturated, loud palette: toxic greens, deep purples, fiery oranges, bold primaries. One dominant light source per panel with hard, high-contrast gradients. Cristian's everyday world is lit cold blue-green and feels empty and repetitive; every real musical instrument is a saturated rock-red. Not anime, not photoreal, not 3D.

PANELS:
1. Top-down extreme close-up of a nightstand: a smartphone screen reads "7:30 — Buen día CRISTIAN" above a pulsing reggaeton sound wave, lighting the scene cold green. Behind it, Cristian's face is squashed into the pillow, one bloodshot eye opening. Caption: "7:30"
2. Reverse shot from inside a TV: we look out through the curved, bulging glass; a news ticker along the bottom edge reads "KELIN DUMA ANUNCIA SU NUEVO SINGLE". Cristian, in pajamas at a crooked kitchen table, stares blankly into the lens, cereal spoon frozen in mid-air, milk dripping. Caption: "Desayuno"
3. Extreme wide shot of a very steep street plunging downhill toward the viewer. At the top, police cars and an ambulance with flashing lights; cops carry confiscated red electric guitars and drum parts. A red upright piano has broken loose and is rolling fast down the slope, with motion lines and sparks from its wheels. At the bottom, tiny in the foreground, Cristian walks away from it with his back turned, head down. Caption: "El piano"
4. Medium shot: Cristian in the foreground, eyes closed, humming blissfully to his earbuds, a few cold-green music notes floating by. Behind him, up the street, cops scream and wave their arms frantically at him. Caption: "No escucha"
5. Extreme low angle, camera on the pavement looking straight up: the red upright piano is airborne directly above Cristian, filling the top half of the frame, its hard triangular shadow covering him. He looks up, eyes wide, mouth open. Speech bubble: "Oh oh". Caption: "Oh oh"
6. Wide shot: the red upright piano has slammed down onto the street, lid cracked, a jagged geometric dust cloud bursting out, ivory keys flying through the air. Only Cristian's two black shoes stick out from under it. A tossed earbud on the asphalt still emits tiny green reggaeton notes. Cops frozen mid-gesture at the top of the street. Caption: "PLONK"
```


### v5 · 2026-09-23 — arreglo de los paneles 3, 4 y 5 para HitPaw

- **Herramienta:** — *no se generó*
- **Largo:** 1.992 caracteres

**Por qué se cayó:** se escribió para HitPaw, que el autor dejó de usar porque es pago. Al pasar a
Higgsfield ya no hacía falta el recorte a 2.000 caracteres, y la v6 recupera el detalle perdido. Sus
arreglos de los paneles 3, 4 y 5 pasaron enteros a la v6.

**Qué cambia respecto de la v4:** el panel 4 ya no es el reflejo en el charco; ahora son los policías
gritándole desde arriba de la calle mientras él tararea. El panel 5 dice "low angle from the ground
looking up" en vez de "worm's-eye". El panel 3 pide el piano rodando con líneas de movimiento. En todo
el prompt dice "red upright piano".

```
3x2 storyboard grid, 6 frames, thin black borders. Bold sans-serif number (1-6) top-left of each panel, short caption below.

Subject: darkly comic 15s game intro. Cristian "Tocho", tired 44-year-old office worker, shaggy dark hair with Mick Jagger fringe, lifeless heavy-lidded eyes, slumped shoulders. Pajamas in 1-2; suit, loose tie, white earbuds in 3-6. A runaway red upright piano crashes down on him.

Style: 2D hand-drawn adventure game art, Day of the Tentacle meets gritty inked graphic novel. Flat color, two-tone cel shading, thick irregular ink outlines, dry-brush texture. No straight lines or right angles: leaning walls, crooked doors. Fisheye distortion, huge foregrounds. Hard-edged triangular shadows. Saturated palette: toxic greens, deep purples, fiery oranges. One dominant light per scene, hard contrast. His world is cold blue-green and empty; real instruments are rock-red.

Scene Flow:
1. Top-down extreme close-up: phone on nightstand reads "7:30 Buen día CRISTIAN" with a reggaeton waveform; behind it, his face squashed in the pillow, one bloodshot eye opens.
2. Reverse shot from inside the TV: ticker "Kelin Duma anuncia su nuevo single" at the edge; Cristian stares blankly, cereal spoon frozen mid-air, milk dripping.
3. Extreme wide: steep street going downhill, police cars at the top. Cops carry confiscated red guitars and drums. The red upright piano rolls fast down the slope, motion lines. Tiny Cristian at the bottom, back to it, head down.
4. Medium shot: Cristian in the foreground, eyes closed, humming happily. Behind him, up the street, cops scream and wave their arms at him.
5. Low angle from the ground looking up: the red piano airborne directly above Cristian, filling the top of the frame, its shadow covering him. He looks up, eyes wide: "Oh oh".
6. Wide shot: the piano slammed down, lid cracked, jagged dust cloud, keys flying. Only his shoes stick out. A tossed earbud still plays tiny green reggaeton notes. Police frozen mid-gesture.
```


### v4 · 2026-09-23 — versión condensada de la v3

- **Herramienta:** HitPaw Edimakor — AI Generator › AI Image
- **Límite de la herramienta:** 2.000 caracteres
- **Largo:** 1.989 caracteres
- **Resultado:** `cin_intro/storyboard/sb_v4.jpg`

**Por qué se cayó:**
- **Panel 4 — falla del prompt.** "El charco refleja el piano que rebota en el aire al pegar en un
  pozo" son tres ideas encadenadas en una sola imagen, y los reflejos casi nunca salen. Salió un
  charco y un pedazo de piano al costado; el panel no se entiende.
- **Panel 5 — culpa compartida.** No salió el contrapicado desde el piso: la cámara quedó a la altura
  de los ojos y el piano parece flotar al lado, no encima. Al condensar se perdió "upright" y el
  piano salió de cola.
- **Panel 3.** El piano quedó quieto en el medio de la calle en lugar de venir rodando.
- **Estilo en general.** Salió bastante recto y limpio, con poca deformación y poco trazo sucio, lejos
  de la Guía de arte de `historia_macro.md`. Pendiente: probar con una referencia de estilo de un
  fondo aprobado.
- **Texto.** Los epígrafes salieron con letras mezcladas ("WAKD UP", "OBDJCUS") y el panel 3 quedó
  numerado como "4." en el epígrafe. El celular del panel 1 tampoco dice "Buen día CRISTIAN".

```
3x2 storyboard grid, 6 frames, thin black borders. Bold sans-serif number (1-6) top-left of each panel, short caption below.

Subject: darkly comic 15s game intro. Cristian "Tocho", tired 44-year-old office worker, shaggy dark hair with Mick Jagger fringe, lifeless heavy-lidded eyes, slumped shoulders. Pajamas in frames 1-2; office clothes, loose tie and white earbuds in 3-6. A runaway piano crashes down on him.

Style: 2D hand-drawn adventure game art, Day of the Tentacle meets gritty inked graphic novel. Flat color, two-tone cel shading, thick irregular ink outlines, dry-brush texture. No straight lines or right angles: leaning walls, crooked doors. Fisheye distortion, huge foregrounds. Wacky but solid shapes, never melted. Hard-edged triangular shadows. Saturated palette: toxic greens, deep purples, fiery oranges. One dominant light per scene, hard contrast. His world is cold blue-green and empty; real instruments are rock-red.

Scene Flow:
1. Top-down extreme close-up: phone on nightstand reads "7:30 Buen día CRISTIAN" with a reggaeton waveform; behind it, his face squashed in the pillow, one bloodshot eye opens.
2. Reverse shot from inside the TV: ticker "Kelin Duma anuncia su nuevo single" at the edge; Cristian stares blankly, cereal spoon frozen mid-air, milk dripping.
3. Extreme wide, low angle: steep warped street, police cars and ambulance at the top. Cops carry confiscated red guitars and drums; medics drag a man in a straitjacket. Two cops lose a red piano, which rolls downhill. Tiny Cristian walks below, head down.
4. Close-up: Cristian humming, eyes half-closed. The puddle at his feet reflects the piano bouncing airborne off a pothole.
5. Worm's-eye: the piano flies right above him, its triangular shadow swallowing him. He looks up, eyes wide: "Oh oh".
6. Wide shot: the piano slammed down, lid cracked, jagged dust cloud, keys flying. Only his shoes stick out. A tossed earbud still plays tiny green reggaeton notes. Police frozen mid-gesture.
```

### v3 · 2026-09-23 — 15 segundos, termina con el piano encima

- **Herramienta:** — *no se generó*
- **Largo:** unos 4.000 caracteres

**Por qué se cayó:** superaba el límite de 2.000 caracteres de la herramienta. Se condensó en la v4
sin cambiar los planos.

**Planos:** los mismos 6 de la v4, con más detalle de ambiente (dormitorio, cocina, 7:30 AM) y de
estilo ("wacky but solid", nubes de polvo como bloques geométricos).

### v2 · 2026-09-23 — 10 segundos, corta antes del impacto

- **Herramienta:** — *no se generó*

**Por qué se cayó:** el autor pidió volver a 15 segundos y que el piano **le caiga encima**, en vez
de cortar a negro un instante antes.

**Planos:** 1 celular a las 7:30 · 2 Cristian sentado en la cama, inerte, con notas verdes zumbando
como moscas · 3 cereal visto desde adentro de la TV · 4 la calle y el piano que se suelta · 5 el
reflejo del piano en un charco · 6 contrapicado con el "Oh oh" y corte a negro.

### v1 · 2026-09-23 — 15 segundos, llega hasta el secuestro en el cielo

- **Herramienta:** — *no se generó*

**Por qué se cayó:** el autor pidió un corto que termine en el piano. Meter el cielo en 15 segundos
obligaba a cortar demasiado.

**Planos:** 1 celular a las 7:30 · 2 cereal visto desde adentro de la TV · 3 la calle y el piano que
se suelta · 4 contrapicado con el "Oh oh" · 5 la puerta del Cielo de las Muertes Prematuras, con los
carteles de Senna vs Villeneuve y Van Gogh · 6 Poe leyendo y la sombra de la barra que golpea a
Cristian.

---

> ➡️ **La parte 2 —el cielo— es su propia cinemática:** `cin_intro_cielo`
> (`output/cinematicas/cin_intro_cielo.md`).

# Video

## Prompt de video vigente — v6 · 2026-09-29

- **Estado:** ◐ **pendiente** — para generar a mano en Google Flow (Veo 3.1 · 16:9)
- **Storyboard de entrada:** `cin_intro/panel-1-v2.png` … `panel-5-v2.png`, ya renombrados en orden
  narrativo (cama, espejo, cocina, combi, choque).
- **Dos formas, en el mismo archivo:** **A)** cinco tomas en Frames to Video unidas en Scenebuilder,
  que es la recomendada, porque Veo genera tomas de unos 8 s; **B)** una sola generación con los cinco
  paneles como ingredientes, por si Flow los acepta.
- **Cambio respecto de la v5:** los nombres de archivo nuevos, y las tomas 4 y 5 descritas como
  salieron los paneles: en el 4, cámara a ras de calle y el sol al fondo de la calle; en el 5, los
  policías y la combi a la derecha.
- **Prompt suelto:** `cin_intro/video/video_v6_flow_prompt.txt`

## Versiones anteriores

### v5 · 2026-09-29 — Cristian de espaldas y el piano a toda velocidad

**Por qué se cae:** nunca se generó. Se escribió antes de tener los paneles; la v6 los nombra con sus
archivos definitivos y describe lo que realmente muestran.


- **Estado:** ◐ **pendiente** — para generar a mano en Google Flow (Veo 3.1 · Frames to Video · 16:9)
- **Storyboard de entrada:** paneles 1 y 3 de la v10 (`panel-3-v2.png`, `panel2-v2.png`); 2, 4 y 5 de
  la v12. Cinco tomas de ~3 s unidas en Scenebuilder.
- **Cambio respecto de la v4:** la toma 4 muestra a Cristian de espaldas bajando, con el piano rodando
  hacia él. La toma 5 es la misma escena desde otro ángulo: el piano a toda velocidad contra él, el
  choque y el corte a negro.
- **Prompt suelto:** `cin_intro/video/video_v5_flow_prompt.txt`


### v4 · 2026-09-29 — 5 tomas en Google Flow, termina en el choque

**Por qué se cae:** nunca se generó. Acompaña el cambio de los paneles 4 y 5 del storyboard v12.


- **Estado:** ◐ **pendiente** — para generar a mano en Google Flow
- **Herramienta:** Google Flow · Veo 3.1 · Frames to Video · 16:9. Son **5 tomas**, una por panel,
  recortadas a unos 3 s y unidas en Scenebuilder.
- **Storyboard de entrada:** los paneles 1 y 3 de la v10 (`panel-3-v2.png` y `panel2-v2.png`) y los
  paneles 2, 4 y 5 de la v11.
- **Cambios respecto de la v3:** el espejo va sin espuma. La toma 4 muestra al piano soltándose, con
  Cristian chiquito colina abajo. La toma 5 termina en el choque: el piano lo embiste de atrás, lo
  deja boca abajo y queda encima de él; corte a negro. Sale la toma 6 y, con ella, el "Oh oh": él no se
  entera nunca.
- **Prompt suelto:** `cin_intro/video/video_v4_flow_prompt.txt`


### v3 · 2026-09-28 — 6 tomas en Google Flow, el piano le cae en la cabeza

**Por qué se cae:** nunca se generó. El autor sacó la espuma del espejo y el panel 6, y rehízo los
paneles 4 y 5 para que sean continuos; el piano ahora lo choca de atrás.


- **Estado:** ◐ **pendiente** — para generar a mano en Google Flow
- **Herramienta:** Google Flow · Veo 3.1 · modo **Frames to Video** · 16:9. Veo genera tomas de ~8 s,
  así que no se hace en una sola generación: son **6 tomas**, una por panel, que se recortan a ~2,5 s
  y se unen en Scenebuilder.
- **Storyboard de entrada:** los paneles sueltos de Midjourney `cin_intro/panel-*-v2.png` (cuadrados;
  Flow los encuadra a 16:9).
- ⚠️ **El nombre de archivo no es el orden narrativo:** toma 1 = `panel-3-v2` (cama) · toma 2 =
  `panel-1-v2` (espejo) · toma 3 = `panel2-v2` (cocina) · 4 = `panel-4-v2` · 5 = `panel-5-v2` →
  `panel-6-v2` (inicio y fin) · 6 = `panel-6-v2`.
- **Cambio respecto de la v2:** el autor pidió que llegue **hasta que el piano le cae en la cabeza**.
  Para no repetir lo que tiró la v8, el piano **no cae del cielo**: viene rodando, pega en un bache
  detrás de él, rebota y se le vuelca encima. Corta a negro después del impacto.
- **Carteles en inglés en los paneles** ("SEIZED", "POLICE", "ANNONCES NEW SINGLE"): Veo los conserva
  del cuadro de inicio; el prompt no los nombra para no reforzarlos.
- **Prompt suelto (los seis):** `cin_intro/video/video_v3_flow_prompt.txt`


### v2 · 2026-09-23 — Wan 3.0 en Higgsfield, sobre el storyboard v9

**Por qué se cae:** Wan tomó los cuadros casi literales (más animatic que animación), y el autor pasó a
Google Flow con los paneles nuevos de Midjourney. Además, la v3 llega hasta el impacto del piano.


- **Estado:** ✅ **generado** — `cin_intro/video/video_v2.mp4` (15,0 s, 1280×720, con audio) · job
  `569a44e4-f8c1-4161-9d00-2bef0c1dfd42`
- **Modelo usado:** `wan3_0` (Wan 3.0), 15 s, 720p, 16:9, audio nativo — **26,25 créditos**. Antes se
  probó `seedance_2_0_mini` y el plan free lo rechazó ("Requires basic plan or higher", sin cobro).
- **Qué salió:** respeta el orden de los seis planos, con cortes en 2,2 · 4,5 · 6,3 · 8,9 · 10,9 s, y
  termina en negro. Wan tomó los cuadros de referencia casi literales, así que la animación es
  mínima: más cercana a un animatic que a un corto animado. En los planos 2 y 4 se cuela el marco
  crema de los paneles sueltos.
- **Cómo se escribió:** con el skill `higgfields-sanjinai` (formato SCENE / DURATION / STYLE,
  timestamps que cubren los 15 s, cámara por plano, checklist de adjuntos).
- **Storyboard de entrada:** v9 — un plano de 2,5 s por panel.
- **Otras cotizaciones (15 s):** `seedance_2_0_mini` 15 (bloqueado en free) · `minimax_h3_max` 37,5 ·
  `grok_video_v15` 67,5 · `flux_3_video` 82,5 · `seedance_2_0` 67,5 · `seedance_2_5` (omni_reference) 105 · `kling3_0` std
  sin sonido 22,5 (solo acepta imagen de inicio, no referencias).
- **Referencias, en este orden (el prompt las cita como image 1…7):**
  1. `sb_v9.png` (media `7d3f22d9-82c5-4ac7-9d93-640df0232854`)
  2. `tocho-pijama-sheet.png` (media `6ab32188-…`)
  3. `tocho-oficinista-sheet.png` (media `4b44009f-…`)
  4. panel espejo, job `165cdc45-…` · 5. panel cocina, job `5fda089f-…`
  6. panel combi, job `8f581a31-…` · 7. panel piano, job `068e0bf8-…`
- Higgsfield sugirió el preset "IN THE DARK"; se descartó por no tener relación con el storyboard.
- **Se aparta de dos reglas del skill, a sabiendas:** usa cuatro locaciones en una sola generación
  (el skill pide una) y seis planos en 15 s (el skill sugiere 3-4). Se respeta el storyboard porque
  el autor pidió un solo video; si la generación mezcla locaciones, la salida es partirlo en dos
  escenas (casa / calle) y unirlas en edición.
- **Prompt suelto:** `cin_intro/video/video_v2_prompt.txt`

```
SCENE: ARG Intro — Tocho's morning and the piano
DURATION: 15 seconds
STYLE: 2D hand-drawn point-and-click adventure cartoon, thick irregular ink outlines, flat two-tone cel shading, dry-brush texture, crooked leaning shapes with no straight lines, fisheye distortion, saturated palette; cold toxic-green light at home, purple-orange sunset on the street, every musical instrument rock-red. Animate the drawings as a 2D cartoon: never photoreal, never 3D.

REFERENCES: @Storyboard_v9 (image 1) is the shot plan: follow its six panels in order, one panel per shot. @Tocho_Pajama_Sheet (image 2) and @Tocho_Office_Sheet (image 3) lock Tocho's design. @Mirror_Frame (image 4), @Kitchen_Frame (image 5), @Van_Frame (image 6) and @Piano_Frame (image 7) are the exact key frames of shots 2, 3, 4 and 6.

[0:00–0:02.5] EXTREME CLOSE-UP, top-down, static — composition: the glowing phone dominates the frame, Tocho's face behind it on the pillow
The phone on the nightstand lights up "7:30 Buen día CRISTIAN", its reggaeton sound wave pulsing cold green. @Tocho_Pajama_Sheet lies squashed into the pillow; one bloodshot eye drags itself open.

[0:02.5–0:05] CUT TO: CLOSE-UP into the bathroom mirror, slow push-in — composition: his reflection centered, match @Mirror_Frame
Tocho brushes his teeth in slow, dead strokes, foam dripping down his chin, staring at his own wrecked face under a flickering green fluorescent tube. The phone on the sink keeps playing.

[0:05–0:07.5] CUT TO: OVER-THE-SHOULDER, eye level, static — composition: the back of his head in the foreground, the glowing TV in the background, match @Kitchen_Frame
Tocho holds a cereal spoon frozen mid-air; a drop of milk falls. On TV, the pop star in sunglasses poses above the ticker "KELIN DUMA ANUNCIA SU NUEVO SINGLE".

[0:07.5–0:10] CUT TO: WIDE SHOT, high angle, slow pan right — composition: the police van and its ramp dominate, match @Van_Frame
Cops load red instruments wrapped in "CONFISCADO" tape into the "POLICÍA" van. Two cops push the red upright piano up the ramp; its casters slip off the edge and it tips backwards, breaking free.

[0:10–0:12.5] CUT TO: MEDIUM SHOT, eye level, static — composition: Tocho in the foreground, the steep street behind him
@Tocho_Office_Sheet walks toward camera in his black suit, eyes closed, humming blissfully with his earbuds in. Behind him, far up the hill, the red piano rolls down toward him while cops scream and wave their arms.

[0:12.5–0:15] CUT TO: EXTREME LOW ANGLE from the asphalt looking uphill, fast push-in — composition: the piano fills the frame, match @Piano_Frame
The red piano, torn "CONFISCADO" tape flapping and sparks flying from its casters, rolls straight at camera. Tocho spins around, eyes wide, earbuds popping out, briefcase slipping. The piano fills the screen, then HARD CUT TO BLACK one instant before impact.
Dialogue: "Oh oh." @Tocho_Voice

AUDIO: a tinny generic reggaeton loop from the phone throughout, muffled in the bathroom and kitchen; street sirens from 0:07.5; the rumble of piano casters building to the cut; total silence on black.

ATTACH IN HIGGSFIELD:
- @Storyboard_v9 — storyboard grid (sb_v9.png)
- @Tocho_Pajama_Sheet — character sheet (Tocho, pajamas)
- @Tocho_Office_Sheet — character sheet (Tocho, black suit)
- @Mirror_Frame — key frame shot 2 (p2_v9.png)
- @Kitchen_Frame — key frame shot 3 (p2_v8.png)
- @Van_Frame — key frame shot 4 (p4_v9.png)
- @Piano_Frame — key frame shot 6 (p6_v9.png)
- @Tocho_Voice — voice (Tocho: tired, deadpan male voice; no saved voice asset, generated natively)
```


### v1 · 2026-09-23 — escrito para la v5 del storyboard

- **Estado:** nunca se generó
- **Por qué se cayó:** describía la secuencia de la v5 del storyboard; se reescribió contra la v9 (v2).
- **Herramienta:** — *ninguna*
- **Storyboard de entrada:** v5

```
Based on this storyboard, generate a coherent and complete 15-second video corresponding to each frame, adhering to its style. Maintain the exact character design, art style, ink outlines and lighting.
- Frame 1 (0-2 s): slow push-in on the phone as the eye opens.
- Frame 2 (2-4 s): holds on Cristian's frozen spoon, then a drop of milk falls.
- Frame 3 (4-7 s): slow tilt down the steep street as the piano rolls loose toward Cristian.
- Frame 4 (7-9.5 s): Cristian hums, eyes closed, while the cops behind him scream and wave.
- Frame 5 (9.5-12 s): the camera looks up from the ground as the piano's shadow grows over him, holding one beat on 'Oh oh'.
- Frame 6 (12-15 s): the piano crashes down with a comedic bounce and a burst of dust and flying keys. The camera holds on the shoes and the still-playing earbud, then fades to black.
Smooth camera movements, snappy cartoon comedic timing. The first frame serves as the opening shot of the video.
```

> 📝 Ajustado a los paneles 4 y 5 de la v5 del storyboard. La versión que se había escrito para la v3
> hablaba del reflejo en el charco.



