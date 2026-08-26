# Sam & Max Hit the Road (1993)

| | |
|---|---|
| **id** | `sam_and_max_hit_the_road` |
| **Estudio / diseñador** | LucasArts. Diseño: Sean Clark, Michael Stemmle, Steve Purcell, Collette Michaud. Purcell es el autor del cómic original y aportó guion y supervisión editorial. Dirección: Sean Clark 🟢 |
| **Motor / sistema de interacción** | SCUMM v6 (noveno juego SCUMM) + iMUSE. **Primer LucasArts que elimina la barra de verbos desde Loom**: los verbos se comprimen en el cursor y se ciclan con clic derecho (o Tab). Inventario en subpantalla; diálogos con **iconos en vez de texto** 🟢 |
| **Modo de investigación** | **A (con internet).** `docs/referencias/juegos/` está vacío, así que todo sale de red. |

> Nota de alcance: esta ficha es de *Hit the Road*. La serie episódica de Telltale (2006–2010) es
> otro juego, con cursor de dos acciones y estructura de capítulos de ~2 h: sirve de contraste, no
> de fuente.

## Métricas

| Métrica | Valor | Marca | Fuente |
|---------|-------|-------|--------|
| Escenarios jugables | ~12 destinos en el mapa de viaje; ~25–30 pantallas contando subescenarios (Freak Show, Cone of Tragedy, Lost and Found, Cable Car, Revolving Restaurant, cámara del Vortex, habitaciones de Bumpusville…) | 🟡 recuento propio | Cruce de los walkthroughs de WalkthroughKing y The Spoiler/JustAdventure (ver Fuentes). El rango es real: las guías no coinciden en qué cuenta como pantalla |
| Puzzles totales | ~56 (rango 50–60) | 🟡 recuento propio | Conté cada obstáculo con solución distinta sobre el walkthrough de The Spoiler/JustAdventure, cruzado con WalkthroughKing. No incluye acciones de mero "recoger lo que está a la vista" |
| Puzzles por escenario | ~4,7 por destino de mapa (56 / 12); ~2 por pantalla | 🟡 derivado del recuento propio | — |
| Profundidad máxima de cadena | 7–8 pasos (cadena del Sno-Globe: globo en Gator Golf → tar + pelo de mamut + tupé → disfraz de Bigfoot → entrar a la fiesta → picahielo → doblarlo en sacacorchos en el Ball of Twine → descorchar el vino → corcho → cargar el mini-vórtice → entregar) | 🟡 recuento propio sobre el mismo walkthrough | — |
| Items de inventario | ~43 nombrados | 🟡 recuento propio | Lista de inventario del walkthrough de The Spoiler/JustAdventure |
| Verbos | **5 cursores**: caminar, mirar, manos (usar/agarrar), hablar y **Max**. Si no hay item seleccionado, el hueco de inventario lo ocupa el cursor Max | 🟢 | Wikipedia + manual/reseñas (ver Fuentes). El nº exacto está bien atestiguado; el naming varía según fuente |
| Duración media de partida | Primera partida: ~5–8 h. **La cifra de "90 minutos" que circula es de rejugada, no de primera vuelta** | 🟠 estimado — derivado de ~56 puzzles a 5–8 min/puzzle. **No encontré un HowLongToBeat citable**: tomarlo como orden de magnitud | — |
| Dead ends posibles | **0** | 🟢 | Wikipedia: "as with the majority of LucasArts adventure games… the player characters cannot die or reach a complete dead-end" |
| Muertes del protagonista | **0** | 🟢 | Ídem |

**Datos que no conseguí y que marcaría 🔴:** número de hotspots, número de líneas de diálogo,
tamaño del guion, presupuesto, unidades vendidas (Purcell dijo en 2000 que fue rentable "by most
standards", sin cifra), y tamaño exacto del equipo. Producción: luz verde en 1992, ~8 meses de
desarrollo, salida en noviembre de 1993 🟢.

## Reparto por tipo de puzzle

Reparto sobre mi recuento de ~56 puzzles. **Todos los porcentajes son 🟠 estimados** derivados de
clasificar a mano cada paso del walkthrough; la clasificación es discutible en los casos mixtos.

| Tipo | Aprox. % | Marca |
|------|----------|-------|
| Uso / combinación de inventario | ~55 % | 🟠 |
| Diálogo como llave | ~12 % (Shuv-Oohl, el tragafuegos, el portero del Savage Jungle Inn, Doug el topo) | 🟠 |
| Observación del escenario | ~8 % (barba del rey en el Tunnel of Love, cabo suelto del ovillo visto desde el restaurante giratorio) | 🟠 |
| Secuencia o timing | ~10 % (los peces del driving range, el droide de limpieza, el bungee del tar) | 🟠 |
| Información (código, contraseña) | ~5 % (colores de las puertas del Vortex, marcador de Gator Golf) | 🟠 |
| Mecánico / minijuego | ~10 % (Wak-a-Rat obligatorio, imanes del Vortex, VR del dragón, Cone of Tragedy) | 🟠 |

**Lectura:** el juego es notoriamente pesado en inventario. El Digital Antiquarian lo dice sin
anestesia: muchos puzzles piden un enfoque de *"use everything on everything else"*, fiel al
espíritu anárquico del cómic pero discutible como diseño de aventura. El humor es lo que sostiene
ese peso.

## Estructura

- **Cómo se divide.** No hay actos declarados ni capítulos. Hay **tres macrofases de facto**:
  (1) **oficina + carnaval Kushman**, tramo cerrado y tutorializante donde se pierde a Bruno y
  Trixie (~14 puzzles 🟡); (2) **carretera abierta**, el grueso del juego, con destinos que se van
  desbloqueando en el mapa (~35 puzzles 🟡); (3) **cierre**: fiesta de Bigfoot, hot tub y captura
  del vórtice (~7 puzzles 🟡).
- **Apertura.** Muy corta: **2–3 puzzles** hasta el objetivo claro. En la oficina agarrás dinero y
  luz negra y le sacás las órdenes al gato usando a Max; el Comisario da el caso y el juego te
  manda al carnaval. El mundo se explica en la primera escena del coche, que es sobre todo
  comedia. **El carnaval funciona de tutorial encubierto**: enseña los cinco cursores, el uso de
  Max como verbo, el minijuego y la mecánica de canje (ticket → objeto).
- **¿Paralelo o lineal?** **Estructura de estrella, no de árbol.** El mapa de EE.UU. es un hub: se
  viaja en el DeSoto Adventurer del 60 y los destinos aparecen al desbloquearse por trama 🟢. Con
  la carretera abierta suele haber **3–5 objetivos vivos a la vez** (pelo de bigfoot, anillo del
  humor, componentes del disfraz, Sno-Globe) 🟠. Pero el desbloqueo por trama mantiene el grafo
  controlado: es paralelismo dentro de una ventana, no libertad total. **El mapa es el
  gatekeeper**: en lugar de cerrar puertas, el juego simplemente no dibuja el destino todavía.
- **Sistema de pistas.** **No hay sistema de pistas in-game** 🟢 (no encontré ninguno documentado).
  La ayuda es diegética y viene por dos canales: **Max comenta** cuando te trabás, y los **NPC de
  cada parada repiten su necesidad** al volver a hablarles. La única red de seguridad formal es la
  línea de pistas telefónica de la época, fuera del juego.
- **Fair play.** **No se puede morir y no se puede quedar bloqueado** 🟢, doctrina LucasArts
  aplicada íntegra. Tampoco hay pixel hunting: los objetos relevantes están claramente marcados
  según las reseñas. **La crítica de fair play que sí le cae** es otra: el Digital Antiquarian
  señala una *"fake difficulty"* nacida de la propia interfaz sin barra de verbos — hay escenas
  que exigen clickear un punto vertical preciso para avanzar, lo que ocasionalmente obliga a
  walkthrough. Es decir: el juego es justo en su lógica y a veces injusto en su superficie
  de clic.

## Tres puzzles ejemplares

### Fácil — Las órdenes del gato (oficina, primer minuto)

- **Objetivo:** conseguir las órdenes de asignación para que empiece el caso.
- **Cadena:** entrar a la oficina → ver al gato sobre el papel → ciclar al cursor **Max** → usar
  Max sobre el gato → Max lo espanta → recoger las órdenes.
- **Por qué funciona:** es un puzzle de un solo paso cuya única función es **enseñar el verbo
  raro**. Max no es un item ni un segundo personaje jugable: es un verbo con personalidad propia.
  El Digital Antiquarian lo llama una elección brillante — Max se mantiene cómicamente
  impredecible pese a estar bajo control del jugador, a diferencia del cambio de personaje de
  *Maniac Mansion*. Ponerlo en el minuto uno con coste cero es diseño de tutorial de manual.
- **Qué lo haría fallar:** si el cursor Max estuviera enterrado en el ciclo, o si el primer uso de
  Max fuera opcional. Al hacerlo obligatorio e inmediato, garantizan que nadie llegue a la hora
  tres sin haber descubierto el verbo estrella.

### Medio — El anillo del humor dentro del ovillo (Ball of Twine + Gator Golf + Mystery Vortex)

- **Objetivo:** Shuv-Oohl, en el Mystery Vortex, pide un anillo del humor. Está incrustado en el
  World's Largest Ball of Twine, fuera de alcance.
- **Cadena:** en Gator Golf, recoger el **recogepelotas extensible** → en el carnaval, canjear el
  ticket del Cone of Tragedy por el **imán de heladera** en Objetos Perdidos → usar a Max sobre el
  **cabo suelto del ovillo** (visto antes desde el restaurante giratorio) para obtener **91 yardas
  de cordel** → combinar imán + cordel + recogepelotas en un **alcanzador magnético** → usarlo
  sobre el ovillo → anillo → dárselo a Shuv-Oohl.
- **Por qué funciona:** es la cadena canónica del juego. Las tres piezas vienen de **tres
  destinos distintos**, ninguna es un item de un solo uso obvio, y la herramienta resultante se
  arma con lógica física legible (imán + cuerda + palo = pescar algo metálico a distancia). Además
  cierra un bucle largo: el cabo suelto se *ve* mucho antes de poder usarse.
- **Qué lo haría fallar:** si el imán y el cordel no se hubieran presentado como objetos con
  presencia propia (el ovillo es un monumento entero; el imán se gana en un minijuego), el jugador
  leería la combinación como arbitraria. **La regla implícita: una herramienta compuesta sólo es
  justa si cada componente tuvo su propia escena.**

### Recordado como brillante — Los peces del driving range (Gator Golf)

- **Objetivo:** cruzar el campo de golf, plagado de caimanes, para llegar al otro lado y recuperar
  a Max.
- **Cadena:** en World of Fish, conseguir el **balde de peces** → en Gator Golf, **cambiar el balde
  de pelotas de golf por el de peces** → golpear los peces con el palo hacia el campo → los
  caimanes se abalanzan sobre cada pez y se quedan quietos → **colocar los peces de modo que los
  caimanes formen una hilera de piedras vivientes** → cruzar caminando sobre ellos.
- **Por qué funciona:** el Digital Antiquarian lo llama *"both intellectually stimulating and
  absolutely hilarious"*, y esa doble condición es la clave. **El chiste y la solución son la misma
  cosa**: no hay una parte "puzzle" y una parte "gag" pegada encima. Es además un puzzle
  *espacial* — no basta con tener la idea, hay que ejecutarla apuntando — lo que le da al jugador
  una segunda dosis de agencia. Y la lógica es 100% deducible del mundo: los caimanes comen
  pescado, uno golpea pelotas en un driving range.
- **Qué lo haría fallar:** si los caimanes no se hubieran mostrado antes comiendo, o si el juego
  no aceptara el swap de baldes con una animación satisfactoria. También falla si el margen de
  puntería es demasiado estrecho: el puzzle es de idea, no de destreza, y castigar la ejecución
  arruinaría el remate del chiste.

## Tres líneas de diálogo ejemplares

> **Sam:** *"Looks to me like we've got a marginally volatile hostage situation here, Max."*
>
> Primera línea del juego, en un secuestro. El registro se declara en un renglón: burocracia
> policial aplicada a un desastre absurdo, con "marginally" haciendo todo el trabajo.

> **Max:** *"Mind if I drive?"* — **Sam:** *"Not if you don't mind me clawing at the dash and
> shrieking like a cheerleader."*
>
> En el DeSoto, al arrancar el viaje. Sam nunca dice "no": responde describiendo su propio pánico
> con dignidad intacta. Es la fórmula del dúo en dos líneas.

> **Sam:** *"I can't pick that up. No really, I can't pick that up. Are you dense? I can't pick
> that up! Read my lips — I… CAN'T… PICK… THAT… UP."*
>
> **Respuesta escalonada al fracaso.** No es un diálogo de trama: es lo que pasa si insistís en
> agarrar un elemento de fondo. Si seguís, Max acota que le rompiste el espíritu a Sam con tus
> estúpidos intentos de levantar ese objeto tonto.

## Humor

- **Densidad.** **Máxima, y repartida hacia abajo.** Este es el punto por el que el juego está en
  esta lista. El chiste no vive en las cutscenes: vive en **cada hotspot**. Las reseñas coinciden
  en que *"everything is worth clicking, and even the most fruitless actions are rewarding"* —
  o sea, **la acción fallida también paga**. Tres capas distintas:
  1. **Descripción de objeto** (mirar): un gag por hotspot, incluido el decorado inútil.
  2. **Acción imposible**: la respuesta de fracaso está escrita, y **escala si insistís** (la
     escalera del "I can't pick that up", rematada por Max rompiendo la cuarta pared).
  3. **Comentario de Max**: segunda voz que reacciona a lo que hace el jugador, no sólo a la
     trama. Max convierte cualquier clic en un dueto.
  Añadido: los árboles de diálogo tienen **más ramas de las que hacen falta**, con rejugabilidad
  explícita para encontrar chistes que te perdiste. Y la decisión de Stemmle de poner **iconos en
  vez de texto en el menú de diálogo** existe por una razón de comedia pura: *"nothing would kill
  a joke worse than reading it before you hear it."* 🟢
- **Registro.** Absurdo violento sobre base de **ironía seca**. Sam es la voz culta, perifrástica,
  de sintaxis policial; Max es el no-sequitur psicótico. La sátira apunta a la **Americana de
  ruta**: trampas turísticas, museos de nada, celebridades de segunda. Hay parodia, meta y algo
  de grueso, pero la marca de la casa es el **contraste de registro entre los dos**: cuanto más
  formal habla Sam, peor es lo que está describiendo. El Digital Antiquarian lo ubica en un
  cinismo posmoderno que **reconoce su propia artificialidad de ficción en vez de defenderla con
  nerviosismo**.
- **¿Se ríe con o de sus personajes?** **Con Sam y Max, siempre.** Los protagonistas son cómplices
  del jugador y nunca el blanco: son competentes a su manera y el juego los quiere. **De todos los
  demás, sin piedad** — Conroy Bumpus, los dueños de trampas turísticas, los fenómenos de feria.
  Pero incluso ahí el desprecio es afectuoso: el juego ama la basura cultural que satiriza.

## Qué robarle a este juego

1. **Escribí la respuesta de fracaso, y escalala.** El mayor retorno por palabra escrita del juego
   no está en la trama: está en lo que dice el protagonista cuando el jugador intenta algo
   imposible. Regla concreta: **tres respuestas distintas por acción inválida, cada una más
   irritada que la anterior, y una cuarta donde el compañero comenta al jugador.** Cuesta párrafos,
   no arte, y convierte el atascarse en contenido en vez de castigo.
2. **Un compañero-verbo.** Max no es item ni personaje jugable: **es un verbo con opinión**. Un
   sexto cursor "usar a X" da (a) una salida de comedia sobre cualquier hotspot, (b) un canal de
   pistas diegético gratis, y (c) una llave de puzzle reservada para momentos concretos. Lo mejor:
   **el chiste de usarlo sobre algo irrelevante es contenido, no ruido**. Enseñalo en el primer
   puzzle, con coste cero, como hace la escena del gato.
3. **El mapa como gatekeeper, no la puerta cerrada.** En vez de bloquear con "está cerrado con
   llave", **no dibujes el destino hasta que esté listo**. Da sensación de mundo abierto con un
   grafo de dependencias tan controlado como el de un pasillo, y evita que el jugador pierda
   tiempo en zonas todavía inertes. Para el demo: 3–4 destinos, el cuarto apareciendo a mitad.
4. **El chiste y la solución tienen que ser el mismo objeto.** El driving range de peces es el
   patrón: cuando la respuesta correcta *es* el remate, el jugador se siente cómplice del guion en
   vez de espectador. Contra-test para el diseñador de puzzles: **si podés contar la solución sin
   que dé risa, el puzzle todavía no está terminado.**
5. **Iconos, no texto, en el menú de diálogo.** Regla de Stemmle: leer el chiste antes de oírlo lo
   mata. Si el diálogo es humorístico y va doblado o animado, la opción se muestra como intención
   (icono o resumen de 2–3 palabras), no como la línea completa. **Barato de implementar,
   transforma el timing de toda la comedia.**
6. *(bonus)* **Sobreescribí los árboles de diálogo.** Más ramas de las necesarias, ninguna
   penalizada. Es lo que produce el "vale la pena clickear todo" que sostiene un juego con 55 %
   de puzzles de inventario.

## Fuentes

Todas consultadas el **2026-08-26**.

| Fuente | Para qué se usó |
|---|---|
| [Wikipedia — Sam & Max Hit the Road](https://en.wikipedia.org/wiki/Sam_%26_Max_Hit_the_Road) | Año, diseñadores, motor SCUMM v6 + iMUSE, interfaz de cursor cíclico, ~8 meses de desarrollo desde 1992, mapa de viaje y minijuegos, cita de Stemmle sobre iconos de diálogo, ausencia de muertes y dead ends, recepción (84 % GameRankings) |
| [The Digital Antiquarian — "Sam and Max Hit the Road" (2019)](https://www.filfre.net/2019/06/sam-and-max-hit-the-road/) | Análisis de diseño: Max como verbo, "use everything on everything else", elogio del puzzle de Gator Golf, crítica de la *fake difficulty* de la interfaz sin barra de verbos, lectura del humor |
| [WalkthroughKing — Sam and Max Hit the Road](https://www.walkthroughking.com/text/samandmaxhittheroad.aspx) | Recuento de escenarios y puzzles (guía 1 de 2) |
| [JustAdventure — Sam & Max Hit the Road walkthrough](https://www.justadventure.com/walkthrough/sam-max-hit-the-road-cheats/) (antes `the-spoiler.com`) | Recuento de escenarios y puzzles, lista de inventario (guía 2 de 2) |
| [MobyGames — Sam & Max: Hit the Road](https://www.mobygames.com/game/745/sam-max-hit-the-road/) y sus reseñas de usuario | Densidad de humor por hotspot, escalera del "I can't pick that up", ausencia de pixel hunting, rejugabilidad de los árboles de diálogo |
| [mixnmojo — LucasArts' Secret History #9](https://mixnmojo.com/features/sitefeatures/LucasArts-Secret-History-9-Sam-and-Max-Hit-the-Road) | Contexto de producción y recepción *(la página no cargó de forma fiable; se usó sólo lo confirmado por otras fuentes)* |
| [GameFAQs — guías de Sam & Max Hit the Road](https://gamefaqs.gamespot.com/pc/562679-sam-and-max-hit-the-road/faqs) | Contraste de la lista de destinos |

**Advertencia de calidad de fuentes.** Descarté una lista de "quotes" agregada
(needsomefun.net) porque mezcla líneas de la serie episódica de Telltale con las de *Hit the
Road*. Las tres citas de esta ficha son las que aparecen atribuidas de forma consistente en
varias fuentes independientes; aun así, **no las verifiqué contra el juego ejecutándose**, así que
tratalas como 🟠 en cuanto a puntuación exacta.
