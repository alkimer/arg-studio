# Intro: clip nuevo de la misión, entre `CLIP_3` y `CLIP-4`

| | |
|---|---|
| **Estado** | 🟡 **propuesto** — el autor eligió la B (2026-11-01); se armaron los prompts de Flow con la B v2 (`output/cinematicas/cin_intro_cielo/video/video_v4_mision_flow_prompt.txt`) |
| **Fecha** | 2026-11-01 |
| **Pedido del autor** | Un clip nuevo entre el clip 3 y el clip 4 donde le explican brevemente la misión: juntar a su vieja banda La Babosa, grabar una canción de rock, ir a la radio que pasa a KELIN DUMA las 24 horas, romper la antena que provocó el Evento y pasar la canción para que todos recuperen la memoria de la música real. Que no se asuste: va a despertar en la morgue y le van a dar un mapa, un MP3 e instrucciones. Tres propuestas, dichas por Hendrix, Janis Joplin y Morrison, discutidas con Gemini. |
| **Afecta** | `cin_intro_cielo` (montaje en `INTRO PARTE 1.blend`, escena `Edit`) |

> 📌 El pedido nombra "Hendrix, Janis Joplin y Hendrix". Se tomó el segundo Hendrix como **Morrison**,
> que es el tercero que ya habla en los clips.

## Dónde entra

El diálogo vigente, copiado del `.blend` (tiras `SUB_EN_…`):

| Clip | Quién | Línea |
|---|---|---|
| CLIP-1.2 | Cristian *(off)* | I remember now! / What is this place? |
| CLIP-1.2 | Janis | Welcome to BAR 27. Home of the rockers who died at 27. |
| CLIP-2.1 | Cristian *(off)* | But… this place is falling apart. |
| CLIP-2.1 | Morrison | This bar lives on every rock song played down there. Since the Event, there's been none. |
| CLIP-2.1 | Hendrix | No songs, no royalties. We're broke. |
| CLIP_3 | Morrison | We'll give you your life back. In return, give real music back to the world. |
| CLIP_3 | Cristian *(off)* | And what if I say no? |
| **→ clip nuevo** | | |
| CLIP-4 | Hendrix | There's a heaven for office workers. You'll love it. |
| CLIP-4 | Cristian *(off)* | Wait… weren't you left-handed? |

⚠️ **El "And what if I say no?" se muda al final del clip nuevo.** Si queda donde está, la amenaza
de Hendrix ("There's a heaven for office workers") ya no le contesta a nada. Se puede mover sin
regenerar el clip 3, porque la voz de Cristian es una tira aparte (`VOZ_CRISTIAN_04`): solo hay que
recortar el final de `CLIP_3`, que queda con Morrison callado.

**Reglas para los prompts de Flow** (las mismas de los clips 1 a 4): cámara = ojos de Cristian; cada
músico le habla a la lente; la línea exacta en inglés va en el prompt; las líneas de Cristian **no**
van en el prompt (en esos tramos, bocas cerradas) y las graba el autor. Flow da 8 s por clip; los
clips actuales entran a unas 3 palabras por segundo.

## Propuesta A — "La lista de mandados"

Los tres en ping-pong, como una banda que se pasa la estrofa. Lo más corto y lo más claro.
**2 clips, ~16 s.**

| Clip | Quién | Inglés | Castellano |
|---|---|---|---|
| 3B | Janis | Step one: get La Babosa back together. | Primero: juntá de nuevo a La Babosa. |
| 3B | Morrison | Step two: record one real rock song. | Segundo: grabá una canción de rock de verdad. |
| 3B | Hendrix | Step three: the radio that plays Kelin Duma twenty-four seven. | Tercero: la radio que pasa a Kelin Duma las veinticuatro horas. |
| 3C | Morrison | Smash the antenna that caused the Event. Play your song on air. Everybody remembers. | Rompé la antena que causó el Evento. Pasá tu canción al aire. Todos se acuerdan. |
| 3C | Janis | Relax, baby. You'll wake up in a morgue. Map, MP3, instructions. Easy. | Tranquilo, nene. Te vas a despertar en una morgue. Mapa, MP3, instrucciones. Fácil. |
| 3C | Cristian *(off)* | And what if I say no? | ¿Y si digo que no? |

**A favor:** se entiende al primer visionado; cada uno tiene su línea. **En contra:** es la más
informativa y la menos graciosa; el chiste descansa en el "Easy." de Janis.

## Propuesta B — "El poeta y el traductor"

Morrison lo cuenta como un poema épico; Hendrix lo traduce a palabras de ferretería. Janis cierra con
la morgue. La misión se dice dos veces sin que aburra, porque la segunda es el chiste.
**3 clips, ~24 s.**

| Clip | Quién | Inglés | Castellano |
|---|---|---|---|
| 3B | Morrison | Reunite the lost tribe. Forge a hymn of fire. | Reuní a la tribu perdida. Forjá un himno de fuego. |
| 3B | Hendrix | Get your band. Record a song. | Juntá a tu banda. Grabá una canción. |
| 3C | Morrison | Storm the tower of the plastic prophet. Topple the spire that silenced the world! | Asaltá la torre del profeta de plástico. ¡Derribá la aguja que silenció al mundo! |
| 3C | Hendrix | Kelin Duma's radio. Break the antenna that caused the Event. Play your song. | La radio de Kelin Duma. Rompé la antena que causó el Evento. Pasá tu canción. |
| 3D | Janis | And don't panic, sugar. You'll wake up in a morgue. We'll leave you a map, an MP3 and instructions. | Y no te asustes, corazón. Te vas a despertar en una morgue. Te dejamos un mapa, un MP3 e instrucciones. |
| 3D | Cristian *(off)* | And what if I say no? | ¿Y si digo que no? |

**A favor:** la más graciosa y la que mejor usa a los personajes (Morrison el poeta). **En contra:**
la más larga (+24 s a un video de 2:32) y la que más clips de Flow necesita.

## Propuesta C — "La madrina"

Janis lleva la charla, cálida y ácida; Cristian mete un bocadillo en off y Hendrix lo remata. La
misión queda en el medio de una charla, no de un parte. **2 clips, ~18 s, más una línea nueva de
Cristian para grabar.**

| Clip | Quién | Inglés | Castellano |
|---|---|---|---|
| 3B | Janis | Listen, sugar. Get La Babosa back together. Record one real rock song. | Escuchame, corazón. Juntá de nuevo a La Babosa. Grabá una canción de rock de verdad. |
| 3B | Cristian *(off)* | We haven't spoken in years. | Hace años que no nos hablamos. |
| 3B | Hendrix | Perfect. Breakups make the best songs. | Perfecto. Las peleas hacen las mejores canciones. |
| 3C | Morrison | Take it to the radio that plays Kelin Duma day and night. Break the antenna that caused the Event. Play your song. | Llevala a la radio que pasa a Kelin Duma día y noche. Rompé la antena que causó el Evento. Pasá tu canción. |
| 3C | Janis | Don't be scared. You'll wake up in a morgue, with a map, an MP3 and instructions. | No te asustes. Te vas a despertar en una morgue, con un mapa, un MP3 e instrucciones. |
| 3C | Cristian *(off)* | And what if I say no? | ¿Y si digo que no? |

**A favor:** la que más se parece a una escena de LucasArts: charla, no lista; el remate de Hendrix
deja plantada la pelea de la banda. **En contra:** suma una grabación de Cristian, y "We haven't
spoken in years" afirma algo de La Babosa que hoy no está en el canon.

## Lo que queda abierto en las tres

- **La radio no se nombra.** En el canon es IMPACTO FM (Radio 1), en Felipe Solá, y el nombre real
  sigue sin decidir (`gdd/locaciones.md`). Las tres dicen "la radio de Kelin Duma".
- **La morgue, el mapa, el MP3 y las instrucciones** se anuncian acá; el juego todavía no tiene esos
  items en `gdd/entidades.json`.
- **Caras reconocibles:** sigue la decisión abierta de `npc_kurt.md` sección 9.

## Discusión con Gemini

Respuesta completa en `gdd/opiniones/2026-11-01_intro_clip_mision_gemini.md` (🟡 externa).

- **Ranking de Gemini: B > A > C.** B es la única con ritmo de comedia LucasArts; A es un tutorial;
  C traba la exposición con un dato de La Babosa que no está en el canon.
- **Falta el "para qué" en B y C:** no dicen que, al pasar la canción, la gente recuerda la música real.
- **El remate mejora:** "And what if I say no?" después de la lista demencial de tareas pesa más, y
  "There's a heaven for office workers" entra con más fuerza.
- **Reescribió B** recortando líneas.

**Con qué no estoy de acuerdo:** su reescritura de B se come dos cosas que pidió el autor: "la
antena **que causó el Evento**" quedó en "the antenna", y se perdió "**twenty-four seven**". Y cambió
"Record a song" por "Record real music", que pierde el "de rock". La versión de abajo junta las dos.

### Propuesta B v2 — B con los ajustes de Gemini y lo que faltaba

**3 clips, ~28 s** (8 + 10 + 10). El 2026-11-01 el autor sacó la línea de Morrison del 3C ("Storm the plastic prophet's tower! Topple the spire!"): en el 3C y el 3D el del medio ya no habla.

| Clip | Quién | Inglés | Castellano |
|---|---|---|---|
| 3B | Morrison | Reunite the lost tribe! Forge a hymn of fire! | ¡Reuní a la tribu perdida! ¡Forjá un himno de fuego! |
| 3B | Hendrix | Get La Babosa back together. Record a rock song. | Juntá de nuevo a La Babosa. Grabá una canción de rock. |
| 3C | Hendrix | Reunite your old rock band. Record a rock song. Go to Kelin Duma's radio. You'll have to smash the antenna behind the Event… and play your song. | Reuní a tu vieja banda de rock. Grabá una canción de rock. Andá a la radio de Kelin Duma. Vas a tener que romper la antena que causó el Evento… y pasar tu canción. |
| 3D | Janis | Then the whole world will remember real music again. And don't panic, sugar: you'll wake up in a morgue. Map, MP3, instructions included. | Y el mundo entero va a volver a recordar la música real. Y no te asustes, corazón: te vas a despertar en una morgue. Mapa, MP3 e instrucciones incluidos. |
| 3D | Cristian *(off)* | And what if I say no? | ¿Y si digo que no? |
