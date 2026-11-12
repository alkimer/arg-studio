# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-3.6-flash` |
| **Fecha** | 2026-11-12 |
| **Contexto enviado** | /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/b02c2d22-c474-46c1-9e9c-836faa4fb9b1/scratchpad/morgue_flujo_unity.md /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/b02c2d22-c474-46c1-9e9c-836faa4fb9b1/scratchpad/morgue_ficha_luz.md |

## Pregunta

Sos diseñador senior de aventuras point & click. Respetá el bloque ALCANCE del primer archivo (no propongas nada de 'Ya descartado'). Hacé lo que pide la sección 'Pregunta' del segundo archivo: 3 ideas nuevas, distintas de la del autor, para que Cristian descubra que la ficha de la camilla tiene que ser la de Juan Pérez para que la luz se ponga verde. Concreto, con verbos y líneas de diálogo en castellano rioplatense.

## Respuesta

Acá van tres alternativas concretas, diseñadas desde la lógica de la burocracia estatal argentina y la narrativa Monkey Island.

---

### Idea 1: El cartel del protocolo (Mirar -> Detector de carga)

* **Paso a paso:** El jugador interactúa con `Mirar` en el **Detector de carga**. Cristian lee un instructivo pegado con cinta en la caja del aparato.
* **Líneas:**
  * Cristian: *“‘Disposición 408/12: La traba electromagnética se liberará únicamente si la óptica registra la Ficha correspondiente al turno de las 08:10 hs.’ Mirá vos, esta maquinita es más burocrática que la AFIP.”*
* **Por qué es justa:** La pista está disponible en el hotspot del detector desde que el jugador empieza a explorar la escena.
* **Costo de producción:** Nulo en arte/animación (usa el sprite del detector). Solo una línea de texto de inspección.
* **Riesgo:** Si el jugador empuja la camilla sin haber mirado el detector antes, puede pasarle el cartel por alto.

---

### Idea 2: La puteada del chofer por la ART (Hablar -> Intercomunicador)

* **Paso a paso:** El jugador empuja la camilla a la plataforma con su propia ficha (o sin ficha). La luz queda en ROJO. El jugador hace `Hablar` en el **Intercomunicador**.
* **Líneas:**
  * Cristian: *“Che, ya puse la camilla en la balanza pero la luz sigue en rojo.”*
  * Chofer: *“¡Y claro, pedazo de zapato! La cámara del portón le apunta al acrílico de la camilla. Si no ve la ficha del fiambre de las 8:10, no destraba. ¡Si me llevo el paquete equivocado la ART me corta los víveres!”*
  * Cristian: *“Bueno, no me grites. Ya te acomodo el papeleo.”*
* **Por qué es justa:** El intercomunicador es el canal lógico para pedir ayuda cuando la maquinaria del proceso de salida rebota.
* **Costo de producción:** Cero arte. Tres líneas de diálogo en el árbol del intercomunicador (activadas solo si la camilla está en la plataforma con luz roja).
* **Riesgo:** Depende de que el jugador decida hablarle de nuevo al chofer tras ver la luz roja.

---

### Idea 3: Error directo en la pantalla del detector (Empujar -> Camilla)

* **Paso a paso:** El jugador hace `Empujar` en la **Camilla derecha**. Al subir a la plataforma, la luz se pone roja y el display digital del detector titila con un mensaje.
* **Líneas:**
  * Cristian: *“‘ERROR: Paciente no coincide con salida 08:10 hs.’ Ajá... la máquina busca la ficha de Pérez. Si no le clavo la ficha de Juan Pérez a mi camilla, esta chatarra no se enterará de que hay viaje.”*
* **Por qué es justa:** Da feedback inmediato y causa-efecto en el segundo exacto en que el jugador comete el error.
* **Costo de producción:** Cero arte nuevo. Solo programar el evento de texto al momento de colocar la camilla sin la ficha correcta.
* **Riesgo:** Requiere empujar la camilla para enterarse; no premia la deducción previa, pero garantiza que nadie se trabe.

---

### Comparación y recomendación

* **La idea del autor (Chip automatizado explicado de entrada por el chofer):** Explicar la regla por adelantado en el diálogo puede sentirse como un "infodump" mecánico antes de que el jugador se choque con el problema.
* **Idea 1 (Cartel):** Pasiva. Si el jugador no examina todo, la pierde.
* **Idea 2 (Chofer y la ART):** Excelente a nivel comedia y coherencia, pero requiere una re-interacción.
* **Idea 3 (Display al empujar):** La más limpia en términos de game design: falla -> lee el error -> entiende qué falta.

**Mi recomendación:** Combinar **Idea 3 + Idea 2**.
Al empujar la camilla con la ficha equivocada, Cristian salta con la **Idea 3** (lee el error del detector en voz alta). Y si el jugador igual insiste en tocar `READY` sin cambiar la ficha, se dispara la **Idea 2** (el chofer lo putea por la ART desde el intercomunicador). Así cubrís al jugador intuitivo y le ponés un freno cómico e inquebrantable al que quiere forzar la salida a los cabezazos.
