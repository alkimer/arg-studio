# Monkey Island 2: LeChuck's Revenge (1991)

| | |
|---|---|
| **id** | `monkey_island_2` |
| **Estudio / diseñador** | LucasArts — dirección y diseño de **Ron Gilbert**, con **Tim Schafer** y **Dave Grossman** 🟢 |
| **Motor / sistema de interacción** | SCUMM (quinta revisión), primer juego con **iMUSE**. Barra de **9 verbos** en la esquina inferior izquierda + inventario gráfico con scroll 🟢 |
| **Modo de investigación** | **A (con internet)** — no había material local en `docs/referencias/juegos/` |

> **Nota de método.** Este juego tiene una particularidad que afecta a todas las cifras: **existen dos
> versiones jugables distintas del mismo juego** (*Regular* / *Monkey 2 Lite*). Salvo que se aclare,
> **todos los números de esta ficha son de la versión Regular**, que es la que Gilbert diseñó primero
> y de la que Lite es un recorte.

---

## Métricas

| Métrica | Valor | Marca | Fuente |
|---------|-------|-------|--------|
| Escenarios jugables | **62 en la Parte II** (Scabb + Booty + Phatt simultáneas). De esos, 16 venían de la Parte I, **46 eran nuevos** y **30 estaban accesibles al abrir el acto**. Total del juego completo (incl. Partes III y IV): sin dato | 🟢 (Parte II) · 🔴 (total) | [Game Developer](https://www.gamedeveloper.com/design/designing-puzzles-for-adventure-games---analyzing-monkey-island-2-puzzle-dependencies-and-balancing) |
| Puzzles totales | **≈48** (P1: 11 · P2: 24 · P3: 2 · P4: 11) | 🟡 recuento propio | Contado sobre el walkthrough de [Walkthrough King](https://www.walkthroughking.com/text/monkeyisland2special.aspx). La Parte III sale sospechosamente baja: esa guía comprime el hueso, la trampa de ácido y los fósforos en 2 entradas; el número real ronda 50 |
| Puzzles por escenario | **≈0,77** (48 ÷ 62) | 🟠 estimado | Derivado de las dos filas de arriba, que no cubren el mismo alcance (48 = juego entero, 62 = Parte II). **Es un número flojo: no decidir nada con él** |
| Profundidad máxima de cadena | **14 pasos** (pieza de mapa de Rum Rogers) · 12 pasos (pieza del anticuario / Young Lindy) · 5 pasos (el "hilo" de Largo, Parte I) | 🟡 recuento propio | Contado paso a paso sobre [Walkthrough King](https://www.walkthroughking.com/text/monkeyisland2special.aspx) |
| Items de inventario | **≥58 objetos distintos** (el listado de fuente da 111 entradas contando variantes de sprite y animaciones-Z; los nombres base distintos son 58, y el listado se ve parcial) | 🟠 estimado | Contado sobre el [inventario de The SCUMM Bar](https://scummbar.com/game/monkey-island-2-lechucks-revenge/inventory). Dato duro asociado: las **cuatro cadenas de mapa de la Parte II mueven ≈38 items** (10 / 9 / 9 / 10) 🟢 según [Game Developer](https://www.gamedeveloper.com/design/designing-puzzles-for-adventure-games---analyzing-monkey-island-2-puzzle-dependencies-and-balancing) |
| Verbos | **9** — se le sacaron *Turn on* y *Turn off* respecto de MI1 | 🟢 | [Wikipedia](https://en.wikipedia.org/wiki/Monkey_Island_2:_LeChuck's_Revenge): "the team enlarged the point-and-click command list menu and removed the 'turn on' and 'turn off' options" |
| Duración media de partida | **≈9 h** (media de 52 usuarios de GameFAQs). Rango declarado 3–10 h. El logro *Speed Demon* de la Special Edition pide terminarlo en **menos de 3 h** | 🟢 | [GameFAQs Q&A](https://gamefaqs.gamespot.com/ps3/991337-monkey-island-2-special-edition-lechucks-revenge/answers/1-how-long-does-it-take-to-beat-this-game) · [TrueAchievements](https://www.trueachievements.com/game/Monkey-Island-2-Lechucks-Revenge/walkthrough) |
| Dead ends posibles | **Ninguno documentado.** No encontré ningún estado irrecuperable reportado en guías ni en las discusiones consultadas | 🟠 estimado | Ausencia de evidencia, no evidencia de ausencia: es la política LucasArts de la época, pero no hallé una declaración explícita del equipo sobre MI2 |
| Muertes del protagonista | **0 muertes reales. 1 muerte escenificada** (el pozo de ácido de la fortaleza de LeChuck, si te quedás colgado varios minutos) que la propia ficción desmiente y rebobina | 🟢 | [Wikipedia](https://en.wikipedia.org/wiki/Monkey_Island_2:_LeChuck's_Revenge) ("Players cannot die"); mecánica del pozo descrita en [TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/MonkeyIsland2LeChucksRevenge) |

### Métrica extra: los dos modos de dificultad

| | Regular ("Monkey Classic") | Monkey 2 Lite |
|---|---|---|
| Cómo se elige | Pantalla de selección al arrancar, **antes** de la escena de Elaine | ídem |
| Qué cambia | — | **Se borran puzzles enteros, no se dan soluciones alternativas** |
| Personajes que desaparecen | — | Bernard el cocinero, Kate Capsize, Rum Rogers Sr., el pescador, el viejo del cañón 🟢 |
| Escenarios que desaparecen | — | Steamin' Weenie Hut, el acantilado, el Árbol Grande 🟢 |
| Marca | 🟢 | 🟢 |

Fuente de las diferencias: [Opinions Can Be Wrong — "Monkey 2 Lite Differences"](http://opinionscanbewrong.blogspot.com/2015/06/monkey-2-lite-differences-and-adventure.html) y
[The Adventurers' Guild — "Monkey 2 LITE!"](https://advgamer.blogspot.com/2016/05/monkey-island-2-interlude-monkey-2-lite.html).

Wikipedia aporta el dato de producción que explica por qué Lite se siente amputado y no rediseñado:
**"the development staff originally implemented the hard mode as the core template of the game and
then restructured this into an abbreviated counterpart"** 🟢. Es decir: **Lite es Regular con cosas
tachadas**, no una segunda curva de dificultad. La versión en CD (compilación *Monkey Island Madness*)
directamente **eliminó la pantalla de selección** y arranca siempre en Regular 🟠 (reportado en foros
de Steam, no en fuente primaria).

---

## Reparto por tipo de puzzle

Recuento propio sobre las ~48 entradas del walkthrough de Walkthrough King, asignando a cada puzzle
su **mecánica dominante** (muchos son mixtos; el reparto es indicativo, no censal).

| Tipo | Aprox. % | Marca |
|------|----------|-------|
| Uso / combinación de inventario | ~45 % | 🟡 recuento propio |
| Diálogo como llave | ~10 % | 🟡 recuento propio |
| Observación del escenario | ~15 % | 🟡 recuento propio |
| Secuencia o timing | ~10 % | 🟡 recuento propio |
| Información (código, contraseña, dato de libro) | ~10 % | 🟡 recuento propio |
| Mecánico (minijuego con reglas propias) | ~10 % | 🟡 recuento propio |

Lectura: **es un juego de inventario con una capa de información encima**. Lo distintivo frente a MI1
no es el reparto sino la categoría "información": la biblioteca de Phatt Island convierte **datos
leídos** en llaves (coordenadas del naufragio, epitafios, citas de piratas). Y el bloque "mecánico"
es todo minijuego con reglas explícitas: ruleta, concurso de escupidas, concurso de bebida, apuesta
del pez.

---

## Estructura

### Cómo se divide

Cuatro partes con título en pantalla, más un prólogo y un epílogo dentro de una **ficción marco**
(Guybrush le cuenta todo a Elaine mientras cuelgan de una cuerda sobre un abismo):

| Tramo | Puzzles 🟡 | Forma |
|---|---|---|
| **Parte I — The Largo Embargo** | 11 | Embudo: una isla, un objetivo, cuatro sub-objetivos paralelos |
| **Parte II — Four Map Pieces** | 24 | **Acto abierto**: tres islas, cuatro cadenas paralelas |
| **Parte III — LeChuck's Fortress** | 2 (real ~4) | Pasillo corto y guionado |
| **Parte IV — Dinky Island** | 11 | Semi-abierto, cadena única larga |

La distribución es brutalmente desigual: **la mitad del juego está en la Parte II**, y las Partes III
y I funcionan como cuellos de botella narrativos. Es exactamente lo que Gilbert describe en su post
sobre puzzle dependency charts: *"each act ends with a bottle neck to the next act. I like doing this
because it gives players a sense of completion"* 🟢
([Grumpy Gamer](https://grumpygamer.com/puzzle_dependency_charts/)).

### Apertura

El primer objetivo claro llega **en el primer minuto y sin resolver ningún puzzle**: Largo te roba la
plata en el puente de entrada, y ya sabés qué querés (sacártelo de encima). Después la Dama Vudú te
convierte ese deseo difuso en una **lista literal de la compra**: necesita algo *del muerto*, *de la
cabeza*, *del hilo* y *del cuerpo* de Largo. Esa lista está en el inventario como objeto consultable.

- Puzzles hasta el primer objetivo claro: **0** 🟢 (es una cinemática de robo).
- Puzzles hasta tener los cuatro sub-objetivos enunciados: **1** (llegar a la Dama Vudú) 🟡.
- El mundo se explica solo: Woodtick es un pueblo de barcos encastrados, y en cinco pantallas ya
  viste la posada, el bar, la lavandería y el muelle.

**El truco de apertura que hay que robarle:** el juego no te pide que descubras el objetivo, te lo
regala; lo que te pide es **cómo**. Y te da la lista por escrito para que nunca te preguntes qué
estabas haciendo.

### ¿Paralelo o lineal?

Es el juego **más paralelo de LucasArts** en su acto central.

- **Parte I:** 4 objetivos abiertos a la vez (los cuatro ingredientes del muñeco), cadenas de 1 a 5
  pasos, más un objetivo económico de fondo (juntar plata para el barco) 🟡.
- **Parte II:** **4 cadenas simultáneas** —Rum Rogers, Elaine/Marley, el anticuario y Rapp Scallion—
  descritas por el análisis de Game Developer como *"four major puzzle lines, barely connected"*
  sobre las que el jugador puede trabajar en simultáneo 🟢. Con **30 escenarios accesibles de golpe**
  y ~24 personajes con los que hablar.
- La lección del análisis: las cuatro cadenas están **balanceadas por presupuesto de recursos**
  (10 / 9 / 9 / 10 items). No están balanceadas por dificultad subjetiva, sino por **carga**.

Ese es el modelo de acto abierto: *no cuatro puzzles difíciles, cuatro cadenas del mismo peso*.

### Sistema de pistas

- **Original de 1991: no hay.** Fuera del juego existía la línea telefónica de hints de LucasArts y el
  manual/mapa. Dentro del juego, lo más parecido a una pista es la **lista de vudú** en el inventario
  y las tres respuestas del loro en la Parte IV.
- **Special Edition (2010): sí.** Añade **sistema de pistas integrado**, resaltado de objetos
  interactivos con un botón, y **2 horas de comentario de los diseñadores** (Gilbert, Schafer,
  Grossman) 🟢 ([Wikipedia](https://en.wikipedia.org/wiki/Monkey_Island_2:_LeChuck's_Revenge),
  [Engadget](https://www.engadget.com/2010-04-26-monkey-island-2-special-edition-commentary.html)).
- **Monkey 2 Lite no es un sistema de pistas.** Es una edición del contenido. Distinción importante
  para cualquiera que piense copiar la idea.

### Fair play

- **No se puede morir.** Wikipedia: *"Players cannot die."* 🟢
- **La única muerte del juego es una broma estructural.** Colgado sobre el pozo de ácido de la
  fortaleza, si te quedás quieto varios minutos la vela quema la cuerda y Guybrush cae. Entonces el
  juego corta a la ficción marco: **Elaine lo interrumpe y le dice que eso no pasó**, y volvés a
  colgar de la cuerda. La ficción marco *es* el sistema de retry 🟢.
- **Bloqueo:** no hay dead ends documentados.
- **Pero fair play ≠ solubilidad.** Es acá donde MI2 se rompe, y hay que decirlo con precisión: no te
  mata y no te bloquea, pero **sí te deja parado**. El propio análisis retrospectivo lo formula así:
  *"the puzzles in Monkey Island 2 often make sense only retrospectively"*
  ([The Adventurers' Guild](https://advgamer.blogspot.com/2016/05/monkey-island-2-lechucks-revenge-final.html),
  que le pone 7/10 a "Puzzles and Solvability" y 9/10 a la interfaz).
- **Fricción de inventario:** a diferencia de MI1, **ningún evento te purga el inventario**, así que
  en las partes finales estás scrolleando entre decenas de objetos. Costo real de una economía de
  ~58 items sin limpieza 🟢 (misma fuente).

---

## Tres puzzles ejemplares

### 1. FÁCIL — El hueso del antepasado de Largo (Parte I, ~2 pasos)

- **Objetivo:** conseguir "algo del muerto" para el muñeco vudú.
- **Cadena:** (1) Agarrar la pala del cartel a la entrada de la isla. (2) Ir al cementerio, **mirar
  las lápidas** hasta encontrar el apellido *LeGrande*. (3) Cavar esa tumba. (4) Agarrar el hueso.
- **Por qué funciona:** el objetivo está enunciado por escrito, el verbo correcto es obvio, y lo único
  que se te pide es **una lectura**. La pala está en la primera pantalla del juego, así que la tenés
  desde antes de saber para qué. Es el puzzle que enseña la gramática: *lista → buscar → verbo simple*.
- **Qué lo haría fallar:** si la pala apareciera después de la lista, dejaría de ser un premio a haber
  explorado y pasaría a ser una ida y vuelta. Y si las lápidas no fueran legibles con *Look at*, el
  puzzle sería adivinar cuál cavar.

### 2. MEDIO — La pieza del anticuario / el Mad Monkey (Parte II, 11–12 pasos)

- **Objetivo:** que el anticuario de Booty Island te dé su cuarto de mapa.
- **Cadena:** (1) Sacar el carnet de la biblioteca de Phatt hablando con la bibliotecaria. (2) Usar el
  fichero para encontrar tres títulos. (3) Retirar los libros. (4) Cambiarle al gobernador Phatt, que
  duerme, su libro por *Famous Pirate Quotations*. (5) Ganar tres veces en la ruleta leyendo la señal
  de los dedos del croupier. (6) Convertir el premio en plata con el anticuario. (7) Leer las
  coordenadas del naufragio en *Great Shipwrecks*. (8) Fletar un barco con esas coordenadas.
  (9) Bajar al fondo con algo pesado y sacar el mascarón de proa. (10) Soltar el ancla para subir.
  (11) Cambiar el mascarón por la pieza de mapa.
- **Por qué funciona:** es la cadena que justifica todo el aparato de "información" del juego. La
  biblioteca no es decorado: es una **base de datos consultable** que convierte un dato en una llave,
  y el mismo carnet sirve para tres cadenas distintas. Además tiene **hitos intermedios que se sienten
  como victorias** (el carnet, la plata, las coordenadas), que es justo lo que hace tolerable una
  cadena de once pasos.
- **Qué lo haría fallar:** que la biblioteca sirviera para una sola cosa. Un sistema de consulta que
  se usa una vez es un puzzle disfrazado de sistema, y el jugador lo detecta.

### 3. RECORDADO COMO INJUSTO — La llave inglesa / *monkey wrench* (Parte II)

- **Objetivo:** cerrar la bomba que alimenta la cascada, para entrar al sótano de la cabaña.
- **Cadena:** (1) Conseguir a Jojo, el mono del bar. (2) Hipnotizarlo poniendo la **banana sobre el
  metrónomo**. (3) Agarrar al mono hipnotizado. (4) **Usar el mono con la bomba.** Funciona porque el
  mono, rígido, es literalmente una *monkey wrench*.
- **Por qué está acá:** es el ejemplo canónico de **puzzle que se resuelve en el idioma, no en el
  mundo**. La solución no es deducible desde la ficción; es deducible desde un chiste. Y ni siquiera
  desde cualquier chiste en inglés: CBR lo señala con precisión — *"most Old World English speakers
  would refer to the tool as a spanner"* 🟢. Un jugador británico no puede resolverlo por diseño, y un
  jugador hispanohablante tampoco.
- **Qué lo haría fallar (y falla):** que el juego no plante en ningún lado la expresión. Si un
  personaje dijera antes "acá haría falta una llave inglesa", el chiste seguiría siendo el mismo y el
  puzzle sería justo. **La regla: un chiste puede ser la solución, pero el chiste tiene que estar
  plantado en el juego, no en el diccionario.** Es tan reconocido como problema que en Monkey 2 Lite
  la cascada **ya está seca desde el principio** 🟢 — el propio equipo lo trató como el puzzle a
  eliminar primero.

---

## Tres líneas de diálogo ejemplares

> **Largo:** "Scream all you want, there are no police on Scabb Island."
> **Guybrush:** "Then who eats all the doughnuts and roughs up the transients?"

*Contexto: Largo lo acaba de asaltar en el puente de entrada. Guybrush contesta una amenaza con un
chiste sobre burocracia municipal.*

> **Wally:** "He didn't say what he was going to do to me!"
> **Guybrush:** "An ottoman comes to mind."

*Contexto: colgados sobre el pozo de ácido, LeChuck acaba de anunciar que hará con los huesos de
Guybrush una silla llamada "My Screaming Chair".*

> **Guybrush:** "Wow... A whole Bucket O' Mud... And it's MINE! ALL MINE!!!"

*Contexto: reacción al recoger un balde de barro del pantano. El juego se ríe de su propia economía
de inventario.*

Fuentes de las citas: [TV Tropes — Funny](https://tvtropes.org/pmwiki/pmwiki.php/Funny/MonkeyIsland2LeChucksRevenge),
[IMDb Quotes](https://www.imdb.com/title/tt0244661/quotes/).

---

## Humor

- **Densidad: alta y distribuida, no concentrada en cutscenes.** El chiste vive en tres capas
  simultáneas: (a) la respuesta de *Look at* sobre casi cualquier hotspot —el balde de barro es el
  ejemplo puro—, (b) los árboles de diálogo, donde casi siempre hay una opción que existe solo para
  ser graciosa, y (c) los gags de sistema: el cartel de "Se busca" **se actualiza con los delitos que
  vas cometiendo** 🟢, Guybrush aguanta la respiración exactamente los diez minutos que se jactó de
  aguantar y después sube, y usar el verbo *Pick up* con Kate Capsize dispara un intento de levante en
  vez de la conversación normal 🟢
  ([Legend of MI — Trivia](https://legendofmi.com/trivia/mi2/)).
- **Registro:** paródico y **meta**, con una vena de absurdo seco. Es humor que da por sentado que el
  jugador conoce las convenciones del género y de los piratas, y que juega contra ellas. La ficción
  marco lleva lo meta al nivel estructural: **Elaine audita la narración en tiempo real** y desmiente
  a Guybrush cuando exagera. El chiste más grande del juego es la forma del juego.
- **¿Se ríe con o de sus personajes?** **Con Guybrush, y a costa de Guybrush.** La diferencia es fina y
  es lo que hace que el tono no sea cruel: el juego se ríe de su vanidad, de su torpeza y de su
  fanfarronería, pero nunca lo humilla ante el jugador — el jugador **es** Guybrush y comparte el
  chiste. Con los secundarios es más filoso (Wally, Stan, Largo son caricaturas), pero incluso ahí
  el afecto es visible: Wally termina siendo un compañero de desgracia, no un blanco.

---

## Qué robarle a este juego

1. **La lista de la compra como objeto de inventario.** La Dama Vudú no dice "traeme cosas": entrega
   una **lista consultable** con cuatro renglones. Convierte cuatro objetivos paralelos en una
   interfaz. Es lo más barato y lo más efectivo de todo el juego, y es directamente portable al demo:
   si Palito o Kurt entregan una lista de items/miembros, el jugador nunca pierde el hilo.
2. **Balancear las cadenas paralelas por presupuesto de recursos, no por "dificultad".** Las cuatro
   piezas de mapa usan 10 / 9 / 9 / 10 items 🟢. Si el juego abre cuatro objetivos a la vez, que
   tengan **la misma cantidad de piezas móviles**; así ninguno se siente el "fácil" ni el "castigo".
3. **La ficción marco como sistema de retry y de fair play.** En vez de una pantalla de "has muerto",
   un narrador que interrumpe y dice "eso no pasó así". Se puede tener peligro, tensión y hasta una
   muerte en pantalla **sin romper la promesa de que no se puede perder**, y encima el mecanismo es un
   chiste. Para una comedia con un protagonista que ya está muerto una vez, esto está tirado en la
   mesa.
4. **Un sistema consultable que sirva para tres cadenas distintas.** La biblioteca de Phatt Island
   funciona porque **se reutiliza**. Un archivo, una radio, un fichero del hospital: si aparece, que
   sea la llave de tres puzzles, no de uno.
5. **El anti-patrón, que es tan útil como los patrones: el chiste que no está plantado.** La *monkey
   wrench* es la regla negativa. Un juego de comedia con barra de verbos va a tener la tentación
   permanente de resolver un puzzle con un juego de palabras. **Se puede, con una condición: que
   alguien en el juego haya dicho la palabra antes.** Y en español rioplatense la trampa es peor,
   porque el mismo objeto cambia de nombre por región.
6. **Bonus de producción: Lite no es un modo de dificultad, es un recorte.** LucasArts hizo el juego
   difícil primero y después tachó puzzles 🟢. El resultado, según quien lo jugó, es *"a decidedly
   anaemic piece"*: al sacar puzzles se van los chistes y los personajes con ellos (desaparecen
   Bernard, Kate Capsize, Rum Rogers). **Aviso directo para este proyecto: si el demo se recorta
   sacando puzzles, se lleva el humor puesto.** Recortar por escenarios completos, no por puzzles
   sueltos dentro de escenarios que quedan.

---

## Fuentes

Todas consultadas el **26 de agosto de 2026**.

**Primarias de diseño**
- Ron Gilbert — *Puzzle Dependency Charts*, Grumpy Gamer — https://grumpygamer.com/puzzle_dependency_charts/
- Comentario de los diseñadores en la Special Edition (Gilbert, Schafer, Grossman), reportado en
  Engadget — https://www.engadget.com/2010-04-26-monkey-island-2-special-edition-commentary.html

**Análisis de estructura**
- *Designing puzzles for adventure games — Analyzing Monkey Island 2 puzzle dependencies and balancing*,
  Game Developer — https://www.gamedeveloper.com/design/designing-puzzles-for-adventure-games---analyzing-monkey-island-2-puzzle-dependencies-and-balancing
- *Monkey 2 Lite Differences and Adventure Game thoughts*, Opinions Can Be Wrong —
  http://opinionscanbewrong.blogspot.com/2015/06/monkey-2-lite-differences-and-adventure.html
- *Monkey Island 2 interlude: Monkey 2 LITE!*, The Adventurers' Guild —
  https://advgamer.blogspot.com/2016/05/monkey-island-2-interlude-monkey-2-lite.html
- *Monkey Island 2: LeChuck's Revenge — Final Rating*, The Adventurers' Guild —
  https://advgamer.blogspot.com/2016/05/monkey-island-2-lechucks-revenge-final.html
- *Monkey Island 2 Is Home to One of Gaming's Most Ridiculously Unsolvable Puzzles*, CBR —
  https://www.cbr.com/hardest-puzzle-monkey-island-2/

**Guías (base de los recuentos propios)**
- Walkthrough King — https://www.walkthroughking.com/text/monkeyisland2special.aspx
- The SCUMM Bar, walkthrough — https://scummbar.com/game/monkey-island-2-lechucks-revenge/walkthrough
- The SCUMM Bar, inventario — https://scummbar.com/game/monkey-island-2-lechucks-revenge/inventory
- Legend of MI, trivia — https://legendofmi.com/trivia/mi2/

**Producción y datos generales**
- Wikipedia (EN) — https://en.wikipedia.org/wiki/Monkey_Island_2:_LeChuck's_Revenge
- GameFAQs Q&A, duración — https://gamefaqs.gamespot.com/ps3/991337-monkey-island-2-special-edition-lechucks-revenge/answers/1-how-long-does-it-take-to-beat-this-game
- TrueAchievements, guía y logro *Speed Demon* — https://www.trueachievements.com/game/Monkey-Island-2-Lechucks-Revenge/walkthrough

**Citas**
- TV Tropes, Funny — https://tvtropes.org/pmwiki/pmwiki.php/Funny/MonkeyIsland2LeChucksRevenge
- TV Tropes, ficha del juego — https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/MonkeyIsland2LeChucksRevenge
- IMDb Quotes — https://www.imdb.com/title/tt0244661/quotes/

**Consultadas sin éxito (bloqueadas)**
- HowLongToBeat, TrueAchievements/completiontime (403), Fandom Monkey Island Wiki (402), StrategyWiki (403).
  Por eso **items de inventario** quedó en 🟠 y el **total de escenarios del juego completo** en 🔴.
