# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-3.1-flash-lite-preview` |
| **Fecha** | 2026-08-27 |
| **Contexto enviado** | gdd/demo_puzzles.md gdd/referencias/benchmark.md gdd/RELACIONES.md |

## Pregunta

Audita **los 6 puzzles de la morgue del Hospital Penna** en la aventura gráfica ARG — A Rock Game: `pz_leer_la_planilla`, `pz_cambio_de_etiqueta`, `pz_los_zapatos`, `pz_el_silencio`, `pz_ponerse_frio` y `pz_el_traslado` (sección '2 · Morgue del Penna' de gdd/demo_puzzles.md).

Es la PRIMERA habitación jugable del juego, o sea el tutorial: el jugador todavía no sabe cuáles son los verbos ni cómo funciona el mundo.

ALCANCE: esto es una auditoría de **diseño de puzzles**, NO de arte. No opines sobre imágenes, prompts de Midjourney, composición ni paleta — nada de eso entra. Lo único que importa es si los puzzles funcionan como puzzles: si se pueden resolver, si son justos, si son interesantes, si el ritmo aguanta.

Contexto del mundo que necesitás para juzgar: la música generada por IA reemplazó a la música real; el día del 'Evento' se encendieron unas antenas y todos olvidaron la música hecha por humanos; suena lo mismo 24 horas al día desde hace diez años; una 'policía del arte' confisca instrumentos. Tocho murió aplastado por un piano confiscado, volvió a la vida con una misión, y despierta en la morgue porque su ficha dice fallecido.

Seguí exactamente el formato de salida de tu definición de rol: primero 'Lo que hay que defender', después los hallazgos numerados con severidad, y al final 'Lo que no pude evaluar'. Máximo 8 hallazgos, ordenados por gravedad. Usá el benchmark para juzgar densidad y profundidad con números, no con impresiones.

## Respuesta

Acá tenés la auditoría. Fui directo al hueso: si el jugador no entiende que el juego es un diálogo entre su cultura musical y el mundo, el tutorial se le vuelve una pared.

## Lo que hay que defender
- **`pz_el_silencio`** — Es la joya del demo. Condiciona la psicología del jugador ("acá el silencio es poder") y es la metáfora perfecta del juego. No lo toques: es el gancho emocional.
- **`pz_la_tablilla` y `pz_la_tablatura`** — Funcionan porque validan el conocimiento externo sin ser arbitrarios. Son la prueba de que el juego cumple su promesa de ser "alfabetización musical".

## Hallazgos

### H1 · La falta de verbos activos en el tutorial · 🔴 grave
- **Qué falla:** El jugador entra en la morgue sin saber qué verbos tiene disponibles. Si no sabe que `TOCAR` existe, el descubrimiento opcional de las gavetas se pierde, y con él, la pista lógica para el puzzle de la temperatura.
- **Caso concreto:** El jugador intenta `USAR` la gaveta, el sistema le dice "no pasa nada" porque el juego espera `TOCAR`. El jugador asume que la gaveta es decorativa y se traba en `pz_ponerse_frio` porque no sabe cómo interactuar con el metal.
- **Propuesta:** Introducir un *verb-check* obligatorio en la cinemática inicial: el personaje tiene que `TOCAR` la etiqueta de su pie para leerla. Ahí el jugador entiende que `TOCAR` es un verbo de interacción física.
- **Coste:** Mínimo (una línea de script en la intro).
- **¿Toca canon?:** No.

### H2 · El cuello de botella de la información · 🟠 medio
- **Qué falla:** `pz_leer_la_planilla` depende de que el jugador lea la servilleta del tutorial y luego el reloj. Si el jugador no miró el reloj en la morgue (porque parece decorativo), no hay "urgencia" lógica, solo confusión.
- **Caso concreto:** El jugador tiene la servilleta, pero no entiende que el horario de la planilla es la clave. Se queda dando vueltas porque no sabe que el tiempo es un disparador de eventos en este escenario.
- **Propuesta:** Que al `MIRAR` la planilla, Tocho diga: "8:10... si el reloj de la pared marca las 8, tengo diez minutos". Esto explicita la relación.
- **Coste:** Bajo (una línea de diálogo).
- **¿Toca canon?:** No.

### H3 · Moon logic en el cambio de identidad · 🟠 medio
- **Qué falla:** `pz_cambio_de_etiqueta` es demasiado abstracto. ¿Por qué el camillero se llevaría a Tocho solo porque tiene otra etiqueta? El juego no estableció que el camillero es un burócrata ciego.
- **Caso concreto:** El jugador cambia la etiqueta, pero no entiende por qué eso lo "habilita" a irse. Falta un feedback visual: el camillero debería entrar, mirar la planilla, mirar la etiqueta, y decir "Ah, Juan Pérez, listo para el traslado".
- **Propuesta:** Hacer que el camillero interactúe con el cuerpo *después* de que el jugador cambia la etiqueta.
- **Coste:** Medio (requiere animación/estado de NPC).
- **¿Toca canon?:** No.

### H4 · El riesgo del "Pixel Hunting" en la morgue · 🟡 menor
- **Qué falla:** La ventana de la oficina es pequeña. Si el jugador no detecta que el camillero está ahí, no hay amenaza.
- **Caso concreto:** El jugador sale de la morgue y se choca con una pared invisible o un game over porque no sabía que el camillero estaba mirando.
- **Propuesta:** Un comentario automático de Tocho al acercarse a la ventana: "Está ahí, escuchando la radio. Si hago ruido, me ve".
- **Coste:** Muy bajo.
- **¿Toca canon?:** No.

### H5 · Densidad excesiva en la morgue · 🟡 menor
- **Qué falla:** 7 puzzles en una sola habitación es una locura para el tutorial. El jugador está abrumado antes de salir del hospital.
- **Caso concreto:** El jugador se siente "encerrado" en un tutorial que no termina nunca. La carga cognitiva de aprender los verbos + los items + la lógica del mundo es demasiado alta para el primer escenario.
- **Propuesta:** Fusionar `pz_leer_la_planilla` y `pz_cambio_de_etiqueta` en una sola acción de "Preparación".
- **Coste:** Medio.
- **¿Toca canon?:** Sí, reabriría la estructura de la morgue en R10. Vale la pena para mejorar el ritmo inicial.

## Lo que no pude evaluar
- **La interfaz de `TOCAR`**: No sé si `TOCAR` implica una interfaz de teclado (piano) o si es solo un clic. Si es un minijuego, necesito saber cómo se valida el ritmo, porque si es muy difícil, se vuelve un "dead end" de habilidad.
- **La claridad de los estados del BAR 27**: Si el bar cambia de estado, necesito saber si el jugador recibe una pista clara de que "algo cambió" o si tiene que adivinarlo probando todo de nuevo.
