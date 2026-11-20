# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | sí (`.claude/gemini_biblia.md`) |
| **Fecha** | 2026-11-20 |
| **Contexto enviado** | gdd/walkthroughs/felipe_sola_gasoil_walkthrough_completo.md gdd/personajes/npc_papa_cristian.md |

## Pregunta

## ALCANCE DE ESTE ENCARGO
- **En alcance:** esc_casa_padres_cristian (el living), npc_papa_cristian (Pincho), npc_wip (Wipi, solo como fuente de pistas), item_control_remoto, item_pilas, item_pendrive, el parlante del papá y la tele con Kelin Duma; pz_por_una_cabeza en su tramo del living.
- **Fuera de alcance:** todo lo demás del juego. En particular lo de Jim (pz_el_control_de_la_mesa) y la estación (pz_la_llamada_falsa): solo importa que el jugador termine con el control y sus dos pilas.
- **Ya descartado, NO lo propongas:**
  - pz_la_tablatura: la Gibson ya no está en la casa, no hay estuche ni candado.
  - Hackear la TELE con el reproductor (era el walkthrough rev 4): el autor, 2026-11-20, movió el hackeo al PARLANTE del papá. La tele solo pasa a Kelin y no se hackea.
  - Apagar la tele con el control: el autor fijó que la tecla de power del control NO funciona; la tele se apaga con su botón rojo.
  - Agarrar la tele: no está disponible.
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de `historia_macro.md`, y las leyes de diseño — cero cronómetro, cero muertes, cero dead ends. Regla del autor (2026-11-18): todo puzzle necesita motivación lógica y deducible; las reacciones de los NPC siguen sus conocimientos y motivaciones; el absurdo respeta la lógica interna.
- **Verbos implementados:** Mirar, Examinar, Usar, Empujar, Hablar, Agarrar.
- **Kelin Duma es VARÓN** (es la máscara de Axel). Papá Cristian se llama Pincho en pantalla y es un personaje homenaje al papá del autor: respeto y cariño.

## Lo que hoy está implementado en Unity (flujo real)

1. Pincho, amnésico, mira a Kelin Duma en la tele. El parlante del mueble está mudo. El control está sobre la mesita, al lado de su sillón, a la vista.
2. Agarrar el control (siempre, hasta que Pincho recupera la memoria): Pincho «Solo tengo esto para entretenerme.» No se lo lleva.
3. Cristian hackea el parlante con el reproductor (cualquier tema). Suena; salen ondas. Pincho: «Si vas a poner música en el parlante, apagá la tele. Tenés que apretar el botón rojo de la tele, porque la tecla del control no funciona.»
4. Usar la tele (solo después de ese pedido): Cristian aprieta el botón rojo. Tele negra, Kelin muda.
5. Con la tele apagada, Pincho reacciona a lo que suena en el parlante:
   - Si no es tango: «¿Qué es ese ruido a lata? ¿Es lo nuevo de Kelin Duma?» (y nada más).
   - Si es tango (del pendrive del cajón, cargado en el reproductor): recupera la memoria («Yo esto lo bailaba con tu vieja en el club…»). Variable PinchoRecuerda = true.
6. Recién con PinchoRecuerda el control se puede agarrar: «Llevátelo. No la prendo más.» En el inventario se abre y salen dos AA.

## El problema que reportó el autor (jugando)

Pone rock en el parlante → Pincho pide apagar la tele → la apaga → intenta agarrar el control → Pincho dice que no, «solo tengo esto para entretenerme». Es incoherente.

## Mi diagnóstico formal (criticalo, no lo tomes como dado)

- **I1 · Motivación rota.** La razón para negar el control («entretenerme» = la tele) desaparece en el paso 4, y la apagó a pedido del propio Pincho. Desde ahí, negarlo no sale de lo que el NPC quiere ni de lo que sabe.
- **I2 · Objeto inútil defendido.** El propio Pincho dijo que la tecla de power del control no anda. Si el control sirve para algo, falta decir para qué (volumen, canales…); si no sirve, aferrarse a él necesita otro motivo.
- **I3 · Reacción sin consecuencia.** Con rock y la tele apagada, Pincho se queja («ruido a lata») pero no actúa: no pide volver a Kelin ni hace nada. Un NPC coherente tendría una reacción con efecto, o una que empuje al jugador hacia el tango.
- **I4 · Doble candado sobre lo mismo.** El tango ya es obligatorio por otro lado: pz_por_una_cabeza (la memoria de Pincho da el título del tango y destraba el camioncito). Atar también el control al tango no agrega deducción; solo agrega un «no» que el jugador no puede explicar.
- **I5 · Choque con el canon escrito.** El walkthrough aprobado (pasos 11 y 23, tabla de casos) dice que el control queda disponible en cuanto la tele se apaga. El autor después pidió atarlo al tango. Hay que elegir uno y que el texto de Pincho lo justifique.
- **I6 · Pista de entrada al parlante.** ¿Qué lleva al jugador a hackear el parlante del papá antes de saber del tango? Hoy: Examinar «Enchufado y prendido. Lo único que le falta es música» y el hábito del reproductor (ya hackeó parlantes en la morgue).

## Qué te pido

1. Auditá el flujo de arriba: confirmá, refutá o completá I1–I6, y marcá cualquier dead end, moon logic o reacción de NPC que no salga de sus motivos.
2. Proponé **dos o tres flujos alternativos** concretos, paso a paso, con verbo y objeto, que mantengan intactos: el hackeo del PARLANTE, la tele que se apaga con su botón rojo porque la tecla del control no anda, el tango como única música que devuelve la memoria, y el control con sus dos AA terminando en el inventario. Para cada flujo decí: por qué Pincho niega o suelta el control en cada momento, qué sabe el jugador y qué pista observable lo empuja.
3. Decí cuál recomendás y por qué, en el tono del juego (ácido, rockero, a lo Monkey Island), con las líneas nuevas de Pincho que hagan falta. Recordá que es un homenaje: humor con cariño, sin burlarse de su amnesia ni de su edad.
4. Sé breve: tablas y listas, no ensayo.

## Respuesta

### 1. Auditoría de tu diagnóstico (I1–I6) y del flujo actual

Tu diagnóstico da en el clavo. El flujo actual en Unity tiene la máquina de estados rota entre lo que hace la tele y lo que dice Pincho.

| Punto | Veredicto | Por qué y caso concreto donde falla |
|---|---|---|
| **I1 · Motivación rota** | **Confirmado (Crítico)** | Es un bug narrativo clásico: la línea de rechazo `Agarrar control` no chequea la variable `TeleApagada`, solo chequea `PinchoRecuerda`. Si la tele está apagada, decir «Solo tengo esto para entretenerme» mirando una pantalla negra es absurdo del malo (rompe la lógica interna). |
| **I2 · Objeto inútil defendido** | **Confirmado** | Si el botón de power no anda y solo hay un canal (Kelin Duma), ¿para qué quiere Pincho el control? Falta justificar que lo usa para el **volumen** (costumbre de viejo ermitaño pegado a la tele), o directamente no puede defenderlo por utilidad si la tele se apaga. |
| **I3 · Reacción sin consecuencia** | **Confirmado** | Si ponés rock, te hace apagar la tele, escucha el rock, dice «qué ruido a lata» y se queda mirando la pantalla negra en silencio... el NPC se "colgó". O te exige que le vuelvas a prender la tele, o el control ya no le importa. |
| **I4 · Doble candado** | **Confirmado (con matiz)** | Tenés razón: el tango ya es obligatorio para las llaves del Ford 4000 y la clave de la iglesia (`pz_por_una_cabeza`). **PERO** ojo al diseño macro: si el jugador se lleva el control apenas apaga la tele con rock, puede irse a lo de Jim sin haber curado a Pincho. No genera *dead end* (eventualmente tiene que volver por las llaves del camión), pero parte al medio una escena emocional muy linda. Si el autor quiere que el control salga recién con el tango, la tele **no puede quedar apagada** durante el intento con rock. |
| **I5 · Choque con el canon** | **Confirmado** | El doc `felipe_sola_gasoil_walkthrough_completo.md` quedó viejo (todavía dice `Usar el reproductor con la tele` en el Paso 9). Hay que alinear documento y Unity. |
| **I6 · Pista de entrada al parlante** | **Parcialmente refutado (es más grave)** | El hábito de la morgue ayuda, sí, pero allá hackeabas el parlante que *ya estaba pasando a Kelin*. Acá Kelin sale de la tele y el parlante está mudo. Si el jugador intenta `Usar reproductor con tele`, el rechazo tiene que dirigirlo sí o sí al parlante del mueble. |

**¿Hay dead ends o moon logic?**
* **Cero dead ends:** Todo es reversible.
* **Roza la moon logic:** Que `Usar tele` (apretar el botón rojo) esté bloqueado hasta que hackees el parlante. Si el botón rojo es físico y visible, el jugador debería poder tocarlo antes (y que Pincho lo frene), o Pincho debería explicarle lo del botón cuando Cristian intenta apagarla.

---

### 2. Tres flujos alternativos

#### Flujo A: "El viejo te hace volver a prenderla" (Mantiene el candado del tango sin incoherencias)
*Si el autor quiere que el control SOLO se consiga después del tango, la tele no puede quedar apagada cuando falla la música.*

1. **Estado base:** Tele prendida con Kelin. Parlante mudo.
   * `Agarrar control` → Pincho: *«Dejalo ahí, que con esto manejo el volumen.»* (Sabe para qué sirve).
   * `Usar tele` → Pincho: *«No me la apagues, che, que estoy mirando.»*
2. **Intento con Rock:** `Usar reproductor con parlante` (eligiendo rock). Suena rock encimado con Kelin.
   * Pincho: *«Pará, que se mezcla todo. Si vas a poner música ahí, apagá la tele del botón rojo, que el del control no anda.»*
3. **Apagar tele (con rock sonando):** `Usar tele`. Cristian aprieta el botón rojo. Se corta Kelin, queda solo el rock.
   * Pincho escucha dos segundos: *«¿Qué es ese ruido a lata? ¿Lo nuevo de Kelin Duma? Cortá eso y prendeme la tele de nuevo, hacé el favor.»*
   * **Consecuencia:** Cristian apaga el parlante y vuelve a apretar el botón rojo de la tele **en la misma secuencia automática**. Volvemos al paso 1, pero el jugador ya aprendió la mecánica (el parlante le gana a la tele, pero hace falta *la música correcta*).
4. **Conseguir el tango:** `Hablar con Wipi` (pista del cajón) → `Usar cajón` → `Agarrar pendrive` → `Usar pendrive con reproductor`.
5. **Acierto con Tango:** `Usar reproductor con parlante` (eligiendo tango).
   * Pincho: *«¿A ver eso? Apagá la tele del botón rojo, dale.»* (Si no hizo el paso 2, se entera acá de que el botón del control no anda).
6. **Apagar tele (con tango sonando):** `Usar tele`. Queda solo Gardel.
   * Pincho recupera la memoria (`PinchoRecuerda = true`).
7. **Llevarse el control:** `Agarrar control` → Pincho: *«Llevátelo. No la prendo más.»*

---

#### Flujo B: "Control liberado al apagar la tele" (Separa el puzzle del control del puzzle de la memoria)
*Respeta la lógica física pura: tele apagada = control disponible. Elimina el doble candado (I4).*

1. **Estado base:** Igual al A. Pincho defiende el control porque está mirando la tele (sube y baja el volumen).
2. **Poner cualquier música:** `Usar reproductor con parlante` (rock o tango).
   * Pincho: *«No escucho ni una cosa ni la otra. Apagá la tele del botón rojo, que la tecla del control no anda.»*
3. **Apagar tele:** `Usar tele`. Tele negra.
   * **Si suena rock:** Pincho: *«Mirá que Kelin es malo, pero ese ruido a lata le pelea mano a mano, eh.»* (La tele **queda apagada** porque ahora hay música en el ambiente; Pincho no vuelve a Kelin).
   * **El control se libera acá:** `Agarrar control` → Pincho: *«Sí, llevátelo. Total para prenderla igual me tengo que levantar.»*
4. **Curar la memoria (obligatorio para el camión, no para el control):** Cuando el jugador carga el pendrive y hace `Usar reproductor con parlante` (tango), como la tele ya está apagada, Pincho escucha a Gardel directo y recupera la memoria.

---

#### Flujo C: "El botón rojo directo" (Menos pasos burocráticos)
*Cuando ponés el tango, Pincho no te pide permiso: te manda a apagar la tele en la misma cinemática.*

1. **Estado base:** Igual. Si intentás `Usar reproductor con tele` → Cristian: *«No tiene entrada auxiliar. El parlante del mueble sí.»* (Resuelve I6).
2. **Intento con Rock en parlante:** `Usar reproductor con parlante` (rock).
   * Pincho (gritando por encima de la tele): *«¡Sacá esa batucada que no escucho la tele!»* Cristian corta el reproductor. No hay paso intermedio de apagar la tele al cuete.
3. **Acierto con Tango en parlante:** `Usar reproductor con parlante` (tango, tras sacar el pendrive del cajón).
   * Apenas arranca el bandoneón, a Pincho le cambia la cara: *«Pará… ¿qué pusiste ahí? Apagame la tele del botón rojo, que el del control no anda. Rápido.»*
4. **Apagar tele:** `Usar tele`. Cristian aprieta el botón rojo.
   * Con el silencio de la tele y Gardel sonando limpio, Pincho recupera la memoria (`PinchoRecuerda = true`).
5. **Llevarse el control:** `Agarrar control` → Pincho: *«Llevátelo. No la prendo más.»*

---

### 3. Recomendación y diálogos

Te recomiendo el **Flujo C** (o el **Flujo A** si el autor ya tiene animada y encariñada la secuencia de apagar la tele durante el rock). 

**¿Por qué el C es mejor diseño?**
Porque en el flujo actual (y en el B), apagar la tele con rock te deja en un estado tibio ("tele apagada + viejo todavía amnésico escuchando rock que odia") que no aporta ningún descubrimiento nuevo y te obliga a programar estados intermedios raros. En el **Flujo C**, el rock rebota con humor rápido, y la orden de apagar la tele del botón rojo se siente como un **premio dramático**: lograste llamarle la atención a través de la amnesia.

**Líneas propuestas para el Flujo C (tono ácido pero cariñoso con Pincho):**

* **`Examinar control` (en la mesita):**
  > **Cristian:** «El control de la tele. Tiene la tecla roja de apagar hundida hasta el fondo, como si hubieran querido matar a Kelin Duma con el pulgar.» *(Planta de entrada la regla del botón roto).*
* **`Agarrar control` (antes del tango):**
  > **Pincho:** «Dejalo ahí, che. Es lo único que me queda para bajarle el volumen cuando este muchacho grita mucho.»
  > **Cristian:** «¿Y por qué no la apagás directamente?»
  > **Pincho:** «Porque la tecla roja del control no anda, y levantarme hasta la tele es todo un presupuesto.» *(Justifica I1 e I2 con lógica impecable de señor de 75 años en su sillón).*
* **`Usar reproductor con tele` (para cubrir I6):**
  > **Cristian:** «Esta tele es más cerrada que comisaría de pueblo, no tiene dónde enchufarle el reproductor. Pero el parlante del mueble sí tiene entrada.»
* **`Usar reproductor con parlante` (eligiendo Rock):**
  > *(Suena rock tapando a Kelin)*
  > **Pincho:** «¡Eh! ¡Cortá ese ruido a lata, che, que con un solo cantante gritando ya tengo bastante!»
  > *(Cristian apaga el parlante)*
* **`Usar reproductor con parlante` (eligiendo Tango del pendrive):**
  > *(Arranca el tango mezclado con Kelin)*
  > **Pincho:** «Pará un poco… ¿Qué es eso que pusiste? Che, haceme un favor: apretá el botón rojo de la tele para apagarla, que desde acá con el control no puedo.»
* **`Usar tele` (con el tango sonando):**
  > *(Cristian aprieta el botón rojo. Silencio de Kelin. Queda solo Gardel).*
  > **Pincho:** «…Mirá vos. Cuánto hace que no escuchaba esto. Yo esto lo bailaba con tu vieja en el club, cuando todavía tenía cintura… ¿Y yo estuve todo el día mirando al pavote ese de la tele?»
* **`Agarrar control` (con `PinchoRecuerda = true`):**
  > **Pincho:** «Llevátelo nomás. No la prendo más. Si total para escuchar porquerías ya tengo la radio.» *(Guiño directo a su ficha de personaje).*
