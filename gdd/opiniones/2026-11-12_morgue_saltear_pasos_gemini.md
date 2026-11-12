# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-3.6-flash` |
| **Fecha** | 2026-11-12 |
| **Contexto enviado** | /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/b02c2d22-c474-46c1-9e9c-836faa4fb9b1/scratchpad/morgue_flujo_unity.md gdd/walkthroughs/morgue_v4.md |

## Pregunta

Sos diseñador de aventuras gráficas point & click (LucasArts). Leé el bloque ALCANCE del primer archivo y respetalo: no propongas nada de la lista 'Ya descartado'. Pregunta concreta: en el flujo IMPLEMENTADO de la morgue (primer archivo), enumerá cada forma en que el jugador puede llegar al final (READY con luz verde → lo cargan en la ambulancia) salteándose un paso o puzzle que el diseño (segundo archivo, canon) considera necesario: el cambio de ficha a Juan Pérez, la cajonera con sus pertenencias (mapa y llaves, que necesita después en el viaje), la lectura de la planilla, la charla con el chofer. Incluí también secuencias raras: hacer las cosas en otro orden, agarrar las dos fichas y no ponerlas, empujar la camilla sin ficha, tocar READY sin haber hablado, sacar la camilla de la plataforma, etc. Para cada agujero decí: (a) qué pasa hoy, (b) por qué importa (¿rompe historia, deja al jugador sin un ítem que necesita después, o solo le quita gracia?), (c) una solución ELEGANTE y diegética — que el mundo reaccione con una línea, un gesto o una consecuencia que enseñe, nunca un candado arbitrario ni un 'no puedo hacer eso todavía' sin razón. Respetá: cero dead ends, cero cronómetro, red de seguridad del fracaso que enseña. Al final, priorizá: qué 3 agujeros cerrar sí o sí para el demo de fundraising y cuáles se pueden dejar abiertos porque son libertad del jugador y no rompen nada.

## Respuesta

Acá va el análisis técnico y de diseño sobre los agujeros de flujo en la morgue, respetando las restricciones del proyecto.

---

### 1. Saltearse el cambio de ficha (Salir con la ficha de Cristian o sin ficha)
* **(a) Qué pasa hoy en Unity:** Si empujás la camilla a la plataforma con la luz verde y tocás `READY`, el juego te dispara la secuencia final y ganás, aunque la camilla siga teniendo la ficha de Cristian Gutiérrez o no tenga ninguna.
* **(b) Por qué importa:** Rompe la historia y anula el puzzle central del escenario (`pz_hacerse_cargo`). Te están llevando en un traslado de las 8:10 que era para Juan Pérez; si te llevan siendo Cristian, el mundo carece de lógica.
* **(c) Solución elegante y diegética:** Usar la **red de seguridad (Camino B del Canon)**. Al tocar `READY`, la camilla entra a la ambulancia, pero antes de arrancar se escucha la voz del chofer desde afuera: *"…Gutiérrez. Che, este Cristian Gutiérrez no me figura en la lista de las 8:10. El camillero se volvió a equivocar de camilla."* Se oye el ruido de ruedas devolviendo la camilla a la morgue. Tocho remata: *"Tengo que lograr que en la camilla figura el nombre del que sale a las 8:10."*

---

### 2. Saltearse la cajonera (Irse sin llaves, mapa ni pertenencias)
* **(a) Qué pasa hoy en Unity:** Podés hacer todo el flujo de empujar y activar el `READY` sin haber abierto jamás la cajonera 37.
* **(b) Por qué importa:** **Rompe la historia y el loop macro.** El jugador llega al acto siguiente sin las llaves de Felipe Solá ni el mapa. Es un *soft lock* (o un hueco argumental grave) para los escenarios posteriores.
* **(c) Solución elegante y diegética:** Cristian se niega a taparse en la camilla si no tiene sus cosas en el inventario. Al querer acostarse o al gatillar el traslado sin los ítems clave, Tocho reacciona: *"Ni en pedo me subo en bolas y con los bolsillos vacíos; si me bajan en el medio del campo sin mis llaves ni mis cosas, estoy al horno."* El mundo reacciona a su necesidad física y práctica, no con un candado de interfaz.

---

### 3. Saltearse la planilla de traslados (`pz_leer_la_planilla`)
* **(a) Qué pasa hoy en Unity:** Podés interactuar con las fichas o saber que hay que cambiarlas sin haber leído nunca la planilla sobre el escritorio.
* **(b) Por qué importa:** Quita la gracia de la deducción narrativa. El jugador cambia el papel de la camilla "porque es un videojuego de adivinar", no porque Tocho entendió que el viaje de las 8:10 es el de Juan Pérez.
* **(c) Solución elegante y diegética:** Si el jugador intenta usar la ficha de Juan Pérez en su camilla *antes* de leer la planilla, Tocho dice: *"¿Para qué le pondría el nombre de este tipo a mi camilla? Ni sé quién es ni adónde va."* Esto fuerza a que la acción de cambiar el papel sea una consecuencia directa del descubrimiento en la planilla.

---

### 4. Sacar ambas fichas o dejar la camilla "pelada"
* **(a) Qué pasa hoy en Unity:** El jugador puede arrancar las dos fichas y ponerlas en su inventario, dejando las dos camillas sin identificación, y apretar `READY`.
* **(b) Por qué importa:** Es un caso borde típico de testeo de aventuras gráficas. Deja el estado del mundo ambiguo y saltea la validación.
* **(c) Solución elegante y diegética:** Mismo feedback que el Agujero 1 pero adaptado: el chofer escucha la plataforma, mira la camilla y protesta desde afuera: *"¿Y la ficha? Estos monos ni le pegaron el papel al muerto."* Devuelve la camilla. Tocho acota: *"Necesita ver un papel pegado en la camilla para saber a quién se lleva."*

---

### 5. Tocar `READY` sin haber hablado con el chofer o sin camilla en la plataforma
* **(a) Qué pasa hoy en Unity:** Si la camilla no está cargada, la primera vez el chofer se queja y después Tocho dice "mejor no molestar".
* **(b) Por qué importa:** Funciona bien en lo mecánico, pero si no hablaste con él previamente para entender cómo funciona la placa de peso y el smart watch, el jugador está apretando botones a ciegas sin saber qué gatilla qué.
* **(c) Solución elegante y diegética:** Si aprieta `READY` antes de hacer la charla completa por el intercomunicador, el chofer responde: *"¿Quién toca ahí? La plataforma marca cero kilos, flaco. No me hagas perder el tiempo que me estoy fumando un pucho."* Esa sola respuesta le enseña al jugador las dos reglas clave (peso + intercomunicador) en un diálogo natural.

---

### Priorización para el demo de fundraising

#### Los 3 que hay que cerrar SÍ O SÍ:
1. **Agujero 1 (Cambio de ficha / Validación del chofer):** Es el puzzle principal de la escena. Si te podés ir con tu propia ficha, el demo pierde su clímax de diseño y la demostración de la "red de seguridad que enseña".
2. **Agujero 2 (Requisito de pertenencias / Cajonera 37):** Es crítico para no romper la continuidad. No podés entregar un demo donde el jugador termine la escena sin el mapa y las llaves que necesita en el siguiente acto.
3. **Agujero 3 (Bloqueo de ficha sin leer planilla):** Da sentido a la deducción. Sin esto, el jugador resuelve el escenario por prueba y error sin leer la historia.

#### Lo que se puede dejar abierto / Libertad del jugador:
* **Secuencia de agarre de fichas e inventario:** Dejá que el jugador agarre las fichas cuando quiera, las combine o las tenga encima. No le impidas meterlas al inventario. Mientras el chofer rebote la camilla al momento del `READY` cuando el papel no es *Juan Pérez*, la libertad de probar cosas raras con los ítems enriquece el feeling de aventura clásica sin romper el juego.
