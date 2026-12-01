# Auditoría Integral de Diseño, Guion y Mercado — *ARG: A Rock Game* (*La Babosa*)

**Fecha:** 1 de diciembre de 2026  
**Estado auditado:** Corte oficial de la demo decidido el 30/11/2026 (`Intro + BAR 27 → Morgue del Penna → Felipe Solá → Iglesia de López Lecube`, cerrando al tocar *Por una cabeza* en `pz_el_organo` y abrir la puerta secreta).  
**Fuentes leídas en disco (sin memoria previa):** `CLAUDE.md`, `gdd/ESTADO.md`, `gdd/RELACIONES.md`, `gdd/DIALOGOS.md`, `gdd/historia_macro.md`, `gdd/modo_demo.md`, `gdd/demo_puzzles.md`, `gdd/ideas/idea_v06.md`, `gdd/saberes.json`, `gdd/entidades.json`, `gdd/walkthroughs/morgue_v4.md`, `gdd/walkthroughs/felipe_sola_v1.md`, `gdd/walkthroughs/felipe_sola_gasoil_paso_a_paso.md`, `gdd/walkthroughs/felipe_sola_gasoil_walkthrough_completo.md`, fichas de personajes (`npc_tocho`, `npc_wip`, `npc_papa_cristian`, `npc_jim`, `npc_frames`, `npc_kelin_duma`), `output/items/item_servilleta/item_servilleta.md`, `gdd/debates/2026-11-03_intro_textos_trailer.md`, y salida en vivo de `python3 scripts/validar.py`.

---

## 0. Veredicto Ejecutivo (Sin Anestesia)

Voy a empezar con la noticia buena para que no me tires un piano desde una combi en pendiente: **tenés un juego con alma de verdad**. En un mercado indie ahogado en aventuras gráficas genéricas sobre "detectives cínicos en un futuro cyberpunk" o "niñas tristes en bosques alegóricos", un rockero barrial de 44 años de Felipe Solá que muere aplastado por un piano confiscado, negocia su resurrección con un Club 27 en bancarrota por falta de regalías y resuelve la mitad de sus problemas con una planta de marihuana atendiendo el teléfono como "Despacho" **es oro puro**.

Ahora la noticia mala —porque para aplaudirte ya tenés a tus amigos y a las IAs complacientes—: **hoy tenés un juego excelente atrapado adentro de un Frankenstein documental y con un final de demo que todavía vive en PowerPoint.**

El corte que decidiste el 30/11 (cerrar en la Iglesia de López Lecube abriendo la puerta secreta con *Por una cabeza*) es **narrativa y comercialmente mucho más inteligente** que el viejo corte en el cementerio. Pero tiene tres problemas inmediatos:

1. **Tu clímax de demo (`pz_el_organo`) hoy es un trámite de copiar números**, justo después de que el jugador ya copió el `37` en la morgue y el `492012`/`3421` en la estación. Si tu cierre musical se siente como cargar un CBU en homebanking, perdiste el aplauso final.
2. **El desarrollo concurrente con varias IAs dejó contradicciones vivas** entre Unity y el GDD (62 avisos de `validar.py`, contradicciones escritas el mismo día en el mismo archivo, y un hueco narrativo en la morgue donde desapareció `pz_familia_avisada`).
3. **Tenés dos minas antipersona internacionales** antes de salir a Steam/Kickstarter: los derechos de imagen/voz del **Club 27** y el elefante radioactivo de **usar arte generado con IA para vender un juego cuyo villano es el arte generado con IA**.

Debajo va la autopsia completa y el plan quirúrgico para cerrar la demo como un producto profesional.

---

## 1. Auditoría Narrativa y de Guion

### Lo que ya es brillante (no lo toques ni bajo tortura)

- **La premisa egoísta del BAR 27:** Que Kurt y compañía no te revivan por un discurso cursi sobre "el poder del arte", sino porque llevan 6 meses sin cobrar regalías, Brian Jones se está volviendo transparente y les van a cortar la luz, es **escritura de comedia de primer nivel**. Es cínica, memorable y desarma cualquier cursilería desde el minuto uno.
- **El defecto interno de Cristian (*esconderse en la logística*):** Haber unido el arquetipo del jugador de point & click (el tipo que resuelve trámites desde atrás con objetos) con el pánico escénico de Cristian ("cuatro giras, cero conciertos") es una de las mejores ideas de diseño narrativo que vi en años. Y que hayas eliminado el "doble tono de voz" (29/11) fue un acierto enorme: Cristian ya recuperó la memoria en el BAR 27; su personalidad es una sola, seca, ácida y cansada.
- **El tango con Papá (`pz_por_una_cabeza`):** Es el corazón de la demo. Que el jugador use un aparato absurdo (un MP3 modificado que dispara rayos) para algo profundamente íntimo —devolverle la memoria a su viejo con Gardel— y que al final Papá pregunte *"¿Te quedás un ratito a escucharla conmigo?"* dándote la opción real de quedarte en silencio o huir hacia la logística, **es digno de los mejores momentos de *Grim Fandango* o *To the Moon***.
- **Wipi como "Despacho":** Una planta de faso con gorrito rasta fácilmente podría haber quedado en chiste de secundaria de 2004. Convertirlo en el operador de "Despacho" que sostiene una estafa telefónica contra un ambulanciero estresado mientras vos robás gasoil lo eleva a **comedia clásica de LucasArts**.
- **Los gags cortos con puntería:** *"¿Y por qué lo pusiste afuera?" / "Porque es público."*, *"¿Tenés pecera?" / "Tengo mesa."*, *"Era cremación y hubo viento"*, y Frames pasando de caballero inglés a *"¡EL MATE! …Disculpá."* tienen timing impecable.

### Lo que flojea y pide bisturí de guionista

1. **¿Dónde está la música en los primeros 15 minutos?**
   - El juego se llama *A Rock Game* / *La Babosa: Save the Music*. Sin embargo, toda la Morgue es burocracia hospitalaria, y gran parte de Felipe Solá es logística de gasoil.
   - **Diagnóstico:** Los puzzles son buenísimos, pero la *música* solo aparece de verdad en el living (el tango) y al final (el órgano). En la morgue y la estación, la música es apenas ruido de fondo.
   - **Sugerencia:** Usá la radio/tele de Kelin Duma como **personaje cómico insoportable**. En la demo, Kelin casi no tiene voz ni frases memorables fuera de la intro. Metele 2 o 3 snippets cortitos y exasperantes de radio/TV (locutores hipnotizados diciendo barbaridades corporativas tipo *"Escuchás el éxito número 1 de la semana, y también el 2, y el 3: Kelin Duma"*). Eso mantiene vivo al villano durante toda la demo y hace que el jugador **odie** a Kelin antes de conocerlo.

2. **El salto fantasma entre la Morgue y la Estación (`pz_escapar_de_la_ambulancia`):**
   - En Unity, Cristian se sube a la camilla en Bahía Blanca, viaja por el mapa, y de pronto aparece parado en la estación de servicio de Felipe Solá (Seteo 1) con una zona prohibida y la única salida es el mapa del pueblo.
   - **Diagnóstico:** En `entidades.json`, `pz_escapar_de_la_ambulancia` sigue como `propuesto ("a definir")`. Si el jugador pasa de "me cargan en la ambulancia" a "estoy parado en la vereda de la estación" sin ver cómo se bajó, se siente un corte de presupuesto.
   - **Sugerencia:** **NO agregues un puzzle nuevo ahí** (alargaría la demo innecesariamente y retrasaría la llegada a la casa de Papá). Resolvé la bajada con una **micro-viñeta de 4 segundos o 2 paneles estilo cómic** (puerta trasera que se abre un poquito, Cristian mira, el chofer se mete al kiosco a quejarse, Cristian salta y se acomoda el saco roto). Barato, cómico y cierra el bache narrativo.

3. **El misterio sin resolver de "Por qué Papá no sabe que Cristian murió":**
   - En el diseño de `morgue_v4.md` (14/11), esto se resolvía con `pz_familia_avisada` (marcar AVISADO en la planilla con la hojita de faso del camillero).
   - En **Unity** (`gdd/DIALOGOS.md`), `pz_familia_avisada` **no existe**.
   - **Diagnóstico:** Como guionista, si el jugador despierta en una morgue con su ficha real (`Cristian Gutiérrez`) y 10 minutos después entra a la casa de su padre y el viejo le pregunta *"¿Cómo te va en la oficina en Bahía?"*, un jugador atento se pregunta: *"¿Y el hospital nunca avisó?"*.
   - **Sugerencia:** Tenés dos salidas limpias y baratas:
     - **Opción A (cero arte extra):** Que el chofer en el intercomunicador de la morgue tire al pasar la excusa cómica: *"El fumón del camillero nunca le avisa a las familias, se olvida siempre; por eso acá se acumulan los fiambres."* En una línea cerraste el hueco sin agregar un puzzle.
     - **Opción B:** Implementar `pz_familia_avisada` si querés sumar un gag más en la morgue (aunque hoy la morgue ya tiene muy buen ritmo sin él).

4. **La Servilleta en pantalla vs. el idioma del juego:**
   - En `output/items/item_servilleta/item_servilleta.md` consta que el prefab `ServilletaUI` muestra la imagen **en inglés** (`servilleta-bar-27-instrucciones-en.png`), mientras los subtítulos de Unity están en **español**.
   - Para la demo pública, texto diegético en pantalla (servilleta, planilla de la morgue, remito, carteles) tiene que coincidir con el idioma seleccionado, o ofrecer subtítulo/transcripción limpia al examinar.

---

## 2. Auditoría de Consistencia (El "Síndrome de la Orquesta con Varias IAs")

Cuando trabajás en paralelo con varias IAs y cambiás cosas directo en Unity, pasa exactamente lo que acaba de pasar acá: **Unity avanzó 20 kilómetros y el GDD se quedó mirando el paisaje.** Al correr `python3 scripts/validar.py` hoy aparecieron **62 avisos**. Estos son los choques reales que hay que limpiar antes de seguir:

| # | Contradicción detectada hoy en el repo | Qué dice un lado | Qué dice el otro | Impacto |
|---|---|---|---|---|
| 1 | **La prueba de Wipi (mismo archivo, mismo día 30/11)** | `felipe_sola_gasoil_paso_a_paso.md` L34: *«¿cuántos guitarristas hacen falta para cambiar una lamparita?»* (sin Charly García) | `felipe_sola_gasoil_paso_a_paso.md` L321: *«se conserva ¿Quién es Charly García? / Dios.»* | **Alto.** Dos IAs/rondas del 30/11 se pisaron la decisión. Hay que fijar una sola en Unity y borrar la otra del doc. |
| 2 | **Qué abre el órgano de López Lecube** | `demo_puzzles.md` / `entidades.json` (`pz_el_portal`): el órgano es el **portal al BAR 27** | `felipe_sola_v1.md` / `entidades.json` (`pz_el_organo`): el órgano abre **la entrada secreta a La Tapera** | **Crítico (es el final de la demo).** Si abre La Tapera, definí explícitamente si el BAR 27 se accede con *otra* melodía en el mismo órgano o por otro medio. |
| 3 | **Morgue en GDD vs. Morgue en Unity** | `morgue_v4.md`: cajón 14, escenario `esc_playon_penna` con chofer cara a cara, `pz_familia_avisada` obligatorio | Unity (`DIALOGOS.md`): cajón 37, intercomunicador con voz de lata (sin playón), sin `pz_familia_avisada` | **Alto.** El GDD describe una morgue que no es la que está programada. |
| 4 | **Lo de Jim: Pasillo + Carrete vs. Interior + Mesa** | `entidades.json` / `RELACIONES.md`: `esc_pasillo_casa_jim` aprobado, `pz_el_control_de_la_mesa` cableado ahí | Unity (`DIALOGOS.md`): todo pasa en `CasaJimInterior` con mesa de madera de pata corta y billetera como calza | **Medio.** Cualquier IA que lea `entidades.json` va a volver a proponerte el carrete y el control como calza. |
| 5 | **Formación de La Babosa y Axel** | `idea_v06.md` sigue listando a Maira (descartada), al bajista sin nombre y a Axel como 2ª guitarra | `npc_tocho.md` y `npc_kelin_duma.md`: Tocho (voz/1ª), Frames (2ª), Jim (batería), Axel (bajo) | **Medio.** `npc_kelin_duma.md` L19 todavía dice que Axel *"estuvo al lado de Tocho en el mismo escenario"*, pero `npc_tocho.md` fija que **La Babosa nunca tocó en vivo**. ¡Ojo con esa contradicción! |
| 6 | **Cronología "6 meses" vs. "todos estos años"** | Decisión oficial 30/11: pasaron **6 meses** desde el Evento | `npc_wip.md` L54 dice *"todos estos años"* y `morgue_v4.md` / planilla gráfica de Unity todavía imprime `2026` | **Bajo/Medio.** Fácil de barrer con un buscar-y-reemplazar. |
| 7 | **Celular fantasma y llaves** | Decisión 28/11: **no hay llaves ni celular** en el inventario | `felipe_sola_gasoil_paso_a_paso.md` L134 todavía documenta `Celular · Examinar` y `DIALOGOS.md` menciona `Examinar_*` para llaves | **Bajo.** Limpiar scripts/docs viejos para que no queden ítems zombis. |
| 8 | **Sistema de verbos** | `historia_macro.md` sección 10 y `demo_puzzles.md` siguen hablando de la **barra de 9 verbos de Thimbleweed Park** y verbos efímeros | Unity implementa la **rueda punk de 6 verbos** (`Mirar, Examinar, Usar, Empujar, Hablar, Agarrar`) en modo *Choose Hotspot Then Interaction* | **Alto.** Toda la discusión sobre "verbos efímeros" de `historia_macro.md` ya no aplica a la rueda contextual de 6 gajos. |
| 9 | **Canon formal vacío** | `gdd/historia_macro.md` secciones 1 a 8 siguen con `<placeholders>` | Todo el canon real está desperdigado entre `idea_v06.md` y 5 walkthroughs | **Medio.** Urge promover lo aprobado a `historia_macro.md` para que todas las IAs lean una sola Biblia. |

---

## 3. Alcance Internacional y Riesgos Comerciales / Legales

### Lo que juega A FAVOR afuera (y no debés diluir)
Muchos desarrolladores latinoamericanos cometen el error de "neutralizar" tanto su juego que termina pareciendo hecho por una IA en Ohio. **No hagas eso.**

- **Felipe Solá, Bahía Blanca, el mate y Gardel son tu diferenciador.** En Steam, el público de aventuras gráficas ama viajar a lugares específicos con identidad real (*Broken Sword* en París, *Norco* en Luisiana, *Disco Elysium* en Revachol, *Kentucky Route Zero* en la ruta rural estadounidense). Un pueblo polvoriento de la provincia de Buenos Aires con un taller de electrónica donde dos tipos toman mate y un viejo revive con Gardel es **exótico, cálido y memorable** para un jugador en Alemania, EE. UU. o Japón.
- ***Por una cabeza* es el pasaporte internacional perfecto.** Gracias al cine (*Perfume de Mujer*, *Mentiras Verdaderas*, *La lista de Schindler*), es probablemente la melodía argentina más reconocida del planeta. Haber cambiado la pista a *"un tango sobre una carrera de caballos"* (*a tango about a horse race*) fue un gol de media cancha: funciona perfecto en inglés, alemán, francés y japonés.
- **El voseo en español** suma muchísimo carácter (siempre evitando lunfardo hermético que ni un mexicano o un español entiendan). En inglés, el equivalente de tono no es "inglés neutro de manual", sino un inglés seco, irónico y callejero estilo *Full Throttle* / *The Big Lebowski*.

### Los 4 escollos que SÍ pueden lastimarte afuera

1. **La prueba de Wipi: Charly García vs. los 5 guitarristas.**
   - Si el objetivo es alcance internacional, **gana por goleada el chiste de los 5 guitarristas cambiando la lamparita** (versión L34 del 30/11). ¿Por qué? Porque en inglés *"Who is Charly García?" / "God."* deja al 95% de los jugadores fuera de Sudamérica pensando *"¿Es un personaje del juego que me perdí?"*. En cambio, *"How many guitarists does it take to change a lightbulb? — Five: one to change it, and four to say they would've done it better"* se entiende en Tokio, Berlín y Bahía Blanca, y **además refuerza que Cristian es guitarrista**. Si querés dejar el guiño a Charly, dejalo como un póster en la pared o un easter egg en español, no como el gag central del reencuentro.
2. **YPF en el remito y los diálogos (Trademark + Localización).**
   - En Unity pasaste de "La Reserva" a **YPF**. Para un público argentino es muy gracioso y realista, pero: (a) **YPF es una marca registrada real** (riesgo innecesario en un juego comercial de Steam), y (b) fuera de Argentina/España nadie sabe qué es YPF.
   - **Sugerencia:** Usá una marca ficticia con guiño argentino que sea transparente en inglés (ej. **Y.P.G.** o **PetroPampa** o **La Reserva**). Un cartel que diga *PetroPampa — 2,000L Diesel* se entiende en todo el mundo y no te trae cartas documento.
3. **Los 5 del BAR 27 (Riesgo Legal Real — Bloqueante P0).**
   - Usar el nombre, rostro y voz clonada de **Kurt Cobain, Jimi Hendrix, Janis Joplin, Jim Morrison y Brian Jones** en un juego comercial con Kickstarter y Steam **es jugar a la ruleta rusa con 5 balas en el tambor**. Los patrimonios (*estates*) de Hendrix y Cobain son famosos por litigar agresivamente por uso comercial no autorizado de nombre e imagen.
   - Ya demostraste criterio impecable al reemplazar a Ayrton Senna por el Salón de los Decapitados (1793). Hacé lo mismo con el BAR 27 antes de publicar la demo: **parodias cariñosas e inconfundibles** (ej. "El Zurdo", "La Reina del Blues", "El Rey Lagarto", "El Rubio de Seattle" — o nombres guiñados + siluetas/caricaturas propias que no clonen fotos ni voces reales). Todo el mundo va a entender el chiste en 0,2 segundos y dormís tranquilo.
4. **La Bomba de PR: Arte con IA en un juego cuyo villano es la IA.**
   - En `idea_v06.md` ya está anotado con 🔥, pero hay que decirlo todavía más fuerte: **hoy en Steam es obligatorio declarar el uso de IA generativa en la página de tienda**, y el nicho de aventuras gráficas point & click es uno de los más hostiles al arte IA del mercado. Si lanzás una demo donde tu discurso es *"#SAVETHEMUSIC contra la música de plástico sin alma hecha por IA"* y los jugadores ven arte de Midjourney o voces de IA sin una postura honesta, te van a devorar en Reddit y los comentarios de Steam antes de probar el primer puzzle.
   - **Estrategia de mitigación para el fundraising:** Sé **100% transparente y usalo a favor del Kickstarter**: declaralo de frente en el pitch (*"Esta demo fue prototipada por un desarrollador solo con herramientas de IA para demostrar el gameplay, el guion y el humor; el objetivo de este Kickstarter es contratar artistas 2D, actores de voz y músicos humanos reales para reemplazar el 100% del arte y las voces de la versión final — literal #SaveTheArt"*). Convertís tu mayor debilidad en el mejor argumento de campaña del año.
5. **Wipi y la voz jamaiquina en inglés:**
   - En el mercado anglosajón, un personaje con gorro rasta y acento jamaiquino escrito por alguien fuera de esa cultura corre riesgo de leerse como estereotipo si se exagera el dialecto (*"ya mon"* cada dos palabras). Mantené el foco en que es **una planta de marihuana colgada, leal y fanática del reggae/dub** (otra víctima del Evento que perdió a Bob Marley y Peter Tosh), y si se graba voz en inglés, que sea cálida, relajada y con buen gusto, nunca una caricatura.

---

## 4. Auditoría Forense de los Puzzles de la Demo

### Revisión puzzle por puzzle (Estado real de Unity + Cierre en la Iglesia)

| Puzzle | Escenario | Diversión | Lógica | ¿Puntos muertos / Softlocks? | Diagnóstico y ajuste fino |
|---|---|---|---|---|---|
| **`pz_la_ropa` / Cajón 37** | Morgue | 7/10 | 9/10 | No | Buen tutorial silencioso de `Mirar` → `Usar`. La servilleta dentro del cajón cerrado es un gran beat narrativo. **Ajuste:** Asegurar que el teclado numérico de 50 cajones sea rápido y no frustre al que no lee el 37 primero. |
| **`pz_leer_la_planilla` + `pz_la_placa` + `pz_hacerse_cargo`** | Morgue | 8,5/10 | 9/10 | No (excelente red de seguridad) | **De lo mejor del arranque.** La excusa de la placa de peso (dos empleados peleados que compraron un gadget para no saludarse) es brillante. La red de seguridad (si te subís sin cambiar la ficha, el chofer te devuelve la camilla) es diseño maestro. **Ajuste:** Aclarar la pequeña discordancia gráfica de la planilla (`Felipe Sola` vs `Darregueira`) y resolver en 1 línea por qué nadie avisó a la familia. |
| **`pz_por_una_cabeza`** | Living Papá | 9/10 | 8,5/10 | No | **Pico emocional y mecánico de la demo.** La preescucha en el MP3 + el contraste entre poner rock (rechazo) y tango (despertar + apagar tele) es impecable. **Riesgo único:** Si el jugador nunca hace `Examinar` sobre el MP3 en el inventario, puede no entender la mecánica del "rayo des-kelindumizador". **Ajuste:** Si intenta `Usar` el MP3 directo sobre el parlante o la tele, que Cristian mire el sticker y explique el rayo automáticamente. |
| **`pz_el_control_de_la_mesa`** | Lo de Jim + Living | 9/10 | 9,5/10 | No | **Nivel LucasArts 1993.** Convertir la billetera vacía (que parecía un chiste de pobreza de la morgue) en la calza física de la mesa, mientras el control remoto de Papá entrega las pilas AA, es reciclaje de inventario de libro de texto. Bien cubierto el intento con el control sin pilas. |
| **`pz_la_llamada_falsa`** | Estación + Lo de Jim | 9,5/10 | 9/10 | **Revisar 1 caso borde** (ver abajo) | **Pico cómico de la demo.** El timbre por evento al mirar tanque/remito eliminó el tiempo muerto; el discado en 1 clic y las 2 preguntas ágiles (29/11) limpiaron la burocracia; Wipi como "Despacho" es inolvidable. **Riesgo:** Backtracking (5 viajes de mapa en el tramo final). **Caso borde a testear:** ¿Qué pasa si el jugador deja a Wipi al teléfono, va a la estación **sin haber combinado todavía las pilas con la bomba o la bomba con el bidón**? Debe poder combinarlo ahí mismo o volver a buscar lo que falte sin quedar trabado. |
| **`pz_el_organo` *(cierre demo)*** | Iglesia López Lecube | **5/10 (hoy)** → **9/10 (con ajuste)** | 8/10 | **Riesgo de fricción por fuelle** | **⚠️ ALERTA ROJA.** Tal como está diseñado hoy en papel (libro con números `1-2-3...` → tocar teclas numeradas `1-2-3...` mientras apretás una tecla de fuelle), **repite por tercera vez el patrón "leer número y copiarlo"** (ya lo hiciste en el cajón 37 y en el remito 3421). Además, si el fuelle exige timing/coordinación en tiempo real, contradice la política de aventura accesible sin estrés motriz. |

### Cómo arreglar `pz_el_organo` para que sea un cierre de demo INOLVIDABLE

Tenés la herramienta perfecta ya programada desde el 30/11: **la preescucha local del MP3** (que ya tiene cargado *Por una cabeza*). Usala para que el cierre sea musical de verdad, accesible para gente sin oído musical y **cero "copiar números"**:

1. **El problema observable:** En el atril está la partitura numerada de *Por una cabeza* (8 notas), pero **las últimas 2 o 3 cifras están borradas por humedad/cera de vela** (o a 2 teclas del órgano se les salió la etiqueta del número).
2. **La solución deducible (doble vía, 100% justa):**
   - El jugador que conoce la melodía o tiene oído la saca probando (sin penalidad al equivocarse).
   - El jugador que **no sabe música** abre su MP3 (o hackea el parlante de la iglesia si hay uno) y **escucha *Por una cabeza*** para comparar qué tecla suena igual — y/o Wipi te tira una pista visual/rítmica simpática (*"Más arriba, hermano, esa sonó a gato pisado"*).
3. **Qué hacemos con el fuelle (cero estrés motriz):** En vez de obligarte a apretar una tecla de fuelle en tiempo real mientras hacés clic en las notas, **el fuelle es un micro-puzzle ambiental de 1 paso**: el pedal del fuelle está duro/trancado o necesita peso constante → **dejás a Wipi (su maceta) arriba del pedal** o le pedís a Wipi que bombee (*"Dale, hermano, hacé un poco de pierna"* — *"¿Qué piernas, man?"*), o usás un objeto pesado de la iglesia (un misal grueso). Así el fuelle es un chiste, no un obstáculo de destreza.
4. **La recompensa visual y sonora (el cliffhanger):** Al acertar la última nota de la frase de *Por una cabeza*, **el órgano completa el acorde triunfal**, un mecanismo antiguo retumba, **se corre el altar / se abre una compuerta secreta en el piso iluminada con luz cálida roja/ámbar** (contraste de tu Guía de Arte: música humana = cálido), Cristian y Wipi se asoman, se oye un acorde de guitarra eléctrica lejana... **CORTE A NEGRO → "TO BE CONTINUED — #SAVETHEMUSIC" → Botón de Wishlist en Steam / Kickstarter.**

---

## 5. Comparativa contra 6 Aventuras Gráficas Aclamadas por la Crítica

Para calibrar si tus puzzles están a la altura de las ligas mayores, los comparamos contra **6 referentes críticos** (clásicos y modernos) evaluando **dificultad, creatividad, integración narrativa, sistema de pistas y fricción**.

| Juego (Año) | Crítica (Metacritic / Consenso) | Dificultad promedio | Creatividad de puzzles | Integración narrativa | Sistema de pistas | Lección directa para *ARG* |
|---|---|---|---|---|---|---|
| ***The Secret of Monkey Island*** (1990) | Clásico canónico (~86+ en Special Ed.) | Media (curva corta-corta-larga) | Muy alta (comedia lateral justa, ej. polea de pollo, duelos de insultos) | Excelente | Ninguno original (hints en Special Ed.) | **Tu nivel actual en Felipe Solá compite muy bien con Part One.** La billetera-calza y Despacho Wipi tienen el mismo ADN de comedia lógica. Cuidá no perder la variedad: MI1 alterna inventario, diálogo y exploración; no repitas 3 veces "leer código numérico". |
| ***Day of the Tentacle*** (1993) | ~87 (Remastered) | Media-Alta | Legendaria (causalidad temporal, 3 inventarios) | Excepcional | Ninguno | DOTT triunfa porque el jugador **siempre entiende la regla física del absurdo** ("si pongo vino en el pasado, en el futuro es vinagre"). Tu regla del **rayo del MP3** necesita esa misma claridad instantánea antes de usarla. |
| ***Loom*** (1990) | Clásico de culto (pionero musical) | Baja-Media (*"diseñado para terminarse"*) | Altísima (interfaz musical sin inventario, hechizos reversibles) | Total (música = verbo) | Ninguno (pedía papel y lápiz) | **Lección crítica para `pz_el_organo`:** *Loom* fue amado por su fluidez pero criticado en accesibilidad por depender del oído puro. Tu idea de teclas numeradas + audio opcional del MP3 supera el fallo de accesibilidad de *Loom*, siempre que le agregues un mínimo de deducción para que no sea mecánico. |
| ***Grim Fandango*** (1998) | ~84–94 (según edición) | Alta (picos de frustración) | Muy alta en concepto, irregular en ejecución | Obra maestra (más allá burocrático) | Ninguno | **Es tu espejo temático directo** (más allá con expedientes y burocracia). La lección que dejó *Grim Fandango*: **un puzzle obtuso frena una gran comedia.** Tus redes de seguridad (la camilla que vuelve sola, el timbre por evento, la preescucha) ya te ponen **por delante de Grim Fandango en UX**. |
| ***Machinarium*** (2009) | ~85 | Alta (puzzles mecánicos/lógicos) | Altísima (sin una sola palabra de texto) | Total (historia por globos dibujados) | **Brillante (2 niveles):** pista visual rápida + libro de walkthrough tras minijuego | **Lección para alcance internacional:** cuando un puzzle se explica con feedback visual (como la mesa que se inclina y el mate temblando, o el parlante tirando ondas), **viaja a cualquier idioma sin perder nada**. Potenciá el feedback visual en el órgano y el MP3. |
| ***Return to Monkey Island*** (2022) *(+ Thimbleweed Park, 2017, ~84)* | ~87 | Baja-Media (2 modos: Casual / Hard) | Alta, ultra depurada, cero relleno | Muy alta | **Estándar de oro moderno:** Libro de pistas diegético escalonado (nudge → pista → solución) | **Tu Wipi HUD ya está a un paso del Hint Book de *Return to Monkey Island*.** Hoy Wipi da 1 pista directa; si le ponés **2 niveles** (1er clic: chiste/empujoncito vago; 2do clic: pista concreta), evitás spoilear al jugador que solo quería charlar con Wipi y contentás tanto a veteranos como a casuales. |
| ***ARG: A Rock Game* (Demo 2026)** | *En desarrollo* | **Baja-Media (accesible, bien calibrada)** | **Muy alta en Felipe Solá (8,5/10), Media en Morgue (7,5/10), Baja hoy en Iglesia (5/10)** | **Excelente** (el tango y Despacho son top tier) | **Muy bueno** (Wipi HUD siempre a mano, mejorable a 2 niveles) | **Diagnóstico global:** Estás en la zona dulce moderna (más cerca de *Return to Monkey Island* y *Monkey Island 1* que de los bloqueos crueles de *Grim Fandango*). Si elevás `pz_el_organo` y reducís la sensación de trámite en el backtracking del gasoil, **tus puzzles tienen nivel comercial internacional real.** |

### Resumen del posicionamiento de tus puzzles
- **¿Son divertidos?** Sí, mucho. Especialmente de la mitad en adelante (living + taller de Jim + estafa telefónica).
- **¿Tienen lógica?** Sí. Se nota muchísimo el trabajo que hiciste desde el 18/11 aplicando la regla de motivación deducible: no hay *moon logic* ni combinaciones absurdas de "usar goma de pollo con cactus".
- **¿Tienen puntos muertos?** No hay dead ends estructurales conocidos (el de Wipi atrapado al teléfono tras cargar la camioneta ya se cerró el 27/11). Solo queda testear en partida real el **orden raro del inventario** en el tramo del gasoil (ir a la estación con Wipi al teléfono sin la bomba armada) y la **visita temprana a lo de Jim** (ahora que lo de Jim arranca deshabilitado hasta la pista del tanque, ese riesgo bajó casi a cero).

---

## 6. Qué prestar atención para CERRAR la Demo (Checklist Priorizado)

Tu mayor enemigo hoy no es la falta de talento: es el **scope creep** (seguir agregando ideas mientras el cierre de la demo no existe en Unity). Usá esta lista para cerrar la demo con llave.

### 🔥 P0 — Bloqueantes (Sin esto, la demo NO sale)

1. **Construir e implementar `esc_iglesia_lopez_lecube` + `pz_el_organo` en Unity.**
   - Rediseñar `pz_el_organo` con el giro musical/deductivo (2-3 notas faltantes deducibles con el MP3 + fuelle resuelto por objeto/Wipi sin timing).
   - Definir y dibujar **qué se abre** (compuerta/altar con luz cálida de música real) y cerrar la demo ahí con un cliffhanger potente + pantalla de cierre con CTA (*Wishlist on Steam / Follow on Kickstarter*).
   - Definir en el canon si el órgano abre solo La Tapera o también el portal al BAR 27 (con otra melodía) para no dejar incoherencias con el juego completo.
2. **Resolver el estatus legal del Club 27 antes de publicar nada.**
   - Decidir hoy si los 5 del BAR 27 pasan a ser parodias con nombres/apodos y caras propias no demandables. **No subas una demo pública a Steam/itch.io con Kurt Cobain y Jimi Hendrix literales.**
3. **Unificar idioma de assets diegéticos (ES / EN).**
   - Hoy la servilleta en Unity está en inglés dentro de un build en español, y la planilla tiene texto en inglés (`TODAY`). Para la demo, elegí si lanzás bilingüe (ES + EN desde el día 1 — **altamente recomendado para Steam/Kickstarter**) y hacé que **Servilleta, Remito y Planilla** tengan versión localizada o subtítulo claro en ambos idiomas.
4. **Barrer las 3 contradicciones vivas en Unity:**
   - Fijar **una sola prueba de Wipi** (recomendado: los 5 guitarristas y la lamparita para versión internacional).
   - Cambiar **YPF** por una marca ficticia en el remito y los diálogos (evita trademark + mejora traducción).
   - Cerrar con 1 línea de diálogo el porqué nadie avisó a Papá de la muerte de Cristian (y la pequeña discordancia `Felipe Sola` vs `Darregueira` en la planilla).
5. **Cerrar el salto de la ambulancia** con una micro-viñeta de 3-5 segundos bajando en la estación (sin agregar puzzle).

### ⚡ P1 — Alto impacto (Lo que hace que la gente comparta la demo y ponga plata)

6. **Wipi HUD en 2 niveles de pista:**
   - Primer clic en *"¿Qué hago ahora?"* → empujoncito sutil con chiste. Segundo clic → pista explícita. Evita que el jugador sienta que el juego le sopla todo demasiado rápido (la queja clásica de los veteranos en *Return to Monkey Island*).
7. **Playtest ciego con 5 personas que NO conozcan el proyecto (al menos 2 fuera de Argentina y 1 que no juegue aventuras gráficas).**
   - Medí dos números reales: **duración total** (apuntá a 25–35 minutos redondos) y **dónde frenan más de 2 minutos sin entender qué hacer** (sospechosos principales: el rayo del MP3, el salto a la estación y el backtracking del gasoil).
8. **Asegurar el "momento rayo del MP3" a prueba de distraídos:**
   - Si el jugador intenta `Usar` el MP3 en el parlante sin haber examinado el sticker atrás, que Cristian lo dé vuelta y lo lea en ese mismo instante.
9. **Definir la postura pública sobre la IA (para la página de Steam / Kickstarter / Devlog):**
   - Escribí un párrafo honesto, valiente y con humor explicando que la demo usa arte/voces prototipadas con IA por ser un dev solo, y que los fondos son para reemplazarlo por artistas y músicos humanos.
10. **Actualizar el GDD una sola vez y congelarlo para la demo:**
    - Promover lo canonizado a `gdd/historia_macro.md`, marcar `esc_casa_jim_interior` como el escenario vigente en `entidades.json` (y archivar `esc_pasillo_casa_jim`), y bajar los 62 avisos de `validar.py` a menos de 10 para que las otras IAs dejen de reintroducir diseños muertos.

### 🧊 P2 — Post-demo (No tocar hasta que la demo esté cerrada y publicada)

- Todo lo de La Tapera, Palito, La Sede, El Cabeza, el Cementerio, los rescates de Jim y Frames, y el clímax con Axel/Kelin.
- Las tarjetas de memoria coleccionables de bandas reales (`gdd/bandas_en_el_juego.md`).
- La idea de meter una IA conversacional real dentro de Wipi (en la demo **ni loco**: caro, lento, rompe la comedia guionada y contradice el tema del juego).

---

## 7. Palabra final del guionista

Tenés algo muy raro en el desarrollo indie: **un protagonista de 44 años con una herida real, un homenaje sincero a gente querida que no cae en el melodrama, y chistes que de verdad dan risa.** La estructura de la demo —Morgue → Tango con Papá → Robo de gasoil con una planta en Despacho → Órgano secreto en la iglesia— tiene arco, tiene variedad emocional y demuestra todo lo que promete el juego completo.

No agregues un solo escenario más. Arreglá el cierre del órgano para que sea un momento musical memorable, blindate legalmente con el Club 27 y la marca de nafta, hacé 5 playtests en silencio anotando dónde se traba la gente, y **sacá esta demo al mundo**.
