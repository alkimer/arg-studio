# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-3.6-flash` |
| **Fecha** | 2026-11-12 |
| **Contexto enviado** | /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/b02c2d22-c474-46c1-9e9c-836faa4fb9b1/scratchpad/morgue_flujo_unity.md /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/b02c2d22-c474-46c1-9e9c-836faa4fb9b1/scratchpad/morgue_empujar_camilla.md |

## Pregunta

Sos diseñador senior de aventuras gráficas point & click. Respetá el bloque ALCANCE del primer archivo (no propongas nada de 'Ya descartado'). Leé el segundo archivo: describe el problema de que el jugador pueda empujar la camilla 'porque sí' y trae 5 ideas para evitarlo. Hacé lo que pide su sección 'Pregunta': evaluá cada una de las 5 ideas con ejemplos concretos de juegos reales (nombre del juego y el momento), proponé hasta 2 ideas nuevas, recomendá la mejor combinación para el demo y resolvé quién toca READY si Cristian tiene que estar acostado. Sé crítico: si una idea es un candado arbitrario disfrazado, decilo.

## Respuesta

Acá va mi evaluación técnica sobre la escena de la morgue y la mecánica de la camilla.

---

### Evaluación de las 5 ideas

#### 1. Gate por motivo, con línea que redirige
* **Veredicto:** **FUNCIONA PERFECTO.** Es la regla básica de Ron Gilbert ("No backwards puzzles"). El personaje no tiene por qué mover muebles si no sabe para qué.
* **Ejemplo real:** *Return to Monkey Island*. Si intentás meterte al bosque profundo sin la receta o la ruta, Guybrush se frena solo diciendo que no tiene sentido vagar sin rumbo. En *Grim Fandango*, Manny se niega a usar la guadaña en objetos del escenario si no tiene un objetivo claro ("I don't want to mess with that").

#### 2. La plataforma pide camilla + peso de verdad
* **Veredicto:** **FUNCIONA.** Es consistente con la lógica del mundo (diegética). Si la plataforma tiene un sensor de carga, que se prenda en verde sin peso rompe las reglas que el propio chofer te acaba de explicar.
* **Ejemplo real:** *Day of the Tentacle*. Los mecanismos con balanzas o sensores de peso (como la estatua o los rompecabezas de peso de Hoagie) reaccionan estrictamente a la masa física real, no a la intención del jugador.

#### 3. El freno de la camilla
* **Veredicto:** **NO FUNCIONA.** Es un **candado arbitrario disfrazado**. Si el jugador ve una palanca de freno y Cristian dice *"Está frenada y no la voy a destrabar sin motivo"*, se nota la mano del diseñador tapándole la pantalla al jugador. Destrabar un freno mecánico no es un enigma, es apretar un pedal.
* **Ejemplo real donde falla:** *Deponia*. Rufus a menudo se niega a interactuar con objetos obvios con excusas flojas tipo *"No necesito tocar esto ahora"*, lo que genera frustración y rompe la inmersión.

#### 4. Empujar es la decisión, con un beat
* **Veredicto:** **FUNCIONA**, pero como refuerzo narrativo, no como barrera de diseño. Le da peso dramático a la acción una vez que el jugador ya descubrió el plan.
* **Ejemplo real:** *Broken Sword: The Shadow of the Templars*. George Stobbart tira un monólogo interno justificando una acción peligrosa o definitiva justo en el momento en que el jugador ejecuta el clic decisivo.

#### 5. El mundo reacciona si la deja en la plataforma sin estar listo
* **Veredicto:** **FUNCIONA** como sistema de feedback (red de seguridad), pero no debería reemplazar la falta de motivo del personaje.
* **Ejemplo real:** *Thimbleweed Park*. Si activás maquinaria o sistemas antes de tiempo, los altavoces o los personajes del entorno te tiran un comentario ácido marcándote que hiciste las cosas a medias.

---

### Ideas nuevas propuestas

1. **Gate dinámico por diálogo (sin inventario obligatorio):** Si empujás la camilla habiendo hablado con el chofer pero SIN haber leído la planilla de traslados, Cristian dice: *"El chofer se lleva al de las 8:10... pero no tengo idea de quién es ni adónde va."* Esto te redirige directamente a examinar la Planilla de Traslados sin usar un cartel de tutorial.
2. **Timer diegético al tocar READY:** Para solucionar la física de la escena sin meter ítems raros ni volver obligatorio el celular, al presionar READY en el intercomunicador, la máquina emite un pitido y una voz sintética/el chofer dice: *"Secuencia iniciada. Tenés 10 segundos para posicionar la carga"*.

---

### Cómo resolver quién toca READY si Cristian está acostado

Hay dos formas diegéticas y limpias de resolverlo sin romper el inventario:

* **Opción A (Recomendada - Por diseño de escenario):** El intercomunicador está ubicado en la pared **pegado a la plataforma**. Cristian posiciona la camilla, se acuesta, estira el brazo, aprieta READY desde la camilla y se tapa con la sábana.
* **Opción B (Por lógica de secuencia):** Cristian aprieta READY en el panel, el sistema le da el margen de tiempo (el temporizador diegético de la Idea Nueva 2), lo que le permite caminar hacia la camilla, subirse y taparse antes de que abra el portón.

---

### Recomendación final para el Demo

La combinación ideal de 3 pasos para cerrar el atajo sin candados arbitrarios es:

1. **Aplicar la Idea 1 + Idea Nueva 1 (Gate por motivo):** Si intentás empujar la camilla antes de leer la planilla y hablar con el chofer, Cristian se niega con una frase que apunta a lo que falta (*"Primero tengo que ver quién se va a las 8:10"* / *"Primero tengo que saber cómo se hace el traslado"*).
2. **Aplicar la Idea 2 (Plataforma por peso):** Empujar la camilla a la plataforma la deja ahí, pero la luz sigue en ROJO. Cristian debe acostarse en la camilla sobre la plataforma para que el sensor marque VERDE.
3. **Aplicar la Opción A para el READY:** Cristian aprieta READY estirando la mano ya acostado en la camilla (o usando el temporizador de la Opción B). Si la luz está en verde, se dispara la cinemática de salida y fin del demo.
