# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | sí (`.claude/gemini_biblia.md`) |
| **Fecha** | 2026-11-18 |
| **Contexto enviado** | /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/b31610f7-a042-453a-bf1e-388223fc9c38/scratchpad/encargo_jim.md |

## Pregunta

Leé el encargo adjunto y respondé punto por punto, en español rioplatense.

## Respuesta

Acá tenés la auditoría de `esc_casa_jim`. Te voy a hablar como el jugador que lleva dos horas dando vueltas por Felipe Solá y como el productor que no quiere que a un streamer le bajen el canal de Twitch en el minuto cuarenta.

---

## Lo que hay que defender

- **La postal de la vereda (`npc_jim` + `npc_frames` tomando mate):** Es el corazón emocional del tramo. Venís de una morgue, un hospital y una ambulancia; sentarte en una reposera en la vereda con dos amigos reales del autor es el respiro que el ritmo necesita. **No los separes ni metas urgencia.** Si tocás eso, rompés el tono de pueblo y el homenaje.
- **`item_bomba_pecera` como compra inútil por aburrimiento:** Es comedia pura de personaje y cierra perfecto sin explicar nada. Nadie pregunta por qué hay una bomba de pecera en una casa sin peces si el dueño tiene diez cajas de Mercado Libre apiladas al lado de la puerta.
- **El apodo "Jim" dentro del motivo de *nombres que sobrevivieron a su significado*:** Que a un tipo le digan Jim toda la vida y el Evento le haya borrado a Jim Morrison de la cabeza es **la mejor idea narrativa del documento**. Defendela a muerte.

---

## Hallazgos (Crítica a las 6 ideas de Claude)

### H1 · El riesgo de licencia + Content ID rompe una regla dura del canon · 🔴 grave
- **Qué falla:** La Idea 6 propone un cover de una banda tributo con licencia, ignorando cómo funciona el algoritmo de Content ID de YouTube/Twitch y la licencia mecánica/editorial (*publishing*).
- **Caso concreto:** Conseguís que una banda tributo de La Plata te firme el permiso de su grabación (el *master*). Un streamer juega esta escena. El bot de YouTube no detecta el *master* original de 1967: detecta **la melodía y la composición** (que es de *Doors Music Co. / Warner Chappell*). A los 8 segundos de *Light My Fire* o *Riders on the Storm*, aunque la toque una banda de garaje con un Casio, salta el *claim* automático de la editorial y le mutea el VOD al streamer. Además, para poner un cover en un juego comercial necesitás la **licencia de sincronización** de la editorial estadounidense, que sale decenas de miles de dólares. Es un **dead end legal y de producción**.
- **Propuesta:** Ver sección **4. Licencia** más abajo (el diseño de "El Riff / El Sonido Manzarek" o el cambio a una banda del catálogo ya firmado del juego).
- **Coste:** Cero en código; reescribir el nombre del tema en el display de `item_mp3` y grabar 15 segundos de audio propio.
- **¿Toca canon?:** No, al revés: hace cumplir la regla dura de *"Bandas en el juego"* que la propuesta 6 estaba violando.

### H2 · Wipi te resuelve el puzzle en la cara (Idea 3) · 🔴 grave
- **Qué falla:** Si el jugador pregunta *"¿Por qué te dicen Jim?"* y `npc_wip` salta automáticamente a decir *"Jim por Jim Morrison, ponía The Doors todo el día"*, **no hay puzzle**.
- **Caso concreto:** El jugador entra a la escena, agota el árbol de diálogo haciendo clic en las líneas de arriba hacia abajo (lo que hace el 90% de los jugadores de point & click), Wipi le dicta la respuesta exacta, el jugador abre `item_mp3`, toca la canción que dice "The Doors" y gana. Es un trámite burocrático, no un momento "¡Ajá!". Además, la pista visual (la remera desteñida) queda completamente al pedo si el loro jamaiquino en tu bolsillo te lee la solución en voz alta.
- **Propuesta:** Dividir la deducción en dos mitades que el jugador tenga que unir en su cabeza. Jim te da el síntoma (*"No sé por qué me dicen Jim, mi viejo me puso Horacio"*), la escena te da el indicio visual (`MIRAR` remera o un póster/calco en el termo), y Wipi solo te da el contexto si vos **USÁS a Wipi** o le preguntás específicamente, o bien Wipi tira una pista lateral (*"Uh, el Rey Lagarto... qué épocas"*).
- **Coste:** Ajustar 4 líneas de diálogo y el *trigger* de Wipi.
- **¿Toca canon?:** No. Respeta que Wipi se acuerda de todo, pero aprovecha su rasgo canon: **es colgado y se olvida de lo que decía**, así que no te tira un Wikipediazo limpio a la primera.

### H3 · "Jim no te da la bomba porque es egoísta" traiciona el homenaje (Idea 2) · 🟠 medio
- **Qué falla:** Hacer que Jim diga *"Es mía. La voy a usar"* como un nene caprichoso lo deja como un gil mezquino con su propio amigo, cuando el canon dice que **nos reímos con él, nunca de él**.
- **Caso concreto:** Cristian llega a pedirle una mano a un amigo de toda la vida y el amigo le niega un cacho de plástico inútil de tres mil pesos sin motivo real. Cuando le ponés la canción, pasa de mezquino a generoso en un segundo (*"Llevate todo"*). Se siente artificial, como un candado de videojuego disfrazado de psicología barata.
- **Propuesta:** Que Jim **quiera** dártela desde el minuto uno (es un tipazo), pero el Evento + su aburrimiento crónico le generaron un problema práctico ridículo: **compró tantas boludeces por correo que no sabe en cuál de las 40 cajas sin abrir está**, o la está usando para algo absurdamente inútil en la vereda (ver mis 2 propuestas abajo). La música no lo cura de "ser egoísta": lo despierta de la modorra mental de Kelin Duma.
- **Coste:** Cambiar la excusa del bloqueo en el diálogo inicial.
- **¿Toca canon?:** No, protege el trato de homenaje del personaje.

### H4 · Darle la bomba sin puzzle (Idea 1) desperdicia el mejor tutorial de "Hacer recordar" · 🟠 medio
- **Qué falla:** Si Jim te da la bomba directo y el parlante es opcional, el 70% de los jugadores se va con la bomba y **se pierde el rescate emocional de un personaje central**.
- **Caso concreto:** El jugador viene con la misión en la cabeza (*"necesito algo que bombee"*). Habla con Jim, recibe `item_bomba_pecera`, y como ya tiene el ítem que destraba el puzzle de la estación/ambulancia, se va de la pantalla. Nunca usa `item_mp3` en la vereda, nunca escucha el chiste de Frames calentándose con Guns N' Roses, y cuando llegue el momento de reclutar a la banda más adelante, la mecánica de `item_mp3` no va a estar entrenada.
- **Propuesta:** Descartar la Idea 1. El hackeo del parlante con `item_mp3` **tiene** que ser la llave que libera `item_bomba_pecera`.
- **Coste:** Ninguno, es elegir el camino B del autor.
- **¿Toca canon?:** Resuelve la duda explícita del autor de 2026-11-18 a favor del puzzle integrado.

### H5 · "Todas las canciones disponibles desde el inicio" = riesgo de fuerza bruta · 🟡 menor
- **Qué falla:** Si `item_mp3` tiene una lista de temas desde que arrancás y no hay penalización por errar, el jugador perezoso no investiga quién es Jim: prueba el tema 1, el 2, el 3 y el 4 hasta que salta la cinemática.
- **Caso concreto:** El jugador ve el parlante kelindumizado, usa `item_mp3` en el parlante, le sale un menú con 6 canciones. Toca la primera (Tango → *"Esto es de viejo"*), toca la segunda (Guns → Frames se calienta), toca la tercera (The Doors → gana). Tardó 15 segundos y no leyó un solo diálogo de Jim.
- **Propuesta:** Dos opciones muy baratas:
  1. Que la interfaz del `item_mp3` tenga los temas con **nombres en código / archivos rotos de Ares o Kazaa** (ej: `track_04_rey_lagarto_vivo.mp3`, `pista_07_ciudad_paraiso.wma`, `02_intoxicados_fuego.mp3`), o que haya una docena de temas pero cuando el jugador descubre la pista del NPC en el diálogo, Cristian diga *"Ah, ya sé qué ponerle"* y el tema correcto se destaque o pase arriba.
  2. O mejor aún (ver Idea Propia 1): que para poder *disparar* el rayo del MP3 al parlante sin que Jim o Frames te lo apaguen, primero tengas que saber qué buscar.
- **Coste:** Mínimo (ajustar textos en la UI de `item_mp3` o una variable booleana `sabe_gusto_jim`).
- **¿Toca canon?:** No, mantiene todas las canciones disponibles desde el inicio.

---

## 2. Dos ideas propias (con precedente clásico)

### Idea A: "El Mago del Mate Automatizado" (Precedente: *Wally llorando por su monóculo en Monkey Island 2* / *Ben y el mecánico en Full Throttle*)
En vez de que Jim sea un mezquino que te dice *"No te la doy"*, Jim **está usando la bomba de pecera ahora mismo** en la mesita de la vereda. Como sabe electrónica y estaba aburridísimo escuchando a Kelin Duma en loop, conectó la bomba de pecera adentro del termo con una manguerita para **cebar mate automáticamente apretando un botón**, sin levantar el termo.
- **Por qué no te la da:** *"¿Estás loco, Cris? Es mi obra maestra. Sabés el laburo que da levantar el brazo cada tres minutos con esta música de fondo. Me da una fiaca existencial."*
- **Qué pasa cuando ponés su música en el parlante:** El ritmo de la batería le devuelve el nervio de baterista. Empieza a llevar el pulso con el pie y con los dedos en la reposera, se acelera, y cuando el mate automático empieza a cebar desfasado del compás de la canción (hace *bzzzz-puf* fuera de tiempo), le agarra un ataque de baterista: *"¡No, pará, va corrido de tempo este aparato del orto! Sacámelo de acá que me vuelve loco, cebemos a mano como la gente. Tomá, llevate esta porquería."*
- **Por qué funciona:** Es 100% Jim (baterista + sabe electrónica + vago por aburrimiento + compra boludeces). Nadie queda como egoísta, el chiste es visual y musical, y la razón por la que suelta el ítem nace de su oficio en la banda.

### Idea B: "La Torre de Cajas de Correo" (Precedente: *El gag del inventario inútil de Stan / Carla la Maestra de la Espada en MI1*)
Al lado de la reposera de Jim hay una pila absurda de 15 cajas cerradas de correo ("Envíos Solá") que compró por internet sin saber ni qué pidió.
- **Por qué no te la da:** *"¡Sí, boludo, llevátela! Compré una el martes pasado... o el otro. Está en una de esas cajas. Pero ni en pedo me levanto a abrirlas ahora, estoy en un estado de paz kelindumiana. Y si tocás vos me desordenás el sistema."*
- **La pista cruzada con Frames:** Frames (que es calentón y les instaló el Wi-Fi) se queja: *"Le tuve que limitar el ancho de banda del router porque se pone a comprar porquerías a las tres de la mañana cuando suena Kelin Duma."*
- **Qué pasa cuando ponés su música:** Jim se para de un salto de la reposera (*"¡Pará, qué es ese órgano, boludo!"*), recupera la energía, patea la pila de cajas con una sonrisa, saca la bomba al toque porque se acuerda exactamente del día que la compró, y te la tira al pecho.

*(Mi recomendación fuerte es la **Idea A**: aprovecha que sabe electrónica y que es baterista en un solo gag visual).*

---

## 3. Decisión de trama: ¿Rescate entero o primer paso?

**Tiene que ser el PRIMER PASO (el "Despertar"), NO el rescate entero.**

Si lo rescatás del todo acá, perdés por goleada por tres motivos de diseño:
1. **Te quedás sin segundo acto para la banda:** Si Jim ya se acordó de La Babosa, de quién es y ya quiere ir a la tapera en el minuto en que buscás una bomba de pecera para el puzzle del muerto, ¿qué hace Jim durante el resto del tramo de Felipe Solá? ¿Se queda sentado en la vereda tomando mate esperando que termines tus trámites? Te rompe la verosimilitud.
2. **Desaprovechás la dupla con Frames:** Están sentados juntos. Si rescatás a Jim del todo y a Frames lo dejás lobotomizado al lado, la escena queda renga.
3. **Cómo funciona como Primer Paso (y qué gana el juego):**
   - **Paso 1 (Acá, buscando la bomba):** El tema de The Doors / Intoxicados le **rompe la hipnosis de Kelin Duma**. Jim recupera su pulso, su carácter, se acuerda de por qué le dicen Jim y te da `item_bomba_pecera`. Pero todavía **no tiene su instrumento / no se acuerda de LA CANCIÓN o de La Babosa completa**. Queda en un estado de *"Che, me dejaste re manija con ese tema... siento que me falta algo en las manos"*.
   - **Paso 2 (El rescate de la banda, más adelante):** Cuando ya resolviste lo de Papá Cristian/la ambulancia y venís a armar la banda en serio para ir a la tapera, tenés que rescatar a **Jim y a Frames como dupla** (donde entra el chiste ya plantado de Guns N' Roses que lo hacía calentar a Frames). Ahí el jugador siente que lo que hizo en el Paso 1 tuvo consecuencias y preparó el terreno.

---

## 4. Licencia: Cómo diseñar el puzzle sin depender de The Doors

La regla del proyecto es sagrada: **ningún puzzle obligatorio puede depender de un tema que quizá no esté, y cero reclamos de Content ID.** The Doors (Warner/Elektra) es **imposible** de licenciar para un indie y un cover **sí salta en Content ID** por reconocimiento melódico.

Tenés **dos caminos blindados** que no pierden ni un gramo del homenaje al Jim real:

### Solución 1 (La más elegante): "El Sonido, no el Master" (Composición original *sound-alike* + Lore de Jim Morrison)
En los juegos clásicos (como *Full Throttle* o *Sam & Max*), cuando no podés usar un tema por derechos, componés en el estudio **15 segundos de un tema original que usa exactamente los mismos instrumentos y cadencia** (un órgano Vox Continental bien psicodélico a lo Ray Manzarek + una bata con ride bien de jazz-rock 1967), pero con una progresión de acordes y melodía 100% propia del músico del juego.
- **Cómo se llama en el `item_mp3`:** No le ponés *"The Doors - Light My Fire"*. Le ponés lo que diría un archivo bajado en un cyber de pueblo en 2004: **`rey_lagarto_organo_67.mp3`** o **`morrison_jam_vereda.mp3`**.
- **Por qué es 100% legal y anti-Content ID:** La composición y la grabación son tuyas. Ningún bot de YouTube la puede reclamar porque la melodía no existe en la base de datos de Warner.
- **Por qué mantiene el chiste y el canon intactos:** El diálogo sigue hablando de **"Jim por Jim Morrison"**, la remera desteñida tiene la cara de Morrison o un lagarto, y cuando suena ese órgano psicodélico 60s, cualquier ser humano entiende que es The Doors.

### Solución 2 (El Plan B 100% canon): Pivote a Intoxicados / Pity
El canon de Jim dice explícitamente: **"Fanático de Jim Morrison y The Doors, y de Intoxicados."**
- Si por algún motivo conseguís licencia escrita de una banda nacional del palo (o tenés un tema de rock barrial/stone firmado para el juego), la pista de "Jim Morrison" te sirve para identificar su palo musical, o la pista visual se divide entre Morrison y el Pity.
- **Recomendación:** Quedate con la **Solución 1**. El motivo del nombre ("Jim" = Jim Morrison) es demasiado bueno para perderlo, y componer 20 segundos de órgano Manzarek + batería sesentosa te cuesta cero pesos de licencia y cero riesgo en Twitch.

---

## 5. Versión final recomendada (Paso a paso + Diálogo)

### Estado inicial de `esc_casa_jim`
- **En pantalla:** `npc_jim` y `npc_frames` en la vereda con reposeras. En el medio, una mesita plegable con:
  1. Un parlante bluetooth chino (`obj_parlante_vereda`) escupiendo el jingle chato de Kelin Duma.
  2. Un "Termo-Matic" (`obj_termo_bomba`): un termo común al que Jim le injertó `item_bomba_pecera` con precintos y una manguerita que ceba sola cada 10 segundos con un *bzzzz-plop*.
- **Pista visual en Jim:** Tiene puesta una remera negra recontra desteñida (`obj_remera_jim`) donde apenas se ve la silueta de una cara con rulos largos y las letras **"...HE DOO..."**.

### Paso 1: El bloqueo (por qué no te da la bomba)
El jugador usa `MIRAR` o `COGER` en `obj_termo_bomba`, o `HABLAR CON` `npc_jim` sobre la bomba.

> **CRISTIAN:** Che, Jim, ¿eso que le metiste al termo no es una bomba de pecera?
> **JIM:** *(Sin dejar de mirar la nada, voz pachorra)* Afirmativo. Trescientos litros por hora. La compré el martes a las cuatro de la mañana por internet.
> **FRAMES:** Se compró tres. Y no tiene pecera. Le tuve que bloquear el puerto del router porque se patinaba el sueldo en envíos desde Bahía Blanca.
> **CRISTIAN:** Necesito una urgente. ¿Me la prestás?
> **JIM:** Ni en pedo, Cris. Mirá lo que es esta ingeniería: aprieto acá y el mate se ceba solo. Con lo linda y parejita que suena esta música de Kelin, levantar el brazo para cebar era un esfuerzo inhumano.
> **CRISTIAN:** *(Para sí)* Está completamente achanchado por esa radio del orto.

### Paso 2: La investigación (unir el apodo + la remera, sin que Wipi te regale todo de golpe)
Si el jugador intenta usar `item_mp3` en el parlante al azar, tiene varias pistas con nombres de archivo viejos (`01_milonga_triste.mp3`, `02_bienvenido_a_la_jungla.mp3`, `03_jinete_tormenta_67.mp3`, etc.). Si quiere deducirlo limpio:

1. **`MIRAR` a `npc_jim` (o su remera):**
   > **CRISTIAN:** Tiene esa remera desde que íbamos al polimodal. Está tan lavada que solo se lee *"HE DOO"* abajo de un flaco con rulos.

2. **`HABLAR CON` `npc_jim` → *"Che, ¿por qué te decíamos Jim si te llamás Horacio?"*:**
   > **JIM:** Sabés que recién le preguntaba eso a Frames. En el documento dice Horacio. Pero en la cuadrilla de la muni todos me dicen Jim. Qué sé yo, me habrá quedado de algún perro.
   > **WIP** *(asoma la cabeza del bolsillo de Cristian, medio dormido)*: ¡Pará, pará! No era por un perro, hermano... Era por el Rey Lagarto. El flaco del cuero negro que cantaba con el tecladito ese psicodélico... Uh, se me fue el nombre. Pero este pelado quemaba el cassette en esta misma vereda.

*(Acá el jugador une: **"Jim"** + **"...HE DOO..."** + **"Rey Lagarto / tecladito psicodélico"** = el tema `03_jinete_tormenta_67.mp3` / The Doors en el reproductor).*

### Paso 3: Feedback de errores (gracia + setup de Frames)
Si el jugador usa `item_mp3` con el tema equivocado en `obj_parlante_vereda`:
- **Si pone Tango:**
  > **JIM:** *(Ni se mueve)* Sacá eso, Cris, que ya bastante pelado estoy como para escuchar música de viejo. *(Vuelve a poner Kelin Duma).*
- **Si pone el simil Guns N' Roses (`02_bienvenido_a_la_jungla.mp3`):**
  > *(Suena un riff de viola hard rock).*
  > **FRAMES:** *(Se pone colorado de golpe y le pega un manotazo a la mesita)* ¡Apagá eso ya! ¡No sé qué es pero me hace hervir la sangre, loco, me dan ganas de revolear la reposera a la zanja!
  > **JIM:** Fua, tranquilo, Frames. Qué calentón que estás hoy.
  > **WIP** *(desde el bolsillo, bajito)*: Jeje... miralo a Frames. Todavía le toca el nervio esa viola. Acordate de esto para después, Cris.

### Paso 4: La resolución
El jugador selecciona **`03_jinete_tormenta_67.mp3`** (los 15 segundos de órgano estilo Manzarek + bata original libres de Content ID) y usa `item_mp3` en `obj_parlante_vereda`.

> *(El rayo del MP3 apaga a Kelin Duma. Entra un órgano Vox hipnótico y un ride de batería bien sesentoso).*
> **JIM:** *(Abre los ojos de golpe. El pie derecho le empieza a marcar el tempo solo contra la baldosa)* ...Epa.
> **FRAMES:** ¿Y ese órgano de iglesia borracha?
> **JIM:** Shhh. Callate, Frames. Escuchá ese ride. *(Empieza a tocar una batería invisible sobre las rodillas, cada vez más despierto)*. Ta-ka-tun, ta-ka-tun... ¡Por Jim Morrison me decían Jim, boludo! ¡Cómo me voy a olvidar de Morrison!
> *(En el medio del compás, el Termo-Matic hace **BZZZZZ-PLOP** completamente fuera de tiempo).*
> **JIM:** *(Frena en seco, indignado)* ¡No, pará! ¡Ese motorcito de mierda está entrando en contratiempo! ¡Me está arruinando el groove de la tarde!
> *(Jim arranca la bomba de pecera del termo de un tirón, desconecta la manguerita y se la tira a Cristian).*
> **JIM:** ¡Tomá, Cris, sacame este engendro de la vista que vamos a cebar a mano como corresponde!
> *(Cristian recibe `item_bomba_pecera`).*
> **JIM:** *(Se queda mirando sus propias manos, haciendo el gesto de agarrar dos palillos)* Che, Cris... qué loco. Escuché esa bata y me agarró un cosquilleo acá en las muñecas. Como si hace mil años que no le pego a un tacho. Si encontrás dónde quedó todo aquello... chiflame, ¿eh?

---

## Fuera de alcance
- **`npc_tocho`:** Está listado en el bloque `En alcance` del encabezado, pero no aparece ni una sola vez en el Canon ni en las Ideas de la escena de la vereda. No lo metí a la fuerza porque cuatro personajes hablando al mismo tiempo en la vereda (Cristian + Wipi + Jim + Frames) ya están al límite del ritmo de diálogo. Si Tocho tiene que cumplir una función acá, me falta su ficha o el beat que el autor quería para él en esta pantalla.
- **El catálogo real de bandas firmadas en `item_mp3`:** No tengo la lista cerrada de qué bandas reales ya firmaron permiso escrito. Por eso diseñé la **Solución 1** (audio *sound-alike* original libre de derechos) para que el puzzle sea 100% inmune a problemas legales desde hoy.
