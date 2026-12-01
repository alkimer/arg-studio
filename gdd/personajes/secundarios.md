# Secundarios

Fichas abreviadas: personajes con función clara pero poco texto. Si alguno crece, se le saca su
propio fichero. Misma convención: 📗 del material · 🟡 propuesta.

---

## `npc_captador` — El captador del BAR 27

🟢 activo · Soporte cómico · `esc_calle_cielo`

- **Logline** 🟡 — El departamento del más allá peor financiado tiene un solo empleado de captación, y su folleto es un palazo en la cabeza.
- **Rol y arquetipo** 🟡 — El matón de comedia. Subversión: no es un matón, es **un vendedor sin presupuesto**. Los demás negocios del cielo reparten volantes 📗 (*"¡Pase! ¡Pase! ¡Sombreros para llevar en la mano!"*, el promotor del Salón de los Decapitados); él no tiene para imprimir.
- **Función** 🟢 (R3) — Secuestra a Cristian: lo noquea con una barra, lo embolsa y lo arrastra al bar. Tiene prisa porque el expediente lo iba a mandar al cielo de los oficinistas, y el BAR 27 lo reclama por el tecnicismo del piano confiscado.
- **Voz** 🟡 — Cordialísimo mientras hace algo violento. Se disculpa en el mismo acto: *"Perdoná, eh. Es que si no venís por las buenas…"*. Habla de la agresión como de un procedimiento administrativo.
- **Tics** 🟡 — Se acomoda la bolsa antes de usarla, como quien alisa un mantel.
- **Assets** — NPC de intro no jugable. No necesita walk cycle propio si la intro es animada. 🟡 Reaparece de fondo en los estados del bar, secando vasos: chiste barato y gratis.
- **Abierto** — 🟡 ¿es el mismo que el barman de `A ROCK GAME _ VER 2.docx`? Unificarlos ahorra un personaje. · 🟡 el chiste de noquear a alguien que ya está muerto (inbox #004).

---

## Los otros cuatro del Club 27

🟢 activo · Sistema de ayuda · `esc_bar_27`

📗 **Hendrix, Morrison, Brian Jones, Janis Joplin.** Con Kurt, los cinco. Su función es el sistema
de pistas: cada canción recuperada habilita sus consejos por los auriculares del MP4 📗.

**Mecánica cerrada (R2):** su nitidez depende de cuánto se les recuerda. **Brian Jones está medio
transparente** porque es el menos recordado; Hendrix se ve nítido. El más borroso **da consejos
entrecortados y malos**: el sistema de ayuda mejora conforme avanza el juego.

🟡 **Reparto de especialidad** (el material sugiere *"cada uno se centre en alguna fase"*):

| Personaje | Especialidad | Voz en una línea |
|-----------|--------------|------------------|
| Hendrix | Sonido, volumen, equipo | Técnico y suave; habla de los amplificadores como de personas |
| Janis Joplin | Público, cómo agarrar una sala | Frontal, ruidosa, sin filtro; la única que alienta de verdad |
| Morrison | Provocación, distracción, entrar donde no se puede | Grandilocuente e insoportable; recita |
| Brian Jones | Sabotaje, lo que nadie mira | Frases a medio terminar — **porque está borroso**, y se completan a medida que se lo recuerda |

⚠️ **Ver `npc_kurt.md` la Guía de arte:** son personas reales. La decisión sobre nombres y caras reales afecta
a los cinco y hay que tomarla antes de producir su arte.

- **Assets** — Cuatro NPCs fijos sentados, sin walk cycle. Cada uno con **estados de nitidez**
  (opacidad progresiva), que es un efecto de material, no cuatro sprites nuevos.
- **Abierto** — 📗 *"se complica con algunos miembros del club de los 27 que aún no murieron"*: nota del material sin resolver.

---

## Policía del arte

🟢 activo · Fuerza opositora · Bahía Blanca y zona

- **Función** 📗 — Incauta y destruye instrumentos, discos y material; encarcela a quien los atesore. **Sobornada por Kelin Duma.** Es la causa del detonante: el piano que mata a Cristian es un piano confiscado por ellos.
- **Rol dramático** 🟡 — Amenaza ambiental constante, no un personaje. Su presencia justifica que Palito esté escondido y que llevar un instrumento por la calle sea peligroso: eso es **presión de puzzle** en cada escena de exterior.
- **Voz** 🟡 — Burocrática y aburrida. No son fanáticos ideológicos, son empleados con una lista. Nunca gritan consignas: piden documentación.
- **Assets** 🟡 — Dos o tres sprites genéricos reutilizables + el camión. Uniforme reconocible de silueta a distancia, porque el jugador tiene que poder evitarlos.
- **Abierto** — el hombre en camisa de fuerza de `Inicio.pdf` aparece en la cinemática de intro como parte del decorado 📗, pero **no es personaje ni puzzle** (decisión del autor, R13): no tiene id ni ficha.

---

## Cameos del cielo de las muertes prematuras

🟢 activo · Color · `esc_calle_cielo`

📗 Salen de `Inicio.pdf`, salvo el primero: el **SALÓN DE LOS DECAPITADOS** y su **promotor**, un
lacayo que reparte folletos con su propia cabeza en la otra mano *(2026-10-01: reemplaza al Centro Celestial Automovilístico del guion; decisión del autor)*, la **Gran Galería de Arte** con *"Este mes,
lo nuevo de Van Gogh"*, y **EDGAR ALLAN POE** recitando sobre una tarima ante mucha gente.

- **Función** 🟡 — Establecen la regla del mundo antes de explicarla: el cielo está compartimentado por causa de muerte y **cada departamento prospera menos el BAR 27**. El promotor de folletos es el que hace legible el chiste del captador.
- **Assets** 🟡 — Sprites de fondo y carteles. Poe necesita un poco más porque tiene línea de diálogo 📗.
- **Abierto** — 🟡 cuántos cameos más entran. Es el sitio más barato del juego para meter chistes, pero cada uno cuesta arte.

---

## Acompañante de Kelin Duma

🟡 **en revisión** · Color

- **Del material** 📗 — *"tiene al lado una chica tetona que está siempre haciendo el perreo y es hueca."*
- **Problema** 🟡 — Es un remate de hace veinte años y no le suma a nadie: no aporta puzzle, no aporta información y el chiste no tiene segunda lectura. Cuesta arte y no rinde.
- **Alternativas** 🟡 — (a) eliminarla; (b) conservar la figura pero darle vuelta: es **la única que sabe que Kelin es un fraude** y le da exactamente lo mismo, lo que la vuelve una fuente de información y un chiste mejor; (c) dejarla como está.
- **Recomendación** 🟡 — la (b): cuesta lo mismo dibujarla y pasa de decorado a personaje útil.

---

## `npc_chofer_ambulancia` — El chofer de la ambulancia

🟢 activo · Guardián de puzzle · `esc_morgue_penna` (por el intercomunicador) · ~~`esc_playon_penna`~~ · ~~`esc_ambulancia`~~ *(descartados: en Unity el chofer solo aparece por el intercomunicador)* · `esc_felipe_sola_estacion_servicio` (también atiende la estación)

- **Logline** 🟡 — Treinta años manejando muertos porque no hablan, no piden música y no paran a hacer pis; armó un sistema entero para no verle la cara a nadie, y por eso se lleva a un vivo sin enterarse.
- **Función** 📗 (R21) — Maneja el traslado de Juan Pérez. No lleva pasajeros (reglamento, seguro, la lista). Peleado con el camillero, montó la placa de peso + el detector + el smartwatch para no cruzárselo. Verifica el papel de la camilla contra su lista y nunca mira la cara. 🟡 En Unity explica el sistema **por el intercomunicador** (`2026-10-29_morgue_charla_chofer_intercomunicador.md`, sin aprobar).
- **Aspecto** 🟢 (el autor, 2026-11-03) — **50 años, medio gordito, uniforme de chofer de ambulancia azul marino.**
  - 🟡 Cuerpo de pera: panza que tensa los botones, la camisa escapándose del pantalón por un costado, cuello corto, papada.
  - 🟡 Bigote tupido canoso, entradas, pelo gris corto a los costados, párpados caídos: cara de *"no me sorprende nada"*.
  - 🟡 Uniforme: camisa de trabajo de manga corta con dos bolsillos y un parche médico redondo **sin texto ni logo**, pantalón cargo con bandas reflectivas plateadas, borceguíes gastados.
  - 🟡 **Props que cuentan la historia:** el **smartwatch** grande y barato con la pantalla encendida (es la mitad del puzzle: tiene que leerse en la silueta), un **cigarrillo** detrás de la oreja (canon: espera fumando) y un **pinito aromatizante** colgado del llavero, que es el ambientador que según él se fumó el camillero.
- **Voz** 🟡 — Ácido, seco, de vuelta de todo. Tutea a todos ("flaco", "fumanchero"). Cada respuesta es un portazo con remate. Por el intercomunicador roto de la morgue, la voz de Cristian sale como lata distorsionada, así que cuando se cruzan cara a cara en la estación de Felipe Solá no lo reconoce por la voz (aunque sí le llama la atención el traje roto y manchado). Inglés del trailer: Gemini TTS `Charon` con filtro de intercomunicador.
  - *"Habla muy bien de los pasajeros. Están todos muertos."*
  - *"Técnicamente yo estuve casado. Tampoco cuenta."*
  - *"El detector no pregunta quién la puso. Por eso lo quiero más que a mi familia."*
- **Qué nunca diría** 🟡 — nada amable dicho en serio, ni una pregunta personal: no quiere saber de nadie.
- **Línea de rechazo** 🟡 — *"No, gracias. Yo acepto cuerpos, no regalos."*
- **Assets** 📗 — **Sin walk cycle** (R21) en la morgue y la ambulancia: todo lo que hace adentro pasa con el jugador bajo la sábana. 📗 *(2026-11-27 / actualizado 2026-11-29)* En la **estación de Felipe Solá** sí camina: el teléfono del kiosco suena al examinar por primera vez el tanque de la ambulancia o el remito (y luego cada 2 min como respaldo), va a atender y vuelve quejándose de las estafas telefónicas mientras espera la llamada de PampaPetrol (usa la maqueta con `walk` de Unity). 🟡 La hoja de personaje sirve para el trailer, el playón (quieto, fumando) y `esc_ambulancia`. Prompt: `output/personajes/npc_chofer_ambulancia/npc_chofer_ambulancia.md`.
- **Abierto** — 🔴 sin nombre (como el camillero; el chofer le dice *fumanchero* y nadie le dice nada a él).
