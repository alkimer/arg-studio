# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | sí (`.claude/gemini_biblia.md`) |
| **Fecha** | 2026-11-18 |
| **Contexto enviado** | /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/b31610f7-a042-453a-bf1e-388223fc9c38/scratchpad/encargo_gasoil_r2.md gdd/walkthroughs/gasoil_felipe_sola_v1.md |

## Pregunta

Leé el encargo y los walkthroughs adjuntos y respondé punto por punto, en español rioplatense.

## Respuesta

Acá tenés la auditoría completa del tramo, revisando la jugabilidad real con los 9 verbos en mano y buscando por dónde el jugador real va a romper las secuencias o cerrar el juego.

---

## Lo que hay que defender
- **El Tronco Común (T6–T16) — La curación de Papá Cristian con el tango:** Funciona bárbaro porque el diseño es cerrado (un solo cuarto), la pista de Wipi ("del cajón, creo") dirige la mirada sin regalar la combinación, y el paso T12 (probar otra música y fallar) le enseña al jugador qué está buscando sin penalizarlo. No se toca.
- **El paso 1.14 (Propuesta 1) — Wipi haciéndose pasar por el muerto:** Es el mejor gag jugable de las tres propuestas. Usa a Wipi como objeto físico en el mundo (no solo como un botón de pistas en el inventario), aprovecha el *lore* inmediato de la morgue y resuelve un puzzle de sigilo sin necesidad de cronómetros.
- **La cadena de deuda (Propuesta 2, pasos 2.2 a 2.4 y 2.10):** A nivel narrativo es impecable. Pagar gasoil tachando una deuda ajena en una libreta de almacén es 100% pueblo bonaerense, tiene lógica interna perfecta y no requiere combinar objetos raros, sino entender las relaciones del pueblo.

---

## Hallazgos (Puntos 1 y 3 del encargo: pasos a ciegas, trabas y diálogos)

### H1 · Propuesta 1 (1.14): Moon logic y salto de estado en el plan del muerto · 🔴 grave
- **Qué falla:** El jugador no tiene ninguna razón lógica para usar una planta de marihuana con la puerta trasera de una ambulancia, y el paso 1.13 no cambia el estado del mundo.
- **Caso concreto:** En 1.13 el jugador le dice al chofer "vi a tu muerto", el chofer dice "vuelve solo" y no hace nada. Frustrado porque el diálogo no sirvió, el jugador tiene que adivinar por arte de magia que ahora debe hacer `Usar` `item_wipi` con `puerta_trasera_ambulancia` para que Wipi imite a un fantasma. Además, si no hizo el 1.13 antes, ¿por qué Wipi sabría que hay un muerto perdido?
- **Propuesta (y diálogo necesario):** Cuando falla el intento de robo en 1.12 y post-charla 1.13, al hacer `Hablar con` Wipi en el inventario (o automático al terminar 1.13), Wipi tiene que cantar la jugada: *"Si cree que el muerto vuelve solo, escondeme atrás de la chata, man. Yo le hablo desde adentro y vos le chupás el tanque"*.
- **Coste:** 2 líneas de diálogo de Wipi y una variable de estado (`hablo_muerto_con_chofer = true`) que habilite el uso de Wipi en la puerta.
- **¿Toca canon?:** No.

### H2 · Propuesta 3 (3.6 y 3.9): Mentira no plantada e incongruencia de escenario · 🔴 grave
- **Qué falla:** En 3.9 aparece una opción de diálogo para mentir ("Atrás de la estación hay una piedra rara") sin que el juego haya plantado ni la intención de mentir ni el lugar ("atrás de la estación"), y recarga a *Lo de Jim* con cosas de otro NPC.
- **Caso concreto:** El jugador está en *Lo de Jim*. Ve "el estante de Flato" (¿por qué Flato tiene su colección geológica y su estante en la casa de Jim?). Habla de la piedra y de golpe en el árbol de diálogo aparece una mentira específica sobre un galpón de la estación que nadie mencionó. Si el jugador no agotó antes la charla 3.5, tampoco sabe que necesita llevar a Flato a la estación. Es apretar opciones de diálogo a lo pavo hasta que Flato camine.
- **Propuesta:** Sacar la mentira de diálogo. Que Flato tenga **una piedra común / meteorito** en la mesa (la trajo para mostrarle a los pibes). El jugador le da manija con los muertos (3.5), pero Flato dice: *"Para ir necesito una señal de aterrizaje"*. El jugador agarra una piedra/escoria con grasa de la estación (o la piedra de Flato), la **tira/usa atrás de la estación**, y el mismo chofer grita o el jugador le avisa a Flato con una prueba real. (Ver sección 4 para la mejora limpia).
- **Coste:** Cambiar 1 hotspot y 2 líneas de diálogo.
- **¿Toca canon?:** No.

### H3 · Propuesta 2 (2.8): Prueba y error con las llaves de la casa · 🟠 medio
- **Qué falla:** `Dar` las llaves de tu casa a un barman para que te dé la cartera de tu vieja es *prueba y error* de inventario porque el vínculo visual (el llavero igual) no está plantado en el inventario del jugador.
- **Caso concreto:** En 2.6 el jugador mira la cartera y Cristian dice *"Con el llavero del caballito"*. Pero el jugador tiene `item_llaves_casa` desde el arranque del tramo y nunca supo que tenían un caballito. Cuando El Cabeza le niega la cartera en 2.7 ("Vos te fuiste", que encima contradice que sí lo reconoce como el hijo de Nancy), el jugador no piensa "le voy a mostrar mis llaves como DNI", empieza a arrastrar todos los ítems del inventario sobre El Cabeza.
- **Propuesta (y diálogos necesarios):**
  1. Al hacer `Mirar` en `item_llaves_casa` (desde T1): *"Las llaves de casa. Tienen el llavero del caballito de la talabartería de papá"*.
  2. Cambiar la respuesta de El Cabeza en 2.7 para que pida prueba de acceso, no de identidad: *"Ya sé quién sos, pero te fuiste hace mil años. ¿Cómo sé que tu vieja te deja entrar a la casa y no le querés manotear la billetera?"*. Ahí las llaves de la casa son la respuesta directa y lógica.
- **Coste:** 1 descripción de ítem y reescribir 1 línea de El Cabeza.
- **¿Toca canon?:** No.

### H4 · Propuestas 1 y 2 (1.6 y 2.5): "Wipi-dependencia" sin disparador · 🟠 medio
- **Qué falla:** El destrabe del mapa depende de que al jugador se le ocurra hacer `Hablar con` Wipi adentro del inventario después de rebotar en el mundo, sin nada que se lo sugiera.
- **Caso concreto:** En 2.4 Papá Cristian dice *"Siempre la deja en algún lado"*. El jugador sale a la calle, abre el mapa y solo ve **Casa** y **Estación**. Va a la estación, no hay cartera. Vuelve a la casa, revisa todos los muebles, no hay cartera. Se traba porque no adivinó que Wipi (que es una planta en su bolsillo) escuchó a Nancy el día anterior.
- **Propuesta:** En los momentos bisagra (1.6 al fallar con el tanque y 2.4 cuando Papá Cristian dice que no sabe dónde está la cartera), como Wipi ya está en el inventario, **que salte ella sola en la conversación** (igual que salta en T15 cuando Papá Cristian nombra el tango o en 1.4 con la nafta). En 2.4, apenas Papá Cristian dice *"vaya a saber"*, Wipi mete bocado: *"Ayer vino a buscarla y dijo que la dejó en el club, man"*. Te ahorrás un paso de inventario aburrido y cero jugadores trabados.
- **Coste:** Eliminar el paso 2.5 como acción manual y pegarlo al final del diálogo 2.4 (igual que ya está hecho en 1.6).
- **¿Toca canon?:** No.

### H5 · Propuesta 1 (1.12 y 1.15): Inconsistencia de verbos e ítems (Bomba vs. Bidón) · 🟡 menor
- **Qué falla:** El walkthrough pide `Usar` `item_bomba_pecera` con el tanque y mágicamente se llena `item_bidon` sin haberlos combinado ni apoyado el bidón.
- **Caso concreto:** El jugador tiene por separado `item_bomba_pecera` (con pilas) e `item_bidon` (vacío). Si usa la bomba sola en el tanque, el gasoil caería al piso. Y el jugador que intente lo lógico (`Usar` `item_bidon` con el tanque teniendo la bomba en el bolsillo) va a recibir el mensaje viejo de 1.6 ("Tendría que chupar la manguera").
- **Propuesta:** O en el paso 1.11 permitís combinar `item_bomba_pecera` + `item_bidon` = `item_bidon_con_bomba` (y que tanto en 1.12 como en 1.15 se acepte usar cualquiera de los dos sobre el tanque), o aclarás por script que en 1.12/1.15 usar **cualquiera de los dos ítems** sobre el tanque ejecuta la animación de Cristian poniendo el bidón y la bombita.
- **Coste:** Cero de arte; 1 regla de script para que ambos ítems disparen la misma acción si los dos están en el inventario.
- **¿Toca canon?:** No.

### H6 · Tronco Común (T11 a T14): Orden de T12 y uso del control · 🟡 menor
- **Qué falla:** T12 figura como un paso de la secuencia antes de T13, y en T13 el jugador enchufa un MP3 a una tele que está pasando un canal sin cambiar la entrada.
- **Caso concreto:** Si el jugador carga los tangos en T11 y en T13 usa el MP3 con la tele, ¿cómo elige entre "otra música" (T12) y "un tango" (T13)? Si aparece un menú al usar el MP3 con la tele, nadie va a elegir "otra música" después de que Wipi le dijo explícitamente *"tiene que ser con un tango"*. T12 solo tiene sentido si el jugador prueba usar el MP3 con la tele **antes** de conseguir el pendrive (T10).
- **Propuesta:** Mover T12 como respuesta de fallo para el estado `mp3_sin_tangos` (si el jugador usa el MP3 de entrada antes de T11). Una vez que hizo T11 (unió pendrive + MP3), usar el MP3 en la tele dispara directamente T13 sin submenú.
- **Coste:** Sacar un menú innecesario.
- **¿Toca canon?:** T12 es 🟡 propuesta, así que se puede ajustar.

---

## Punto 2 · Estados del mundo y secuencias fuera de orden

Como desde T6 el jugador ya puede salir de la casa (porque tiene a Wipi encima), un jugador curioso **va a salir a la calle antes de curar a Papá Cristian (T13) o antes de pedirle el camioncito (T16)**. Qué tiene que pasar en cada cruce para que no se rompa nada:

| Acción fuera de orden | Qué pasa hoy si no se cubre | Qué tiene que responder el juego |
|---|---|---|
| **Salir al Frente e intentar abrir la caja térmica / agarrar el bidón antes de T16** (Prop. 1 y 2) | Se lleva el bidón sin saber para qué, o el bidón aparece en el inventario antes de tener el objetivo del gasoil. | **Permitirlo.** Es un clásico de LucasArts agarrar todo lo que no esté clavado al piso. Al hacer `Coger` bidón antes de T16: *"Un bidón vacío con olor a pescado. Por las dudas me lo llevo"*. Cuando llega a T16, ya tiene la mitad del problema resuelto. |
| **Ir a la Estación antes de T16 (sin saber que necesita gasoil)** | Habla con el chofer y en el árbol de diálogo aparece *"Quiero gasoil"* cuando Cristian todavía no sabe que el camioncito está seco. | **Ocultar la línea `"Quiero gasoil"` hasta que se cumpla T16** (o hasta que el jugador intente arrancar el camioncito en el Frente con las llaves). Antes de eso, el chofer solo tiene el diálogo de presentación (*"Bastante tengo con que se me perdió un muerto"*), que encima sirve para ir plantando el tema temprano. |
| **Prop. 1: Ir a la Casa a agarrar el control después de T14, pero antes de hablar con Jim (1.7)** | En T14 Papá Cristian ya dejó el control en la mesita. El jugador lo ve suelto y hace `Coger` antes de saber que necesita pilas. | **Permitirlo siempre que T14 haya ocurrido.** Si Papá Cristian ya apagó la tele, el control está libre. Si el jugador lo agarra temprano y encima lo abre (`Abrir` control en el inventario → `item_pilas`), cuando Jim le da la bomba sin pilas en 1.7, el jugador se siente un genio porque ya las tiene. (En ese caso, la pista 1.8 de Wipi se desactiva sola). |
| **Prop. 1: Intentar `Coger` el control antes de T14, pero después de 1.7 (fue a lo de Jim sin curar a Papá Cristian)** | No puede pasar si *Lo de Jim* solo se destraba con el objetivo del gasoil (que requiere T16, que requiere T13/T14). | Está blindado por el grafo: sin curar a Papá Cristian (T13) no hay llaves del camioncito (T16), sin T16 no hay necesidad de gasoil, sin eso no se habilita *Lo de Jim*. |
| **Prop. 1: Hacer 1.14 (esconder a Wipi atrás de la ambulancia) ANTES de tener la bomba con pilas (1.11)** | El chofer se mete atrás de la ambulancia, pero Cristian no tiene con qué sacar el gasoil. Cuando se va a buscar las pilas, ¿el chofer queda encerrado para siempre o el puzzle se gasta y hay dead end? | **Regla de reseteo o bloqueo:** O bien al hacer `Usar` Wipi con la puerta sin tener `item_bomba_pecera (con pilas)` Wipi te frena (*"Pará, man, primero conseguí con qué chupar el gasoil, no voy a hacer el show al pedo"* — **la opción más barata en animaciones**), o el gag es repetible todas las veces que quieras. Recomiendo que Wipi te frene: ahorrás estados de escena. |
| **Prop. 2:Hablar con Papá Cristian sobre el chofer (2.4) antes de haber ido a la estación (2.2)** | El jugador no conoce al chofer todavía. | La opción de diálogo `"¿El chofer de la ambulancia?"` en Papá Cristian solo se activa con la variable `chofer_no_fia = true` (paso 2.2/2.3). |
| **Prop. 3: Agarrar y lavar el bidón en lo de Jim (3.7 y 3.8) después de mandar a Flato a la estación (3.9)** | En 3.9 Flato se va a la estación y en 3.10 el chofer se va al fondo. Si el jugador fue a la estación sin haber agarrado el bidón en lo de Jim, habilita el surtidor (3.11), vuelve a lo de Jim por el bidón y al regresar a la estación ¿siguen en el fondo eternamente? | Una vez disparado 3.10, **Flato y el chofer quedan clavados en el fondo hablando de ovnis de forma permanente** por el resto del capítulo (loop de fondo o fuera de cámara con globos de texto saliendo de atrás del galpón). Así el jugador puede ir y venir a buscar el bidón sin riesgo de dead end ni timers. |

---

## Punto 3 · Resumen de diálogos que faltan o sobran

* **Tronco común:** En **T16**, falta una línea de Cristian o Wipi que conecte el patio/frente con el contenedor: cuando Papá Cristian dice *"no tiene una gota de gasoil"*, que agregue: *"Fijate en la heladerita de pesca de afuera si quedó el bidón"*. Sin eso, abrir una conservadora de telgopor para buscar un bidón de combustible es poco intuitivo.
* **Propuesta 1:**
  * **Sobra/Confunde en 1.13:** El mini-puzzle de "tres descripciones del muerto" si el chofer igual te contesta *"No les miro la cara"* y encima no sale de la casilla. Es un árbol de diálogo que no da recompensa ni cambia el estado. Achicalo a una sola línea donde Cristian le dice que vio al fiambre rondando la ambulancia.
  * **Falta entre 1.13 y 1.14:** La línea de Wipi proponiendo esconderse atrás (ver **H1**).
* **Propuesta 2:**
  * **Falta en `item_llaves_casa`:** La descripción del llavero del caballito al hacer `Mirar` (ver **H3**).
  * **Corregir en 2.7:** El motivo por el que El Cabeza no te da la cartera (que dude de si tu vieja te deja entrar a la casa, no de quién sos).
* **Propuesta 3:**
  * **Falta en 3.1:** Cuando el chofer dice *"Contado"*, Cristian tiene que contestar *"No tengo un mango"* para que quede claro que el objetivo no es conseguir plata sino **robarle** el gasoil habilitando el surtidor desde adentro. Tal como está escrito 3.1, parece que tenés que ir a buscar plata Y además sacarlo de la casilla.

---

## Punto 4 · Una mejora concreta y mínima por propuesta

1. **Mejora para Propuesta 1 ("El muerto que habla"):**
   Unificar 1.12 y 1.13. Cuando Cristian intenta usar la bomba en el tanque (1.12) y el chofer le grita desde la casilla *"¡Eh! ¿Qué hacés con mi ambulancia? ¡Bastante tengo con que se me escapó el fiambre de atrás!"*, **ahí mismo** cuando Cristian se aleja, Wipi asoma del bolsillo y te tira el plan: *"¿Escuchaste, man? Piensa que el muerto anda suelto. Poneme atrás de la puerta trasera que le hago el fantasma"*. Te ahorrás todo el paso 1.13 (que era hablar para que no pase nada) y el puzzle fluye sin baches ni moon logic.

2. **Mejora para Propuesta 2 ("La libreta de fiado"):**
   Para que el paso de las llaves con El Cabeza (2.8) sea 100% deducible sin mirar el inventario con lupa: que en el **Frente de la casa**, cuando Cristian sale por primera vez o mira la puerta, o en **2.7** cuando El Cabeza le dice *"A la seño se la doy en mano"*, El Cabeza agregue: *"Salvo que me muestres que seguís viviendo con ella"*. Con esa frase sola ("que seguís viviendo con ella"), el 100% de los jugadores piensa inmediatamente en `item_llaves_casa`, y cuando se las da, El Cabeza reconoce el llavero del caballito como remate.

3. **Mejora para Propuesta 3 ("Flato y la piedra que no es de acá"):**
   Tapar el hueco del paso 3.9 (la mentira sacada de la galera) con un ítem real que no requiere arte nuevo de personajes. En el patio de *Lo de Jim* (o al lado del surtidor de la estación) hay un **pedazo de escoria / carbón / bocha de fundición** (`item_piedra_rara`). Se lo mostrás a Flato en 3.6 y Flato delira solo: *"¡Es corteza de meteorito! ¿Dónde estaba?"*. Ahí sí se destraba la mentira lógica en el diálogo: *"Atrás de la estación de servicio, lleno de estas, y el playero vio seres raros"*. Flato sale corriendo con fundamento.

---

## Punto 5 · Ranking final para una Demo y costo de producción

Si comparamos contra el benchmark de los clásicos (*Monkey Island 1*: 1,3 puzzles por pantalla; *Full Throttle*: 1,4), el Tronco Común + cualquiera de las propuestas nos da **5 escenarios** (Interior Casa, Frente, Mapa, Estación, y 1 escenario nuevo) para unos **6 a 7 puzzles en total**. La densidad es de **~1,3 puzzles por pantalla**, clavada en el estándar ideal para una demo.

Acá va el ranking de mejor a peor para construir e incluir en la demo:

### 🥇 1º Puesto: PROPUESTA 1 ("El muerto que habla")
* **Por qué gana para la demo:**
  1. **Variedad mecánica y ritmo:** Es la única que combina los tres tipos de puzzles clásicos sin repetir: inventario puro (control → pilas → bomba), diálogo/información (el chofer y el muerto) y puesta en escena en el mundo (usar a Wipi en la puerta de la ambulancia).
  2. **Aprovecha el gancho del juego:** Conecta directamente con el comienzo en la morgue (el muerto perdido sos vos) y le da a Wipi un rol activo brillantísimo. Un jugador que prueba esta demo se acuerda del chiste de la planta jamaiquina haciéndose pasar por cadáver adentro de la ambulancia.
  3. **Reutiliza el Interior de la Casa:** El regreso a buscar el control remoto (1.9) hace que el cambio de estado de Papá Cristian (T14, apagar la tele) tenga una recompensa mecánica real y no sea solo cosmético.
* **Costo de producción:** **MEDIO-BAJO.**
  * *Escenarios nuevos:* 2 (`esc_casa_jim`, `esc_mapa_felipe_sola`).
  * *Personajes nuevos:* **1 solo sprite estático** (`npc_jim` sentado/parado entre cajas). El chofer, Papá Cristian y Wipi ya existen.
  * *Ítems de inventario nuevos:* 3 (`item_bomba_pecera`, `item_control_remoto`, `item_pilas`) + `item_bidon` que comparte con las otras.

### 🥈 2º Puesto: PROPUESTA 2 ("La libreta de fiado")
* **Por qué queda segunda:**
  1. Es **la más corta, elegante y barata de programar**, y tiene la mejor identidad costumbrista.
  2. **Su punto débil para una demo:** Es **demasiado lineal y pasiva** en sus verbos. Mirá la columna de acciones desde 2.2 hasta 2.10: `Dar`, `Hablar con`, `Hablar con`, `Mirar`, `Hablar con`, `Dar`, `Abrir`, `Dar`. Casi todo el tramo se resuelve hablando y entregando papeles/llaves de un NPC a otro, y Wipi queda reducida a un GPS en el bolsillo. Como tramo de un juego largo descansa el ritmo; como carta de presentación en una demo, le falta un momento de ingenio mecánico fuerte como el de la ambulancia en la Propuesta 1.
* **Costo de producción:** **BAJO (la más barata en lógica, empatada en arte con la 1).**
  * *Escenarios nuevos:* 2 (`esc_la_sede`, `esc_mapa_felipe_sola`).
  * *Personajes nuevos:* 1 sprite con diálogo (`npc_el_cabeza` atrás de la barra) + siluetas/parroquianos estáticos de fondo (opcionales).
  * *Ítems nuevos:* 2 (`item_cartera_nancy`, `item_libreta_fiado`).

### 🥉 3º Puesto: PROPUESTA 3 ("Flato y la piedra que no es de acá")
* **Por qué queda última:**
  1. **Pésima relación costo/beneficio para una demo:** Te obliga a dibujar y meter en una sola pantalla (*Lo de Jim*) a **cuatro personajes nuevos juntos** (`npc_jim`, `npc_frames`, `npc_flato`, `npc_tatuana` —que encima no tiene ficha cerrada—), de los cuales dos están pintados al óleo porque no participan del puzzle.
  2. **Cara de animar:** Es la única que exige un *walk cycle* nuevo de un NPC secundario (`npc_flato` caminando e interactuando en dos escenarios distintos: *Lo de Jim* y *Estación*).
  3. **Diseño más flojo:** El puzzle del bidón con nafta que se lava en una canilla a dos metros de donde lo agarrás (3.7 y 3.8) es "el puzzle aburrido" de manual (relleno de dos clics en la misma pantalla sin obstáculo), y el remate (3.11, entrar a la casilla a tirar de una palanca) tiene mucha menos gracia que los remates de la 1 y la 2.
* **Costo de producción:** **ALTO.**
  * *Escenarios nuevos:* 2 (`esc_casa_jim`, `esc_mapa_felipe_sola`).
  * *Personajes nuevos:* **4 sprites nuevos** (`npc_flato` con caminata y presencia en 2 cuartos + `npc_jim`, `npc_frames` y `npc_tatuana` de fondo tomando mate).
  * *Ítems nuevos:* 1 (`item_bidon` con 3 estados).

**Veredicto:** Andá con la **Propuesta 1** aplicando los ajustes de **H1/Mejora 1** (que Wipi proponga el plan del fantasma apenas el chofer te grita) y **H5** (permitir usar bidón o bomba indistintamente en el tanque). Es la más divertida de jugar y pide un solo personaje nuevo.

---

## Lo que no pude evaluar / Fuera de alcance
- No tengo a la vista las fichas detalladas de `npc_jim`, `npc_flato` ni `npc_el_cabeza` (solo lo que el documento de walkthrough cita de ellas), así que evalué su tono por lo que está escrito en las tablas.
- Queda fuera de alcance cómo consiguió Cristian `item_llaves_casa` y cómo llegó del escape de la ambulancia a la puerta de lo de Papá Cristian, que el documento da por resuelto en el punto de partida.
