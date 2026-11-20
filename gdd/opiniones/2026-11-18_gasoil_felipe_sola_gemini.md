# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | sí (`.claude/gemini_biblia.md`) |
| **Fecha** | 2026-11-18 |
| **Contexto enviado** | /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/b31610f7-a042-453a-bf1e-388223fc9c38/scratchpad/encargo_gasoil.md |

## Pregunta

Leé el encargo adjunto y respondé punto por punto, en español rioplatense.

## Respuesta

Acá tenés la auditoría de los tres borradores y las propuestas nuevas, calzadas en el formato oficial de crítica pero respondiendo punto por punto a los 4 ítems que pediste.

---

## Lo que hay que defender

- **El gag de "describirte a vos mismo como el muerto" (Borrador A):** Es puro *Monkey Island*. Explota la premisa del juego (sos tu propio cadáver prófugo) y el rasgo canónico del chofer ("nunca les mira la cara"). Si tocás o tirás este diálogo, perdés el mejor chiste situacional de la estación de servicio.
- **La línea *"Ya estuve muerto una vez hoy"* al intentar chupar la manguera (Borrador C):** Es un bloqueo de diseño brillante. En el mundo real cualquiera chupa la manguera; en una aventura gráfica necesitás una excusa narrativa con humor ácido para forzar el uso de un objeto mecánico sin que el jugador sienta que el protagonista es un idiota.
- **Usar a Wipi como objeto/NPC infiltrado (Borrador B):** El hecho de que una planta parlante pueda pasar por "decoración" si cierra la boca (pero falle porque está re loca) es oro cómico y justifica que vaya en el inventario.

---

## 1. Crítica a tus tres borradores (Hallazgos)

### H1 · Borrador A ("El muerto de cebo"): Moon logic patronal y puzzle que se juega solo · 🔴 grave
- **Qué falla:** Dejar a una maceta desconocida a cargo de la caja registradora de una YPF rompe la suspensión de la incredulidad, y el resto del puzzle es un árbol de diálogo que se pasa cliqueando todo.
- **Caso concreto:** El jugador llega a la estación, habla con el chofer y elige las opciones de diálogo hasta que acierta su propia ropa. No hay deducción externa: el jugador se está viendo en pantalla. Cuando el chofer se convence de ir a buscar al fiambre, ¿por qué necesitaría dejar a alguien "a cargo" en un pueblo donde no pasa nadie en vez de echar llave a la casilla? Y peor: el canon dice que *"todos los NPC la oyen y reaccionan a una planta que habla"*. Ningún tipo de 50 años que cuida su segundo laburo deja una planta rastafari desconocida cuidando la recaudación. Es *moon logic* disfrazada de comedia.
- **Propuesta:** El chofer no necesita un "reemplazo", necesita no perder su puesto o está bloqueado por otra cosa (ej. la ambulancia no arranca o no quiere gastar su propio gasoil en buscar al muerto si no es seguro). Si querés usar el cebo del muerto, que sirva para que el chofer **abra la parte trasera de la ambulancia** o salga de la casilla dos segundos a mirar la ruta con binoculares, no para que se vaya del pueblo dejando a un arbusto de encargado.
- **Coste:** Reescribir la resolución del Borrador A; mantener el diálogo de la descripción.
- **¿Toca canon?:** Sí, choca con cómo reaccionan los NPCs a Wipi.

### H2 · Borrador B ("El truco de las señas"): El síndrome de "El que ya sabía" + traición al humor del propio chiste · 🔴 grave
- **Qué falla:** Exige aprender o leer reglas de Truco (tedioso para el que no juega, trivial para el argentino) y el propio chiste que proponés anula la solución lógica del puzzle.
- **Caso concreto:** Ponés un cartel en la pared con las señas (cejas arriba = ancho de espadas, guiño = ancho de basto, etc.). Si Wipi *tiene los párpados siempre caídos y se olvida de qué hablaba*, entonces **todas sus señas parecen "ciego" (cerrar los ojos) o "tres"**. El jugador que mira a Wipi tratando de adivinar qué carta tiene el Cabeza va a caer en *prueba y error* puro porque la interfaz visual (la cara de Wipi) está diseñada para ser ambigua. Además, ¿con qué plata entra Cristian a la apuesta si el canon dice que "llega sin plata"? En el truco por guita no te dejan sentar "de arriba".
- **Propuesta:** Si hay timba o trampa con Wipi, que no sea leyendo microexpresiones en un sprite con ojos achinados. Que Wipi le queme la cabeza al rival hablándole en voz baja (solo el rival la oye y piensa que se volvió loco, mientras Cristian lo niega), haciendo que el rival abandone la mesa dejando lo apostado.
- **Coste:** Descartar el minijuego de señas (ahorrás animaciones de cara de Wipi y UI de cartas).
- **¿Toca canon?:** No.

### H3 · Borrador C ("La bomba de Jim"): Cadena lineal aburrida y contradicción del chofer · 🟠 medio
- **Qué falla:** Es un *fetch quest* de recadero sin fricción mental y contradice el estado del chofer en los otros borradores.
- **Caso concreto:** En el borrador A el chofer vigila desde la casilla; en el C "duerme la siesta". Si duerme la siesta, ¿por qué Cristian no entra a la casilla y habilita el surtidor y listo? Por otro lado, la cadena `Ver ambulancia -> Ir a lo de Jim -> Pedir bomba -> Ir a lo de Papá Cristian -> Sacar pilas del control -> Volver a la estación` tiene **cero ingenio en la combinación**: todo el mundo sabe que las pilas van en los aparatos a pilas y que las están en los controles remotos. Además, en `esc_casa_padres_cristian`, ¿por qué Papá Cristian te dejaría sacarle las pilas a la tele si la está mirando fuerte? Si no hay resistencia, es pasear por el mapa.
- **Propuesta:** Que la bomba de Jim no sea a pilas AA comunes, o que el control remoto esté "defendido" por la sordera/costumbre de Papá Cristian (solo suelta el control si en la tele o en el ambiente suena Gardel vía MP3, dejándolo embobado). Y que la bomba no sea una bomba de trasvase obvia, sino una **compra inútil y ridícula de Jim** (ej. un "inflador/extractor eléctrico para pelopincho USB" o un "ordeñador portátil para bonsáis").
- **Coste:** Ajustar el item de Jim y poner una condición al control remoto.
- **¿Toca canon?:** No, de hecho refuerza el canon de Jim ("compra cosas que no necesita") y Papá Cristian (el tango).

### H4 · Inventario fantasma: El porro huérfano · 🟡 menor
- **Qué falla:** `item_porro_encendedor_y_cogolo` está en la lista de items en alcance y no se usa en ninguno de los tres borradores.
- **Caso concreto:** El jugador tiene un porro/cogollo y un encendedor en el bolsillo, además de una planta de marihuana que habla, y ninguno de los puzzles de la zona los integra. Es un **inventario abierto** clásico.
- **Propuesta:** Integrarlo como catalizador en las propuestas de abajo (humo, trueque o distracción), sin caer en "fumar a Wipi" (que sería medio macabro para la relación con el NPC).
- **Coste:** Bajo, un uso contextual.
- **¿Toca canon?:** No.

---

## 2. Dos alternativas nuevas (con precedentes clásicos)

### Alternativa D · "El parte médico trucho y la cartera de Nancy" (Estación + Casa de Papá Cristian)
- **Precedente clásico:** *Day of the Tentacle* — cuando Bernard necesita el corrector líquido o las llaves y manipula las reacciones automáticas de un NPC obsesivo/distraído mediante un estímulo falso, combinado con *Monkey Island 1* (el ciudadano de Mêlée Island / el vendedor de mapas al que le sacás algo aprovechando su distracción rutinaria). Más preciso aún: **Sam & Max Hit the Road**, el puzzle del baño portátil / la multa o los turistas, donde cruzás la burocracia de un empleado con un objeto olvidado por otro NPC.
- **Cómo funciona:**
  1. En la estación (o en la mesa de La Sede / Casa de Papá Cristian), está olvidada **la cartera de Nancy** (canon: *"deja la cartera con plata en cualquier lado"*). Pero Cristian es buen pibe y el pueblo lo conoce: si intentás `Abrir` o `Coger` plata de la cartera de Nancy, Cristian dice *"No le voy a chorear a Nancy, me conoce desde que usaba jardinero"* (bloqueo moral lógico).
  2. El chofer de la ambulancia no te fía gasoil porque no sos del rubro médico ni tenés plata, y no suelta la casilla porque está llenando la planilla de viáticos.
  3. Hablando con el chofer, te enterás de que se le escapó el fiambre ("Juan Pérez"). Cristian usa el **engaño del Borrador A**: le dice que vio al muerto yendo para atrás del galpón/baño de la estación (se describe a sí mismo).
  4. El chofer no quiere ir porque tiene miedo de que sea un zombie o un loco, a menos que haya "humo para desinfectar/ahuyentar" o alguien vigile. No: mejor y más limpio → El chofer **sale corriendo hacia el fondo de la estación** a buscar a su muerto prófugo para no perder el bono del traslado, dejando la ventana de la casilla abierta por un momento, PERO el surtidor pide una ficha/clave o el bidón está vacío y el surtidor tiene candado.
  5. **Giro mejorado sin robo:** Nancy dejó la cartera en la estación cuando fue a cargar. Cristian le da la cartera al chofer diciendo *"El muerto que buscás se descartó esto en la zanja"*. El chofer, desesperado por cerrar el caso de Juan Pérez y cobrar el traslado sin que lo echen, agarra la cartera como "pertenencia del occiso" o te da una "carga de gasoil oficial de emergencia" a cambio de que vos y Wipi firmen como testigos de que el muerto se fue caminando solo (así él no devuelve la plata del viaje a la morgue).
  - *Revisión dura:* Es más redondo el **Alternativa D2 (abajo)** para usar los 9 verbos sin tanto diálogo.

### Alternativa D (Definitiva) · "El flete de Gardel y la cartera de Nancy" (Estación + Casa de Papá Cristian)
- **Precedente clásico:** *Full Throttle* — el puzzle del **remolque de combustible en la torre de agua (Fuel Tower)** + el viejo de los recuerdos (hacer sonar la sirena para que el guardia abandone el puesto y chupar el combustible con la manguera).
- **Paso a paso:**
  1. El surtidor de gasoil de la estación está **sin corriente/bloqueado desde adentro** y el chofer solo carga "a vehículos oficiales o pago contado".
  2. En el mostrador de la estación quedó **la cartera de Nancy** (canon). Cristian no le quiere robar la plata a una maestra del pueblo, pero al `Mirar` la cartera ve que asoma un **"Vale por 20 litros de Gasoil Municipal"** (o la plata justa, pero solo la usaría si puede reponerla o si es un vale que a Nancy no le sirve porque tiene auto a nafta). Si querés usar la plata directo: el chofer no te deja tocar la cartera porque *"la dejó la seño Nancy y yo la cuido"*.
  3. Para sacar al chofer de la casilla, usás el **Borrador A mejorado**: le decís que viste a su muerto ("Juan Pérez") metiéndose en la caja térmica del **camioncito Ford 4000 de Papá Cristian** (o atrás de la estación) y te describís a vos mismo.
  4. El chofer igual duda en ir solo porque es cagón y medio vago. Acá entra **Wipi**: Cristian usa a Wipi escondida cerca de la ambulancia (o desde el inventario) para gritar con voz de ultratumba jamaiquina: *"¡Devolveme los zapatos, gordo, que en el más allá hace frío!"* (en la morgue suelen sacarles cosas, o simplemente *"¡Soy Juan Pérez, llevame a Bahía!"*).
  5. El chofer escucha una voz saliendo de la nada, entra en pánico burocrático (*"¡Se despertó el traslado!"*), sale corriendo de la casilla hacia la ruta/ambulancia, y Cristian entra a la casilla a **Tirar de la palanca del surtidor** (o **Coger las llaves del candado del surtidor**) y llena el `item_bidon`.

### Alternativa E · "El síndrome de abstinencia de Kelin Duma" (Lo de Jim + Estación)
- **Precedente clásico:** *Monkey Island 2: LeChuck's Revenge* — el puzzle del **mono hipnotizado (Jojo) que usamos como llave inglesa (monkey wrench)** en la cascada para cerrar la bomba, combinado con el puzzle de **ponerle música/sonido al entorno para alterar el comportamiento del guardia** (como en *Sam & Max Hit the Road* en el Conroy Bumpus o *The Dig*).
- **Paso a paso:**
  1. Querés sifonear el gasoil del tanque de la ambulancia (Borrador C), porque el surtidor de la estación no tiene gasoil (el camión cisterna no vino, clásico de pueblo chico; por eso el chofer paró a descansar nomás, o la estación solo tiene nafta Súper y el Ford 4000 es gasolero). **¡Ojo a esto!:** Si la estación "no tiene gasoil hoy, solo nafta", justificás al 100% por qué no podés simplemente pagarle y por qué estás obligado a **sacárselo al tanque de la ambulancia**, que sí es gasolera.
  2. La tapa del tanque de la ambulancia está del lado de la ventana de la casilla: el chofer te ve si te acercás con el bidón. Además, el chofer escucha por el parlante de la estación a **Kelin Duma (música IA)** que lo mantiene despierto en su doble turno.
  3. Vas a **Lo de Jim**. Jim compró por internet un **"Sifoneador Automático USB para Acuarios"** (porque estaba en oferta y pensó que servía para enfriar la birra, aunque no tiene peces). Te lo da si lo ayudás o después de hackear el parlante de lo de Jim con el `item_mp3`.
  4. El sifoneador USB no tiene dónde enchufarse en la calle... salvo en el **puerto USB del estéreo de la ambulancia** (o conectándolo al propio `item_mp3` de Cristian como batería portátil: `Usar MP3 con Sifoneador`).
  5. En la estación, usás el `item_mp3` (o le pedís a Papá Cristian un cassette/tema de **Gardel** cuando Papá Cristian recupera la memoria en su casa) en el parlante de la estación. En vez de rock, ponés un **tango lentísimo o un nocturno** (o Wipi usa el `item_porro_encendedor_y_cogolo` cerca de la ventilación de la casilla). El chofer, agotado por sus dos trabajos y sin el ritmo artificial de Kelin Duma, cabecea y se duerme sobre el mostrador.
  6. Usás el sifoneador de Jim + `item_bidon` en el tanque de la ambulancia (`Cristian: "Ya estuve muerto una vez hoy, ni loco chupo la manguera"`).

---

## 3. Evaluación de escenarios nuevos (¿La Sede y Lo de Jim valen la pena?)

Comparando contra el benchmark (*Monkey Island 1* tiene ~1,3 puzzles por escenario; *Full Throttle* ~1,4):

- **Si esto es un tramo de DEMO:** Sumar **dos** escenarios nuevos (`esc_la_sede` con El Cabeza + `esc_casa_jim` con 4 NPCs: Jim, Frames, Flato, Tatuana) **solo para llenar un bidón de gasoil es un error de producción enorme**.
  - **Por qué:** Meter 5 NPCs nuevos con árboles de diálogo y trasfondo (y encima amigos reales del autor a los que vas a querer escribirles mucho texto) para sacar **un solo ítem** (la bomba o ganar al truco) te hunde la densidad a **0,3 puzzles por pantalla**. El jugador se va a comer 25 minutos de cháchara en un club y en un patio tomando mate y se va a olvidar de que tenía que poner en marcha un camión.
- **Veredicto de alcance:**
  1. **NO sumes `esc_la_sede` ahora**, salvo que ahí también se resuelva otro objetivo troncal (como conseguir un instrumento o a un miembro de la banda).
  2. **Elegí UNO solo de los dos escenarios nuevos, y mi voto es `esc_casa_jim`**, pero **solo si en Lo de Jim ya están Jim y Frames y ese escenario sirve TAMBIÉN para el objetivo de "recuperar la vieja banda"**. Si Lo de Jim cumple doble función (conseguir la herramienta para el gasoil + reclutar/despertar a los músicos con el MP3), la densidad sube a 2 o 3 puzzles en esa pantalla y ahí sí rinde como en *Day of the Tentacle*. Si en cambio los músicos recién se reclutan en otro capítulo, resolvé todo el gasoil entre **Casa de Papá Cristian (`esc_casa_padres_cristian`) y la Estación (`esc_felipe_sola_estacion_servicio`)**.

---

## 4. La combinación recomendada (3+ pasos con Wipi y Papá Cristian)

Esta es la arquitectura que te recomiendo dejar en el GDD porque **no tiene moon logic, usa tus mejores chistes de los borradores A y C, respeta los 9 verbos e involucra a Papá Cristian y a Wipi de forma obligatoria**:

### Nombre del Macro-Puzzle: `"El tanque oficial y la voz del más allá"`
**Escenarios:** `esc_casa_padres_cristian` (+ `_frente`), `esc_felipe_sola_estacion_servicio` y `esc_casa_jim`.

1. **El problema claro (Estación):** Cristian necesita gasoil para el Ford 4000. En la estación, el surtidor de gasoil tiene un cartel de *"SIN GASOIL HASTA EL MARTES (solo nafta)"*. Pero ahí estacionada está la **ambulancia**, que es gasolera y el chofer acaba de llenarle el tanque con el último fondo de reserva. El objetivo real es **sifonear la ambulancia**, pero:
   - a) El chofer está al lado vigilando.
   - b) Cristian se niega a chupar la manguera a pulmón (*"Ya estuve muerto una vez hoy"*).
2. **Paso 1 — Papá Cristian y las pilas / la pera de goma (Casa de Papá Cristian):**
   - Para que Papá Cristian reaccione y suelte lo que tiene en la mano (el control remoto de la tele que está al mango, o las llaves del galpón/camioncito), Cristian usa el `item_mp3` en el parlante de la casa para sacar a Kelin Duma y poner el tango que escuchaba con Wipi.
   - Papá Cristian recuerda la música, se emociona con Gardel, deja de mirar la tele fija y te habilita las `item_llaves_camioncito`, el `item_bidon` vacío y el **control remoto (con pilas)** (y de paso baja el volumen infernal de la tele, gran micro-recompensa).
3. **Paso 2 — La compra inútil de Jim (Lo de Jim):**
   - En lo de Jim, Cristian intenta pedir una manguera. Jim le da su última compra compulsiva de internet: una **bomba de trasvase a pilas** (nueva en caja, sin pilas).
   - En el inventario: `Usar Control Remoto (o Pilas) con Bomba de Trasvase` -> tenés la bomba andando.
4. **Paso 3 — El cebo del muerto con Wipi (Estación):**
   - Si intentás usar la bomba en la ambulancia, el chofer te frena desde la casilla.
   - Hablás con el chofer: te enterás de que perdió un fiambre ("Juan Pérez") y que nunca les mira la cara. Cristian le dice que vio un muerto caminando por atrás de los tamariscos / el baño de la estación, y **lo describe usando su propia ropa actual** (chiste del Borrador A).
   - El chofer desconfía: *"Mirá si voy a salir de la casilla por un bolazo, hace frío"*.
   - **Acción con Wipi:** Cristian usa a `npc_wip` con la **ventana trasera / rejilla de ventilación de la casilla** (o con la parte trasera de la ambulancia). Wipi, con su voz colgada de fumona, tira un lamento de "muerto": *"Cheee... chofer... me dejaste sin frazada en la camilla, man... qué bajón estar frío..."*.
   - El chofer se pega el susto burocrático de su vida (*"¡La puta madre, el Juan Pérez me habla desde el chasis!"*), sale de la casilla con la planilla en la mano hacia el fondo del terreno (o se encierra en el baño / se mete abajo de la camilla a revisar), y **deja la ambulancia sin vista directa**.
5. **Paso 4 — El robo limpio:**
   - Cristian usa el `item_bidon` + la `bomba con pilas` en el tanque de la ambulancia y se lleva el gasoil.

**Por qué esta combinación gana:**
- Usa el **mejor diálogo del Borrador A** (describirse a uno mismo) sin la estupidez de dejar una maceta atendiendo una YPF.
- Usa la **cadena física del Borrador C** (bomba de Jim + pilas de Papá Cristian + chiste de no chupar manguera) que es jugabilidad pura de inventario, no solo cháchara.
- Le da a **Wipi** un rol activo que explota su naturaleza (hablar sin que sospechen que el sonido viene de una planta) en vez de un minijuego de truco confuso.
- Le da a **Papá Cristian** un beat emotivo con el tango que encima destraba dos cosas (camioncito + pilas).

---

## Lo que no pude evaluar / Fuera de alcance
- No tengo el grafo completo de `esc_casa_jim` para saber si Frames, Flato y Tatuana ya tienen puzzles asignados para el objetivo "recuperar la vieja banda". Si no tienen puzzles asignados todavía, meter a los 4 juntos en esa pantalla solo por la bomba de trasvase va a generar un cuello de botella de diálogos enorme.
- Tampoco está definido en el alcance de dónde sale inicialmente `item_porro_encendedor_y_cogolo` ni si está reservado para un puzzle fuera de Felipe Solá (en la tapera o la iglesia); por eso lo marqué en H4 como cabo suelto pero no forcé su consumo en la solución principal para no crearte un *dead end* en el capítulo siguiente.
