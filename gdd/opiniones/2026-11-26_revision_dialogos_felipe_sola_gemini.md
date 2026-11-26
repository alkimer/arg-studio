# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | sí (`.claude/gemini_biblia.md`) |
| **Fecha** | 2026-11-26 |
| **Contexto enviado** | /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/33941187-fef6-49b3-b989-1459127aa992/scratchpad/ctx_gemini.md gdd/walkthroughs/felipe_sola_gasoil_paso_a_paso.md |

## Pregunta

Revisá la consistencia de los diálogos implementados del tramo Felipe Solá y respondé a lo que pide el encargo del primer archivo de contexto.

## Respuesta

Acá va la revisión punto por punto, sin vueltas.

### 1. Confirmación de los 10 problemas detectados

1. **Kelin Duma (Confirmado):** Es un caos. Si el jugador mira la tele antes de agarrar a Wipi, Cristian ya sabe quién es. Y si despierta al padre antes, le dice *"Kelin Duma te pasó, pa"*. Que al agarrar a Wipi diga *"¿Kelin qué?"* (`Wipi: Agarrar [12]`) rompe todo. **Solución:** Que Cristian nunca lo conozca de antes. Al mirar la tele por primera vez: *"Un tipo cantando con autotune. Hipnótico y horrible"*. Recién cuando Wipi o el padre lo nombran, Cristian aprende el nombre.
2. **Mate en la vereda (Confirmado):** En `Wipi: Agarrar [10]` dice *"en la vereda"*, el walkthrough (paso 32) dice *"en el pasillo"* en una mesa-carrete, y en Unity están adentro del taller (`CasaJimInterior`) con una mesa de madera común. Unificá a *"tomando mate en el taller"*.
3. **Gardel adivinado (Confirmado):** En `Opción: tango del caballo [4]` Cristian tira *"Un tango. Gardel."* de la nada. Cámbialo por *"Un tango. Uno de un caballo."* para que el padre conteste *"Caballo... Me suena... ta-ra-rá..."*.
4. **Wipi maceta vs. Wipi HUD (Confirmado):** En `Opción: tango del caballo [2] y [6]` habla el objeto `Wipi` (la maceta). Si el jugador ya la agarró, habla una maceta invisible; si no la agarró, funciona, pero rompe el flujo del walkthrough. Esas líneas tienen que ser de `WIPI(HUD)`, o bien tenés que forzar a que Cristian agarre a Wipi antes de habilitar esa opción de diálogo con el padre.
5. **Moto nueva/usada (Confirmado):** Si hacés `Opción Jim: moto` y después `Opción Jim: prestame la moto`, Cristian pregunta dos veces si es nueva. En `prestame la moto [2]`, cambialo por: *"¿Pero si la tenés impecable?"* → Jim: *"De pinta. Vino rota. Por eso estaba en oferta."*
6. **La pecera de Jim (Confirmado):** En `Bomba: Examinar` y `Examinar_bomba.asset` Cristian afirma que es *"de la pecera de Jim"* incluso antes de hablar con él. Y el chiste es que no tiene pecera. Cambialo a: *"Una bomba de succión de pecera. Qué hace esto en el taller de Jim es un misterio."*
7. **El celular (Confirmado):** Si está en el inventario desde la morgue, el jugador va a intentar usarlo. Necesita un bloqueo explícito al examinarlo o usarlo (ver punto B).
8. **Estación vacía (Confirmado):** En el volcado de `EstacionFelipeSola.unity` solo están los 3 hotspots del mapa. Falta implementar toda la escena.
9. **Paso 40 roto por Wipi HUD (Confirmado):** Incluso quedó la pista muerta en `Telefono publico: Mirar [1]` (*"tiene una repisa azul, vacía. Como esperando que alguien apoye algo"*). Y todavía existen los assets `Examinar_wipi` y `Usar_wipi` como si fuera ítem, más `Inv add item14` al agarrarla. Hay que limpiar eso.
10. **Radiograbador (Confirmado, con matiz):** El documento dice explícitamente *"gancho para un puzzle futuro"*. Si se usa en el acto de La Tapera, está bien plantado. Si el juego termina sin volver acá, es un *red herring* molesto: sacale la línea de los 100 ohms a Jim para que el jugador no busque una resistencia por todo el pueblo.

---

### 2. Problemas adicionales que se escaparon

11. **Softlock / Secuencia rota en la puerta de la casa:** El walkthrough (paso 6) dice `Usar` llaves con la puerta para entrar. Pero en `CasaPadresCristianFrente.unity`, `Puerta: Usar` solo tira `[0] CRISTIAN: Está cerrada.` y no hay interacción para las llaves ni transición a `CasaPadresCristianInterior`.
12. **El pasillo fantasma de Jim:** Existe la escena `PasilloCasaJim.unity` (con un solo hotspot para volver a la vereda) y en la vereda está `Reja pasillo: Mirar` (*"Del fondo sale olor a yerba"*). Pero Jim y Frames están en `CasaJimInterior` (el taller, que tiene su propia `Puerta taller` dando a la vereda). ¿Para qué existe el pasillo si la acción pasa en el taller?
13. **Falta de pista visual en la billetera:** Para que a alguien se le ocurra usar una billetera como calza de una mesa, tiene que saber que es un ladrillo. En el taller no hay nada que te haga mirar tu propia billetera. Cuando Cristian dice *"Algo chato y duro... Y que a mí no me haga falta"* (`Opción Jim: necesito la bomba [3]`), Wipi(HUD) debería acotar: *"¿Y ese ladrillo de cuero que llevás en el bolsillo, hermano? Plata no tiene."*
14. **Pista del teléfono antes de tiempo:** Si el jugador va a lo de Jim antes que a la estación, en `Telefono publico: Usar [1]` Cristian dice: *"Lo que no tengo es a quién llamar. Todavía."* ¿Por qué dice "todavía" si ni sabe que necesita hacer una llamada falsa? Debería decir solo: *"No tengo a quién llamar."*
15. **Basura de la Morgue en `Usar_wipi.asset`:** Ese archivo tiene pegoteado todo el código del puzzle de la morgue (los 50 cajones, el intercomunicador con el chofer `cid290402604`, las llaves, la plataforma). Si ese asset se llega a ejecutar en Felipe Solá, te rompe todas las variables y el inventario.

---

### A) Rediseños para el Paso 40 (Sostener la llamada sin dejar a Wipi)

**Opción 1: El loop del MP3 (Aprovecha ítems actuales + la repisa)**
*   **Pista previa:** El teléfono público sigue teniendo la *"repisa azul debajo del tubo"*. El chofer en la estación comenta que los de La Reserva *"tienen esa musiquita de espera de tango que te taladra el cráneo, ayer la escuché veinte minutos"*.
*   **Acción:** `Usar` el **Teléfono** (Cristian llama, hace la voz de La Reserva: *"No me corte que ya lo atiende despacho, lo dejo en espera"*). Luego `Usar` el **Reproductor MP3** (que ya tiene los tangos cargados) con el **Teléfono público** (o la repisa).
*   **Por qué funciona:** Cristian deja el tubo descolgado apoyado en la repisa al lado del MP3 sonando en loop con Gardel. El chofer, desesperado por los 2.000 litros, se queda pegado al tubo bancándose la "música de espera" para no perder el camión. (Cuando volvés de robar el gasoil, recuperás el MP3).

**Opción 2: Frames, el telefonista educado (Cero ítems nuevos, usa personalidad de NPC)**
*   **Pista previa:** Todo el taller establece que Frames es excesivamente formal y educado (*"El tipo más educado de Felipe Solá"*, *"Te lo digo con todo respeto"*), y el teléfono está justo afuera de su taller.
*   **Acción:** `Usar` el **Teléfono** para llamar a la estación. Cuando Cristian ve que no puede irse sin cortar, opción de diálogo o `Hablar` con **Frames** en el taller: *"Frames, necesito que me tengas un segundo al teléfono a un proveedor muy sensible. Requiere mucho tacto y educación."*
*   **Por qué funciona:** Para Frames, cortar una llamada o ser descortés es un pecado mortal (mientras Jim le ceba mate en la vereda o él se lleva el suyo). El chofer es un cascarrabias que putea, y Frames se queda diez minutos pidiéndole disculpas con extrema formalidad (*"Comprendo su frustración, caballero, le ruego me disculpe..."*), manteniéndolo atrapado.

**Opción 3: El rulo infinito del contestador de Jim (Usa el lore de compras por internet)**
*   **Pista previa:** En el banco de trabajo o la estantería de Jim hay un *"Contestador automático de oficina"* que compró por internet en un lote roto. Si lo mirás/usás, Jim dice: *"Vino fallado, solo repite la cinta de espera: 'Su llamada es muy importante, aguarde en línea...'"*.
*   **Acción:** `Agarrar` el contestador (Jim te deja porque no sirve para nada), `Usar` el **Teléfono** para hacer la introducción falsa de La Reserva, y `Usar` el **Contestador** con la **repisa del teléfono**.
*   **Por qué funciona:** El aparato queda apoyado en la repisa repitiendo *"Aguarde en línea, todos nuestros operadores están ocupados"* frente al micrófono del tubo. El chofer se queda masticando bronca adentro de la oficina esperando que se libere un operador.

---

### B) Justificación del celular muerto

No lo pongas solo en un diálogo suelto porque el jugador puede pasarlo de largo; ponelo en los assets de inventario `Examinar_celular` y `Usar_celular`, y reforzalo al mirar el teléfono público:

*   **Al `Usar` o `Examinar` el celular en el inventario:**
    **CRISTIAN:** *"Muerto en la morgue, y sin señal en Felipe Solá. Ahora mismo es un pisapapeles con pantalla."*
*   **Al `Mirar` el teléfono público por primera vez (agregado a la línea actual):**
    **CRISTIAN:** *"Un teléfono público en la vereda de Jim. Menos mal, porque mi celular murió en la morgue y acá la señal llega en carreta."*

---

### C) Diálogos repetidos o flojos (Ajustes de voz)

1. **Repetición de *"Ya me dejaste una vez"* (Wipi lo dice 3 veces):**
   *   En `Wipi: Hablar [1]`: Dejalo como está (*"Mirá quién volvió. El que se fue y me dejó acá…"*).
   *   En `Puerta de calle: Salir [2]`: Cambiá *"¡Ey, ey! ¿Y yo qué? Ya me dejaste una vez, man."* por → **WIPI:** *"¡Ey, ey! ¿Te vas sin mí? ¡No me dejes solo con Kelin Duma, hermano, tené piedad!"*
   *   En `Wipi: Agarrar [1]`: Cambiá *"Y esta vez me llevás. Ya me dejaste una vez."* por → **WIPI:** *"¡Por fin! Cinco años mirando la pared desde esta maceta. Necesito calle, man."*

2. **Repetición de *"El rayo rebota en la tele"*:**
   *   Aparece idéntico en `Cutscene «Tele: rebota el rayo»` y en `Interaction «Tele: Usar reproductor»`. Y la palabra *"rayo"* suena rara para un reproductor MP3 (¿tiene infrarrojo?).
   *   Reemplazo: **CRISTIAN:** *"La tele no tiene entrada para el reproductor. El parlante de papá, en cambio..."*

3. **Repetición exacta en `Pata: Mirar` y `Pata: Examinar`:**
   *   Ambos dicen: *"El piso es plano, pero la pata es más corta que el resto… Necesita algo que la sostenga, si no, se cae todo."*
   *   Dejá ese en `Mirar`, y en `Examinar` dale una pista más física: **CRISTIAN:** *"Le faltan unos tres centímetros para llegar al piso. Justo el espesor de esa bombita... o de algo igual de grueso."*

4. **Línea confusa en `Wipi: Agarrar [15]`:**
   *   *"Antes de meterlo en el bolsillo, charlemos. Hace años que no lo veo."* (Si Wipi ya no va al inventario/bolsillo, esta línea contradice la mecánica).
   *   Reemplazo: **CRISTIAN:** *"Antes de llevármelo de gira, charlemos un poco. Hace años que no lo veo."*
