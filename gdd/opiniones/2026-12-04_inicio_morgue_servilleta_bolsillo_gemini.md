# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | sí (`.claude/gemini_biblia.md`) |
| **Fecha** | 2026-12-04 |
| **Contexto enviado** | (ninguno) |

## Pregunta

## ALCANCE DE ESTE ENCARGO
- **En alcance:** el arranque de esc_morgue (los primeros 30 segundos de juego), item_servilleta, item_mapa, item_mp3, el cajón de pertenencias 37.
- **Fuera de alcance:** todo lo demás del juego (puzzles de la placa, del chofer, Felipe Solá, etc.).
- **Ya descartado, NO lo propongas:** llaves y celular en el cajón (autor 2026-11-28: Cristian no tiene llaves, la casa de los padres se abre sin llave); escena jugable dentro de la ambulancia; tutorial con carteles; puzzle de la ropa (la morgue de Unity no lo tiene).
- **Constitución que siempre aplica:** Guía de arte y Sistema de interacción de historia_macro.md; cero cronómetro, cero muertes, cero dead ends.

## ESTADO ACTUAL EN UNITY
Cristian despierta en la morgue (vestido). Suena la música de plástico de Kelin Duma por un parlante. Tras 1 s dice: «¿Qué pasó? ¿Qué es esa música exasperante? ¿Dónde estoy?». Inventario vacío.
En la cajonera de pertenencias, el cajón 37 (el número sale de su etiqueta de óbito) le da juntos el MP3, la billetera vacía, la servilleta del BAR 27 y el mapa de los alrededores. Ahí la servilleta se abre y Cristian lee en voz alta las 6 instrucciones firmadas «J. J. J.» (1. Buscá a Wipi en la casa de tus papás, en Felipe Solá... 6. romper la antena). Después descubre (planilla) que lo trasladan a Bahía Blanca y que tiene que hacerse pasar por Juan Pérez, que va a Darregueira pasando por Felipe Solá.

## PROPUESTA DEL AUTOR
Al despertar se queja de la música; además siente que tiene algo en el bolsillo: se muestra el inventario con el efecto de recoger (el mismo con que se recoge la servilleta en el BAR 27) y dice: «Según recuerdo, Janis me dijo que también me daban un mapa y un MP3 player... Debo encontrarlos y luego llegar hasta Felipe Solá.»
Objetivo: que el jugador sepa qué tiene que hacer desde el principio.

## PREGUNTAS
1. ¿Tiene sentido? ¿Mejora el arranque respecto del estado actual? Riesgos (lógica interna: ¿por qué la servilleta quedó en el bolsillo y el resto en el cajón? ¿le revisan los bolsillos a un muerto?; ritmo; ¿se pisa con la lectura de la servilleta del cajón?).
2. Cómo justificar en una línea que la servilleta esté en el bolsillo y lo demás no (idea previa del canon: la servilleta en el cuerpo es la prueba física de que el BAR 27 pasó de verdad).
3. ¿Conviene que lea la servilleta entera ahí, o solo el paso 1 y la deje para examinar?
4. Tres variantes de la línea de Cristian (voseo, ácido/rockero a lo Monkey Island, sin argentinismos cerrados, cortas). Recordá: lo perdido es "la música", no solo el rock.
Respondé corto y concreto.

## Respuesta

Acá va mi opinión punto por punto:

**1. ¿Tiene sentido y mejora el arranque? Riesgos.**
**Sí, mejora muchísimo el arranque.** En el estado actual, el jugador empieza a ciegas haciendo clic en todo hasta dar con el cajón 37. Con este cambio, a los 10 segundos ya tiene un objetivo concreto de corto plazo (recuperar el MP3 y el mapa) y uno de mediano plazo (ir a Felipe Solá), y además le enseñás dónde está la interfaz de inventario sin meter un tutorial.
* **Riesgo de lógica interna (el bolsillo):** Es totalmente creíble. Cuando ingresan un cadáver vestido a una morgue, le sacan los objetos de valor o bultos rígidos (billetera, MP3, un mapa plegado), pero nadie se pone a escarbar un papelito arrugado al fondo del bolsillo o apretado en el puño.
* **Riesgo de ritmo / pisarse con el cajón:** Si la servilleta ya está en el bolsillo, **tenés que sacarla del evento del cajón 37**. Si no, la lee dos veces. En realidad esto te *mejora* el ritmo del cajón 37: hoy ese cajón escupe 4 ítems juntos más un bloque gigante de texto (sobrecarga de información). Separar la servilleta al inicio hace que abrir el cajón sea solo el premio de recuperar las herramientas (MP3, mapa, billetera).

**2. Cómo justificar en una línea que la servilleta quedó con él**
Que no esté en el bolsillo: que la tenga **apretada en el puño** al despertar (es el clásico cliché de "lo trajo del más allá" y explica por qué el morguero no se la sacó al vaciarle los bolsillos).
* *Justificación en una línea:* «Me vaciaron los bolsillos, pero ni muertos me iban a abrir la mano...» (o si preferís bolsillo: «Me sacaron todo de los bolsillos menos este papel arrugado»).

**3. ¿Leerla entera al despertar o solo el paso 1?**
**Que no la lea entera de arranque.** Clavarle 6 pasos sobre antenas, canciones y Wipi a un jugador que todavía no dio su primer clic es un paredón de texto que corta las ganas de jugar y se olvida a los diez segundos.
* **Cómo resolverlo:** Al despertar, Cristian mira la servilleta, menciona solo el **Paso 1** (ir a Felipe Solá a buscar a Wipi) y lo que le falta (el MP3 y el mapa). La lista completa de 6 pasos queda para cuando el jugador haga clic en **Examinar servilleta** dentro del inventario. Así le das control al jugador desde el segundo 15.

**4. Tres variantes de la línea inicial (después de quejarse de la música de Kelin Duma)**
*(Nota: el borrador decía "Debo encontrarlos", que suena a doblaje neutro; lo paso a voseo natural pero neutro y con tono ácido).*

* **Opción A (Foco en la prueba física / más cínica):**
  *(Efecto de ítem a inventario)* «Un momento... la servilleta del Bar 27. Entonces no fue una alucinación. Pero me vaciaron los bolsillos: tengo que encontrar el mapa y el MP3 que me dejaron los chicos, y rajar de acá hacia Felipe Solá.»
* **Opción B (Directa al hueso y cortita):**
  *(Efecto de ítem a inventario)* «La lista de Janis... menos mal que no me abrieron la mano. Dice que primero busque a Wipi en Felipe Solá. Pero antes tengo que recuperar el mapa y el MP3 que me dieron; alguien me vació los bolsillos.»
* **Opción C (Tono aventura clásica / el contraste con la música):**
  *(Efecto de ítem a inventario)* «Todavía tengo la servilleta del bar. Okey, el plan para salvar la música arranca en Felipe Solá... pero antes necesito encontrar el MP3 y el mapa que me dio Janis. ¿Dónde ponen las cosas de los muertos acá?»
