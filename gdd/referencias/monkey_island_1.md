# The Secret of Monkey Island (1990)

| | |
|---|---|
| **id** | `monkey_island_1` |
| **Estudio / diseñador** | Lucasfilm Games. Diseño: **Ron Gilbert**, con **Tim Schafer** y **Dave Grossman**. Productor: Greg Hammond. Arte: Steve Purcell, Mark Ferrari, Mike Ebert, Martin Cameron. Música: Michael Land ([Wikipedia](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island)) |
| **Motor / sistema de interacción** | **SCUMM** (quinto juego construido con el motor). Barra de verbos + inventario en pantalla. **12 verbos en la versión original de 1990**, reducidos a 9 en versiones posteriores 🟢 ([Wikipedia](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island)) |
| **Modo de investigación** | **A (con internet)**. `docs/referencias/juegos/` estaba vacío, así que no hubo material local que cruzar |

> **Nota de método.** Casi ningún dato numérico de este juego está publicado como cifra oficial:
> LucasArts nunca sacó un postmortem con métricas y el chart de dependencias original de Monkey
> Island **Gilbert dice explícitamente que no lo conserva** ([grumpygamer.com](https://grumpygamer.com/puzzle_dependency_charts)).
> Por eso la mayoría de las métricas de esta ficha son **🟡 recuento propio sobre walkthroughs**, no
> datos de fuente. Están marcadas una por una y **no deben tratarse como cifras publicadas**.

## Métricas

**Marcas:** 🟢 dato con fuente · 🟡 recuento propio sobre una guía · 🟠 estimado · 🔴 sin dato

| Métrica | Valor | Marca | Fuente |
|---------|-------|-------|--------|
| Escenarios jugables | **Part One: ≈ 20 pantallas** (Mêlée: bar, cocina, muelle, calle, almacén, casa vudú, callejón del sheriff, circo, gimnasio de Smirk, puente del troll, varias pantallas de bosque casi idénticas, mansión ext./int., prisión, Stan's, isla de Meathook, sitio del tesoro). **Juego completo: sin dato** | 🟡 / 🔴 | Recuento propio cruzando [SCUMM Bar](https://scummbar.com/game/the-secret-of-monkey-island/walkthrough), [legendofmi](https://legendofmi.com/walkthroughs/mi1/) y [metzomagic](https://metzomagic.com/showArticle.php?index=871). El bosque infla el número sin aportar puzzles |
| Puzzles totales | **Part One: ≈ 26 pasos-puzzle discretos.** Juego completo: sin dato | 🟡 / 🔴 | Recuento propio sobre el walkthrough de [metzomagic](https://metzomagic.com/showArticle.php?index=871), contando un "puzzle" por acción que desbloquea estado |
| Puzzles por escenario | **≈ 1,3 en Part One** | 🟡 | Derivado de las dos filas anteriores (26 / 20) |
| Profundidad máxima de cadena | **6 pasos** (cadena de la espada: comprar espada → pagar a Capitán Smirk → dar el pescado al troll para cruzar → perder contra piratas para aprender insultos → aprender las respuestas → vencer a la Maestra de Esgrima) | 🟡 | Recuento propio sobre [legendofmi](https://legendofmi.com/walkthroughs/mi1/). La mayoría de las cadenas son de **2–3 pasos** |
| Items de inventario | **Juego completo: sin cifra publicada.** La lista de la wiki nombra **más de 40** objetos recogibles. **Part One: ≈ 20** | 🟡 / 🔴 | [Lista de items, Monkey Island Wiki](https://monkeyisland.fandom.com/wiki/List_of_items_in_The_Secret_of_Monkey_Island) (accedida vía buscador; el sitio bloquea la lectura directa, así que **no pude verificar el total**) |
| Verbos | **12** (original 1990) → **9** (versiones posteriores). Incluye verbos casi decorativos como *Turn on* | 🟢 | [Wikipedia](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island) |
| Duración media de partida | **≈ 6–7 h** el juego completo. Rango reportado por jugadores: **4,5 – 11 h**. **Part One: ≈ 1,5–2 h** | 🟠 | Estimado: HowLongToBeat da ~7 h y reseñas dan 4,5–6 h (HLTB bloquea la lectura directa, dato tomado de agregadores). El tramo de Part One lo derivo de que son ~26 de los pasos del juego, no de una medición |
| Dead ends posibles | **0 — evitados por decisión de diseño explícita** | 🟢 | "The team also avoided dead-end situations that would prevent game completion" ([Wikipedia](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island)) |
| Muertes del protagonista | **1 sola, y hay que buscarla**: Guybrush se ahoga si permanece **más de diez minutos** bajo el agua | 🟢 | [Wikipedia](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island) |

## Reparto por tipo de puzzle

⚠️ **Toda esta tabla es 🟠 estimado.** Es mi propia clasificación de los ≈26 pasos de Part One
sobre el walkthrough de metzomagic. No existe un desglose publicado. Los porcentajes valen como
*forma general*, no como medición.

| Tipo | Aprox. % | Marca |
|------|----------|-------|
| Uso / combinación de inventario | ~45 % | 🟠 |
| Diálogo como llave | ~20 % | 🟠 |
| Observación del escenario | ~15 % | 🟠 |
| Secuencia o timing | ~10 % | 🟠 |
| Información (código, contraseña) | ~7 % | 🟠 |
| Mecánico | ~3 % | 🟠 |

**Lectura:** el juego es de inventario, pero **no es solo de inventario**. Un quinto de los puzzles
se resuelven hablando, y eso es lo que sostiene el humor: el chiste es la mecánica.

## Estructura

**Cómo se divide.** Cuatro partes con cartel en pantalla 🟢 ([SCUMM Bar](https://scummbar.com/game/the-secret-of-monkey-island/walkthrough)):

| Parte | Título | Peso |
|-------|--------|------|
| I | *The Three Trials* | El tramo más grande y más denso: ≈26 pasos 🟡 |
| II | *The Journey* | Corto, casi un interludio |
| III | *Under Monkey Island* | Medio |
| IV | *Guybrush Kicks Butt* | Corto, resolución |

Las partes funcionan como **cuellos de botella**: Gilbert describe exactamente esta arquitectura —
actos con estrangulamientos entre medio, "giving players completion milestones and inventory
management opportunities" 🟢 ([grumpygamer.com](https://grumpygamer.com/puzzle_dependency_charts)).
Cada cuello permite vaciar el inventario y reencuadrar el objetivo.

**Part One por dentro — la estructura de tamaño demo.** Es **cinco tareas, no una** 🟢 (walkthroughs
concuerdan): (1) conseguir dinero, (2)(3)(4) las tres pruebas **en cualquier orden**, (5) conseguir
barco y tripulación.

**Apertura.** El objetivo se enuncia en la **primera pantalla jugable**: Guybrush llega al Scumm Bar
y los piratas le dicen que para ser pirata hay que superar tres pruebas. **Cero puzzles hasta el
primer objetivo claro** — el objetivo se da por diálogo, gratis, antes de que el jugador toque nada.
Esto es la regla 2 de *Why Adventure Games Suck* aplicada al pie de la letra: *"Letting the player
know at least the first sub-goal is essential in hooking them"* 🟢
([grumpygamer.com](https://grumpygamer.com/why_adventure_games_suck)).

El **primer puzzle real** (agarrar la olla y la carne en la cocina, esquivando al cocinero) es
deliberadamente trivial y enseña la interfaz sin decir que la está enseñando.

**¿Paralelo o lineal?** **Fuertemente paralelo.** Después de los primeros minutos hay **tres
objetivos abiertos simultáneos** (espada, robo, tesoro), y dentro de cada uno, subobjetivos.
Es literalmente el patrón que Gilbert dibuja: *"a lot of little sub-diamond shaped expansion and
contraction of puzzles"*, donde resolver uno abre 2–3 en paralelo 🟢
([grumpygamer.com](https://grumpygamer.com/puzzle_dependency_charts)). Su frase: *"There is nothing
(NOTHING!) worse than linear adventure games"*.

**Sistema de pistas.** No hay sistema formal. Las pistas están **repartidas en el diálogo y en las
descripciones de objetos**, y hay un NPC-oráculo permanente (la Voodoo Lady) al que se puede volver
siempre. El diseño apuesta a que el mundo es chico y legible, no a que haya un botón de ayuda.

**Fair play.** El caso ejemplar del género:
- **Morir:** prácticamente imposible. Gilbert atacaba los juegos donde *"you died any time you did
  anything wrong"*, y lo llamaba *"a cheap way out for the designer"* 🟢
  ([Wikipedia](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island)). La única muerte es un
  chiste sobre la propia regla: hay que quedarse diez minutos bajo el agua para lograrla.
- **Bloquearse:** no se puede. Sin dead ends por decisión de diseño 🟢.
- **Cómo lo evita:** los objetos no se pierden ni se gastan mal, los cuellos entre partes limpian
  estado, y los puzzles que podrían romperse (el grog corrosivo) son **reintentables infinitas veces**.

## Tres puzzles ejemplares

### 1. Fácil — la olla como casco (los Hermanos Fettucini)

- **Objetivo:** conseguir dinero para arrancar (478 piezas de a ocho).
- **Cadena:** entrar a la cocina del Scumm Bar → agarrar **la olla** → ir al circo → hablar con los
  Fettucini, que buscan a alguien para dispararlo con un cañón → aceptar → **ponerse la olla como
  casco** → ser disparado.
- **Por qué funciona:** es una cadena de **3 pasos** y no depende de nada más. Se puede resolver en
  los primeros diez minutos, le da al jugador plata (o sea: **poder de compra**, que abre otros tres
  puzzles a la vez) y le enseña que **los objetos del mundo tienen un uso distinto del obvio**. Es
  recompensa incremental de manual: *"The player needs to know that she is achieving"* 🟢.
- **Qué lo haría fallar:** si la olla estuviera en una pantalla lejana, o si el juego no dijera en
  voz alta que los Fettucini necesitan una cabeza protegida. El chiste solo se cierra porque la
  necesidad está enunciada.

### 2. Medio — el pescado y el troll del puente

- **Objetivo:** cruzar el puente hacia el gimnasio de Capitán Smirk.
- **Cadena:** el troll pide *"algo que llame la atención pero no tenga valor"* → conseguir **el
  pescado** en el muelle (hay que esperar/espantar a la gaviota) → dárselo al troll → paso libre.
- **Por qué funciona:** el enigma se enuncia como acertijo verbal y la respuesta es **un objeto
  físico**. La traducción de una a otra es el trabajo del jugador, y es corta. Además es una
  **llave-peaje**: bloquea una rama entera (la de la espada) pero no las otras dos, así que el
  jugador atascado **tiene a dónde ir**.
- **Qué lo haría fallar:** si el troll bloqueara las tres pruebas a la vez. El puzzle es justo
  porque **su fallo no es terminal**.

### 3. Brillante — la esgrima de insultos

- **Objetivo:** vencer a la Maestra de Esgrima (Carla), que es intocable en combate directo.
- **Cadena:** comprar la espada → pagar el entrenamiento a Capitán Smirk (que enseña que en Mêlée
  se pelea con la lengua) → **perder** peleas contra piratas errantes del bosque para **cobrar los
  insultos y las respuestas** → acumular repertorio → encontrar a la Maestra siguiendo el mapa →
  vencerla usando las respuestas correctas. Ella usa **insultos que nunca se oyeron antes**, pero
  las respuestas aprendidas **encajan por rima y por sentido**.
- **Por qué funciona:** convierte **perder en progreso** — el fracaso es el mecanismo de
  aprendizaje, así que el jugador nunca está atascado, está coleccionando. Y el "combate" no es de
  reflejos: es un test de si prestaste atención al chiste. **La mecánica y el humor son la misma
  cosa**, que es lo más difícil de conseguir en una comedia interactiva.
- **Qué lo haría fallar:** si las respuestas fueran arbitrarias en vez de rimadas, sería memorización
  pura y se rompe. La regla 9 de Gilbert: *"Puzzles and their solutions need to make sense"* 🟢. El
  puzzle vive de que la respuesta correcta **se puede deducir por ingenio** aunque no la hayas visto.

### Bonus — el que se cita como el más cerca de injusto: las jarras de grog

Llevar grog corrosivo desde el Scumm Bar hasta la prisión de Otis exige **trasvasar el líquido de
jarra en jarra antes de que derrita cada una**, con un contador real corriendo. Es el único puzzle
de **timing** del tramo y el que más rompe el tono relajado del resto. Se salva porque **es
reintentable sin castigo**: fallar solo devuelve al jugador al barril.

## Tres líneas de diálogo ejemplares

> **"Hi, I'm Guybrush Threepwood, and I want to be a pirate."**
> Primera línea del protagonista, repetida ante cualquiera. Establece de un saque el registro: el
> héroe es un chico entusiasta y ridículo en un mundo que no lo toma en serio.

> **"You fight like a dairy farmer."** — **"How appropriate. You fight like a cow."**
> El intercambio central de la esgrima de insultos: el chiste **es** la solución del puzzle.

> **"Look behind you, a three-headed monkey!"**
> Opción de diálogo disponible en momentos donde obviamente no va a funcionar. Es humor **meta**:
> el juego se ríe de sus propias convenciones de aventura gráfica.

## Humor

- **Densidad.** Alta y **distribuida en el hotspot**, no reservada a las cutscenes. Mirar casi
  cualquier objeto del escenario devuelve una línea escrita, y muchas son chistes autónomos. El
  humor no está en la trama: está en **la fricción entre el verbo y el objeto**. Esto es caro en
  escritura y barato en producción — no cuesta un solo asset nuevo.
- **Registro.** Mezcla de **absurdo** (el mono de tres cabezas, la gallina de goma con polea),
  **paródico** (todo el aparato pirata leído como burocracia y comercio) y **meta** (Stan como
  vendedor de autos usados en el siglo XVII; los chistes sobre guardar la partida). Casi nunca es
  grueso.
- **¿Se ríe con o de sus personajes?** **Con.** Guybrush es ridículo pero nunca despreciable, y el
  juego lo deja ganar. Los NPC son absurdos pero tienen dignidad y objetivos propios: Stan quiere
  vender, el troll quiere su peaje, Otis quiere salir. **Nadie es el tonto del chiste** — el chiste
  es la situación. Es la diferencia entre la comedia cálida de LucasArts y la comedia cruel.

## Qué robarle a este juego

1. **El objetivo se enuncia por diálogo antes del primer puzzle.** Costo cero, y compra veinte
   minutos de paciencia del jugador. *Aplicación directa al demo de La Babosa: Kurt puede dar la misión
   completa en el bar antes de que el jugador toque nada, y el hospital arranca con objetivo claro.*
2. **Tres objetivos paralelos, no una cadena.** La regla operativa es: **si el jugador se atasca,
   tiene que tener otro lado a dónde ir**. Con seis escenarios esto significa abrir dos o tres
   subobjetivos simultáneos en el Penna en vez de una cadena única de seis pasos.
3. **Cadenas cortas (2–3 pasos) con una sola cadena larga por acto.** La profundidad 6 es la
   excepción, no la norma. Una cadena de 5+ pasos por tramo, y el resto cortas y recompensadas.
4. **Convertir el fracaso en progreso.** La esgrima de insultos: perder da munición. Cualquier
   mecánica donde equivocarse **entregue información** elimina la frustración sin bajar la
   dificultad. *Aplicación: el loop de devolverle la memoria a un amnésico puede funcionar igual —
   el objeto equivocado no castiga, revela algo del personaje.*
5. **El chiste en el hotspot, no en la cutscene.** Escribir dos o tres líneas por objeto mirable es
   lo que hace que un juego de seis escenarios se sienta grande. Es presupuesto de **escritura**,
   no de arte, y es exactamente donde un proyecto chico puede competir con uno grande.
6. **Cuellos de botella entre actos que vacían el inventario.** Permiten que el jugador cierre un
   capítulo mentalmente y que el diseñador controle la carga cognitiva.

## Fuentes

Todas consultadas el **2026-08-26**.

- Wikipedia — *The Secret of Monkey Island*: https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island (equipo, motor, 12→9 verbos, filosofía sobre muerte y dead ends, coste y duración de producción)
- Ron Gilbert — *Why Adventure Games Suck* (1989), en Grumpy Gamer: https://grumpygamer.com/why_adventure_games_suck (reglas de diseño citadas)
- Ron Gilbert — *Puzzle Dependency Charts*, Grumpy Gamer: https://grumpygamer.com/puzzle_dependency_charts (estructura no lineal, actos con cuellos de botella, uso en Monkey Island, y aclaración de que no conserva el chart original)
- The SCUMM Bar — Walkthrough: https://scummbar.com/game/the-secret-of-monkey-island/walkthrough (títulos de las cuatro partes, locaciones)
- metzomagic — Walkthrough: https://metzomagic.com/showArticle.php?index=871 (base del recuento de ≈26 pasos de Part One)
- Legend of Monkey Island — Walkthrough: https://legendofmi.com/walkthroughs/mi1/ (cadenas de puzzles, verificación cruzada)
- alterego.cc — Walkthrough: https://alterego.cc/wp/2026/05/22/the-secret-of-monkey-island-walkthrough/ (orden y prerrequisitos de Part One)
- Monkey Island Wiki — *List of items*: https://monkeyisland.fandom.com/wiki/List_of_items_in_The_Secret_of_Monkey_Island (lista parcial de items; **el sitio bloquea la lectura directa, total no verificado**)

### Lo que quedó sin verificar

- **Nº total de escenarios/rooms SCUMM.** No hay recuento publicado. Se resolvería extrayendo los
  recursos del `.LFL` con una herramienta tipo ScummVM tools.
- **Nº total de puzzles y de items del juego completo.** Solo hay recuentos propios parciales.
- **Duración de referencia con fuente directa.** HowLongToBeat y GameFAQs bloquean la lectura
  automatizada; las cifras vienen de agregadores secundarios y por eso van marcadas 🟠.
- **El puzzle dependency chart original de Monkey Island.** Gilbert dice que no lo tiene. Los que
  circulan online son reconstrucciones de fans y **él mismo advierte que son flowcharts mal
  entendidos**, así que no los usé.
