# Intro mashup · borrador 20 · documento completo para revisar y mejorar

🟡 Descripción del montaje vigente, 23/12/2026. Lo que dice cada plano sale del .blend (`mashup - borrador 20.blend`,
escena `Edit`), que es la fuente de verdad; los diálogos en inglés salen de transcribir el audio del export (Whisper, local).
Este documento **describe**; no aprueba nada. Solo Marco aprueba.

- **Video:** `/Users/marcoustarroz/Documents/BlenderProjects/exports/mashup/ARG intro mashup borrador 20_EN_subES_2026-12-23.mp4`
- **Blender:** `/Users/marcoustarroz/Documents/BlenderProjects/intros/mashup/mashup - borrador 20.blend` (generado por `output/intros/mashup/scripts/borrador20.py`)
- **Hojas de cuadros (4 por plano):** `output/intros/mashup/revisiones/borrador20-hojas/borrador20-planos-1.jpg` a `-4.jpg`
- **Todas las tiras del .blend con sus cuadros:** `output/intros/mashup/revisiones/borrador20-hojas/borrador20-tiras-blender.json`
- **Historial de decisiones:** `output/intros/mashup/continuidad/ESTADO_ACTUAL.md`

---

## Para la IA que lo lea: encargo

```markdown
## ALCANCE DE ESTE ENCARGO
- **En alcance:** la intro mashup, borrador 20 (este documento): orden de planos, ritmo, gancho, textos de placas,
  diálogos, subtítulos, música, sonido, cortes y continuidad.
- **Fuera de alcance:** el resto del juego (puzzles, escenarios que no salen acá, diálogos de Unity), y la cutscene del
  juego «Reencuentro en casa: primera vez», que es otra pieza.
- **Ya descartado, NO lo propongas:** la lista «Ya descartado» de abajo, con el motivo de cada uno.
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de `gdd/historia_macro.md`, y las leyes
  de diseño — cero cronómetro, cero muertes, cero dead ends.
```

**Qué se pide:** propuestas para que la intro sea más cinematográfica, «de Hollywood», más atrapante desde el primer
segundo; encontrar huecos de historia, de ritmo y de continuidad. Cada propuesta: qué cambiar, en qué plano y segundo,
por qué mejora, y qué material nuevo haría falta (y si cuesta generar). Las propuestas van a `gdd/opiniones/` como 🟡.

## Qué es esta intro

- **Para qué:** video de presentación del juego (fundraising), en **inglés americano**: voces, placas y carteles en
  inglés; subtítulos en castellano quemados en el video (el nombre `EN_subES` lo dice).
- **Formato:** 1920×1080, 24 fps, 3.459 cuadros = **2:24** (144,1 s).
- **Nombre:** «mashup» porque mezcla lo que a Marco le gusta de la intro original (V2) y de la intro «Doce oyentes».
- **Estética:** «cartoon flow alk» (aprobada 21/12/2026): luz cálida dura contra sombras frías, contorno fino, no
  caricatura. Las tomas del Bar 27 son anteriores (Google Flow, octubre) y tienen otro tratamiento, más fotográfico.
  Las capturas del juego son pixel art pintado de Adventure Creator.

### La historia que cuenta (canon, `gdd/historia_macro.md`)

Cristian «Tocho» Gutiérrez, 44 años, ex líder de La Babosa, una banda de rock barrial que nunca tocó en vivo (tenía
**doce oyentes mensuales**). Un Evento hizo que el mundo olvide la música real: solo existe **Kelin Duma**, el único
artista del planeta. Cristian muere aplastado por un piano confiscado por la policía del arte. En el **BAR 27**, rockstars
muertos a los 27 que no cobran regalías desde el Evento le ofrecen volver a la vida: reunir a La Babosa, grabar una
canción, romper la antena que causó el Evento y pasarla en la radio de Kelin Duma. Despierta en una morgue, hackea
parlantes con su MP3 y vuelve a su casa, donde lo esperan Papá y Wipi, una planta rastafari que habla.
Lo que la intro **no** cuenta (secreto del juego): detrás de Kelin hay un modelo de IA y, detrás del modelo, el bajista de
la propia banda. Lo perdido es **la música** (todos los géneros), no solo el rock: #SAVETHEMUSIC.

---

## Plano por plano

Tiempos en minutos:segundos del video. «Se oye» es la transcripción del audio; «Subtítulo» es el texto quemado en
castellano. El nombre del plano es el marcador del .blend.

### Acto 1 · Placas (0:00–0:13)

Cuatro placas negras, texto en inglés con tipografía de tiza (Chalkduster), subtítulo en castellano abajo.

| Tiempo | Plano | Se ve | Se oye | Subtítulo |
|---|---|---|---|---|
| 0:00–0:03.5 | PLACA 1 | «A strange Event made / the whole world / forget real music.» | golpe de impacto (`impact_3.mp3`) | Un extraño Evento hizo que el mundo entero olvidara la música real. |
| 0:03.5–0:06 | PLACA 2 | «Now there's only» + **KELIN DUMA** grande, con aberración cian/roja | silencio | Ahora solo existe Kelin Duma. |
| 0:06–0:10 | PLACA 3 | «Cristian was a rocker.» y a 0:07.6 se suma «He forgot that too.» | silencio | Cristian era rockero. / También se olvidó de eso. |
| 0:10–0:13 | PLACA 4 | «Today, Cristian / is going to die.» | otro golpe de impacto | Hoy Cristian va a morir. |

### Acto 2 · La mañana y la muerte (0:13–0:31)

| Tiempo | Plano · archivo | Se ve | Se oye | Subtítulo |
|---|---|---|---|---|
| 0:13–0:16 | I1 · `toma5-despertar-flow-v02.mp4` (Google Flow) | Cristian en la cama, primer plano, abre los ojos; al lado, el celular: «7:30 · Playing KELIN DUMA» con forma de onda | alarma del celular y Kelin filtrada por el parlantito | — |
| 0:16–0:20.2 | A2 desayuno · `toma6-desayuno-flow-v01.mp4` (Flow) | Cristian de espaldas en la cocina, taza humeante; en la tele, Kelin Duma (anteojos, campera de cuero) con zócalo «LIVE · KELIN DUMA ANNOUNCES NEW SINGLE» | la tele: Kelin canta «Like, like, like / Share, share, share / Do it / Tell it» | — |
| 0:20.2–0:23.2 | B4 · `04B-B1-Intercom-Despertar-v02.mp4` (de «Doce oyentes») | un piano rojo atado con cinta «SEIZED» se cae de una rampa; dos policías; Cristian de traje caminando con auriculares; después Cristian parado delante del piano en la calle; termina en negro | sonido de la escena | — |
| 0:23.2–0:31.2 | B5 · `B5-cielo-bolsa-v01.mp4` | portón dorado del cielo «PREMATURE DEATHS» visto desde la nuca de Cristian (2 s); ficha de ingreso: foto de Cristian, «CAUSE OF DEATH: PIANO», sello rojo «MUSIC DEPARTMENT»; le ponen una capucha de tela en primera persona (negro) | Empleada de Música (ElevenLabs, Sharon Duvall): «Death by piano.» «Music Department.» · Cristian: «How do I get there?» · Empleada: «Transportation is included.» · sonido de la capucha (Stable Audio) | Muerte por piano. / Departamento de Música. / ¿Y cómo llego? / El traslado está incluido. |
| 0:31.2–0:31.8 | I3 · `I3-saca-bolsa-v01.mp4` | en el bar, le sacan la capucha de un tirón (16 cuadros) | sonido de la capucha | — |

### Acto 3 · El BAR 27 (0:31.8–1:19.9)

Seis tomas de Google Flow (octubre de 2026), **todas con el mismo encuadre**: plano subjetivo de Cristian desde la mesa,
contrapicado, una lámpara colgante arriba; Hendrix con su Stratocaster blanca a la izquierda, Morrison al centro, Janis
Joplin a la derecha (plumas y anteojos redondos). Le hablan a cámara. Entre toma y toma, **un parpadeo de Cristian**
(párpados negros de la V2, 15 cuadros) que deja la pantalla casi negra unos 0,6 s. Sonido: aire del bar más la voz de
cada clip; las voces de Cristian son grabaciones aparte (Orus + Seed-VC). Sin música.

| Tiempo | Plano · archivo | Se oye (inglés) | Subtítulo |
|---|---|---|---|
| 0:31.8–0:37 | A5 bienvenida · `CLIP-1-NEW_1080p_20261008184100.mp4` (desde el cuadro 98) | «Welcome to Bar 27, home of the rockers who died at 27.» | Bienvenido al BAR 27. Acá vivimos los rockeros que murieron a los 27. |
| 0:37–0:47 | A5 bar fundido · `CLIP-2.1_1080p_20261009102640.mp4` | Cristian: «But this place is falling apart.» · bar: «This bar lives on every rock song played down there. Since the Event, there's been none. No songs, no royalties: we're broke.» | Pero… esto se cae a pedazos. / El bar vive de cada canción de rock que suena allá abajo. Desde el Evento, no suena ninguna. / Sin canciones no hay regalías. Estamos fundidos. |
| 0:47–0:52.5 | A5 trato · `CLIP_3_1080p_20261008174155.mp4` (cuadros 20-154) | Morrison: «We'll give you your life back. In return, give real music back to the world.» | Te devolvemos la vida. A cambio, devolvele la música real al mundo. |
| 0:52.5–1:01.1 | A5 banda y antena · `CLIP-M1_3C_1080p.mp4` | Hendrix: «Reunite your old rock band, record a rock song, go to Kelin Duma's radio. You'll have to smash the antenna behind the Event… and play your song.» | Reuní a tu vieja banda de rock. Grabá una canción de rock. / Andá a la radio de Kelin Duma. / Vas a tener que romper la antena que causó el Evento… y pasar tu canción. |
| 1:01.1–1:10.3 | A5 morgue · `CLIP-M2_3D_1080p.mp4` | Janis: «Then the whole world will remember real music again. And don't panic, sugar: you'll wake up in a morgue. Map, MP3, instructions included.» | Y el mundo entero va a volver a recordar la música real. / Y no te asustes, corazón: te vas a despertar en una morgue. / Mapa, MP3 e instrucciones incluidos. |
| 1:10.3–1:11.9 | A5 y si digo que no · `CLIP_3…` (cuadros 154-192) | Cristian: «And what if I say no?» | ¿Y si digo que no? |
| 1:11.9–1:19.9 | A5 oficinistas y zurdo · `CLIP-4_1080p_20261008175346.mp4` (entero, 192 cuadros) | Hendrix: «There's a heaven for office workers. You'll love it.» · Cristian: «Wait, weren't you left-handed?»; se lo ve reaccionar | Hay un cielo para oficinistas. Te va a encantar. / ¿Pero vos no eras zurdo? |

Quién dice la bienvenida y lo del bar fundido no está registrado en `output/audio/voces.json`; las otras atribuciones salen
de ahí.

### Acto 4 · Vuelve a la vida (1:19.9–1:52.7)

Acá entra la única música del video: **«I Don't Look Back»** de [MGO], una de las bandas del juego
(`Assets/StreamingAssets/Musica/[MGO]/I don't look back.mp3`). Arranca a 1:19.9 con el corte a la morgue y sigue hasta el
final; sin sonidos del juego en las capturas (Marco los muteó).

| Tiempo | Plano · archivo | Se ve | Se oye | Subtítulo |
|---|---|---|---|---|
| 1:19.9–1:34.7 | G1 · `toma17-haz-kling-veo-v03.mp4` (haz dibujado + Kling 3 Pro + Veo 3.1, 1080p) | la morgue del juego, verde, dos camillas; un haz dorado con notas musicales cae sobre la camilla de la derecha; la sábana se levanta, Cristian se sienta y se para; termina en la placa exacta del juego | la canción entra con un fundido | — |
| 1:34.7–1:42.7 | G2 · `05-G2-Hackeo-v01.mp4` (captura del juego) | la interfaz del MP3: lista de artistas (Diego Savoretti 13, Intoxicados 9, LA 25 10, Los Ratones Paranoicos 10, [MGO] 1); «CHOOSE SPEAKER TO HACK»; Cristian apunta el MP3 y un rayo naranja con notas pega en un parlante de la pared | la canción sube al golpe del rayo | — |
| 1:42.7–1:52.7 | B1 · `intercom-toma-1-simple-A-v04.mp4` (Flow) | pantalla partida al atardecer: Cristian aprieta el intercomunicador de una puerta; a la derecha, el chofer de la ambulancia (bigote) le contesta; luces de patrullero al fondo | la canción baja 22 dB. Chofer, filtrado (Gemini TTS, Charon): «You were dead, man. Clinically. Like your band's Spotify numbers.» · Cristian: «Hey! We had twelve monthly listeners.» | Estabas muerto, loco. Clínicamente. / Como los números de tu banda en Spotify. / ¡Ey! Teníamos doce oyentes mensuales. |

### Acto 5 · La casa y el juego (1:52.7–2:13.1)

| Tiempo | Plano · archivo | Se ve | Se oye | Subtítulo |
|---|---|---|---|---|
| 1:52.7–1:54.7 | G3 · `05-G3-Frente-v01.mp4` (juego) | el frente de la casa de los padres al atardecer: cartel con QR, camioneta roja, bidón amarillo; Cristian va hasta la puerta | la canción a pleno | — |
| 1:54.7–1:56.7 | G4 · `05-G4-Living-v02.mp4` (juego) | el living: Cristian entra caminando hacia la derecha; Wipi en su maceta junto a la tele **apagada**; de Papá se ve apenas un brazo en el borde | la canción | — |
| 1:56.7–2:07.1 | B10 · `reencuentro-juego-corto-v07.mp4`, cuadros 0-249 (grabación del juego) | plano general del living más abierto: Papá en el sillón a la izquierda, la tele **prendida** con Kelin, el hogar encendido; Cristian ya en cuclillas junto a Wipi; ella le habla y se abrazan (el abrazo dura unos 6 s) | la canción baja 13 dB. Wipi (voz de Flow aislada): «No hard feelings! All green, bro!» | ¡Sin rencores! ¡All green, bro! |
| 2:07.1–2:09.1 | G5 · `05-G5-Pista-v01.mp4` (juego) | Cristian parado junto a Papá con opciones de diálogo en pantalla («What do I do now?», «What's the art police?», «Nothing. Keep smoking.», una se resalta en verde); después primer plano de Wipi con un globo que se va escribiendo: «López Lecube's too far to walk, brothe…» | el final de la canción, limpio | El rock and roll nunca muere. |
| 2:09.1–2:11.1 | G6 · `05-G6-Jim-v01.mp4` (juego) | el taller de Jim: Cristian entra; dos hombres en una mesa, una moto | la canción | El rock and roll nunca muere. / Parece que yo tampoco. |
| 2:11.1–2:13.1 | G7 · `05-G7-Iglesia-v01.mp4` (juego) | la iglesia de López Lecube de noche, la camioneta roja | la canción | Parece que yo tampoco. |

### Acto 6 · Cierre (2:13.1–2:24.1)

| Tiempo | Plano · archivo | Se ve | Se oye | Subtítulo |
|---|---|---|---|---|
| 2:13.1–2:17.1 | B11 · `04C-B11-Afiche-v01.mp4` | telón rojo, micrófono; aparece el logo **LA BABOSA**, una púa naranja con una B y «COMING SOON» | la canción | Próximamente. |
| 2:17.1–2:23.1 | B12 · `B12-wipi-v02.mp4` | escena poscréditos: Wipi en el living fumando; después primer plano de Cristian que sonríe | Wipi: «Hey bro… I was one of the twelve.» «You guys were good.» | Che, hermano… / Yo era uno de los doce. / Eran muy buenos. |
| 2:23.1–2:24.1 | B13 · `04C-B13-Cierre-v01.mp4` | **#SAVETHEMUSIC** en rojo sobre negro (1 s) | el final de la canción | — |

---

## Música y sonido, de corrido

- **0:00–1:19.9, sin música.** Solo golpes en las placas 1 y 4, silencio en las 2 y 3, la alarma del celular con Kelin
  filtrada, Kelin en la tele, el sonido de las tomas de la calle y el portón, la capucha, el aire del bar y las voces.
- **1:19.9–2:07.1, «I Don't Look Back» ([MGO]).** Entra con la morgue; baja durante la charla del intercomunicador
  (1:42.7–1:52.7) y durante el reencuentro con Wipi (1:56.7–2:07.1), y se funde al llegar a la G5.
- **2:07.1–2:24.1, el final de la misma canción, limpio** (otro tramo del tema, empalmado), por debajo de las capturas,
  el afiche, la escena de Wipi y el cierre.
- **Voces** (registro: `output/audio/voces.json`; no se reemplaza una voz asignada sin acordarlo con Marco): Cristian
  (Google Flow + Gemini TTS Orus + Seed-VC), Empleada de Música (ElevenLabs, Sharon Duvall), los del Bar 27 (las voces de
  los clips de Flow), chofer (Gemini TTS Charon con filtro de intercomunicador), Wipi (la voz de los clips de Flow,
  aislada; decidido por Marco el 22/12).

## Textos en pantalla, completos

- Placas en inglés: «A strange Event made the whole world forget real music.» · «Now there's only KELIN DUMA» ·
  «Cristian was a rocker.» «He forgot that too.» · «Today, Cristian is going to die.»
- Carteles dentro de las tomas: «7:30 · Playing KELIN DUMA» (celular) · «LIVE · KELIN DUMA ANNOUNCES NEW SINGLE» (tele) ·
  «SEIZED» (piano) · «PREMATURE DEATHS» (portón) · ficha «PREMATURE DEATHS · NAME CRISTIAN · CAUSE OF DEATH PIANO ·
  DESTINATION» con sello «MUSIC DEPARTMENT» · «BAR 27» (neón) · interfaz del MP3, «CHOOSE SPEAKER TO HACK» · opciones de
  diálogo y globo de Wipi en la G5 · «LA BABOSA» · «COMING SOON» · «#SAVETHEMUSIC».
- Subtítulos en castellano: los de las tablas, 33 en total, Arial Bold 48 con caja oscura.

---

## Huecos ya detectados (hechos, sin propuesta)

1. **Subtítulos sin voz en la G5-G7 (2:08-2:13).** Se leen «El rock and roll nunca muere.» y «Parece que yo tampoco.»
   pero en inglés no se oye nada: desde el borrador 16 ahí va el final de la canción limpio, y con el sonido del juego se
   fue la línea («Rock 'n' roll never dies. Apparently neither do I.»).
2. **La G5 muestra la interfaz del juego:** opciones de diálogo, una resaltada en verde, el cursor, y un globo de Wipi
   cortado a mitad de palabra («…brothe») que no tiene subtítulo y no se relaciona con lo que se dice.
3. **Continuidad G4 → B10 (1:56.7):** en la G4 la tele está apagada y Papá casi no se ve; en el B10 la tele está prendida
   y Papá está en el sillón, con otro encuadre. Además, Cristian pasa de entrar caminando a estar ya agachado junto a Wipi.
4. **B10 → G5 (2:07.1):** del abrazo se corta a Cristian parado junto a Papá eligiendo opciones de diálogo.
5. **El Bar 27 es un solo encuadre durante 48 s** (seis tomas iguales, frontal y fijo), separadas por parpadeos casi
   negros. Es la parte más larga de la intro y la que tiene toda la exposición del trato.
6. **Los primeros 80 s no tienen música.** La canción entra recién a 1:19.9.
7. **El video abre con 13 s de placas negras** con texto, antes de la primera imagen.
8. **La muerte no se ve:** la placa 4 la anuncia, la B4 muestra el piano ya caído y a la policía (3 s), y la B5 pasa al cielo.
9. **El «Evento» se nombra en la placa 1 y se explica recién a 0:58** (la antena), por boca de Hendrix.
10. **Mezcla de estilos:** Flow cartoon (mañana, intercom), Flow fotográfico (Bar 27), Kling/Veo sobre el juego (morgue) y
    pixel art del juego (G2-G7, B10). Hoy los cambios de estilo caen en los cortes de acto.
11. **Wipi aparece dos veces** (reencuentro y escena poscréditos); la segunda revela que era uno de los doce oyentes.
12. **El abrazo dura unos 6 s sin texto** (2:01-2:07), con la canción baja.

## Ya descartado (no proponer), con el motivo

| Qué | Por qué se cayó |
|---|---|
| Cartel «EARLIER THAT MORNING» y su subtítulo antes de la toma de la cama | Marco lo sacó (21/12). |
| «Now he works in an office.» en la placa 3 | Marco: «que no diga que trabaja en una oficina» (21/12). |
| «Was the bag really necessary?» / «It's policy.» al sacarle la capucha | Marco los quitó (borrador 08). La bolsa como mancha negra también se cayó: es una capucha de tela en primera persona. |
| La charla del intercomunicador (B1) abriendo el video | Va después del hackeo (borrador 10). |
| Sonidos del juego en las capturas (cinemática del rayo, clics del hackeo, living) | Marco: «los sonidos del juego mutealos» (21/12). |
| El chofer moviendo la boca después de «Spotify numbers» | Corregido (borradores 12 y 15); no volver a una toma donde siga hablando callado. |
| La toma 17 cuadrada o de Unity (v7) | Se veía en baja resolución y con la cara rara; la vigente es Kling + Veo en 1080p (borrador 19). |
| En el reencuentro del mashup: la entrada, el saludo a Papá, el reproche de Bahía Blanca, el «But», «I'm so sorry» y «This time, I'm coming with you» | Marco: en el mashup «la animación cortita que ya hiciste y nada más» (23/12); sin el «But» (22/12). Esas líneas viven en la cutscene del juego. |
| El clip de Flow del reencuentro en el B10 | Reemplazado por el v07 del juego (23/12). Antes: la unión de dos clips de Flow con salto de imagen y cabeceo raro. |
| Reencuentro hecho con MiniMax o con Kling desde el sprite, y la corrección de mirada v04 | Caminaba por la puerta, flotaba, cara deformada; la mirada corregida «no me gusta cómo quedó» (22-23/12). |
| Otras voces para Wipi (diseñadas, de biblioteca, Andre, Jamal) en clips de Flow | Marco: «las voces que vienen de Flow son las que más me gustan para Wipi» (22/12). |
| Que Wipi mueva la boca sin hablar después de «All green, bro» | Marco lo hizo sacar (23/12): se abrazan enseguida. |

## Reglas que cualquier propuesta tiene que respetar

- Estilo «cartoon flow alk» para material nuevo: `output/intros/mashup/arte/estilo-cartoon-flow-alk/GUIA.md`.
- Cristian después del piano tiene el traje roto **solo** en la rodilla derecha y el omóplato derecho; leer su hoja
  (`output/intros/mashup/arte/cristian-cine/Cristian-cine-44-hoja-definitiva-v01.png`) antes de pedir imágenes.
- Las locaciones son lugares reales de Bahía Blanca y su zona (`gdd/locaciones.md`): Felipe Solá, López Lecube.
- Se dice «la música», no solo «el rock». #SAVETHEMUSIC y #SAVETHEROCKANDROLL son parte de la narrativa.
- Todo en inglés americano en pantalla y en voz; subtítulos en castellano.
- Las voces asignadas no se cambian sin acordarlo con Marco.
- En prompts de imagen de Wipi no se escribe cannabis ni joint: es una planta personaje.
- Cualquier generación paga (video, voz) se cotiza antes y la aprueba Marco.
- Los textos vigentes son los del .blend; si este documento y el .blend difieren, manda el .blend.
