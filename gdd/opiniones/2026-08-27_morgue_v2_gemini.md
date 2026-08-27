# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-3.1-flash-lite-preview` |
| **Fecha** | 2026-08-27 |
| **Contexto enviado** | gdd/debates/2026-08-27_morgue_puzzles_v2_propuesta.md gdd/referencias/benchmark.md gdd/demo_puzzles.md |

## Pregunta

Auditá la propuesta v2 de los puzzles de la morgue de ARG — A Rock Game (el archivo de propuesta que te paso primero). Es la PRIMERA habitación jugable del juego: el tutorial.

Decisiones ya CERRADAS por el autor humano, que NO se discuten — auditá el diseño dando esto por dado:
- Los dos cuerpos están desnudos. Cristian aparece de pie con un blureado y un chiste a cámara.
- Conseguir la ropa es un bloqueante duro: no puede hacer nada hasta vestirse.
- El cambio de identidad es un papel pegado a la camilla, no la etiqueta del dedo.
- Se acuesta y se tapa entero porque si no se le vería la ropa.
- Sistema de interacción: CURSOR CONTEXTUAL, sin barra de verbos. Un hotspot = una acción.
- Política: cero dead ends, cero muertes, cero cronómetros reales.

Lo que quiero que audites es la parte del medio y el final: si los 7 nodos funcionan, si alguno es prueba y error, si el orden se sostiene, si falta o sobra algo, y sobre todo si el jugador puede trabarse. Prestá atención especial a:
- pz_el_circuito: ¿la doble vía observación + oído alcanza para que no sea prueba y error?
- pz_la_gaveta_hueca: ¿enseña TOCAR de verdad, con cursor contextual?
- La propuesta A: volver a subir el térmico para llamar al camillero. ¿Funciona o tiene un agujero?
- El costo en minutos: 7 nodos en la primera habitación.

Seguí exactamente el formato de salida de tu definición de rol. Máximo 8 hallazgos por gravedad.

## Respuesta

Esta es la auditoría de la morgue (pz 0 al 6). El diseño es sólido en cuanto a tono, pero tiene **fallos de usabilidad críticos** que van a hacer que el jugador se sienta estafado o bloqueado.

## Lo que hay que defender
- **`pz_ponerse_frio` (el beat de la gaveta):** Es brillante. Convierte un problema de "lógica de inventario" en una acción física que el jugador siente. No lo toquen, es el momento que va a quedar en la memoria.
- **La etiqueta como objeto de lectura:** Usar el pie del propio personaje para identificar el número de casillero es un tutorial de verbos elegante y orgánico. Es perfecto.

---

## Hallazgos

### H1 · `pz_el_circuito` · 🔴 Grave (Moon Logic)
- **Qué falla:** El paso de "oído" es inmanejable sin feedback visual.
- **Caso concreto:** El jugador baja un térmico y escucha un "zumbido". Si no tiene un oído absoluto o el juego no le da una señal clara de *cambio* (ej. una onda de sonido en pantalla o un cambio en la interfaz), va a estar 10 minutos bajando y subiendo los diez térmicos al azar.
- **Propuesta:** El tablero debe tener un **indicador visual (una aguja o luz)** que reaccione al sonido. Al tocar el térmico correcto, la aguja debe saltar o una luz debe parpadear. El oído es el *concepto*, pero el ojo es el que *confirma*.
- **Coste:** Mínimo. Agregar un sprite de estado al tablero.
- **¿Toca canon?:** No.

### H2 · `pz_la_gaveta_hueca` · 🟠 Medio (Pixel Hunting/Lógica)
- **Qué falla:** No hay forma de saber que "golpear" es una acción posible para encontrar algo hueco a menos que el juego lo fuerce.
- **Caso concreto:** El jugador llega a la pared de gavetas y hace clic en todas. Como no pasa nada, asume que es decorado. El verbo `TOCAR` no es intuitivo si el sistema es "un hotspot = una acción".
- **Propuesta:** La primera gaveta debe estar entreabierta o tener un cartel de "Mantenimiento". Al usar `TOCAR` ahí, el juego dispara una animación de sonido (el "toc-toc" hueco) que el jugador *necesita* escuchar para entender que es un verbo activo.
- **Coste:** Bajo. Un hotspot de "tutorial" en una gaveta específica.
- **¿Toca canon?:** No.

### H3 · `pz_el_papel_de_la_camilla` · 🟠 Medio (Dead End por omisión)
- **Qué falla:** El jugador puede cambiar el papel pero no saber que debe *acostarse* después.
- **Caso concreto:** El jugador intercambia los papeles, se pone la ropa, y espera que pase algo. Se queda parado al lado de la camilla porque el cursor no le indica que "acostarse" es una acción válida.
- **Propuesta:** El hotspot de la camilla debe cambiar de estado: una vez que el papel está cambiado, el cursor sobre la camilla debe indicar "Acostarse" explícitamente.
- **Coste:** Bajo. Cambio en la lógica de estados del hotspot.
- **¿Toca canon?:** No.

### H4 · La propuesta A (volver a subir el térmico) · 🟠 Medio (Fallo de ritmo)
- **Qué falla:** Es un "backtracking" forzado que se siente como un castigo, no como una solución.
- **Caso concreto:** El jugador ya resolvió el silencio y la oscuridad (el puzzle estrella). Obligarlo a volver a subir el térmico se siente como "deshacer" su logro para activar una cinemática. Rompe la inmersión.
- **Propuesta:** Que el camillero, al volver y encontrar el cuarto a oscuras y en silencio, **encienda la luz él mismo** (y la radio) al entrar, maldiciendo. El jugador solo tiene que esconderse.
- **Coste:** Medio. Requiere una breve animación de entrada del NPC.
- **¿Toca canon?:** Sí, reabre la decisión A de la ronda 14. Vale la pena porque evita que el jugador sienta que está "jugando mal" al apagar la luz.

### H5 · Densidad de la Morgue · 🟡 Menor (Ritmo)
- **Qué falla:** 7 nodos en una sola habitación es una densidad de 2.33 (sobre el objetivo de 2.0). Es demasiado para un tutorial.
- **Caso concreto:** El jugador entra y siente una "lista de tareas" (hacer esto, luego esto, luego esto). La morgue debería ser un *escape*, no una oficina de trámites.
- **Propuesta:** Fusionar `pz_leer_la_planilla` y `pz_cambio_de_etiqueta` en un único nodo de "Preparación". No hagas que el jugador lea y luego cambie; que al leer la planilla, el juego *muestre* la etiqueta del dedo como una opción de interacción inmediata.
- **Coste:** Medio. Reescribir el flujo de diálogos/pensamientos.
- **¿Toca canon?:** No.

---

## Lo que no pude evaluar
- **La interfaz de `TOCAR`:** No tengo claro cómo el jugador elige "tocar" en lugar de "mirar" o "usar" si el sistema es un solo cursor contextual. Si el juego decide la acción por mí, ¿cómo sé que estoy golpeando y no simplemente acariciando la pared? Necesito ver la especificación del cursor contextual para saber si esto es intuitivo o una lotería de clics.
