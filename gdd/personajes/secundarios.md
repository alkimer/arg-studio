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
