# Thimbleweed Park (2017)

| | |
|---|---|
| **id** | `thimbleweed_park` |
| **Estudio / diseñador** | Terrible Toybox — Ron Gilbert y Gary Winnick (diseño), con David Fox (diseño/scripting), Jenn Sandercock (programación), Mark Ferrari (arte de fondos), Octavi Navarro (arte), Steve Kirk (música) |
| **Motor / sistema de interacción** | Motor propio en C/C++ + SDL, scripting en **Squirrel**. Barra de **9 verbos** al estilo SCUMM tardío: Open, Close, Give, Pick up, Look at, Talk to, Push, Pull, Use. **5 personajes jugables intercambiables** con iconos en la esquina superior derecha |
| **Modo de investigación** | **A (con internet)** — priorizando el dev blog oficial `blog.thimbleweedpark.com` como fuente primaria |

> **Nota de método.** Este es el juego del género con mejores datos primarios: Gilbert publicó ~2 años
> de dev blog con puzzle dependency charts reales. **Pero**: los charts publicados están
> deliberadamente **borroneados para evitar spoilers**, y el equipo **nunca publicó un total de
> puzzles ni de items de inventario**. Por eso varias celdas de abajo son 🟡 recuento propio o
> 🔴 sin dato, y no un número redondo sacado de una wiki de fans.

## Métricas

| Métrica | Valor | Marca | Fuente |
|---------|-------|-------|--------|
| Escenarios jugables | **120 rooms** en total (incluye interiores, flashbacks y rooms de cutscene; el subconjunto estrictamente jugable no está desglosado) | ✅ dato oficial | [Content Complete, dev blog, 15-oct-2016](https://blog.thimbleweedpark.com/content_complete.html) |
| Puzzles totales | **~45 nodos-objetivo** en modo Hard (p. ej. "Get a fingerprint from the murder weapon", "Charge the battery"). Contando pasos atómicos el número es bastante mayor | 🟡 recuento propio | Conteo de los 48 encabezados de objetivo del [walkthrough Hard Mode de Adventure Gamers](https://adventuregamers.com/walkthroughs/thimbleweed-park-hard-mode), descontando 3 secciones "Other things to do" |
| Puzzles por escenario | **~0,4** (45 / 120) | 🟠 estimado — derivado de las dos filas anteriores; es un promedio engañoso porque muchas de las 120 rooms son de ambiente o de cutscene | — |
| Profundidad máxima de cadena | — | 🔴 sin dato | El chart existe y Gilbert lo publicó, pero **borroneado**: "the puzzle dependency chart is blurred out, so there are no spoilers" ([Almost Final Puzzle Dependency Charts](https://blog.thimbleweedpark.com/final_puzzles.html)) |
| Items de inventario | — | 🔴 sin dato | No publicado. Sí hay contadores de otros objetos: **926 libros** y **1.100 mensajes de voz** ([Content Complete](https://blog.thimbleweedpark.com/content_complete.html)) |
| Verbos | **9** | ✅ dato | Interfaz del juego; lista confirmada en reseñas ([PCWorld](https://www.pcworld.com/article/406260/thimbleweed-park-review-an-incredible-homage-to-point-and-click-lucasarts-adventures.html)) |
| Duración media de partida | **~10 h en Casual · ~20 h en Hard** | 🟠 estimado — derivado de reportes de jugadores (un mismo jugador reporta 21-22 h en Hard y ~10 h en Casual); **no hay cifra oficial ni pude acceder a HowLongToBeat** | [Steam Community: "how long did it take you to finish the game?"](https://steamcommunity.com/app/569860/discussions/0/133261370003804001/) |
| Dead ends posibles | **0 por diseño** | ✅ dato de diseño | Regla LucasArts post-*Monkey Island*, tematizada dentro del juego: los plomeros le explican al jugador que no se puede perder ([Kotaku review](https://kotaku.com/thimbleweed-park-the-kotaku-review-1793821288)) |
| Muertes del protagonista | **0** | ✅ dato de diseño | Ídem |

**Otros datos de producción (todos ✅):**

| Dato | Valor | Fuente |
|---|---|---|
| Líneas de diálogo grabables | **>16.000** al content-complete, proyectadas a **~24.000** finales | [Content Complete](https://blog.thimbleweedpark.com/content_complete.html) |
| Clips musicales | **90** | ídem |
| Personajes jugables | **5** (Ray, Reyes, Delores, Franklin, Ransome) | ídem |
| Financiación | Kickstarter: **US$626.250** de **15.623** backers (meta US$375.000); neto ~US$564.162 | [Wikipedia](https://en.wikipedia.org/wiki/Thimbleweed_Park) |
| Equipo | Arranca con 2 (Gilbert + Winnick); a los 6 meses suman artista y programador, más músico part-time | ídem |
| Ciclo | ~2 años de producción, lanzamiento 30-mar-2017 | ídem |

## Reparto por tipo de puzzle

Clasificación propia sobre los ~45 nodos-objetivo del walkthrough Hard. **Ningún porcentaje viene
de una fuente**: son mi recuento redondeado.

| Tipo | Aprox. % | Marca |
|------|----------|-------|
| Uso / combinación de inventario | ~40 % | 🟡 recuento propio (walkthrough Hard de Adventure Gamers) |
| Diálogo como llave | ~15 % | 🟡 recuento propio |
| Observación del escenario | ~10 % | 🟡 recuento propio |
| Secuencia o timing | ~10 % | 🟡 recuento propio |
| Información (código, contraseña, número de teléfono) | ~15 % | 🟡 recuento propio |
| Mecánico | ~10 % | 🟡 recuento propio |

Notas del recuento: la categoría "información" pesa inusualmente porque el juego usa **números de
teléfono, códigos de repuesto (WC-67), contraseñas de terminal y una palabra de debug** como llaves
de primera clase. La categoría "mecánico" es baja pero visible (cajas de tiempo de la fábrica,
brazos robot, ventilador).

## Estructura

- **Cómo se divide.** Diseñado en **3 actos** más un **epílogo jugable** (Gilbert: *"blowing up the
  Death Star was act 3, the medal ceremony was the ending"*, [Story Layout](https://blog.thimbleweedpark.com/story_layout.html)).
  Al jugador se le presenta en **8 partes numeradas** con título: 1 The Meeting · 2 The Body ·
  3 The Arrest · 4 The Will · 5 The Reading · 6 The Factory · 7 The Madness · 8 The Escape, más
  epílogo. **Reparto de puzzles por tramo (🟡 recuento propio sobre el walkthrough):** Parte 1 ≈ 1
  (prólogo tutorial), Parte 2 ≈ 8, Parte 3 ≈ 10 (la más densa: cuatro "informes Tron" en paralelo),
  Parte 4 ≈ 5, Parte 5 ≈ 2, Parte 6 ≈ 11, Parte 7 ≈ 4, Parte 8 ≈ 4.
- **Apertura.** El prólogo de Boris es una **intro de 3-4 rooms** explícitamente diseñada como
  laboratorio de interfaz ([Story Layout](https://blog.thimbleweedpark.com/story_layout.html)), con
  **un solo puzzle de 2 pasos** (agarrar la piedra → tirarla a la luz del cartel). El primer objetivo
  claro del juego real llega enseguida: *fotografiar el cuerpo*. O sea: **~2 puzzles hasta el primer
  objetivo claro**, y el mundo queda explicado en cuestión de minutos.
- **¿Paralelo o lineal?** Fuertemente **paralelo**, y el paralelismo es *obligatorio*: los 5
  personajes son mandatorios y hay que rotar entre ellos. Gilbert: *"you will have to switch to other
  characters to complete puzzles, so it's not like players will be able to play all of Delores, then
  switch to Franklin"*. El pico de apertura simultánea es la **Parte 3**, donde hay **4 cadenas
  abiertas a la vez** (BloodTron / FingerTron / FaceTron / ArrestTron), cada una con sus propios
  sub-objetivos. Encima corren **3 arcos personales opcionales** (Delores, Ransome, Franklin) de los
  que *"you can (but aren't required to) do about 90% of the side stories before completing the
  game"* ([Almost Final Puzzle Dependency Charts](https://blog.thimbleweedpark.com/final_puzzles.html)).
- **Sistema de pistas.** Sí, y es diegético: una **línea telefónica de pistas dentro del juego**,
  **gratis**, sensible al contexto (sabe dónde estás y evita spoilers). La fricción es física: hay que
  *llegar* a un teléfono o cambiar de personaje. Se puede desactivar con `hintsEnabled: 0`, y entonces
  *"the phone will just ring and ring"* ([Dialogs, Hints and more…](https://blog.thimbleweedpark.com/hints_and_dialogs.html)).
  Además hay **libretas de notas por personaje** que funcionan como to-do list auto-actualizada, y
  **máquinas "Tron"** que dictan tareas. Tres capas de pista, ninguna modal.
- **Fair play.** No se puede morir, no se puede quedar bloqueado, no hay callejones sin salida. El
  juego además *chistea* con esto: los plomeros le avisan al jugador que perder no es posible y que
  eso fue así "hasta Monkey Island", cuando los diseñadores se dieron cuenta de que muerte y dead ends
  no hacían el juego más disfrutable. Es literalmente *Why Adventure Games Suck* convertido en gag.

### Casual vs. Hard

| | Casual | Hard |
|---|---|---|
| Cantidad de puzzles | Reducida: las cadenas más obtusas se recortan y varios items **aparecen ya listos** en el inventario | Todas las cadenas completas |
| Contenido | Se pierden **ramas de historia, locaciones y personajes** enteros (p. ej. la cabina del DJ de la radio, un búnker subterráneo) | Juego completo |
| Tutorial | Presente | Ausente |
| Ejemplo canónico | La tarta de thimbleberry **aparece directamente en el inventario de Delores** | Hay que **hornearla** paso a paso |

Racional de diseño de Gilbert: si el jugador que pagó se traba, no recomienda el juego, y un indie
vive del boca a boca; de ahí el modo fácil. **Lectura crítica de la comunidad:** los nombres engañan,
porque Casual no es "el mismo juego más fácil" sino **una versión recortada** — es un modo *menos
juego*, no *menos difícil*
([forum: Names and descriptions of the modes](https://forums.thimbleweedpark.com/t/names-and-descriptions-of-the-modes-casual-hard/1639)).

## Tres puzzles ejemplares

### 1. Fácil — Apagar la luz del cartel (Parte 1, prólogo de Boris)

- **Objetivo:** que la zona del puente quede a oscuras para poder "completar la misión".
- **Cadena:** `Look at` la luz sobre el cartel → no hay interruptor → `Pick up` la piedra del medio del
  arroyo → `Use` piedra con la luz → se rompe → el camino a la cloaca queda accesible a la derecha.
- **Por qué funciona:** dos pasos, cero inventario previo, y enseña **el bucle entero del juego**
  (mirar → detectar la falta → buscar objeto → aplicarlo) antes de que el jugador sepa siquiera de qué
  va la trama. Además el `Look at` que dice "no hay interruptor" es la pista, no un chiste vacío:
  **la descripción es el hint**.
- **Qué lo haría fallar:** si la piedra no fuera visible desde la misma pantalla que la luz. La
  legibilidad depende de que problema y solución convivan en un solo plano.

### 2. Medio — El hidrante roto (Parte 2, Main Street)

- **Objetivo:** abrir A Street, que está cerrada por un hidrante reventado.
- **Cadena:** `Talk to` las Pigeon Sisters → piden un **tubo de vacío** → la opción de diálogo
  "pedir tubo WC-67" **solo aparece después** de esa charla → ir a Ricki's Cakes en B Street →
  `Talk to` Ricki y pedir el **WC-67** → volver → `Give` el tubo a las Sisters → hidrante arreglado →
  **A Street desbloqueada**.
- **Por qué funciona:** es un **gate de mapa disfrazado de favor**. El código `WC-67` convierte una
  fetch quest en un puzzle de información: no alcanza con tener el objeto, hay que **haber escuchado
  el nombre**. Y de paso, mientras estás ahí, el juego te muestra la caja de herramientas con la llave
  inglesa de luz parpadeante — **siembra un objeto que recién se usa muchas horas después**.
- **Qué lo haría fallar:** si el diálogo con Ricki estuviera disponible antes de hablar con las
  Sisters. El gating conversacional es lo que impide resolverlo por accidente y lo que garantiza que
  el jugador *entienda* lo que hizo.

### 3. Recordado como brillante — El ventilador y los láseres (Parte 8, fuga de la fábrica)

- **Objetivo:** que Delores atraviese tres salas-trampa consecutivas.
- **Cadena:** brazos robot → apagar la computadora (cadena previa) → cruzar y `Push` el botón rojo →
  sala de láseres: `Use` hat no alcanza → `Use` **papel de aluminio** con el sombrero → `Use` sombrero
  forrado → sala del ventilador: `Look at` el **cartel con un número de teléfono** al lado del
  ventilador → **cambiar a Franklin** (el fantasma del hotel, el único con un teléfono que funciona) →
  `Use` teléfono y **llamar a ese número** → el ventilador se apaga → Delores pasa → la sala siguiente
  **se recalienta** → volver a Franklin y **volver a llamar** para *encender* el ventilador → enfriar →
  `Open` la escotilla → cambiar a Ray, bajar por la trampilla → `Use` la herramienta rara en la ranura
  → Delores entra al PillowTron → `Push` los tubos de vacío.
- **Por qué funciona:** es el **remate temático** del sistema de multi-personaje. El obstáculo está en
  un lado del mapa y el interruptor en otro, en manos de otro personaje, y el vínculo entre ambos es
  **un número de teléfono que leíste en un cartel**. Además invierte la solución a los 30 segundos
  (apagar → encender), lo que obliga a entender el mecanismo en vez de memorizar el paso.
- **Qué lo haría fallar:** si el cartel del número no fuera legible, o si Franklin no hubiera sido
  establecido durante horas como "el que puede usar teléfonos". **La regla se enseña temprano y se
  cobra tarde**; sin esa siembra, sería adivinanza pura.

## Tres líneas de diálogo ejemplares

> Transcripciones de la comunidad, no capturas propias: [hilo "Thimbleweed Park best quotes"](https://forums.thimbleweedpark.com/t/thimbleweed-park-best-quotes/769).

1. **Ransome a Leonard** (el payaso insultador ejerciendo su oficio con un empleado de tienda):
   > "How does it feel to know that this is your peak?"

2. **Delores a Doug** (el sepulturero le acaba de explicar que cava pozos y después los tapa):
   > "You're doing a good job."

3. **Madame Morena** (la vidente, después de consumir hongos, respondiendo a la investigación del asesinato):
   > "Unless the killer was a rainbow dragon powered by starshine I can't help you."

*(Bonus estructural, no cita: "Shut up, Dave!" de Sandy es un runner que reaparece ~11 veces a lo
largo del juego — el chiste repetido como marcador de mundo.)*

## Humor

- **Densidad.** Muy alta y **distribuida en los hotspots**, no concentrada en cutscenes. La evidencia
  es de producción, no de opinión: **926 libros leíbles** en la biblioteca de la mansión, **1.100
  mensajes de voz** en las contestadoras, y **>16.000 líneas grabadas** (el doble de lo que Gilbert
  esperaba). El chiste vive en el `Look at`, en llamar números de la guía telefónica y en hablarle a
  las máquinas Tron. Es un juego donde **interactuar con lo inútil rinde**.
- **Registro.** Mezcla de tres capas: (a) **parodia noir/Twin Peaks** en la trama marco; (b) **meta**
  descarado — el juego se sabe un juego (los plomeros explicando por qué no podés morir; "we're all
  just living in a giant computer game!"; la convención ThimbleCon; el mod de Chuck en la terminal);
  (c) **grueso contenido, censurado en forma** — Ransome dice obscenidades bipeadas. Gilbert es
  explícito sobre por qué: rating global consistente y *"I actually have very strong feelings about
  swearing around kids"*; el bip es a la vez restricción y remate.
- **¿Se ríe con o de sus personajes?** Mayormente **con**, incluso con los patéticos: Franklin,
  Delores y Ransome tienen arcos personales con final propio y el juego les concede dignidad. La
  excepción deliberada es **Ransome**, que es un mecanismo para reírse **de** alguien — pero el
  juego arma su backstory (la maldición de Madame Morena) para que al final el jugador también se ría
  *con* él. La ironía es seca y afectuosa; el desprecio está tercerizado al payaso.

## Qué robarle a este juego

1. **La línea de pistas diegética con fricción física.** Pista gratuita e ilimitada, pero hay que
   caminar hasta un teléfono. Elimina la frustración sin regalar la solución, no rompe la ficción y
   no requiere sistema de monedas. **Es el mejor sistema de pistas del género para copiar tal cual**
   en un demo: un objeto en escena al que le preguntás.
2. **La libreta de notas auto-actualizada como to-do list.** Objetivos visibles en todo momento, con
   feedback de que "entró información nueva" (la libreta se sacude). Resuelve el problema clásico del
   jugador que no sabe qué está intentando hacer, sin poner un HUD de quest log encima del arte.
3. **El gating conversacional de opciones de diálogo.** La opción "pedir el tubo WC-67" **no existe**
   hasta haber oído hablar del tubo. Barato de implementar, y garantiza que el jugador nunca resuelva
   un puzzle sin entenderlo. Convierte diálogo en llave sin agregar items.
4. **El multi-personaje como generador de puzzles remotos.** Un obstáculo acá, el interruptor allá, y
   solo un personaje específico puede accionarlo (Franklin/teléfonos). Regla enseñada temprano,
   cobrada tarde. Multiplica la profundidad de cadena **sin agregar escenarios**, que es exactamente
   lo que necesita un demo con pocas locaciones.
5. **Prólogo de 3-4 rooms con un único puzzle de 2 pasos.** Enseña la interfaz completa antes de
   presentar la trama y da un cierre satisfactorio en 5 minutos. Plantilla directa para la apertura
   de un demo.
6. **La advertencia (anti-robo):** el modo Casual de Thimbleweed Park **recorta contenido, no
   dificultad**, y la comunidad lo señaló como engañoso. Si se hace un modo fácil, que quite *pasos
   de cadena*, no *locaciones y personajes*.

## Fuentes

Todas consultadas el **26-ago-2026**.

**Primarias (dev blog oficial / declaraciones de los autores):**
- Ron Gilbert, "Content Complete", Thimbleweed Park Blog — https://blog.thimbleweedpark.com/content_complete.html *(120 rooms, >16.000 líneas, 90 clips musicales, 926 libros, 1.100 voicemails, 5 personajes)*
- Ron Gilbert, "Almost Final Puzzle Dependency Charts" — https://blog.thimbleweedpark.com/final_puzzles.html *(chart borroneado; 90% de las side stories antes del final)*
- Ron Gilbert, "Act 1, 2 and 3 Combined Puzzles" — https://blog.thimbleweedpark.com/act_123_puzzles.html *(método del chart, soluciones alternativas no representadas)*
- Ron Gilbert, "Story Layout" — https://blog.thimbleweedpark.com/story_layout.html *(3 actos + epílogo, intro de 3-4 rooms, arcos de 3 actos por personaje, obligatoriedad del switching)*
- Ron Gilbert, "Dialogs, Hints and more…" — https://blog.thimbleweedpark.com/hints_and_dialogs.html *(línea de pistas, hintsEnabled)*
- Ron Gilbert, "Ransome the *Beeping* Clown" — https://blog.thimbleweedpark.com/ransome_trailer.html *(razón del bip)*
- Ron Gilbert, "One Last Entry" — https://blog.thimbleweedpark.com/one_last_entry.html *(cierre del blog; consultado, sin cifras finales)*
- Ron Gilbert, *Why Adventure Games Suck* (1989) — documento canónico cuyas reglas (no muerte, no dead ends) este juego aplica y parodia.

**Guías (base de los recuentos propios):**
- Adventure Gamers, "Walkthrough for Thimbleweed Park (Hard Mode)" — https://adventuregamers.com/walkthroughs/thimbleweed-park-hard-mode *(base del conteo de ~45 nodos-objetivo y del reparto por partes)*
- Adventure Gamers, "Walkthrough for Thimbleweed Park (Casual Mode)" — https://adventuregamers.com/walkthroughs/thimbleweed-park-casual-mode

**Secundarias:**
- Wikipedia, "Thimbleweed Park" — https://en.wikipedia.org/wiki/Thimbleweed_Park *(Kickstarter, equipo, motor)*
- Hardcore Gaming 101, "Thimbleweed Park" — https://www.hardcoregaming101.net/thimbleweed-park/ *(diferencias Casual/Hard)*
- PCWorld, review — https://www.pcworld.com/article/406260/thimbleweed-park-review-an-incredible-homage-to-point-and-click-lucasarts-adventures.html *(los 9 verbos)*
- Kotaku, review — https://kotaku.com/thimbleweed-park-the-kotaku-review-1793821288 *(gag de los plomeros sobre muerte/dead ends)*
- Foros oficiales, "Names and descriptions of the modes (Casual, Hard)" — https://forums.thimbleweedpark.com/t/names-and-descriptions-of-the-modes-casual-hard/1639
- Foros oficiales, "Thimbleweed Park best quotes" — https://forums.thimbleweedpark.com/t/thimbleweed-park-best-quotes/769 *(citas)*
- Steam Community, "how long did it take you to finish the game?" — https://steamcommunity.com/app/569860/discussions/0/133261370003804001/ *(duraciones reportadas por jugadores)*

**No accesible:** HowLongToBeat (bloqueado desde este entorno) — por eso la duración queda 🟠 estimada
y no ✅.
