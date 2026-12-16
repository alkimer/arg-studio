# `npc_kurt` — Kurt

| | |
|---|---|
| **id** | `npc_kurt` |
| **Estado** | 🟢 activo |
| **Rol** | Mentor — encarga la misión |
| **Aparece en** | `esc_bar_27`, los cuatro estados del hub |

## 1. Perfil conceptual

- **Logline** 🟡 — El rockstar muerto más recordado del mundo te explica, sin adornarlo, que necesita que salves la música para poder terminar de morirse tranquilo.
- **Rol narrativo** 📗 — Mentor y acreedor. *"Kurt nos quita la capucha y nos explica lo que está pasando"* y *"nos da la opción de volver a vivir, pero con una misión"*.
- **Arquetipo y subversión** 🟡 — El mentor sabio del umbral. La subversión: **es un mentor con conflicto de intereses y lo dice de entrada.** No te guía por generosidad, te contrata porque su bar se funde. Eso lo vuelve más confiable que un mentor noble, no menos.

## 2. Psicología y motivación

- **Motivación principal** 📗 + R2 *(actualizado 2026-11-30)* — Que el BAR 27 no cierre. Las regalías celestiales dejaron de entrar tras el Evento (hace 6 meses) y el bar está al borde de la quiebra antes del debut mundial de Kelin.
- **Conflicto interno / defecto** 🟡 — **Está harto de ser un símbolo.** Lo recuerdan tanto que no se puede apagar: es el más nítido de los cinco y eso, para él, es una condena. Su defecto es la impaciencia: te da la misión y no te acompaña.
- **Filosofía / visión del mundo** 🟡 — Ninguna épica. Cree que las cosas se arruinan porque alguien gana plata arruinándolas, y no le sorprende.
- **Miedos y deseos** 🟡 — Teme que los otros cuatro se borren antes que él y quedarse solo en un bar vacío. Y desea, literalmente, **poder descansar**.

## 3. Diseño de voz y diálogo

- **Registro y vocabulario** 🟡 — Seco, corto, sin solemnidad. Nunca usa la palabra "rock" con mayúsculas. Habla de la misión como de un trámite.
- **Ritmo de habla** 🟡 — Frases cortas y silencios largos. Es el contrapunto exacto de Tocho, que se apaga a mitad de frase: Kurt termina todas y después se calla.
- **Subtexto y tono** 🟡 — Cansancio absoluto por debajo de una amabilidad mínima. No es hostil: está agotado.
- **Actitud hacia el protagonista** 🟡 — Empieza tratándolo como a un expediente. A medida que el bar mejora, se le ablanda — y el juego lo mide sin decirlo: en el estado 0 no lo mira a los ojos; en el estado 3 le sirve un trago.
- **Tres líneas de muestra** 🟡
  1. "Te trajimos porque nos servís. Si querés que te mienta, te miento, pero nos vas a servir igual."
  2. "No te pido que salves la música. Te pido que **alguien vuelva a tocar algo**, y de paso cobramos."
  3. *(estado 3)* "Sentate. Hoy hay cerveza."
  4. 🟡 *(remate cruzado, R6)* — Tocho cierra la búsqueda de Axel diciendo *"Nirvana eran tres. Arreglate."* sin pensar en con quién está tratando. Kurt tiene el remate cuando Tocho vuelva al bar. El chiste se cobra dos veces sin costar una línea de producción.
- **Qué nunca diría** 🟡 — Un discurso motivacional. Si Tocho duda, Kurt no lo arenga: le recuerda el plazo.
- **Línea de rechazo** 🟡 — "Eso servía en la tierra."

## 4. Trasfondo

- **Origen y pasado** 📗 — Uno de los rockstars que murieron a los 27. Habitante del BAR 27 junto a Hendrix, Morrison, Brian Jones y Janis Joplin.
- **Secretos / información clave** 📗 + R2 — Conoce todo el estado del mundo: la amnesia, que es inducida, y qué hace falta para revertirla. 🟡 Lo que **no** dice de entrada: cómo consiguieron reclamar a Cristian —el tecnicismo del piano confiscado (R3)— y que el papeleo lo tenía asignado al cielo de los oficinistas.
- **Lo que no sabe** 📗 *(autor, 2026-12-16)* — **Que Kelin Duma es Axel.** Lo que el bar sabe de los vivos les llega por algunos **médiums**, y ese dato nunca les llegó. No le oculta nada a Cristian sobre eso.
- **Relaciones** — Tocho: contrato, no amistad 🟡 · Los otros cuatro: responsabilidad, sobre todo con Brian Jones, que es el que peor está (R2) 🟡 · El captador: empleado, y le da vergüenza sus métodos 🟡.

## 5. Expresión visual y comportamiento

- **Rasgo físico distintivo** 🟡 — El más nítido de los cinco: **es el único que no se transparenta**, y eso lo distingue visualmente sin necesidad de explicarlo. 27 años para siempre, al lado de un Tocho de 44.
- **Lenguaje corporal y postura** 🟡 — Sentado. Casi siempre sentado. Cuando se levanta, algo grave pasa.
- **Tics / gestos característicos** 🟡 — Se frota los ojos como alguien que no durmió, aunque está muerto y no duerme.

## 6. Función en el juego

- **Qué bloquea** — Nada: es la puerta que se abre. 🟡 Aunque controla el acceso a los consejos de los otros cuatro.
- **Qué entrega** 📗 + R2 — La misión, la segunda vida, el plazo (el debut mundial de Kelin) y las pistas iniciales: reunir la banda, grabar LA CANCIÓN, intervenir Radio 1 y hackear garchify. 🟡 Y el contrato, si entra la propuesta de la servilleta.
- **Habilidad que aporta** 🟡 — Información. Es el único que puede decirle a Tocho qué está pasando de verdad.
- **Qué le devuelve la memoria** — n/a: los muertos no olvidaron. 🟡 Lo que se le devuelve es **el cuerpo**: cada canción recuperada lo hace más nítido, y en su caso ya está al máximo — el que cambia visiblemente es Brian Jones.

## 7. Estados y assets

Los estados de Kurt son los del hub: 4 estados de `esc_bar_27` (R2).

| Estado | Cuándo | Qué cambia visualmente | Qué cambia en diálogo |
|--------|--------|------------------------|-----------------------|
| **0 — antro** 📗 | El trato | Bar sucio y sin luz. No lo mira a los ojos | Trámite, distancia |
| **1–3** 🟡 | Tras cada rescate | El bar se ilumina, vuelve la cerveza, entra gente | Se ablanda por escalones |
| 🟡 **Epílogo** | Final | Bar lleno | Puede descansar |

- **Sprites necesarios** — NPC fijo sentado. Sin walk cycle: ahorro grande para un personaje central.
- **Hoja de expresiones** — Sí, mínima: cansancio, ironía, y una de sorpresa para el final.
- **Referencia canónica** 🔴 — pendiente de la guía de arte. ⚠️ **Ver la Guía de arte: es una persona real.**

## 8. Anti-referencias

No es un fantasma clásico —nada de sábanas ni cadenas— ni un ángel. No es un santo del rock: es un empleado harto de un bar que se funde.

## 9. Sensibilidad y humor

⚠️ **Decisión pendiente que afecta al proyecto entero.** Kurt, Hendrix, Morrison, Brian Jones y Janis Joplin son **personas reales muertas**, con familias y herederos. Ponerles diálogo, cara y una motivación mercenaria es una decisión con consecuencias, no un detalle de guion:

- **Derechos de imagen y nombre.** Varios de esos patrimonios se defienden activamente. Un juego comercial con su cara reconocible y su nombre puede tener problema legal, no solo estético.
- **Tono.** Que el bar quiera que vuelvan a morirse pibes de 27 es un chiste que R2 ya aprobó como gag sin consecuencia. Con personas reales identificadas, ese chiste se lee distinto.
- **Salidas posibles:** (a) nombres y caras reales, asumiendo el riesgo; (b) **personajes claramente inspirados sin ser ellos** —el zurdo, la voz, el que se fue primero— reconocibles para quien sabe y legalmente propios; (c) reales pero nunca nombrados ni con cara legible.

Esto hay que decidirlo antes de producir arte de estos cinco personajes, porque cambia todos sus sprites.

## 10. Procedencia y decisiones

- **Del material original:** Kurt le quita la capucha, le explica el mundo, le encarga la misión, le da las pistas. El BAR 27 y los cinco muertos a los 27. El bar en crisis por falta de clientes.
- **Cerradas:** el trato se ofrece de frente, sin motivo oculto (R2) · regalías celestiales + recuerdo (R2) · plazo = debut mundial de Kelin (R2) · el bar es hub con 4 estados (R2) · el captador es quien secuestra, no Kurt (R3).
- **Abierto:** 🔥 si los cinco son personas reales identificables (la Guía de arte) · si entra el contrato-servilleta · cómo se viaja al bar en cada visita — candidato fuerte: la iglesia de López Lecube (locaciones).
