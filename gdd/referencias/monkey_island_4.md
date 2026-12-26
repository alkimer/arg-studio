# Escape from Monkey Island (2000)

| | |
|---|---|
| **id** | `monkey_island_4` |
| **Estudio / diseñador** | LucasArts. Co-directores de proyecto: **Sean Clark** y **Michael (Mike) Stemmle** (ambos venían de *Sam & Max Hit the Road*). Voces: Dominic Armato (Guybrush), Earl Boen (LeChuck), Charity James (Elaine) |
| **Motor / sistema de interacción** | **GrimE** (2º y último juego que lo usa, tras *Grim Fandango*); fondos 2D prerrenderizados con personajes 3D. Scripting en **Lua**, no SCUMM. **Control directo por teclado o joystick, sin ratón**: el único Monkey Island que no es point-and-click. Interfaz reducida a **3 verbos** |
| **Modo de investigación** | **A (con internet)** |

> **Nota de método.** No había material local en `docs/referencias/juegos/` (carpeta vacía), así que
> todo sale de red. Los recuentos de escenarios, puzzles y cadena se hicieron sobre el walkthrough
> de The SCUMM Bar y están marcados 🟡 / 🟠; **no son cifras oficiales de producción**.

## Métricas

| Métrica | Valor | Marca | Fuente |
|---------|-------|-------|--------|
| Escenarios jugables | ~35 localizaciones nombradas (Mêlée 8, Lucre 10, Jambalaya 8, Knuttin Atoll 2, Monkey Island 7), repartidas en **5 islas** + el barco *Dainty Lady* / *Manatee*. El nº real de pantallas es mayor | 🟡 recuento propio sobre el walkthrough de [scummbar.com](https://scummbar.com/game/escape-from-monkey-island/walkthrough) | scummbar.com (consultado 2026-08-26) |
| Puzzles totales | ~114 **pasos de acción** en el walkthrough, que agrupo en **~60 puzzles distintos** | 🟡 recuento propio (pasos) · 🟠 estimado (agrupación en puzzles) | scummbar.com |
| Puzzles por escenario | **~1,7** (60 ÷ 35) | 🟠 estimado, derivado de las dos filas anteriores | — |
| Profundidad máxima de cadena | **7–8 pasos** (cadena de la taza falsa en Jambalaya: Grog Jr. → pegamento en el manatí mecánico → cupón → Planet Threepwood → Mega Monkey Meal Ticket → caricatura del Jolly Pirate → caricatura + pegamento → taza con logo → taza falsa → cambiazo) | 🟡 recuento propio sobre el walkthrough | scummbar.com |
| Items de inventario | **~67 items nombrados** en el walkthrough | 🟡 recuento propio; el inventario real puede ser mayor (objetos opcionales, gags) | scummbar.com |
| Verbos | **3**: *Examine/Look at* (E/L), *Use / Talk to* (U), *Pick up / Put away* (P). Inventario en I/Ins, salida rápida en O. Contra los 9 verbos SCUMM de MI1–MI2 y la moneda de verbos de MI3 | 🟢 dato con fuente | [Disney Games Support — keyboard commands](https://appsupport.disney.com/hc/en-us/articles/360000748643-What-are-the-keyboard-commands-for-Escape-from-Monkey-Island) · [g4li.org](https://www.g4li.org/escape-from-monkey-island/key-commands.html) |
| Duración media de partida | **~19 h (PC)** / **~23 h (PS2)** según encuestas de usuarios de GameFAQs (87 y 55 votos). HowLongToBeat no fue accesible | 🟢 dato con fuente, pero **es dato autodeclarado por usuarios**, no medición | [GameFAQs Q&A PC](https://gamefaqs.gamespot.com/pc/913819-escape-from-monkey-island/answers/1-how-long-does-it-take-to-beat-this-game) · [GameFAQs Q&A PS2](https://gamefaqs.gamespot.com/ps2/472543-escape-from-monkey-island/answers/1-how-long-does-it-take-to-beat-this-game) |
| Dead ends posibles | **Ninguno por diseño de inventario** (regla LucasArts post-1989). Pero **Monkey Kombat produce un bloqueo funcional**: si el rival adopta siempre la postura que te gana y todavía no descubriste las combinaciones, la partida es *"effectively Unwinnable"* hasta que perdés 10–15 veces aprendiendo | 🟢 dato con fuente (calificación cualitativa, no cifra) | [Tropedia](https://tropedia.fandom.com/wiki/Escape_from_Monkey_Island) · [genesistemple.com sobre dead ends LucasArts](https://genesistemple.com/dead-end-the-most-dreaded-adventure-game-feature) |
| Muertes del protagonista | **0** — mantiene la regla de la casa: Guybrush no muere | 🟢 dato con fuente | genesistemple.com; ninguna guía consultada documenta una muerte |
| Puntuación crítica (contexto) | Metacritic **86/100** (PC), **84/100** (PS2). Ventas PC: **55.275 copias** a fin de 2000, ~2 M USD en EE. UU. | 🟢 dato con fuente | [Wikipedia](https://en.wikipedia.org/wiki/Escape_from_Monkey_Island) |

## Reparto por tipo de puzzle

> Reparto derivado de clasificar a mano los ~114 pasos del walkthrough de scummbar. Es una lectura,
> no un dato de producción.

| Tipo | Aprox. % | Marca |
|------|----------|-------|
| Uso / combinación de inventario | ~45 % | 🟠 estimado (clasificación propia sobre el walkthrough) |
| Diálogo como llave | ~15 % (contrato del cargo público a los piratas, sonsacar a Herman, el loro que dice la verdad, insult arm-wrestling) | 🟠 estimado |
| Observación del escenario | ~10 % (rastro de serrín en la mansión de Ozzie, el mapa revelado en el cuadro, el globo del pirata borracho) | 🟠 estimado |
| Secuencia o timing | ~15 % (piedras en los tres canales en orden, parar el barquito de sushi en el punto exacto, pilotar la barca de lava, competición de salto) | 🟠 estimado |
| Información (código, contraseña) | ~10 % (nombres de las tapas de alcantarilla como identidad, archivo por inicial, coordenadas hora+brújula de la balsa del pantano) | 🟠 estimado |
| Mecánico (subsistema propio) | ~5 % en número de puzzles, pero **desproporcionado en tiempo real de juego**: Monkey Kombat es un subsistema completo con tabla de 5 posturas y 20 combinaciones a descubrir | 🟠 estimado |

## Estructura

- **Cómo se divide.** Prólogo + **Acto I** (Mêlée: parar la catapulta, reclutar tripulación → Lucre: probar la inocencia de Guybrush) + **Acto II** (Mêlée: mapa del Insulto Definitivo → Jambalaya y Knuttin Atoll: reunir las tres piezas: cabeza de mono de plata, estatua de oro, sombrero de bronce) + **Acto III** (Monkey Island: botella de leche, acordeón, Símbolo Gubernatorial, Monkey Kombat, robot mono) + **"Acto III+: Guybrush Kicks Unusually Large Butt"** (Mêlée: torres y Monkey Kombat final contra LeChuck). Reparto de puzzles por tramo: Acto I ~32 pasos, Acto II ~44, Acto III ~32, Acto III+ ~6 🟡 recuento propio.
- **Apertura.** El prólogo es **un solo puzzle** (coger un carbón del brasero y usarlo con el cañón cargado) y funciona como tutorial del verbo *Use*. El primer objetivo claro y grande —parar la catapulta que está demoliendo la mansión— llega tras ese puzzle y se resuelve en ~6 pasos. Es una apertura correcta en ritmo; el problema es que **enseña los verbos pero no enseña a moverse**, que es justo lo que el jugador de la serie no sabía hacer.
- **¿Paralelo o lineal?** Mixto, y ahí está lo bueno. El Acto II es el clásico **abanico de tres objetivos simultáneos** (las tres piezas del Insulto Definitivo), heredado de los "tres desafíos" de MI1. El Acto I y el Acto III son mucho más lineales, con puertas duras entre islas. Objetivos abiertos a la vez: **3** en el Acto II, **1–2** en el resto 🟠.
- **Sistema de pistas.** **No hay sistema interno de pistas documentado** 🔴. Los únicos mecanismos son diegéticos: la Voodoo Lady como dispensadora de objetivos, los comentarios de Guybrush al examinar, y la inspección del inventario. Sin resaltado de hotspots —agravante crítico, porque **sin ratón no podés barrer la pantalla para descubrir qué es interactivo**: hay que caminar hasta cada objeto para que aparezca el rótulo.
- **Fair play.** No se puede morir y no hay dead ends de inventario: en eso respeta el canon LucasArts. Pero **rompe el fair play en el eje de la información**: Monkey Kombat te obliga a perder repetidamente para aprender, y —según los propios diseñadores— el puzzle final no explica por qué funciona. Stemmle lo admitió: bastaban *"a few foreshadowing lines, a couple of critical sound queues, and some post-puzzle commentary"*.

## Tres puzzles ejemplares

### Fácil — El cañón del prólogo
- **Objetivo:** disparar el cañón del barco.
- **Cadena:** (1) usar el brasero de carbones calientes; (2) coger un carbón; (3) usar el carbón con el cañón cargado. **2 pasos reales.**
- **Por qué funciona:** es un puzzle-tutorial honesto. Enseña los tres verbos en un espacio de un solo escenario, con un solo objeto cogible y una sola diana. La causalidad (fuego → pólvora) es física y universal, no requiere conocimiento del mundo.
- **Qué lo haría fallar:** si el brasero no se distinguiera visualmente del decorado. En un juego sin ratón, un tutorial que dependa de encontrar un hotspot pequeño se convierte en un puzzle de navegación. Aquí se salva porque el escenario está casi vacío.

### Medio — El mapa escondido en el cuadro (Mêlée, Acto II)
- **Objetivo:** obtener el mapa del Insulto Definitivo, que está oculto bajo la pintura de un cuadro.
- **Cadena:** (1) coger el pincel del cubo de Meathook; (2) conseguir una moneda y una lata de grog en la máquina expendedora; (3) pedir un *flaming scuttlefish* en el Lua Bar; (4) meter el pincel en la cinta de los barquitos de sushi para **detenerla justo cuando el cuadro está sobre el generador de vapor**; (5) usar el grog sobre el generador; el calor derrite la pintura; (6) examinar el mapa revelado en el inventario. **5–6 pasos.**
- **Por qué funciona:** es la mejor arquitectura de la serie en miniatura: un objetivo de información, tres subobjetivos de objeto independientes que se pueden resolver en cualquier orden, y una **convergencia física legible** (calor derrite pintura). El pincel como freno de una cinta transportadora es un uso "incorrecto pero mecánicamente creíble" —exactamente el registro del género.
- **Qué lo haría fallar:** el componente de timing. El walkthrough tiene que decir literalmente *"si no pasó, probá de nuevo"*: la ventana depende de dónde para la cinta, y con control por teclado el jugador no tiene precisión. **Un puzzle de lógica correcto degradado por la capa de input.** Es el patrón que se repite en todo el juego.

### Recordado como injusto — Monkey Kombat (Acto III)
- **Objetivo:** vencer a JoJo Jr. y, después, a la estatua de LeChuck.
- **Cadena:** (1) descubrir que hay **5 posturas** (Drunken Monkey, Charging Chimp, Bobbing Baboon, Gimpy Gibbon, Anxious Ape); (2) descubrir que cada postura vence a 2 y pierde contra 2 (un pentagrama de dominancia); (3) descubrir que se cambia de postura emitiendo **combinaciones de 3 sonidos** sacados de 4 (*oop, aak, chee, eek*); (4) **mapear a mano las 20 transiciones postura→postura**, que están **aleatorizadas en cada partida nueva**; (5) practicar con los monos del claro; (6) ganar la pelea a JoJo Jr.; (7) al final, forzar **tres empates seguidos** contra LeChuck.
- **Por qué se recuerda mal:** GameSpot lo llamó *"the single biggest problem in Escape from Monkey Island"*. Cuatro fallos acumulados, todos instructivos:
  1. **Trabajo fuera del juego.** La solución obliga a llevar una tabla en papel. No es que el jugador quiera anotar: es que **no puede resolverlo sin anotar**, y el juego no le da la libreta.
  2. **Aleatorización que anula el diseño.** Al randomizar por partida, el diseñador renuncia a poder *diseñar* la curva. No hay "primer combate fácil": hay ruido hasta que el jugador termina la tabla.
  3. **Aprender solo perdiendo.** La única forma de recoger datos es entrar a combates que vas a perder. El bucle de fracaso es la mecánica de aprendizaje, sin coste narrativo pero con coste de paciencia enorme.
  4. **Longitud.** Se estira a lo largo de un acto entero y reaparece en el clímax, con una regla nueva (empatar tres veces) que **nadie te anticipa**. Los propios diseñadores admitieron que faltaba foreshadowing.
- **Qué lo salvaría:** posturas fijas (no aleatorias), una tabla in-game que se autocompleta a medida que ves combinaciones (registro automático), 3 combates en vez de N, y una línea de un personaje que anticipe la regla del empate.

## Tres líneas de diálogo ejemplares

> **Contexto:** Guybrush decide defenderse a sí mismo en el juicio de Lucre Island.
> **Juez Grindstump:** «¿Conoce el viejo dicho de los tribunales piratas sobre representarse a uno mismo?»
> **Guybrush:** *"Yes, your honor... and I am that fool."*

> **Contexto:** Guybrush cree haber descubierto la conspiración y se la echa en cara al villano.
> **Ozzie Mandrill:** *"I'm afraid you've got it backwards, pirate boy. LeChuck's working for me."*

> **Contexto:** despedida final entre villano y héroe, con el timing de chiste por encima del dramatismo.
> **Ozzie:** «¡Nos vemos en el infierno, Threepwood!» — **Guybrush:** *"Yes, but I'll be on vacation."*

*(Bonus de registro, LeChuck sobre Guybrush: «¿Seguro que no puedo matarlo ya? Ya lo dejé vivo antes y siempre resultó ser un gran error.» — el villano como empleado exasperado.)*

## Humor

- **Densidad.** **Alta en objeto examinado, media en cutscene.** El juego mantiene la tradición de que casi todo hotspot tiene una línea escrita de Guybrush, y sostiene una capa entera de parodia corporativa/turística: *StarBuccaneer's* (Starbucks), *Planet Threepwood* (Planet Hollywood), *ScupperWare* (Tupperware), *Pirate Transmogrification Academy*, el time-share de Stan, la *Micro-groggery*. **Pero el control por teclado destruye buena parte de esa densidad**: si tenés que caminar hasta cada objeto para ver si existe, dejás de examinar cosas por gusto, y el chiste por hotspot —que es donde vive el humor de la serie— se pierde en la fricción. Es la lección más importante de esta ficha: *la interfaz es un multiplicador de la densidad de humor*.
- **Registro.** Paródico y referencial (marcas reales, cultura de los 90), con una capa **meta** sobre la propia serie (el insulto convertido en arm-wrestling, en concurso de salto y en Kombat: el mismo chiste estructural reciclado tres veces) y un villano cuyo gag central es **ser incomprensible** —el argot australiano de Ozzie como barrera de idioma. Menos absurdo onírico que MI2, menos ironía seca que Grim Fandango. Reseñas de la época lo describen como *"the least humorous"* de la serie.
- **¿Se ríe con o de sus personajes?** **Con Guybrush** (sigue siendo el idiota competente al que el jugador quiere), **de todo lo demás**: turistas, burócratas, franquicias, el propio género. Elaine está escrita como la adulta de la sala y el chiste es siempre a costa del entorno, no de ella.

## Qué robarle a este juego

Casi todo lo transferible aquí son **lecciones negativas**, que es lo que lo hace útil: es el juego que muestra dónde se rompe una comedia de verbos.

1. **Reducir verbos está bien; quitar el ratón, no.** EMI baja de 9 verbos a 3 y eso *no* es su problema —3 verbos son suficientes para 60 puzzles. El problema es el **coste de descubrimiento**: sin cursor no hay barrido de pantalla. **Regla para La Babosa: sea cual sea el nº de verbos, el jugador tiene que poder saber qué es interactivo sin desplazar al personaje.** Un modo "resaltar hotspots" resuelve gratis el 80 % de la queja de EMI.
2. **Nunca pidas al jugador una tabla en papel sin darle la tabla.** Si un puzzle exige registrar información sistemática, **el juego debe registrarla por vos** (libreta/diario que se autocompleta cuando el jugador *ve* el dato). El descubrimiento debe ser el reto; la contabilidad, no.
3. **No aleatorices lo que querés poder diseñar.** La aleatorización por partida de Monkey Kombat impide construir curva de dificultad y convierte el primer contacto en ruido. Contenido fijo y bien ordenado > contenido aleatorio y "rejugable".
4. **El abanico de 3 objetivos paralelos sigue siendo la mejor estructura de acto** (Acto II: tres piezas del Insulto Definitivo, resolubles en cualquier orden, con convergencia). Para un demo de 20–30 min, esta es la forma a copiar, en versión reducida.
5. **Foreshadowing del clímax, dicho por los propios autores.** Stemmle: bastaban *"unas líneas de anticipación, un par de señales sonoras y comentario post-puzzle"*. **Coste bajísimo, impacto altísimo.** Todo puzzle final de La Babosa debería tener: (a) una línea que planta la regla antes, (b) un feedback claro mientras se resuelve, (c) una línea que celebra y explica después.
6. **Bonus — no recicles el mismo chiste estructural tres veces.** El insulto de MI1 aparece en EMI como arm-wrestling, como concurso de salto y como Monkey Kombat. La tercera vez ya no es homenaje: es falta de ideas. Un mecanismo de comedia, un uso memorable.

## Fuentes

Todas consultadas el **2026-08-26**.

- [Wikipedia — *Escape from Monkey Island*](https://en.wikipedia.org/wiki/Escape_from_Monkey_Island) — año, diseñadores, motor GrimE, Lua, control por teclado/joystick, Metacritic, ventas, reparto de voces.
- [The SCUMM Bar — Walkthrough de *Escape from Monkey Island*](https://scummbar.com/game/escape-from-monkey-island/walkthrough) — base de todos los recuentos 🟡 (escenarios, pasos, items, cadenas, estructura de actos).
- [Disney Games Support — *What are the keyboard commands for Escape from Monkey Island?*](https://appsupport.disney.com/hc/en-us/articles/360000748643-What-are-the-keyboard-commands-for-Escape-from-Monkey-Island) — lista de verbos y teclas.
- [g4li.org — Key Commands, Escape From Monkey Island](https://www.g4li.org/escape-from-monkey-island/key-commands.html) — confirmación de los 3 verbos.
- [GameFAQs Q&A — duración PC](https://gamefaqs.gamespot.com/pc/913819-escape-from-monkey-island/answers/1-how-long-does-it-take-to-beat-this-game) y [PS2](https://gamefaqs.gamespot.com/ps2/472543-escape-from-monkey-island/answers/1-how-long-does-it-take-to-beat-this-game) — 19 h / 23 h autodeclaradas.
- [Steam Community — *Mastering the Art of Monkey Kombat*](https://steamcommunity.com/sharedfiles/filedetails/?id=3281240526) — 5 posturas, 4 sonidos, combos de 3, aleatorización por partida.
- [Speedrun.com — Monkey Kombat guide](https://www.speedrun.com/efmi/guides/76t48) — referenciado vía búsqueda; **la página devolvió 403 y no pude leerla directamente** 🔴.
- [Monkey Island Wiki — Monkey Kombat](https://monkeyisland.fandom.com/wiki/Monkey_Kombat) — nombres de posturas.
- [metzomagic.com — reseña de EMI](https://www.metzomagic.com/showArticle.php?index=338) — crítica de navegación y control; citas sobre movimiento por teclado.
- [RPGFan — Escape From Monkey Island Review](https://www.rpgfan.com/review/escape-from-monkey-island/) — crítica del ratón inutilizado y ausencia de atajos de movimiento.
- [Tropedia — Escape from Monkey Island](https://tropedia.fandom.com/wiki/Escape_from_Monkey_Island) — el "effectively Unwinnable" de Monkey Kombat; duelo de insultos imposible contra Ozzie.
- [genesistemple.com — *Dead end, the most dreaded adventure game feature*](https://genesistemple.com/dead-end-the-most-dreaded-adventure-game-feature) — política LucasArts post-1989: sin muertes, sin dead ends.
- [Mix'n'Mojo — LucasArts' Secret History #14: Mike Stemmle, co-project lead](https://mixnmojo.com/features/sitefeatures/LucasArts-Secret-History-Escape-from-Monkey-Island/8) — cita de Stemmle sobre el foreshadowing faltante en el puzzle final. **La página dio *socket hang up* dos veces; la cita se recuperó vía resumen de búsqueda, no de lectura directa** 🟠 verificar.
- [IMDb — Escape from Monkey Island, Quotes](https://www.imdb.com/title/tt0245097/quotes/) y [TV Tropes — Funny/EscapeFromMonkeyIsland](https://tvtropes.org/pmwiki/pmwiki.php/Funny/EscapeFromMonkeyIsland) — citas de diálogo.
- GameSpot, *Escape from Monkey Island Review* (2000) — la frase *"the single biggest problem in Escape from Monkey Island"* está ampliamente citada (Wikipedia, wiki de LucasArts). **El original en gamespot.com devolvió 403; la cita es de segunda mano** 🟠 verificar.

### Datos que quedaron sin conseguir 🔴

- Tamaño de equipo, presupuesto y duración del desarrollo.
- Recuento oficial de pantallas, puzzles e items (no existe publicado; ningún *puzzle dependency chart* de EMI es público, a diferencia de *Thimbleweed Park*).
- Reseña original de GameSpot y entrevista completa de Mix'n'Mojo (bloqueadas: 403 y socket hang up).
- Datos de HowLongToBeat (dominio no accesible desde este entorno).
