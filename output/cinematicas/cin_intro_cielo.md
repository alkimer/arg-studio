# `cin_intro_cielo` — Intro, parte 2: el cielo

| | |
|---|---|
| **Estado** | 🟡 **propuesto** — estructura acordada, storyboard v9 por generar |
| **Guion fuente** | `docs/original/ARG-INTRO.pdf` · transcripción en `docs/transcritos/inicio-cinematica.md` (desde "PUERTA DEL CIELO DE LAS MUERTES PREMATURAS") |
| **Viene de** | `cin_intro` — la parte 1 termina en negro después de que el piano choca a Cristian |
| **Sigue** | el juego: `esc_bar_27`, estado 0, con Kurt sacándole la capucha |
| **Personajes** | `npc_tocho` (traje de oficinista) · `npc_captador` · Poe y el promotor (cameos) |
| **Escenarios** | `esc_calle_cielo` · la fachada de `esc_bar_27` |
| **Duración** | **~38 s** (7 paneles) — con los ~26 s de la parte 1, la intro queda en ~64 s, dentro de los 60-90 s del demo |
| **Voces** | sin diálogo en la generación; las voces se graban aparte y se montan en edición |

## Estructura — propuesta 🟡 · 2026-09-30

Arranca donde termina la parte 1: después del choque del piano y del negro. Termina en negro, con
Cristian embolsado; ahí empieza el juego, con Kurt sacándole la capucha en el BAR 27.

| # | Tiempo | Toma | Qué pasa | Voz (se graba aparte) |
|---|---|---|---|---|
| 1 | 0–5 s | Plano general | Fundido desde blanco. Reja dorada enorme, cerrada, entre nubes de bloques dentados; Cristian chiquito, de traje y sin auriculares, lee el cartel **"HEAVEN OF PREMATURE DEATHS"** | *"¿Cielo de las muertes prematuras? Mmm… parece que sucedió algo serio."* |
| 2 | 5–11 s | Travelling lateral | Ya camina por el cielo. Se cruza con el **Salón de los Decapitados**: el promotor, con su propia cabeza en una mano, le mete un folleto | *"¡Pase! ¡Pase! ¡Sombreros para llevar en la mano!"* |
| 3 | 11–16 s | Travelling lateral | Pasa por la **Grand Art Gallery** sin frenar y mira el cartelito. Van Gogh no se ve | *"Este mes, lo nuevo de Van Gogh… Eso suena interesante."* |
| 4 | 16–20 s | Plano general | Ve el **BAR 27 derruido** desde afuera y sigue caminando | *"No me atrevería a entrar ahí."* |
| 5 | 20–27 s | General → medio | **Poe** recita en su tarima; Cristian escucha fascinado al fondo del público y el captador le baja el pie de micrófono en la cabeza. Negro | Poe: *"Permítanme leerles mi nuevo poema. (carraspea) El viento estremeció las ventanas…"* |
| 6 | 27–33 s | Plano medio, adentro | Fundido desde negro. Adentro del BAR 27: Cristian sentado, con la funda de bombo en la cabeza; **Kurt, a su derecha, se la saca** | — |
| 7 | 33–38 s | Plano subjetivo, desde la silla | Lo que ve al sacarle la bolsa: **Hendrix, Morrison, Janis Joplin y Brian Jones**, caracterizados y en penumbras alrededor de una mesa, mirándolo. Hendrix es el más nítido; Brian Jones, casi transparente. Ahí empieza el juego | — |

**Decisiones del autor, 2026-09-30:**
- **Van Gogh no se ve**: solo el cartel de la galería.
- **El cómplice no se ve.** El guion dice que lo ayuda un cómplice; en la cinemática no aparece.
- **2026-10-01 — La escena queda en 6 paneles** (reemplaza la reducción a 7 de la v8): la puerta ·
  ya camina por el cielo y se cruza con el **Salón de los Decapitados** · pasa por la **Grand Art
  Gallery** · ve el **BAR 27 derruido** desde afuera y sigue de largo · **Poe** recita y ahí le pegan
  el palazo, negro · se despierta adentro del bar con la bolsa en la cabeza y **Kurt, a su derecha,
  se la saca**. Se caen el panel de la entrada por la reja y el arrastre de la bolsa por la calle.
  La cinemática termina donde empieza el juego.
- **2026-10-01 — El Salón de los Decapitados reemplaza al Centro Celestial Automovilístico** del
  guion original. "Sena vs Villanova" deja de usarse.
- **El captador no dice nada.** Se descarta el *"Perdoná, eh"* de su ficha para la cinemática.
- **Cristian no tiene marcas del piano.**
- **Desde que llega al cielo, Cristian ya no tiene auriculares.**
- **Su cara en el cielo es neutra o curiosa, nunca triste ni cansada.**
- **El cartel de la puerta se genera en la imagen y en inglés: "HEAVEN OF PREMATURE DEATHS"**, igual
  que los carteles de la parte 1 ("POLICE", "SEIZED"). Si el generador lo escribe mal, se corrige en
  edición.

**Criterio visual:** la calle del cielo es lo más cálido, lleno y próspero de toda la intro, y el
BAR 27 es lo único apagado. Es el contraste acumulado ↔ vacío de la Guía de arte de
`historia_macro.md`, y cuenta sin palabras que cada departamento prospera menos el BAR 27.

**Pendiente antes de los paneles:** la hoja de personaje del captador, que no tiene aspecto definido
en ninguna ficha y aparece en tres tomas.

## Cómo se produce

Igual que la parte 1: **storyboard** panel por panel en Midjourney V8.2 con los parámetros del
playón, y **video** en Google Flow (Veo 3.1), una toma por panel. Los paneles van en
`cin_intro_cielo/` y los videos en `cin_intro_cielo/video/`.

**Referencias a adjuntar:** `tocho-oficinista-sheet.png` de `output/personajes/npc_tocho/`, y la hoja
del captador cuando exista.


## El trato, en la cinemática — diálogo y subtítulos

> 📌 **La fuente de verdad es el montaje en Blender** (`INTRO PARTE 1.blend`, escena `Edit`, tiras
> `SUB_EN_…` / `SUB_ES_…`). Esta tabla se copió de ahí el 2026-10-09. Si cambia una línea, se cambia
> en `output/cinematicas/subtitulos_blender.py`, se vuelve a correr en Blender y se vuelve a copiar acá.

Después del despertar, cuatro clips de diálogo en subjetiva animados en Google Flow (`CLIP-1.2`,
`CLIP-2.1`, `CLIP_3`, `CLIP-4`): Janis, Morrison y Hendrix le explican el bar y le ofrecen la vuelta a
la vida a cambio de devolverle la música real al mundo. El video va en inglés; la versión en castellano
vive en el mismo montaje. Tiempos en segundos dentro de cada clip.

| Clip | Seg. | Quién | Inglés (va en el video) | Castellano |
|---|---|---|---|---|
| CLIP-1.2 | 0,3-2,9 | Cristian *(off, se mira las manos)* | My band, the Event… now I remember everything! | Mi banda, el Evento… ¡ahora recuerdo todo! |
| CLIP-1.2 | 3,0-4,5 | Cristian *(off)* | What is this place? | ¿Qué es este lugar? |
| CLIP-1.2 | 4,7-9,6 | Janis | Welcome to BAR 27. Home of the rockers who died at 27. | Bienvenido al BAR 27. Acá vivimos los rockeros que murieron a los 27. |
| CLIP-2.1 | 0,1-2,5 | Cristian *(off)* | But… this place is falling apart. | Pero… esto se cae a pedazos. |
| CLIP-2.1 | 2,8-7,7 | Morrison | This bar lives on every rock song played down there. Since the Event, there's been none. | El bar vive de cada canción de rock que suena allá abajo. Desde el Evento, no suena ninguna. |
| CLIP-2.1 | 8,0-9,95 | Hendrix | No songs, no royalties. We're broke. | Sin canciones no hay regalías. Estamos fundidos. |
| CLIP_3 | 0,3-6,4 | Morrison | We'll give you your life back. In return, give real music back to the world. | Te devolvemos la vida. A cambio, devolvele la música real al mundo. |
| CLIP-M1 | 1,2-4,1 | Hendrix | Reunite your old rock band. Record a rock song. | Reuní a tu vieja banda de rock. Grabá una canción de rock. |
| CLIP-M1 | 4,4-9,3 | Hendrix | Go to Kelin Duma's radio. You'll have to smash the antenna behind the Event… and play your song. | Andá a la radio de Kelin Duma. Vas a tener que romper la antena que causó el Evento… y pasar tu canción. |
| CLIP-M2 | 0,9-3,7 | Janis | Then the whole world will remember real music again. | Y el mundo entero va a volver a recordar la música real. |
| CLIP-M2 | 3,9-9,7 | Janis | And don't panic, sugar: you'll wake up in a morgue. Map, MP3, instructions included. | Y no te asustes, corazón: te vas a despertar en una morgue. Mapa, MP3 e instrucciones incluidos. |
| CLIP_NO | 0,1-1,55 | Cristian *(off)* | And what if I say no? | ¿Y si digo que no? |
| CLIP-4 | 0,5-3,7 | Hendrix | There's a heaven for office workers. You'll love it. | Hay un cielo para oficinistas. Te va a encantar. |
| CLIP-4 | 4,1-6,1 | Cristian *(off)* | Wait… weren't you left-handed? | ¿Pero vos no eras zurdo? |

- **La misión (2026-11-01, pedido del autor):** entre `CLIP_3` y `CLIP-4` entran `CLIP-M1` (Hendrix) y
  `CLIP-M2` (Janis), de Flow (prompts en `cin_intro_cielo/video/video_v4_mision_flow_prompt.txt`;
  diálogo en `gdd/debates/2026-11-01_intro_clip_mision.md`). `CLIP_3` se corta en 6,4 s y su cola
  (6,4-8 s, los tres callados) va después de Janis como `CLIP_NO`, para el "And what if I say no?".
  Los cortes `CLIP_3` → `CLIP-M1` y `CLIP-M2` → `CLIP_NO` cambian de encuadre y se tapan con un
  parpadeo corto; los otros dos empalman solos. El video suma ~20 s.
- **"No songs, no royalties. We're broke."** reemplaza a la línea de la lamparita (2026-10-09).
- **Cómo se ve Cristian en el subtítulo (2026-10-08, pedido del autor):** ya no va en itálica. Va con
  la letra de las placas (Chalkduster), en amarillo y con **"CRISTIAN:"** adelante, para que no se
  confunda con los músicos. Los músicos, en Arial Bold blanca con contorno negro.
- **Audio de los clips:** activado otra vez (2026-10-08, `SILENCIAR_CLIPS = False`). Las voces son las
  que generó Flow, no las definitivas.

⚠️ **Dos cosas abiertas:** los tres hablan con cara reconocible (pesa sobre la decisión 🔥 de
`npc_kurt.md`, sección 9), y el "now I remember everything!" adelanta lo que en el juego pasa al
resolver `pz_prueba_de_kurt`.

**Final del video (2026-10-07, ajustado el 2026-10-09):** parpadeo doble al entrar a `intro-8.1`; la
canción baja al 25 % debajo del diálogo; después del chiste del zurdo, **corte seco a negro**, la canción
vuelve a subir con la placa de cierre **#SAVETHEMUSIC** (4 s, cuadros 3685-3781) y se apaga. La escena
termina en el cuadro 3793. **Todo lo que va a pantalla en este video es en inglés.**

**El accidente, antes de entrar al cielo (2026-11-04, `INTRO VERSION 2 - accidente.blend`) 🟡 por aprobar:**
pedido del autor, montado con `accidente_piano_blender.py`. Cuando el piano lo choca (cuadro 1459, donde `intro-4`
se apaga), la canción corta seca y suena el golpe. Sobre el negro (8,6 s) entran las sirenas y, de fondo de ellas, la
radio; después sigue la entrada al cielo como estaba, y la canción retoma en el punto donde se había cortado. Todo lo
que viene después se corrió 180 cuadros (7,5 s). La misma versión agrega el parpadeo corto en `CLIP-M1` → `CLIP-M2`.

**Piano largo y música celestial (2026-11-05, `INTRO VERSION 2 - accidente y cielo.blend`) 🟡 por aprobar:** montado con
`propuestas_piano_blender.py`. El autor probó tres golpes, descartó A y B por secos y eligió el C (`SFX_piano_roto_C.mp3`),
que sigue sonando debajo de la radio. Con el fundido a blanco entra `MUSICA_celestial.mp3`; la canción queda baja hasta
el final del plano del cartel y vuelve a pleno al terminar `intro-6` (cuadro 1981), cuando la música celestial ya se fue.

**Voz frente a la puerta (2026-11-05, `INTRO VERSION 2 - voz cielo.blend`) 🟡 por aprobar:** pedido del autor, montado con
`voz_cielo_blender.py`. Cristian dice *"Heaven of premature deaths?"* (cuadros 1712-1791, `VOZ_CRISTIAN_cielo.wav`: Gemini TTS
"Orus" + Seed-VC). El cartel en inglés queda silenciado y `CARTEL_ES_cielo` pasa a ser el subtítulo *"CRISTIAN: ¿El cielo de
las muertes prematuras?"*, con el estilo de sus diálogos.

**Otra toma y música celestial audible (2026-11-05, `INTRO VERSION 2 - voz cielo y celestial.blend`) 🟡 por aprobar:** montado con
`voz_y_celestial_blender.py`. El autor rechazó la primera toma por solemne: tiene que sonar a pregunta, desconcertado y dudoso.
Se generaron 10 opciones; la del video es provisoria hasta que elija. La celestial no se oía porque sonaba unos 10 dB debajo de la
canción: ahora suena a 0,8 mientras habla.

**Celestial más corta (2026-11-05, `INTRO VERSION 2 - celestial corta.blend`) 🟡 por aprobar:** pedido del autor. Arranca el fade en el
cuadro 1800 y termina en el 1866, con el fin del plano de la puerta; antes seguía hasta el 1981.

**Guasones más arriba (2026-11-05, `INTRO VERSION 2 - guasones arriba.blend`) 🟡 por aprobar:** pedido del autor, que no baje tanto.
Mientras Cristian habla frente a la puerta la canción queda en 0,25, sube a 0,35 con el fin del plano y llega a pleno en el 1981. Debajo
del clip de Gardel (cuadros 2184-2442) pasa de 0,1-0,13 a 0,25.

| Quién | Inglés (audio) | Subtítulo en castellano |
|-------|----------------|-------------------------|
| Policía, por radio | POLICE (radio): Dispatch, Unit Twelve. There's been an accident. We've got one person dead at the scene. | POLICÍA (por radio): Central, Unidad Doce. Hubo un accidente. Tenemos una persona muerta en el lugar. |

### Versiones anteriores del diálogo

- **Versión C (2026-10-08):** Cristian recordaba ("La Babosa… el rock… Me acuerdo de todo."), Morrison
  le daba la misión ("Averiguá qué desató el Evento…") y se iban a generar dos clips puente (10b-A y
  10b-B) entre `intro-10` e `intro-11`. Se cayó porque el autor eligió la versión "clásica" con el
  chiste del zurdo, montada sobre cuatro clips nuevos.
- **Alternativa 1 (2026-10-07):** sobre `intro-9/10/11`, con "Bienvenido de vuelta, querido. Lástima
  que estés muerto." y "Salvá la música." dicho por Janis. Reemplazada por la versión C. Cristian iba
  en itálica; ahora va en amarillo con "CRISTIAN:".

---

# Storyboard

## Prompt vigente — v9 · 2026-10-01

**La estructura del autor, en 6 paneles.** Qué sale de dónde:

| Panel | Viene de | Cambio |
|---|---|---|
| 1 — La puerta | v8 panel 1 | igual |
| 2 — Salón de los Decapitados | v8 panel 3 | igual; deja de ser prueba |
| 3 — Grand Art Gallery | v8 panel 4 | pasa caminando, sin frenar; la cola es más corta |
| 4 — El bar derruido | v8 panel 5 | el bar está **derruido** (paredes que se caen, techo hundido, neón roto colgando torcido) y él **sigue de largo** |
| 5 — Poe y el palazo | v7 paneles 6 y 7 | Poe y el palazo en un mismo cuadro, congelado un instante antes del golpe |
| 6 — Kurt le saca la bolsa | v8 panel 7 | Kurt a la derecha de Cristian (a la izquierda del cuadro) **sacándole** la bolsa; la cara de Cristian, curiosa, no triste |

⚠️ **Kurt sigue sin nombre ni cara legible en el prompt** (salida c de `npc_kurt.md`, sección 9)
hasta que el autor elija entre las tres salidas. Solo afecta al panel 6.

- **Parámetros:** los prompts van sin `--ar`, `--chaos`, `--sref`, `--profile` ni `--v`.
- **Resultado:** ✅ generado por el autor — `cin_intro_cielo/panel-1.png` … `panel-6.png`. Diferencias con
  el prompt que importan para el video: en el **1** todavía se ven los cables de los auriculares; en
  el **5** el captador no aparece (el palazo entra desde fuera de cuadro); en el **6** la bolsa es una
  bolsa de tela, no la funda de bombo roja, y Kurt quedó a la izquierda de Cristian, no a su derecha.
- **Prompts sueltos:** `cin_intro_cielo/storyboard/mj_v9_prompts.txt`
- **Panel 7 agregado el 2026-10-05:** el contraplano subjetivo desde la silla. Se suma a la v9 sin
  tocar los seis paneles ya generados. **Los cuatro van "caracterizados" y en penumbras**, a pedido del
  autor: se los reconoce por el vestuario y el pelo (el afro y la vincha; la melena y el cuero; las
  plumas y los anteojos redondos; el flequillo rubio), no se los nombra en el prompt, y la cara queda
  en sombra. Su nitidez sigue la regla de `secundarios.md`: Hendrix el más sólido, Brian Jones casi
  transparente. ⚠️ No resuelve la decisión 🔥 de `npc_kurt.md` sección 9, que vale para el juego.

```
PANEL 1 — La puerta
Heaven at dawn, above a sea of clouds. Hand painted 2D game cinematic frame, extreme wide shot, low angle, fisheye distortion. A towering, crooked golden wrought-iron gate made of curly bars like a fence, two tall hinged leaves, closed, leans toward the viewer, an arched golden sign over it reading "HEAVEN OF PREMATURE DEATHS". The clouds are hard jagged geometric blocks, no soft cotton. Bottom center, small and seen from behind, a man with messy shaggy dark brown hair, black suit, thin black tie, stands alone, no earbuds, head tilted back in wonder, staring up at the gate. Blinding warm golden light pours from behind the gate, one dominant light source, long hard triangular shadows toward the viewer. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 2 — Salón de los Decapitados
The main street of heaven, a prosperous, crooked boulevard paved in golden cobblestones, with only a few small jagged clouds at the edges of the frame. Hand painted 2D game cinematic frame, medium wide shot, side view, fisheye distortion. On the left, a crooked rococo boutique with pastel pink and turquoise walls, gilded curls, a big sign reading "SALON OF THE BEHEADED" and a tiny golden guillotine as a weathervane on the roof; in the shop window, powdered wigs and fancy tricorn hats on stands. In front of it, a cheerful promoter, an 18th century footman in a powdered wig and a turquoise livery, holds his own smiling head in one hand and a thick stack of flyers in the other, shoving a flyer into the hand of a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, who walks past wide-eyed, eyebrows raised, surprised and curious. The flyer shows a drawing of a fancy hat and no text. Just a few elegant 18th century aristocrats with small golden halos stroll by, each carrying their own cheerful, chatting head under one arm. Clean cartoon necks, no blood, no gore. Plenty of open space on the street. Warm golden light from above, hard shadows. Saturated golden yellows, pastel pinks, turquoise, deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 3 — Grand Art Gallery
The same main street of heaven. Hand painted 2D game cinematic frame, medium wide shot, side view. A grand, crooked neoclassical art gallery facade with a sign reading "GRAND ART GALLERY", a velvet rope and a short queue of well dressed dead people with small golden halos. By the door, on an easel, a poster of a painting of sunflowers in thick swirling brushstrokes, and a small blank placard. A man with messy shaggy dark brown hair, stubble, black suit, thin black tie, walks past without stopping, turning his head toward the placard, eyebrows raised, eyes bright with curiosity, a small intrigued smile. No painter in sight. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep blues. No straight lines. Muted gouache texture, soft outlines.

PANEL 4 — El bar derruido
Further along the main street of heaven. Hand painted 2D game cinematic frame, wide shot, side view, fisheye distortion. Among the bright golden buildings stands one ruined little bar: crumbling grimy walls, cracked bricks, a sagging roof, a boarded window, cobwebs, peeling posters and a dead, broken neon sign reading "BAR 27" hanging crooked. It is the only dark, cold, run-down spot on the whole street, in cold blue-green shadow, its door shut. Foreground, a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, walks past it without stopping, glancing over at the ruined bar with raised eyebrows, curious and a little amused, already moving on. Saturated golden yellows and fiery oranges around, cold teal around the bar. No straight lines. Muted gouache texture, soft outlines.

PANEL 5 — Poe y el palazo
A small plaza on the main street of heaven. Hand painted 2D game cinematic frame, medium wide shot, low angle. On a crooked wooden platform, Edgar Allan Poe, pale, dark wavy hair, thick mustache, deep-set melancholic eyes, black 1840s frock coat and cravat, recites from an open notebook with theatrical gravity; a raven perches on the edge of the platform. A small crowd of dead people with small golden halos listens, spellbound. Foreground, at the back of the crowd, a man with messy shaggy dark brown hair, black suit, thin black tie, listens fascinated, eyes wide with curiosity, completely unaware. Right behind him, a hulking hunched roadie with huge forearms, long greasy hair under a black beanie, a kind sheepish face, faded black band t-shirt, black jeans and a "STAFF" lanyard swings a red microphone stand like a club, frozen an instant before it bonks the man on the top of the head; a red padded bass drum bag hangs folded over the roadie's other forearm. Nobody in the crowd notices. Comic cartoon timing, no blood. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep violets, the red of the stand and the bag the most saturated color in the frame. No straight lines. Muted gouache texture, soft outlines.

PANEL 6 — Kurt le saca la bolsa
Inside a small, ruined, dark bar. Hand painted 2D game cinematic frame, medium shot, eye level, fisheye distortion. Crumbling grimy walls, cobwebs, dusty empty bottles behind a crooked bar counter, old faded rock posters peeling off, a single dim bare bulb swinging above as the only light source, everything else in cold blue-green shadow. Center, facing the viewer: a man with messy shaggy dark brown hair, stubble, black suit and thin black tie sits on a wobbly wooden chair, just coming to. Standing at his right side, on the left of the frame: a slim young man in a worn oversized cardigan, ripped jeans and battered sneakers, his face hidden by long messy blond hair, pulls a red padded bass drum bag off the seated man's head, revealing his blinking face, eyebrows raised, curious, not sad. No straight lines. Muted gouache texture, soft outlines.
PANEL 7 — Los del bar (agregado 2026-10-05)
Inside a small, ruined, dark bar in heaven. Hand painted 2D game cinematic frame, first person point of view of a man sitting on a wobbly wooden chair: at the bottom edge of the frame, his own knees in black suit trousers and his hands on them; at the left edge, a hand in a worn cardigan sleeve still holding the cloth sack that was just pulled off his head. In front of him, around a battered table with half empty glasses and a dusty bottle, four legendary rock musicians of the late sixties sit and stare at him in silence, half hidden in deep shadow, only the edges of their faces and clothes caught by a single dim bare bulb swinging above. From left to right: a man with a huge afro, a colorful headband and a psychedelic military jacket with gold braid, a left handed white electric guitar leaning against his chair, the sharpest and most solid of the four; a brooding man with a dark curly lion mane, bare chest under an open black leather jacket, leather trousers and a concho belt, slightly faded; a woman with long wild frizzy hair woven with feathers, small round tinted glasses, layers of beaded necklaces and wide bell sleeves, a bottle in her hand, slightly faded; a man with a blond bowl haircut and heavy bangs, a mod striped jacket and a silk scarf, a teardrop shaped guitar on his lap, almost completely transparent, the wall showing through him. They look tired and dimmed, legends running out of light. Grimy crumbling walls, cobwebbed bottles behind a crooked bar counter, faded rock posters, an electric guitar hanging on the wall. Low key lighting, deep cold blue-green shadows, one small warm pool of light from the bulb. No straight lines. Muted gouache texture, soft outlines.
```

## Versiones anteriores

### v8 · 2026-10-01 — 7 paneles, el palazo frente al bar

**Por qué se cae:** el autor rearmó la escena en 6 paneles: vuelve Poe y el palazo pasa mientras lo
escucha; el bar se ve derruido y Cristian sigue de largo; sale el panel de la entrada por la reja.


**De 8 paneles a 7.** Los paneles 1 a 4 son los de la v7, con el 3 todavía 🧪 en prueba (el Salón de
los Decapitados). Desde el 5 cambia:

- **5 — El bar sucio:** igual que antes, pero **sin la silueta en la puerta**. Ahora el captador
  llega por atrás, así que no puede estar adentro.
- **6 — El palazo:** nuevo. De costado, frente a la puerta del bar: Cristian se inclina a mirar y el
  roadie le baja el pie de micrófono en la cabeza, un instante antes del golpe.
- **7 — Adentro:** nuevo. El BAR 27 por dentro, en su estado 0: sucio, oscuro, con una lamparita
  colgando como única luz. Cristian sentado, con la funda de bombo en la cabeza, y Kurt al lado
  estirando la mano hacia la bolsa.

⚠️ **Kurt, panel 7: decisión pendiente.** `npc_kurt.md` (sección 9) deja abierto si los cinco del
BAR 27 son personas reales identificables, y eso **bloquea su arte**. El prompt usa la salida (c)
de esa ficha —"reales pero nunca nombrados ni con cara legible"—: no se lo nombra en el prompt, y la
cara queda tapada por el pelo y cortada por el cuadro. Si el autor elige otra salida, solo cambia
este panel.

⚠️ **El interior del BAR 27 no tiene diseño todavía** (en la idea figura como vacío total). Este panel
va a fijar su primera imagen, así que conviene mirarlo pensando en el escenario jugable.

- **Parámetros:** los prompts van sin `--ar`, `--chaos`, `--sref`, `--profile` ni `--v`.
- **Resultado:** — *todavía no generado*
- **Prompts sueltos:** `cin_intro_cielo/storyboard/mj_v8_prompts.txt`

```
PANEL 1 — La puerta
Heaven at dawn, above a sea of clouds. Hand painted 2D game cinematic frame, extreme wide shot, low angle, fisheye distortion. A towering, crooked golden wrought-iron gate made of curly bars like a fence, two tall hinged leaves, closed, leans toward the viewer, an arched golden sign over it reading "HEAVEN OF PREMATURE DEATHS". The clouds are hard jagged geometric blocks, no soft cotton. Bottom center, small and seen from behind, a man with messy shaggy dark brown hair, black suit, thin black tie, stands alone, no earbuds, head tilted back in wonder, staring up at the gate. Blinding warm golden light pours from behind the gate, one dominant light source, long hard triangular shadows toward the viewer. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 2 — Entra
At the golden gate of heaven. Hand painted 2D game cinematic frame, medium shot from behind, slightly low angle, fisheye distortion. Foreground, seen from behind and filling the lower half of the frame: a man with messy shaggy dark brown hair, black suit, thin black tie, standing on the threshold, leaning forward with curiosity. In front of him the tall ornate golden wrought-iron gate, made of curly bars like a fence, swings open on its own, its two hinged leaves slowly swinging inward away from him like ordinary double doors. Background, through the open gate: the first glimpse of a crowded, prosperous heavenly street, banners, bunting, cheerful dead people with small golden halos, crooked shop fronts, everything bathed in warm golden light. Jagged geometric clouds. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 3 — Salón de los Decapitados
The main street of heaven, a prosperous, crooked boulevard paved in golden cobblestones, with only a few small jagged clouds at the edges of the frame. Hand painted 2D game cinematic frame, medium wide shot, side view, fisheye distortion. On the left, a crooked rococo boutique with pastel pink and turquoise walls, gilded curls, a big sign reading "SALON OF THE BEHEADED" and a tiny golden guillotine as a weathervane on the roof; in the shop window, powdered wigs and fancy tricorn hats on stands. In front of it, a cheerful promoter, an 18th century footman in a powdered wig and a turquoise livery, holds his own smiling head in one hand and a thick stack of flyers in the other, shoving a flyer into the hand of a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, who walks past wide-eyed, eyebrows raised, surprised and curious. The flyer shows a drawing of a fancy hat and no text. Just a few elegant 18th century aristocrats with small golden halos stroll by, each carrying their own cheerful, chatting head under one arm. Clean cartoon necks, no blood, no gore. Plenty of open space on the street. Warm golden light from above, hard shadows. Saturated golden yellows, pastel pinks, turquoise, deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 4 — Gran Galería de Arte
The same main street of heaven. Hand painted 2D game cinematic frame, medium shot. A grand, crooked neoclassical art gallery facade with a sign reading "GRAND ART GALLERY", a velvet rope and a long queue of well dressed dead people with small golden halos. By the door, on an easel, a poster of a painting of sunflowers in thick swirling brushstrokes, and a small blank placard. A man with messy shaggy dark brown hair, stubble, black suit, thin black tie, stops in front of the placard, leaning in, eyebrows raised, eyes bright with curiosity, a small intrigued smile. No painter in sight. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep blues. No straight lines. Muted gouache texture, soft outlines.

PANEL 5 — El bar sucio
The far end of the main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. Everything around is bright and golden, except one building at the end of the street: a small dirty bar with grimy walls, a boarded window, cobwebs, peeling posters and a dead, unlit neon sign reading "BAR 27". It is the only dark, cold, empty spot in the whole street, in cold blue-green shadow, its door shut. Foreground, seen from behind and slightly to the side, a man with messy shaggy dark brown hair, black suit, thin black tie, stops short, eyebrows raised in surprise, peering curiously at the odd dark bar. Saturated golden yellows and fiery oranges around, cold teal around the bar. No straight lines. Muted gouache texture, soft outlines.

PANEL 6 — El palazo
In front of the dark, dirty, unlit "BAR 27" at the end of the golden street of heaven. Hand painted 2D game cinematic frame, medium shot, side view, slightly low angle. A man with messy shaggy dark brown hair, black suit, thin black tie, leans forward peering curiously at the bar's grimy door, completely unaware. Right behind him, a hulking hunched roadie with huge forearms, long greasy hair under a black beanie, a kind sheepish face, faded black band t-shirt, black jeans and a "STAFF" lanyard swings a red microphone stand like a club, frozen an instant before it bonks the man on the top of the head; a red padded bass drum bag hangs folded over the roadie's other forearm. Comic cartoon timing, no blood. Golden street light on one side, cold teal shadow of the bar on the other. Saturated golden yellows, fiery oranges, the red of the stand and the bag the most saturated color in the frame. No straight lines. Muted gouache texture, soft outlines.

PANEL 7 — Adentro
Inside a small, dirty, dark bar. Hand painted 2D game cinematic frame, medium shot, eye level, fisheye distortion. Grimy walls, cobwebs, dusty empty bottles behind a crooked bar counter, old faded rock posters peeling off, a single dim bare bulb swinging above as the only light source, everything else in cold blue-green shadow. Center: a man in a black suit and thin black tie sits slumped on a wobbly wooden chair, a red padded bass drum bag pulled over his head like a hood, his hands resting on his knees, just coming to. Standing next to him, partly cropped by the frame and with his face hidden by long messy blond hair: a slim young man in a worn oversized cardigan, ripped jeans and battered sneakers, reaching a hand toward the bag. No straight lines. Muted gouache texture, soft outlines.
```


### v7 · 2026-09-30 · 🧪 prueba — prueba del Salón de los Decapitados

**Por qué se cae:** el autor redujo la escena. Después de mirar el bar desde afuera, el palazo pasa
ahí mismo y se salta adentro del bar con Kurt. Se caen Poe (6), el palazo en la plaza (7) y el
arrastre de la bolsa (8). Los paneles 1 a 4 siguen en la v8.


**Igual que la v6, con otro departamento en el panel 3: el Salón de los Decapitados** (la Revolución
Francesa). Es **una prueba, a pedido del autor**: el Centro Celestial Automovilístico del guion
original (📗) no se descarta hasta ver cómo sale este panel. Si la prueba queda, hay que anotarlo como
decisión, y "Sena vs Villanova" deja de usarse.

- **El gag:** una boutique rococó que vende pelucas y sombreros; el promotor es un lacayo que sostiene
  su propia cabeza sonriente en una mano y los folletos en la otra, y los aristócratas pasean con la
  cabeza bajo el brazo, charlando. Línea del promotor (se graba aparte): *"¡Pase! ¡Pase! ¡Sombreros
  para llevar en la mano!"*.
- **Cuidado del tono:** cuellos limpios de dibujo animado, **sin sangre**. Humor negro sin
  consecuencia (R2), y sin rojo: el rojo saturado sigue reservado a la funda y el pie de micrófono.
  Paleta de pasteles rococó saturados (rosa, turquesa, dorado).
- **Personas reales:** ninguna identificable. Si después se quiere nombrar a alguien (María
  Antonieta, Robespierre), murieron en 1793-1794: van con su nombre.
- **Parámetros:** los prompts van sin `--ar`, `--chaos`, `--sref`, `--profile` ni `--v`.
- **Resultado:** — *todavía no generado*
- **Prompts sueltos:** `cin_intro_cielo/storyboard/mj_v7_prompts.txt`

```
PANEL 1 — La puerta
Heaven at dawn, above a sea of clouds. Hand painted 2D game cinematic frame, extreme wide shot, low angle, fisheye distortion. A towering, crooked golden wrought-iron gate made of curly bars like a fence, two tall hinged leaves, closed, leans toward the viewer, an arched golden sign over it reading "HEAVEN OF PREMATURE DEATHS". The clouds are hard jagged geometric blocks, no soft cotton. Bottom center, small and seen from behind, a man with messy shaggy dark brown hair, black suit, thin black tie, stands alone, no earbuds, head tilted back in wonder, staring up at the gate. Blinding warm golden light pours from behind the gate, one dominant light source, long hard triangular shadows toward the viewer. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 2 — Entra
At the golden gate of heaven. Hand painted 2D game cinematic frame, medium shot from behind, slightly low angle, fisheye distortion. Foreground, seen from behind and filling the lower half of the frame: a man with messy shaggy dark brown hair, black suit, thin black tie, standing on the threshold, leaning forward with curiosity. In front of him the tall ornate golden wrought-iron gate, made of curly bars like a fence, swings open on its own, its two hinged leaves slowly swinging inward away from him like ordinary double doors. Background, through the open gate: the first glimpse of a crowded, prosperous heavenly street, banners, bunting, cheerful dead people with small golden halos, crooked shop fronts, everything bathed in warm golden light. Jagged geometric clouds. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 3 — Salón de los Decapitados
The main street of heaven, a prosperous, crooked boulevard paved in golden cobblestones, with only a few small jagged clouds at the edges of the frame. Hand painted 2D game cinematic frame, medium wide shot, side view, fisheye distortion. On the left, a crooked rococo boutique with pastel pink and turquoise walls, gilded curls, a big sign reading "SALON OF THE BEHEADED" and a tiny golden guillotine as a weathervane on the roof; in the shop window, powdered wigs and fancy tricorn hats on stands. In front of it, a cheerful promoter, an 18th century footman in a powdered wig and a turquoise livery, holds his own smiling head in one hand and a thick stack of flyers in the other, shoving a flyer into the hand of a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, who walks past wide-eyed, eyebrows raised, surprised and curious. The flyer shows a drawing of a fancy hat and no text. Just a few elegant 18th century aristocrats with small golden halos stroll by, each carrying their own cheerful, chatting head under one arm. Clean cartoon necks, no blood, no gore. Plenty of open space on the street. Warm golden light from above, hard shadows. Saturated golden yellows, pastel pinks, turquoise, deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 4 — Gran Galería de Arte
The same main street of heaven. Hand painted 2D game cinematic frame, medium shot. A grand, crooked neoclassical art gallery facade with a sign reading "GRAND ART GALLERY", a velvet rope and a long queue of well dressed dead people with small golden halos. By the door, on an easel, a poster of a painting of sunflowers in thick swirling brushstrokes, and a small blank placard. A man with messy shaggy dark brown hair, stubble, black suit, thin black tie, stops in front of the placard, leaning in, eyebrows raised, eyes bright with curiosity, a small intrigued smile. No painter in sight. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep blues. No straight lines. Muted gouache texture, soft outlines.

PANEL 5 — El bar sucio
The far end of the main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. Everything around is bright, golden and crowded, except one building at the end of the street: a small dirty bar with grimy walls, a boarded window, cobwebs, peeling posters and a dead, unlit neon sign reading "BAR 27". It is the only dark, cold, empty spot in the whole street, in cold blue-green shadow. In its half open doorway, barely visible, a hulking hunched silhouette watches. Foreground, seen from behind and slightly to the side, a man with messy shaggy dark brown hair and a black suit stops short, eyebrows raised in surprise, peering curiously at the odd dark bar. Saturated golden yellows and fiery oranges around, cold teal inside the bar. No straight lines. Muted gouache texture, soft outlines.

PANEL 6 — Poe
A small crowded plaza on the main street of heaven. Hand painted 2D game cinematic frame, wide shot, low angle. On a crooked wooden platform, Edgar Allan Poe, pale, dark wavy hair, thick mustache, sad deep-set eyes, black 1840s frock coat and cravat, holds an open notebook and clears his throat with theatrical gravity; a raven perches on the edge of the platform. A big crowd of dead people with small golden halos gathers, spellbound. At the edge of the crowd, a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, joins in on tiptoe, eyes wide with curiosity, fascinated. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 7 — El palazo
The same plaza in heaven, among the crowd listening to a poet on a platform. Hand painted 2D game cinematic frame, medium shot from behind. Foreground: a man with messy shaggy dark brown hair, black suit, seen from behind, craning his neck to listen, fascinated, completely unaware. Looming right behind him: a hulking hunched roadie with huge forearms, long greasy hair under a black beanie, a kind sheepish face, faded black band t-shirt, black jeans, a fanny pack with rolls of gaffer tape and a "STAFF" lanyard. Over one forearm he smooths a big red padded bass drum bag like a waiter folding a tablecloth, and with the other hand he raises a red microphone stand like a club. The crowd around keeps looking at the poet. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, the red of the bag and the stand the most saturated color in the frame. No straight lines. Muted gouache texture, soft outlines.

PANEL 8 — La bolsa
The main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. The hulking hunched roadie with huge forearms, long greasy hair under a black beanie, faded black band t-shirt, black jeans and a "STAFF" lanyard, drags a bulging red padded bass drum bag along the ground toward the dark, dirty, unlit "BAR 27" at the far end of the street, a red microphone stand over his shoulder. In the background, the poet keeps reciting on his platform and the crowd applauds; nobody notices. Bright golden street, cold teal shadow around the bar. Saturated golden yellows, fiery oranges, bold red. No straight lines. Muted gouache texture, soft outlines.
```


### v6 · 2026-09-30 — panel 3 más despejado

**Por qué se cae:** el autor quiso probar otro departamento del cielo en el panel 3, en lugar del
automovilístico. El panel 3 de la v6 (despejado, con el auto plateado) sigue siendo la opción si la
prueba no convence.


**Igual que la v5, con el panel 3 más despejado.** Pocas nubes, solo unas chicas en los bordes, y
poca gente: unos pocos muertos paseando y la calle con aire. La calle pasa a ser de adoquines
dorados en vez de estar construida sobre nubes. Lo "próspero" lo cargan ahora las fachadas
(banderines, carteles, vidrieras), no la multitud. El auto de carrera pasa de rojo a plateado
y dorado: el rojo queda reservado a la funda y el pie de micrófono del captador.

- **Parámetros:** los prompts van sin `--ar`, `--chaos`, `--sref`, `--profile` ni `--v`.
- **Resultado:** — *todavía no generado*
- **Prompts sueltos:** `cin_intro_cielo/storyboard/mj_v6_prompts.txt`

```
PANEL 1 — La puerta
Heaven at dawn, above a sea of clouds. Hand painted 2D game cinematic frame, extreme wide shot, low angle, fisheye distortion. A towering, crooked golden wrought-iron gate made of curly bars like a fence, two tall hinged leaves, closed, leans toward the viewer, an arched golden sign over it reading "HEAVEN OF PREMATURE DEATHS". The clouds are hard jagged geometric blocks, no soft cotton. Bottom center, small and seen from behind, a man with messy shaggy dark brown hair, black suit, thin black tie, stands alone, no earbuds, head tilted back in wonder, staring up at the gate. Blinding warm golden light pours from behind the gate, one dominant light source, long hard triangular shadows toward the viewer. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 2 — Entra
At the golden gate of heaven. Hand painted 2D game cinematic frame, medium shot from behind, slightly low angle, fisheye distortion. Foreground, seen from behind and filling the lower half of the frame: a man with messy shaggy dark brown hair, black suit, thin black tie, standing on the threshold, leaning forward with curiosity. In front of him the tall ornate golden wrought-iron gate, made of curly bars like a fence, swings open on its own, its two hinged leaves slowly swinging inward away from him like ordinary double doors. Background, through the open gate: the first glimpse of a crowded, prosperous heavenly street, banners, bunting, cheerful dead people with small golden halos, crooked shop fronts, everything bathed in warm golden light. Jagged geometric clouds. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 3 — Centro Celestial Automovilístico
The main street of heaven, a prosperous, crooked boulevard paved in golden cobblestones, with only a few small jagged clouds at the edges of the frame. Hand painted 2D game cinematic frame, medium wide shot, side view, fisheye distortion. On the left, a flashy building with checkered racing flags, a gleaming vintage silver and gold race car on a pedestal and a big sign reading "CELESTIAL MOTOR RACING CENTER". A cheerful promoter in a striped racing blazer and a cap, holding a thick stack of flyers, shoves a flyer into the hand of a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, who walks past wide-eyed, eyebrows raised, surprised and curious, looking all around him. The flyer shows two vintage race cars and no text. Just a few cheerful dead people with small golden halos strolling by, plenty of open space on the street. Bunting, banners and shop windows on the facades. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, bold primaries. No straight lines. Muted gouache texture, soft outlines.

PANEL 4 — Gran Galería de Arte
The same main street of heaven. Hand painted 2D game cinematic frame, medium shot. A grand, crooked neoclassical art gallery facade with a sign reading "GRAND ART GALLERY", a velvet rope and a long queue of well dressed dead people with small golden halos. By the door, on an easel, a poster of a painting of sunflowers in thick swirling brushstrokes, and a small blank placard. A man with messy shaggy dark brown hair, stubble, black suit, thin black tie, stops in front of the placard, leaning in, eyebrows raised, eyes bright with curiosity, a small intrigued smile. No painter in sight. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep blues. No straight lines. Muted gouache texture, soft outlines.

PANEL 5 — El bar sucio
The far end of the main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. Everything around is bright, golden and crowded, except one building at the end of the street: a small dirty bar with grimy walls, a boarded window, cobwebs, peeling posters and a dead, unlit neon sign reading "BAR 27". It is the only dark, cold, empty spot in the whole street, in cold blue-green shadow. In its half open doorway, barely visible, a hulking hunched silhouette watches. Foreground, seen from behind and slightly to the side, a man with messy shaggy dark brown hair and a black suit stops short, eyebrows raised in surprise, peering curiously at the odd dark bar. Saturated golden yellows and fiery oranges around, cold teal inside the bar. No straight lines. Muted gouache texture, soft outlines.

PANEL 6 — Poe
A small crowded plaza on the main street of heaven. Hand painted 2D game cinematic frame, wide shot, low angle. On a crooked wooden platform, Edgar Allan Poe, pale, dark wavy hair, thick mustache, sad deep-set eyes, black 1840s frock coat and cravat, holds an open notebook and clears his throat with theatrical gravity; a raven perches on the edge of the platform. A big crowd of dead people with small golden halos gathers, spellbound. At the edge of the crowd, a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, joins in on tiptoe, eyes wide with curiosity, fascinated. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 7 — El palazo
The same plaza in heaven, among the crowd listening to a poet on a platform. Hand painted 2D game cinematic frame, medium shot from behind. Foreground: a man with messy shaggy dark brown hair, black suit, seen from behind, craning his neck to listen, fascinated, completely unaware. Looming right behind him: a hulking hunched roadie with huge forearms, long greasy hair under a black beanie, a kind sheepish face, faded black band t-shirt, black jeans, a fanny pack with rolls of gaffer tape and a "STAFF" lanyard. Over one forearm he smooths a big red padded bass drum bag like a waiter folding a tablecloth, and with the other hand he raises a red microphone stand like a club. The crowd around keeps looking at the poet. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, the red of the bag and the stand the most saturated color in the frame. No straight lines. Muted gouache texture, soft outlines.

PANEL 8 — La bolsa
The main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. The hulking hunched roadie with huge forearms, long greasy hair under a black beanie, faded black band t-shirt, black jeans and a "STAFF" lanyard, drags a bulging red padded bass drum bag along the ground toward the dark, dirty, unlit "BAR 27" at the far end of the street, a red microphone stand over his shoulder. In the background, the poet keeps reciting on his platform and the crowd applauds; nobody notices. Bright golden street, cold teal shadow around the bar. Saturated golden yellows, fiery oranges, bold red. No straight lines. Muted gouache texture, soft outlines.
```


### v5 · 2026-09-30 — sin auriculares

**Por qué se cae:** en el panel 3 había demasiadas nubes y demasiada gente. El autor lo quiere más
despejado.


**Igual que la v4, sin auriculares.** Desde que llega al cielo, **Cristian ya no tiene auriculares**
(decisión del autor): se sacaron de los paneles 1 a 7, y en el 8 se cae el guiño del cable asomando
por la funda. La cara sigue la regla de la v4: **neutra o curiosa, nunca triste ni cansada.**

- **Parámetros:** los prompts van sin `--ar`, `--chaos`, `--sref`, `--profile` ni `--v`.
- **Resultado:** — *todavía no generado*
- **Prompts sueltos:** `cin_intro_cielo/storyboard/mj_v5_prompts.txt`
- ⚠️ La hoja `tocho-oficinista-sheet.png` lo dibuja con auriculares y cara de cansado; si se adjunta
  como referencia, puede devolverle las dos cosas.

```
PANEL 1 — La puerta
Heaven at dawn, above a sea of clouds. Hand painted 2D game cinematic frame, extreme wide shot, low angle, fisheye distortion. A towering, crooked golden wrought-iron gate made of curly bars like a fence, two tall hinged leaves, closed, leans toward the viewer, an arched golden sign over it reading "HEAVEN OF PREMATURE DEATHS". The clouds are hard jagged geometric blocks, no soft cotton. Bottom center, small and seen from behind, a man with messy shaggy dark brown hair, black suit, thin black tie, stands alone, no earbuds, head tilted back in wonder, staring up at the gate. Blinding warm golden light pours from behind the gate, one dominant light source, long hard triangular shadows toward the viewer. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 2 — Entra
At the golden gate of heaven. Hand painted 2D game cinematic frame, medium shot from behind, slightly low angle, fisheye distortion. Foreground, seen from behind and filling the lower half of the frame: a man with messy shaggy dark brown hair, black suit, thin black tie, standing on the threshold, leaning forward with curiosity. In front of him the tall ornate golden wrought-iron gate, made of curly bars like a fence, swings open on its own, its two hinged leaves slowly swinging inward away from him like ordinary double doors. Background, through the open gate: the first glimpse of a crowded, prosperous heavenly street, banners, bunting, cheerful dead people with small golden halos, crooked shop fronts, everything bathed in warm golden light. Jagged geometric clouds. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 3 — Centro Celestial Automovilístico
The main street of heaven, a crowded, prosperous, crooked boulevard built on clouds. Hand painted 2D game cinematic frame, medium wide shot, side view, fisheye distortion. On the left, a flashy building with checkered racing flags, a vintage red race car on a pedestal and a big sign reading "CELESTIAL MOTOR RACING CENTER". A cheerful promoter in a striped racing blazer and a cap, holding a thick stack of flyers, shoves a flyer into the hand of a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, who walks past wide-eyed, eyebrows raised, surprised and curious, looking all around him. The flyer shows two vintage race cars and no text. Busy crowd of cheerful dead people with small golden halos, bunting, banners, shop windows, stuff everywhere. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, bold primaries. No straight lines. Muted gouache texture, soft outlines.

PANEL 4 — Gran Galería de Arte
The same main street of heaven. Hand painted 2D game cinematic frame, medium shot. A grand, crooked neoclassical art gallery facade with a sign reading "GRAND ART GALLERY", a velvet rope and a long queue of well dressed dead people with small golden halos. By the door, on an easel, a poster of a painting of sunflowers in thick swirling brushstrokes, and a small blank placard. A man with messy shaggy dark brown hair, stubble, black suit, thin black tie, stops in front of the placard, leaning in, eyebrows raised, eyes bright with curiosity, a small intrigued smile. No painter in sight. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep blues. No straight lines. Muted gouache texture, soft outlines.

PANEL 5 — El bar sucio
The far end of the main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. Everything around is bright, golden and crowded, except one building at the end of the street: a small dirty bar with grimy walls, a boarded window, cobwebs, peeling posters and a dead, unlit neon sign reading "BAR 27". It is the only dark, cold, empty spot in the whole street, in cold blue-green shadow. In its half open doorway, barely visible, a hulking hunched silhouette watches. Foreground, seen from behind and slightly to the side, a man with messy shaggy dark brown hair and a black suit stops short, eyebrows raised in surprise, peering curiously at the odd dark bar. Saturated golden yellows and fiery oranges around, cold teal inside the bar. No straight lines. Muted gouache texture, soft outlines.

PANEL 6 — Poe
A small crowded plaza on the main street of heaven. Hand painted 2D game cinematic frame, wide shot, low angle. On a crooked wooden platform, Edgar Allan Poe, pale, dark wavy hair, thick mustache, sad deep-set eyes, black 1840s frock coat and cravat, holds an open notebook and clears his throat with theatrical gravity; a raven perches on the edge of the platform. A big crowd of dead people with small golden halos gathers, spellbound. At the edge of the crowd, a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, joins in on tiptoe, eyes wide with curiosity, fascinated. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 7 — El palazo
The same plaza in heaven, among the crowd listening to a poet on a platform. Hand painted 2D game cinematic frame, medium shot from behind. Foreground: a man with messy shaggy dark brown hair, black suit, seen from behind, craning his neck to listen, fascinated, completely unaware. Looming right behind him: a hulking hunched roadie with huge forearms, long greasy hair under a black beanie, a kind sheepish face, faded black band t-shirt, black jeans, a fanny pack with rolls of gaffer tape and a "STAFF" lanyard. Over one forearm he smooths a big red padded bass drum bag like a waiter folding a tablecloth, and with the other hand he raises a red microphone stand like a club. The crowd around keeps looking at the poet. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, the red of the bag and the stand the most saturated color in the frame. No straight lines. Muted gouache texture, soft outlines.

PANEL 8 — La bolsa
The main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. The hulking hunched roadie with huge forearms, long greasy hair under a black beanie, faded black band t-shirt, black jeans and a "STAFF" lanyard, drags a bulging red padded bass drum bag along the ground toward the dark, dirty, unlit "BAR 27" at the far end of the street, a red microphone stand over his shoulder. In the background, the poet keeps reciting on his platform and the crowd applauds; nobody notices. Bright golden street, cold teal shadow around the bar. Saturated golden yellows, fiery oranges, bold red. No straight lines. Muted gouache texture, soft outlines.
```


### v4 · 2026-09-30 — cara de sorpresa y curiosidad

**Por qué se cae:** seguía con los auriculares colgando del cuello. El autor decidió que desde que
entra al cielo ya no los tiene.


**Igual que la v3, con la cara de Cristian corregida.** En el cielo, Cristian está **sorprendido y
curioso**, nunca triste ni cansado. Se sacó el *"tired man"* que arrastraba de la parte 1 y cada
panel dice qué cara pone: la cabeza hacia atrás, maravillado, frente a la reja (1); se inclina hacia
adelante, curioso, en el umbral (2); mira todo con los ojos muy abiertos y las cejas levantadas (3);
una sonrisita intrigada frente a la galería (4); frena de golpe, sorprendido, mirando con curiosidad
el bar raro (5); en puntas de pie, fascinado, con Poe (6); estira el cuello para escuchar (7).

- **Parámetros:** desde esta versión, **los prompts van sin `--ar`, `--chaos`, `--sref`, `--profile`
  ni `--v`**, por pedido del autor: los configura él en Midjourney.
- **Resultado:** — *todavía no generado*
- **Prompts sueltos:** `cin_intro_cielo/storyboard/mj_v4_prompts.txt`

```
PANEL 1 — La puerta
Heaven at dawn, above a sea of clouds. Hand painted 2D game cinematic frame, extreme wide shot, low angle, fisheye distortion. A towering, crooked golden wrought-iron gate made of curly bars like a fence, two tall hinged leaves, closed, leans toward the viewer, an arched golden sign over it reading "HEAVEN OF PREMATURE DEATHS". The clouds are hard jagged geometric blocks, no soft cotton. Bottom center, small and seen from behind, a man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, stands alone, head tilted back in wonder, staring up at the gate. Blinding warm golden light pours from behind the gate, one dominant light source, long hard triangular shadows toward the viewer. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 2 — Entra
At the golden gate of heaven. Hand painted 2D game cinematic frame, medium shot from behind, slightly low angle, fisheye distortion. Foreground, seen from behind and filling the lower half of the frame: a man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, standing on the threshold, leaning forward with curiosity. In front of him the tall ornate golden wrought-iron gate, made of curly bars like a fence, swings open on its own, its two hinged leaves slowly swinging inward away from him like ordinary double doors. Background, through the open gate: the first glimpse of a crowded, prosperous heavenly street, banners, bunting, cheerful dead people with small golden halos, crooked shop fronts, everything bathed in warm golden light. Jagged geometric clouds. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 3 — Centro Celestial Automovilístico
The main street of heaven, a crowded, prosperous, crooked boulevard built on clouds. Hand painted 2D game cinematic frame, medium wide shot, side view, fisheye distortion. On the left, a flashy building with checkered racing flags, a vintage red race car on a pedestal and a big sign reading "CELESTIAL MOTOR RACING CENTER". A cheerful promoter in a striped racing blazer and a cap, holding a thick stack of flyers, shoves a flyer into the hand of a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, white wired earbuds hanging from his neck, who walks past wide-eyed, eyebrows raised, surprised and curious, looking all around him. The flyer shows two vintage race cars and no text. Busy crowd of cheerful dead people with small golden halos, bunting, banners, shop windows, stuff everywhere. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, bold primaries. No straight lines. Muted gouache texture, soft outlines.

PANEL 4 — Gran Galería de Arte
The same main street of heaven. Hand painted 2D game cinematic frame, medium shot. A grand, crooked neoclassical art gallery facade with a sign reading "GRAND ART GALLERY", a velvet rope and a long queue of well dressed dead people with small golden halos. By the door, on an easel, a poster of a painting of sunflowers in thick swirling brushstrokes, and a small blank placard. A man with messy shaggy dark brown hair, stubble, black suit, thin black tie, white wired earbuds hanging from his neck, stops in front of the placard, leaning in, eyebrows raised, eyes bright with curiosity, a small intrigued smile. No painter in sight. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep blues. No straight lines. Muted gouache texture, soft outlines.

PANEL 5 — El bar sucio
The far end of the main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. Everything around is bright, golden and crowded, except one building at the end of the street: a small dirty bar with grimy walls, a boarded window, cobwebs, peeling posters and a dead, unlit neon sign reading "BAR 27". It is the only dark, cold, empty spot in the whole street, in cold blue-green shadow. In its half open doorway, barely visible, a hulking hunched silhouette watches. Foreground, seen from behind and slightly to the side, a man with messy shaggy dark brown hair and a black suit stops short, eyebrows raised in surprise, peering curiously at the odd dark bar. Saturated golden yellows and fiery oranges around, cold teal inside the bar. No straight lines. Muted gouache texture, soft outlines.

PANEL 6 — Poe
A small crowded plaza on the main street of heaven. Hand painted 2D game cinematic frame, wide shot, low angle. On a crooked wooden platform, Edgar Allan Poe, pale, dark wavy hair, thick mustache, sad deep-set eyes, black 1840s frock coat and cravat, holds an open notebook and clears his throat with theatrical gravity; a raven perches on the edge of the platform. A big crowd of dead people with small golden halos gathers, spellbound. At the edge of the crowd, a man with messy shaggy dark brown hair, stubble, black suit, thin black tie, white wired earbuds hanging from his neck, joins in on tiptoe, eyes wide with curiosity, fascinated. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep violets. No straight lines. Muted gouache texture, soft outlines.

PANEL 7 — El palazo
The same plaza in heaven, among the crowd listening to a poet on a platform. Hand painted 2D game cinematic frame, medium shot from behind. Foreground: a man with messy shaggy dark brown hair, black suit, seen from behind, craning his neck to listen, fascinated, completely unaware. Looming right behind him: a hulking hunched roadie with huge forearms, long greasy hair under a black beanie, a kind sheepish face, faded black band t-shirt, black jeans, a fanny pack with rolls of gaffer tape and a "STAFF" lanyard. Over one forearm he smooths a big red padded bass drum bag like a waiter folding a tablecloth, and with the other hand he raises a red microphone stand like a club. The crowd around keeps looking at the poet. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, the red of the bag and the stand the most saturated color in the frame. No straight lines. Muted gouache texture, soft outlines.

PANEL 8 — La bolsa
The main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. The hulking hunched roadie with huge forearms, long greasy hair under a black beanie, faded black band t-shirt, black jeans and a "STAFF" lanyard, drags a bulging red padded bass drum bag along the ground toward the dark, dirty, unlit "BAR 27" at the far end of the street, a red microphone stand over his shoulder. A white earbud cable trails out of the bag's zipper. In the background, the poet keeps reciting on his platform and the crowd applauds; nobody notices. Bright golden street, cold teal shadow around the bar. Saturated golden yellows, fiery oranges, bold red. No straight lines. Muted gouache texture, soft outlines.
```


### v3 · 2026-09-30 — la puerta es una reja

**Por qué se cae:** Cristian arrastraba el *"tired man"* de la parte 1, y el 3 y el 5 lo pedían
*bewildered* y *uneasy*. El autor quiere que en el cielo tenga cara de sorpresa y curiosidad, no de
tristeza.


**Igual que la v2, con la puerta corregida.** La puerta del cielo es **una reja** de hierro dorado,
de barrotes con volutas, con dos hojas con bisagras que **se abren como puertas comunes**, girando
hacia adentro. No se deslizan hacia los costados como la de un supermercado. Cambian los paneles 1
(la reja cerrada) y 2 (la reja abriéndose sola).

- **Herramienta y parámetros:** los de la v1.
- **Resultado:** — *todavía no generado*
- **Prompts sueltos:** `cin_intro_cielo/storyboard/mj_v3_prompts.txt`

```
PANEL 1 — La puerta
Heaven at dawn, above a sea of clouds. Hand painted 2D game cinematic frame, extreme wide shot, low angle, fisheye distortion. A towering, crooked golden wrought-iron gate made of curly bars like a fence, two tall hinged leaves, closed, leans toward the viewer, an arched golden sign over it reading "HEAVEN OF PREMATURE DEATHS". The clouds are hard jagged geometric blocks, no soft cotton. Bottom center, small and seen from behind, a man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, stands alone staring up at the gate. Blinding warm golden light pours from behind the gate, one dominant light source, long hard triangular shadows toward the viewer. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 2 — Entra
At the golden gate of heaven. Hand painted 2D game cinematic frame, medium shot from behind, slightly low angle, fisheye distortion. Foreground, seen from behind and filling the lower half of the frame: a man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, standing on the threshold. In front of him the tall ornate golden wrought-iron gate, made of curly bars like a fence, swings open on its own, its two hinged leaves slowly swinging inward away from him like ordinary double doors. Background, through the open gate: the first glimpse of a crowded, prosperous heavenly street, banners, bunting, cheerful dead people with small golden halos, crooked shop fronts, everything bathed in warm golden light. Jagged geometric clouds. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 3 — Centro Celestial Automovilístico
The main street of heaven, a crowded, prosperous, crooked boulevard built on clouds. Hand painted 2D game cinematic frame, medium wide shot, side view, fisheye distortion. On the left, a flashy building with checkered racing flags, a vintage red race car on a pedestal and a big sign reading "CELESTIAL MOTOR RACING CENTER". A cheerful promoter in a striped racing blazer and a cap, holding a thick stack of flyers, shoves a flyer into the hand of a tired man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, who walks past bewildered. The flyer shows two vintage race cars and no text. Busy crowd of cheerful dead people with small golden halos, bunting, banners, shop windows, stuff everywhere. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, bold primaries. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 4 — Gran Galería de Arte
The same main street of heaven. Hand painted 2D game cinematic frame, medium shot. A grand, crooked neoclassical art gallery facade with a sign reading "GRAND ART GALLERY", a velvet rope and a long queue of well dressed dead people with small golden halos. By the door, on an easel, a poster of a painting of sunflowers in thick swirling brushstrokes, and a small blank placard. A tired man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, stops in front of the placard, leaning in, genuinely interested for the first time. No painter in sight. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep blues. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 5 — El bar sucio
The far end of the main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. Everything around is bright, golden and crowded, except one building at the end of the street: a small dirty bar with grimy walls, a boarded window, cobwebs, peeling posters and a dead, unlit neon sign reading "BAR 27". It is the only dark, cold, empty spot in the whole street, in cold blue-green shadow. In its half open doorway, barely visible, a hulking hunched silhouette watches. Foreground, seen from behind and slightly to the side, a tired man with messy shaggy dark brown hair and a black suit leans back, uneasy. Saturated golden yellows and fiery oranges around, cold teal inside the bar. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 6 — Poe
A small crowded plaza on the main street of heaven. Hand painted 2D game cinematic frame, wide shot, low angle. On a crooked wooden platform, Edgar Allan Poe, pale, dark wavy hair, thick mustache, sad deep-set eyes, black 1840s frock coat and cravat, holds an open notebook and clears his throat with theatrical gravity; a raven perches on the edge of the platform. A big crowd of dead people with small golden halos gathers, spellbound. At the edge of the crowd, a tired man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, joins in, curious. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep violets. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 7 — El palazo
The same plaza in heaven, among the crowd listening to a poet on a platform. Hand painted 2D game cinematic frame, medium shot from behind. Foreground: a tired man with messy shaggy dark brown hair, black suit, seen from behind, listening, completely unaware. Looming right behind him: a hulking hunched roadie with huge forearms, long greasy hair under a black beanie, a kind sheepish face, faded black band t-shirt, black jeans, a fanny pack with rolls of gaffer tape and a "STAFF" lanyard. Over one forearm he smooths a big red padded bass drum bag like a waiter folding a tablecloth, and with the other hand he raises a red microphone stand like a club. The crowd around keeps looking at the poet. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, the red of the bag and the stand the most saturated color in the frame. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 8 — La bolsa
The main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. The hulking hunched roadie with huge forearms, long greasy hair under a black beanie, faded black band t-shirt, black jeans and a "STAFF" lanyard, drags a bulging red padded bass drum bag along the ground toward the dark, dirty, unlit "BAR 27" at the far end of the street, a red microphone stand over his shoulder. A white earbud cable trails out of the bag's zipper. In the background, the poet keeps reciting on his platform and the crowd applauds; nobody notices. Bright golden street, cold teal shadow around the bar. Saturated golden yellows, fiery oranges, bold red. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2
```


### v2 · 2026-09-30 — panel 2 desde atrás, con la calle de fondo

**Por qué se cae:** el prompt describía la puerta como una de supermercado, que se desliza hacia los
costados. El autor la quiere tipo reja, con hojas que se abren como puertas comunes.


**Igual que la v1, con el panel 2 nuevo.** El 2 deja de ser un primer plano de su cara frente a la
misma puerta y pasa a ser **la entrada**: Cristian de espaldas, en el umbral, la puerta abriéndose
sola a los lados y, de fondo, el primer vistazo de la calle del cielo. Así el 1 cuenta "¿dónde
estoy?" (puerta cerrada, nubes, el cartel) y el 2 cuenta "entro" (puerta abierta, la calle). La
línea *"parece que sucedió algo serio"* va sobre el panel 1.

- **Herramienta y parámetros:** los de la v1.
- **Resultado:** — *todavía no generado*
- **Prompts sueltos:** `cin_intro_cielo/storyboard/mj_v2_prompts.txt`
- Siguen vigentes todas las decisiones de la v1: el roadie sin aprobar, los carteles, Van Gogh que
  no se ve, Cristian sin maletín y la luz.

```
PANEL 1 — La puerta
Heaven at dawn, above a sea of clouds. Hand painted 2D game cinematic frame, extreme wide shot, low angle, fisheye distortion. A towering, crooked golden gate with ornate bars leans toward the viewer, an arched golden sign over it reading "HEAVEN OF PREMATURE DEATHS". The clouds are hard jagged geometric blocks, no soft cotton. Bottom center, small and seen from behind, a man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, stands alone staring up at the gate. Blinding warm golden light pours from behind the gate, one dominant light source, long hard triangular shadows toward the viewer. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 2 — Entra
Just inside the golden gate of heaven. Hand painted 2D game cinematic frame, medium shot from behind, slightly low angle, fisheye distortion. Foreground, seen from behind and filling the lower half of the frame: a man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, standing on the threshold as the ornate crooked golden gate slides open on its own like an automatic supermarket door, its two leaves framing him on each side. Background, through the open gate: the first glimpse of a crowded, prosperous heavenly street, banners, bunting, cheerful dead people with small golden halos, crooked shop fronts, everything bathed in warm golden light. Jagged geometric clouds. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 3 — Centro Celestial Automovilístico
The main street of heaven, a crowded, prosperous, crooked boulevard built on clouds. Hand painted 2D game cinematic frame, medium wide shot, side view, fisheye distortion. On the left, a flashy building with checkered racing flags, a vintage red race car on a pedestal and a big sign reading "CELESTIAL MOTOR RACING CENTER". A cheerful promoter in a striped racing blazer and a cap, holding a thick stack of flyers, shoves a flyer into the hand of a tired man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, who walks past bewildered. The flyer shows two vintage race cars and no text. Busy crowd of cheerful dead people with small golden halos, bunting, banners, shop windows, stuff everywhere. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, bold primaries. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 4 — Gran Galería de Arte
The same main street of heaven. Hand painted 2D game cinematic frame, medium shot. A grand, crooked neoclassical art gallery facade with a sign reading "GRAND ART GALLERY", a velvet rope and a long queue of well dressed dead people with small golden halos. By the door, on an easel, a poster of a painting of sunflowers in thick swirling brushstrokes, and a small blank placard. A tired man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, stops in front of the placard, leaning in, genuinely interested for the first time. No painter in sight. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep blues. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 5 — El bar sucio
The far end of the main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. Everything around is bright, golden and crowded, except one building at the end of the street: a small dirty bar with grimy walls, a boarded window, cobwebs, peeling posters and a dead, unlit neon sign reading "BAR 27". It is the only dark, cold, empty spot in the whole street, in cold blue-green shadow. In its half open doorway, barely visible, a hulking hunched silhouette watches. Foreground, seen from behind and slightly to the side, a tired man with messy shaggy dark brown hair and a black suit leans back, uneasy. Saturated golden yellows and fiery oranges around, cold teal inside the bar. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 6 — Poe
A small crowded plaza on the main street of heaven. Hand painted 2D game cinematic frame, wide shot, low angle. On a crooked wooden platform, Edgar Allan Poe, pale, dark wavy hair, thick mustache, sad deep-set eyes, black 1840s frock coat and cravat, holds an open notebook and clears his throat with theatrical gravity; a raven perches on the edge of the platform. A big crowd of dead people with small golden halos gathers, spellbound. At the edge of the crowd, a tired man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, joins in, curious. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep violets. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 7 — El palazo
The same plaza in heaven, among the crowd listening to a poet on a platform. Hand painted 2D game cinematic frame, medium shot from behind. Foreground: a tired man with messy shaggy dark brown hair, black suit, seen from behind, listening, completely unaware. Looming right behind him: a hulking hunched roadie with huge forearms, long greasy hair under a black beanie, a kind sheepish face, faded black band t-shirt, black jeans, a fanny pack with rolls of gaffer tape and a "STAFF" lanyard. Over one forearm he smooths a big red padded bass drum bag like a waiter folding a tablecloth, and with the other hand he raises a red microphone stand like a club. The crowd around keeps looking at the poet. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, the red of the bag and the stand the most saturated color in the frame. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 8 — La bolsa
The main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. The hulking hunched roadie with huge forearms, long greasy hair under a black beanie, faded black band t-shirt, black jeans and a "STAFF" lanyard, drags a bulging red padded bass drum bag along the ground toward the dark, dirty, unlit "BAR 27" at the far end of the street, a red microphone stand over his shoulder. A white earbud cable trails out of the bag's zipper. In the background, the poet keeps reciting on his platform and the crowd applauds; nobody notices. Bright golden street, cold teal shadow around the bar. Saturated golden yellows, fiery oranges, bold red. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2
```


### v1 · 2026-09-30 — primera versión, 8 paneles

**Por qué se cae:** el autor notó que los paneles 1 y 2 eran casi iguales: el mismo lugar, la misma
luz, la misma puerta y Cristian quieto mirando hacia arriba. El panel 2 pasa a ser la entrada, visto
desde atrás, con la calle de fondo.


- **Herramienta:** Midjourney V8.2 (web), con los parámetros de la parte 1 (los del playón):
  `--ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2`
- **Resultado:** — *todavía no generado*. Los paneles elegidos van a `cin_intro_cielo/` como
  `panel-1.png` … `panel-8.png`, en orden narrativo.
- **Prompts sueltos:** `cin_intro_cielo/storyboard/mj_v1_prompts.txt`
- **Referencias:** `tocho-oficinista-sheet.png` en los paneles 1 a 7. El captador no tiene hoja: se
  genera primero el 7 y el elegido va como image prompt del 8.

**Decisiones de esta versión:**
- ⚠️ **El captador usa la propuesta del roadie, que el autor todavía no aprobó.** Es el plomo del BAR
  27; la barra es un **pie de micrófono** y la bolsa, una **funda de bombo**, los dos en el rojo de
  rock. Si se cambia el diseño, solo se tocan los paneles 7 y 8, porque en el 5 es una silueta.
- **Carteles generados en inglés:** "HEAVEN OF PREMATURE DEATHS", "CELESTIAL MOTOR RACING CENTER",
  "GRAND ART GALLERY", "BAR 27". **El folleto y el cartelito de Van Gogh van en blanco** y el texto
  se pone en edición: es texto chico y largo, y los generadores lo escriben mal.
- **Cristian sin maletín:** lo perdió en el choque.
- **Van Gogh no se ve:** en la puerta de la galería hay un póster de girasoles.
- **Un guiño en el 8:** el cable blanco de los auriculares asoma por el cierre de la funda.
- **Luz:** en el cielo, una sola fuente dorada desde arriba, cálida y saturada. El BAR 27 es el único
  lugar en sombra fría verde azulada: el contraste acumulado ↔ vacío de la Guía de arte.

```
PANEL 1 — La puerta
Heaven at dawn, above a sea of clouds. Hand painted 2D game cinematic frame, extreme wide shot, low angle, fisheye distortion. A towering, crooked golden gate with ornate bars leans toward the viewer, an arched golden sign over it reading "HEAVEN OF PREMATURE DEATHS". The clouds are hard jagged geometric blocks, no soft cotton. Bottom center, small and seen from behind, a man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, stands alone staring up at the gate. Blinding warm golden light pours from behind the gate, one dominant light source, long hard triangular shadows toward the viewer. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 2 — Parece que sucedió algo serio
In front of a golden gate in heaven. Hand painted 2D game cinematic frame, low angle medium close-up. A tired man with messy shaggy dark brown hair, stubble, dark circles under his eyes, black suit, white shirt, thin black tie, white wired earbuds hanging from his neck, looks up with one eyebrow raised, puzzled, reading a sign above him out of frame. Behind him the ornate golden gate slides open on its own like an automatic supermarket door, warm golden light spilling through the gap onto his face. Jagged geometric clouds. Saturated golden yellows, fiery oranges and deep violets. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 3 — Centro Celestial Automovilístico
The main street of heaven, a crowded, prosperous, crooked boulevard built on clouds. Hand painted 2D game cinematic frame, medium wide shot, side view, fisheye distortion. On the left, a flashy building with checkered racing flags, a vintage red race car on a pedestal and a big sign reading "CELESTIAL MOTOR RACING CENTER". A cheerful promoter in a striped racing blazer and a cap, holding a thick stack of flyers, shoves a flyer into the hand of a tired man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, who walks past bewildered. The flyer shows two vintage race cars and no text. Busy crowd of cheerful dead people with small golden halos, bunting, banners, shop windows, stuff everywhere. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, bold primaries. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 4 — Gran Galería de Arte
The same main street of heaven. Hand painted 2D game cinematic frame, medium shot. A grand, crooked neoclassical art gallery facade with a sign reading "GRAND ART GALLERY", a velvet rope and a long queue of well dressed dead people with small golden halos. By the door, on an easel, a poster of a painting of sunflowers in thick swirling brushstrokes, and a small blank placard. A tired man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, stops in front of the placard, leaning in, genuinely interested for the first time. No painter in sight. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep blues. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 5 — El bar sucio
The far end of the main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. Everything around is bright, golden and crowded, except one building at the end of the street: a small dirty bar with grimy walls, a boarded window, cobwebs, peeling posters and a dead, unlit neon sign reading "BAR 27". It is the only dark, cold, empty spot in the whole street, in cold blue-green shadow. In its half open doorway, barely visible, a hulking hunched silhouette watches. Foreground, seen from behind and slightly to the side, a tired man with messy shaggy dark brown hair and a black suit leans back, uneasy. Saturated golden yellows and fiery oranges around, cold teal inside the bar. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 6 — Poe
A small crowded plaza on the main street of heaven. Hand painted 2D game cinematic frame, wide shot, low angle. On a crooked wooden platform, Edgar Allan Poe, pale, dark wavy hair, thick mustache, sad deep-set eyes, black 1840s frock coat and cravat, holds an open notebook and clears his throat with theatrical gravity; a raven perches on the edge of the platform. A big crowd of dead people with small golden halos gathers, spellbound. At the edge of the crowd, a tired man with messy shaggy dark brown hair, black suit, thin black tie, white wired earbuds hanging from his neck, joins in, curious. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, deep violets. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 7 — El palazo
The same plaza in heaven, among the crowd listening to a poet on a platform. Hand painted 2D game cinematic frame, medium shot from behind. Foreground: a tired man with messy shaggy dark brown hair, black suit, seen from behind, listening, completely unaware. Looming right behind him: a hulking hunched roadie with huge forearms, long greasy hair under a black beanie, a kind sheepish face, faded black band t-shirt, black jeans, a fanny pack with rolls of gaffer tape and a "STAFF" lanyard. Over one forearm he smooths a big red padded bass drum bag like a waiter folding a tablecloth, and with the other hand he raises a red microphone stand like a club. The crowd around keeps looking at the poet. Warm golden light from above, hard shadows. Saturated golden yellows, fiery oranges, the red of the bag and the stand the most saturated color in the frame. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2

PANEL 8 — La bolsa
The main street of heaven. Hand painted 2D game cinematic frame, wide shot, fisheye distortion. The hulking hunched roadie with huge forearms, long greasy hair under a black beanie, faded black band t-shirt, black jeans and a "STAFF" lanyard, drags a bulging red padded bass drum bag along the ground toward the dark, dirty, unlit "BAR 27" at the far end of the street, a red microphone stand over his shoulder. A white earbud cable trails out of the bag's zipper. In the background, the poet keeps reciting on his platform and the crowd applauds; nobody notices. Bright golden street, cold teal shadow around the bar. Saturated golden yellows, fiery oranges, bold red. No straight lines. Muted gouache texture, soft outlines. --ar 16:9 --chaos 5 --sref https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2
```



---

# Video

## Prompt de video vigente — v2 · 2026-10-05

- **Estado:** ◐ **pendiente** — para generar a mano en Google Flow (Veo 3.1 · Frames to Video · 16:9)
- **Cambio respecto de la v1:** las tomas 1 a 5 son iguales. La **6** termina en un acercamiento a los
  ojos de Cristian, y se suma la **7**: la cámara pasa a ser sus ojos, que se abren, parpadean, ven
  borroso y terminan enfocando a los cuatro rockeros en penumbras (`panel-7.png`, todavía sin generar).
  El corte entre la 6 y la 7 va **en el parpadeo**.
- **Opción B** en el mismo archivo: la 6 y la 7 en una sola generación, con el `panel-6` como inicio y
  el `panel-7` como fin. Es más arriesgada, porque el paso a subjetiva puede salir como un morph.
- **Kurt:** el prompt no lo nombra y su cara sigue tapada por el pelo (decisión pendiente de
  `npc_kurt.md`, sección 9).
- **Prompt suelto:** `cin_intro_cielo/video/video_v2_flow_prompt.txt`

## Versiones anteriores

### v1 · 2026-10-01 — 6 tomas

**Por qué se cae:** el autor sumó el contraplano subjetivo: después de que Kurt le saca la bolsa, la
cámara pasa a ser los ojos de Cristian y ve a los rockeros enfrente.


- **Estado:** ◐ **pendiente** — para generar a mano en Google Flow (Veo 3.1 · Frames to Video · 16:9)
- **Storyboard de entrada:** `cin_intro_cielo/panel-1.png` … `panel-6.png` (storyboard v9), una toma
  por panel. Recortes: 5 · 6 · 5 · 4 · 7 · 6 s, unos 33 s en total.
- **Sin diálogo:** cada prompt pide solo ambiente y efectos, y dice que la boca se mueve sin voz donde
  alguien habla (el promotor, Poe). Las voces se graban aparte.
- **Escrito sobre los paneles generados, no sobre el prompt:** la reja se abre y él entra (el 1 hace
  también de entrada, porque se cayó ese panel); el palazo del 5 entra desde fuera de cuadro; en el 6
  la bolsa es de tela y la cara de Kurt sigue tapada por el pelo.
- **Prompt suelto:** `cin_intro_cielo/video/video_v1_flow_prompt.txt`

