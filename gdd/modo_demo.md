# MODO DEMO — versión reducida para fundraising

> 📗 **CORTE OFICIAL DE LA DEMO (autor, 2026-11-30):** La demo abarca **Intro + BAR 27 → Morgue del Penna → Felipe Solá (Casa de los padres, Estación de servicio y Lo de Jim, incluyendo despertar a Papá Cristian con el tango y conseguir el gasoil) → Iglesia de López Lecube (`esc_iglesia_lopez_lecube`)**, y **corta exactamente cuando Cristian toca de forma correcta las notas de *Por una cabeza* en el órgano (`pz_el_organo`) y se abre la puerta secreta**. Este recorte ya demuestra el loop central del juego (despertar a un amnésico con música real) y cierra en un *cliffhanger* musical. La Tapera, La Sede y el Cementerio quedan para el juego completo tras el corte de la demo *(las menciones de abajo a cerrar en la tumba de Axel corresponden a las rondas históricas R8–R10)*.
>
> 📗 **Cómo es el cierre (autor, 2026-12-01):** a la partitura numerada de *Por una cabeza* le faltan las últimas 2 o 3 notas; se sacan probando sin penalidad, de oído o comparando con la preescucha del MP3, con pistas de Wipi. En la alternativa 1 aprobada, Cristian acciona el fuelle con el pie al usar el órgano y el jugador completa el remate con ayuda sonora o visual. Al acertar, acorde triunfal, se abre la entrada secreta a La Tapera con luz cálida, guitarra eléctrica lejana y corte a negro: «TO BE CONTINUED — #SAVETHEMUSIC» + Wishlist/Kickstarter. Detalle en `gdd/walkthroughs/felipe_sola_v1.md` sección 4.
>
> ⚫ **2026-11-14: Maira está descartada** (la batería de La Babosa es Jim) y **el bajista es Axel**.
> Todo lo que este documento dice de Maira es histórico. La demo vigente (`morgue_v4.md`) ya no la
> usaba desde la R21.
>
> **Qué es.** Un recorte jugable del primer acto, pensado para conseguir financiación y terminar
> el juego completo. **No es "los primeros 40 minutos"**: es una máquina de demostrar.
>
> **Alcance (R8, reordenado en R10):** desde la intro hasta **la tumba de Axel en el cementerio
> de Felipe Solá**. **Sin conversión de ningún miembro de la banda.**
>
> 🔴 **La morgue se rediseñó en R18-R21** (`gdd/walkthroughs/morgue_v4.md`, 📗 canon) y se le
> agregó el escenario `esc_playon_penna`: el demo pasa de 9 a **10 escenarios**. La sección
> "Nudo — la morgue del Penna" de abajo y las "Decisiones del autor (R9)" de la sección 5
> describen la versión *anterior* a ese rediseño — se conservan como registro, no como diseño
> vigente. Los conteos de escenarios/puzzles de este documento no están recalculados contra el
> rediseño.

## 1. Qué tiene que probar

| # | Tiene que probar | Cómo lo prueba en este recorte |
|---|------------------|-------------------------------|
| 1 | El mundo es original | La intro animada y MELO. Se entiende en 90 segundos |
| 2 | Los puzzles son buenos | El escape del Penna y el viaje a Felipe Solá |
| 3 | El arte es un producto | Nueve escenarios terminados, no bocetos |
| 4 | El humor funciona | El cielo burocrático, El Cabeza, el camillero de la morgue |
| 5 | El pipeline técnico existe | Corre en Unity + Adventure Creator de punta a punta |

⚠️ **Lo que este recorte NO prueba: el loop central del juego.** No hay conversión de un amnésico,
así que el que financia no ve la mecánica que sostiene el resto de la partida.

**Mitigación (sin costo, con canon existente):**
- **Maira baja a la morgue** 📗 a firmar el papeleo del difunto. Tocho, ya lúcido, **la reconoce; ella no lo reconoce a él.** Esa
  escena muestra **el problema que el loop resuelve** sin resolverlo.
- **Palito enuncia la mecánica** 📗 y entrega el **MP4** y los instrumentos: el demo termina
  *equipado* para el loop. 🟡 **MP4 y MP3 son el mismo aparato** (`item_mp3`, ver `CLAUDE.md`) y Cristian lo tiene desde el arranque: falta decidir qué entrega Palito en su lugar (¿la primera canción?).
- El demo no demuestra el juego: lo **plantea y te equipa**. Es una promesa legible, pero conviene
  que el material de fundraising (el pitch escrito, no el demo) explique el loop con claridad.

## 2. Sinopsis del demo

> Ruta reordenada en **R10**. La fuente de verdad de los puzzles es `gdd/demo_puzzles.md` —
> **salvo la morgue y el playón, donde la fuente de verdad es `gdd/walkthroughs/morgue_v4.md`**
> (R18-R21) —; la de ids y relaciones, `gdd/entidades.json` → `gdd/RELACIONES.md`.

### Planteamiento — la intro (cinemática, 60–90 s)

7:30 de la mañana. El teléfono se activa: *"Buen día CRISTIAN, esta es tu selección para hoy"* 📗.
**Cristian Gutiérrez**, 44 años, desayuna cereales mirando la TV, donde **Kelin Duma** anuncia que
el mes que viene hará su debut en vivo para todo el mundo 📗. Sale con los auriculares y la cabeza
gacha.

En una calle de Bahía Blanca la **policía del arte** saca instrumentos confiscados de un edificio 📗
*(el hombre en camisa de fuerza del guion queda afuera de la cinemática; decisión del autor, 2026-09-30)*. Cargan un piano en una combi, en lo alto
de una calle empinada; se les escapa de la rampa y baja rodando hasta chocarlo de atrás. *(2026-09-30,
antes caía de un piso alto.)*

Despierta en el **cielo de las muertes prematuras** y lo recorre como turista: el **Salón de los Decapitados**, con su promotor que sostiene
su propia cabeza *(2026-10-01: reemplaza al Centro Celestial Automovilístico del guion; decisión del autor)*, *"lo nuevo de Van Gogh"*, **Poe** recitando 📗. Al final de la cuadra, un bar sucio y
sin luz: *"No me atrevería a entrar ahí"* 📗. Mientras escucha a Poe, **el captador del BAR 27** lo
noquea y lo embolsa; se despierta adentro del bar y Kurt le saca la bolsa. *(Estructura de la
cinemática en `output/cinematicas/cin_intro_cielo.md`.)*

### El trato — `esc_bar_27`, estado 0

**Kurt** le quita la capucha y le cuenta la verdad sin adornarla. Hubo un día —**el Evento**— en que
se encendieron las antenas y el mundo olvidó la música real, toda, de cualquier género. Hoy solo
suena lo que genera un modelo de IA —música de plástico, sin alma—, que monopolizó las radios, las
redes y las plataformas, y la cara de eso es Kelin Duma. *(Lo que se salva es la música:
#SAVETHEMUSIC · #SAVETHEROCKANDROLL.)* Y ellos, los cinco muertos del
bar, llevan seis meses sin cobrar una regalía desde el Evento: se están apagando —Brian Jones ya se transparenta— y
el bar cierra.

La oferta es transparente y egoísta: volvés a vivir, reunís tu banda, grabás LA CANCIÓN, y ellos
vuelven a cobrar. Plazo: el debut de Kelin. Si falla, lo reubican en **el cielo de los oficinistas**.

Acá **recupera toda su memoria de golpe** 📗. Se va con la **servilleta** del bar: la misión, el
nombre de **Palito**, y *"cerca de la iglesia de López Lecube"*.

> 📗 **Actualizado (autor, 2026-11-14):** la servilleta dice que **en la casa de sus papás en Felipe
> Solá está Wipi, que no fue afectado por el Evento y es el único que puede ayudarlo a encontrar la
> tapera.** Es el motivo del viaje a Felipe Solá. **Nombra solo a Wipi**: Palito y López Lecube ya no
> están escritos ahí. Ver `gdd/personajes/npc_wip.md`.


### Nudo — la morgue del Penna

> 🔴 **SUPERADO (R18-R21).** Ver `gdd/walkthroughs/morgue_v4.md`, canon. En la versión vigente
> Tocho despierta **desnudo** (no con el traje puesto) y vestirse es el primer puzzle
> (`pz_la_ropa`); Maira **no** baja a firmar; no hay cambio de etiqueta ni se corta el térmico.

Una ilustración fija de él volviendo en sí, y la escena jugable arranca con Tocho **ya de pie** al
lado de la camilla, con **su propio traje roto** —nunca lo internaron como paciente, así que nadie
lo cambió de ropa— y una **etiqueta de óbito en el dedo del pie** que dice CRISTIAN GUTIÉRREZ.

En el escritorio, la planilla: *"8:10 — Juan Pérez — destino Felipe Solá, con parada en López Lecube
a cargar combustible"*. **Intercambia las etiquetas** con el cuerpo de al lado y se disculpa antes de
hacerlo. Consigue zapatos —a Felipe Solá no se llega en patas— y para moverse sin que vuelva el
camillero **corta el térmico**: se apaga la refrigeración y se apaga la radio, y en este mundo
**nadie escuchó silencio en diez años**. Se mete un rato en la gaveta refrigerada, porque taparse no
alcanza: está tibio.

Y ahí está **Maira Menduca**, la baterista de La Babosa, que baja a firmar el papeleo del difunto.
**Él la reconoce. Ella no lo reconoce a él.** Ese es el golpe del demo.

### El viaje — la ambulancia y López Lecube

Interior mínimo, Tocho haciéndose el muerto mientras los camilleros hablan adelante, y esa charla es
toda la exposición del mundo. Paran a cargar combustible y se baja.

**Y eso arma el gag largo:** el óbito iba a enterrarse en Felipe Solá, así que los camilleros van a
llegar al cementerio **sin cuerpo**.

> ⚫ *Histórico (autor, 2026-12-01): el órgano no es la puerta al BAR 27; abre la entrada secreta a La Tapera (`pz_el_organo`). El párrafo que sigue es de R10.*

En **la iglesia de López Lecube**, sola en medio del campo, hay un órgano y una **tablilla de
himnos** — el tablero con los números de canciones que nadie puede recordar. Al tocar la secuencia
entiende qué es ese órgano: **la puerta al BAR 27**. Lo prueba, ve que funciona, y decide que
todavía no tiene sentido volver.

### El arsenal — la tapera

Del techo del alero cuelga **una púa**. Un desconocido tira de la cuerda una vez; un músico contesta
el patrón que Palito golpea desde adentro. Tres preguntas después —y las respuestas están en lo que
el jugador ya vio— Palito aprieta el botón y **se abre la pared secreta**: guitarras, bajos,
amplificadores, baterías, discos, revistas, remeras.

**Acá pasa la transformación visual.** Lo viste con sus propias remeras 📗: entra con el traje
destruido y manchado de sangre del piano y **sale vestido de rockero** *(2026-11-29, autor: cambia la ropa, no la voz; Cristian mantiene un solo tono desde que recuperó la memoria en el BAR 27)*. Le da el **MP4 con una sola canción**, y
**suena el primer rock del juego**.

Y le presta **la vieja camioneta de La Babosa**, que tiene pintado en la puerta el nombre que le puso
Axel: **KELIN DUMA**. Tocho lo comenta al pasar y no significa nada.

### El pueblo — Felipe Solá

En **La Sede** está **El Cabeza**, que ubica a la gente por la familia y nunca por el nombre. Con
"Kirchof" en la mano suelta todo: *"El pibe de los Kirchof. Sí. Se murió, eh. Andá al cementerio."*

En **la casa de sus padres**, un estuche con candado numérico cuyo código es una **tablatura** en un
póster. Adentro, su **Gibson Les Paul** — los instrumentos de Palito son de otros; esta es la suya. Y
el riff de la tab pertenece a una canción llamada **"No estoy muerto"**.

### Desenlace — el cementerio

Los dos camilleros están ahí buscando el cuerpo que se les perdió, discutiendo de quién es la culpa.
La tumba de Axel es **la única impecable**: mármol limpio, flores frescas, y nadie sabe quién paga.

Debajo del nombre, un verso. *"Esa frase me suena."* Con el disco del inventario resulta ser de
**"No estoy muerto"** — el mismo título del candado, una escena antes. Lo lee como un gesto lindo de
alguien que quería a la banda, cierra con *"Nirvana eran tres. Arreglate."* y sigue.

**Corte a negro. El verso en pantalla. Título.**

## 3. Estructura

| # | Escena | Escenario | Puzzles |
|---|--------|-----------|---------|
| 0 | Intro | cinemática | — |
| 1 | El trato | `esc_bar_27` (estado 0) | 1 |
| 2 | El escape | `esc_morgue_penna` (+ `esc_playon_penna`, R21)* | 6* |
| 3 | El traslado | `esc_ambulancia` | 2 |
| 4 | El portal | `esc_lopez_lecube` · `esc_iglesia_lopez_lecube` | 2 |
| 5 | El arsenal | `esc_la_tapera` | 4 |
| 6 | El pueblo | `esc_la_sede` | 2 |
| 7 | La casa | `esc_casa_infancia` | 2 |
| 8 | La tumba | `esc_cementerio_felipe_sola` | 2 |
| | **Total** | **9 escenarios** (10 con `esc_playon_penna`)* | **21*** |

**\* fila y total sin recalcular tras R18-R21:** ver `gdd/walkthroughs/morgue_v4.md` para el
desglose real de esa fila (4 nodos, 2 escenarios).

**Tres de los nueve comparten kit de arte de pueblo** (La Sede, la casa, el cementerio) y la
ambulancia es un interior mínimo: coste real ≈ 7 escenarios. A 2 días por fondo (dato de *Day of the
Tentacle*), son **≈18 días solo de arte de fondo**.

**Personajes:** Tocho · Kurt · el captador · ~~Maira~~ ⚫ · el camillero · los dos camilleros del traslado · Palito · El Cabeza · MELO (solo voz) · Kelin Duma (solo en pantallas).
**Solo Tocho necesita walk cycle** (Maira se descartó el 2026-11-14).

## 4. La intro — decisión del autor: **cinemática animada** 🟢

**Reencuadre que la justifica:** no es un asset del juego, **es el video de fundraising**. Se paga
la pieza con la que se pide la plata y el intro queda de regalo.

**Dos condiciones no negociables:**
- **60 a 90 segundos.** El guion de `Inicio.pdf` completo es mucho más largo: hay que comprimirlo.
- **El plano que se paga es el piano.** Todo lo demás puede resolverse con economía.

🟡 Estructura sugerida: la mañana con MELO (20 s) · la calle y los instrumentos confiscados (15 s) ·
**el piano cayendo** (10 s) · el cielo, con el Salón de los Decapitados y Van Gogh de fondo (25 s) · el palazo, la bolsa,
negro (10 s).

## 5. El escape del Penna — en diseño

> 🔴 **SUPERADO (R18-R21).** Las "Decisiones del autor (R9)" de abajo — despierta ya vestido, sin
> bata — quedaron revertidas por `gdd/walkthroughs/morgue_v4.md` (canon): despierta desnudo y
> vestirse es el puzzle `pz_la_ropa`. Se conserva esta sección como registro de la decisión
> anterior y de por qué se tomó.

Es el **puzzle tutorial**: enseña mirar, hablar, agarrar, usar y combinar. Y establece el mundo.

### Restricción de producción 🟢 (R9)

> **Presupuesto bajo: toda animación de un solo uso hay que eliminarla o justificarla.**
> Regla general: **cada escena empieza y termina con el personaje en su pose neutra de pie.** Lo que
> pasa en el corte no se paga.

**Decisiones del autor (R9):**

- 🟢 **No hay animación de levantarse.** El despertar se resuelve con **una ilustración fija** —él
  volviendo en sí, horizontal: la cara, o el plano de la etiqueta del pie con la sábana— y corte. La
  escena jugable **hace fade in con Tocho ya de pie**.
  - Es gramática de historieta: se da el antes y el después y el jugador rellena el medio gratis. Lo
    que ahorra la animación no es evitar que esté acostado, es **no mostrar nunca la transición en
    movimiento**.
  - 🟡 Esa ilustración es **arte promocional listo**: un plano de una etiqueta de morgue con el
    nombre "Cristian" es una imagen de campaña.
- 🟢 **Despierta con su propio traje de oficina, roto y sucio del piano. Sin bata.**
  - **Justificación diegética:** si oficialmente está muerto, **nunca lo internaron como paciente,
    así que nadie lo cambió de ropa.**
  - **Ahorro:** elimina un set de sprites completo. El demo pasa de **tres vestuarios a dos** —
    traje arruinado y rockero. Y sacarse un traje destruido en Felipe Solá pega más que sacarse un
    camisolín.

### Punto de partida

Acaba de morir y volver. Tiene **su traje roto**, ni plata ni teléfono, y una etiqueta de difunto.

🟡 **El nudo — el chiste burocrático a los dos lados de la muerte.** En el cielo hay expedientes y
papeleo 🟢; **en el Penna también.** Murió de verdad, así que **su ficha dice fallecido**, y no se le
puede dar el alta porque a un muerto no se le da el alta. Rima con el expediente del más allá sin
explicarlo.

🔴 **Sin decidir: dónde arranca exactamente.**
- **La morgue** — más props y más chistes, la etiqueta como primer objeto, y no hay que explicar que
  está registrado muerto porque **despierta tratado como tal**. Maira baja a firmar el papeleo del
  difunto, así que **se conserva el beat** de que ella no lo reconoce. Y el gag sale mejor: parado
  mirando la camilla de la que se bajó, con la sábana a los pies y los pies de otro asomando al lado.
- **Terapia intensiva** 📗 — respeta el material al pie de la letra.
- **El pasillo** — lo más barato, con la terapia intensiva detrás de un vidrio.

De ahí salen los obstáculos naturales:
- **Sus efectos personales**, archivados con los de un difunto. Ir a buscar tus propias cosas al
  cajón de un muerto es una escena de aventura gráfica perfecta.
- **Maira no lo deja salir** sin alta. Primer obstáculo y primera aliada.
- 🟡 **Plant gratis:** Maira usa las baquetas de lapicera sin darse cuenta (`npc_maira.md` sección 5). El
  jugador lo ve y no significa nada — hasta el juego completo.

## 6. El viaje — decisión del autor: **es la columna del demo** 🟢

**El problema:** ¿cómo llega un tipo en bata, sin plata y recién resucitado, de **Bahía Blanca** a
**Felipe Solá**? Es distancia real y no está resuelto en ningún documento.

🟢 **El vehículo es el traslado de óbito** (R10). La planilla de la morgue anuncia la salida de
las 8:10 con el cuerpo de Juan Pérez rumbo a Felipe Solá, con parada en López Lecube a cargar
combustible. Tocho se cambia la etiqueta, ocupa el lugar del cuerpo y **se va por donde salen los
muertos**.

Por qué funciona:
- **Reusa la morgue**, que ya está construida: el tramo más largo del demo no cuesta escenarios nuevos.
- **Obliga a resolver identidad, zapatos y temperatura**, que es exactamente lo que el jugador ya quería.
- **Involucra a Maira**, que baja a firmar el papeleo del difunto.
- Y **arma el gag largo del demo**: los camilleros llegan al cementerio sin cuerpo.

🟡 Alternativas descartables si esa no cuaja: el camión de la policía del arte · un tren de carga ·
conseguir plata para un colectivo (pide una terminal, o sea un escenario más).

## 7. El cierre 🟢

Decisión del autor: **termina en la tapera, y la lápida es la última imagen.**

Orden de producción: el cementerio **se juega antes** (escena 6, en el bloque de Felipe Solá), y
después de la pared secreta de la tapera el demo **corta a negro y muestra el epitafio** — el verso
de *"No estoy muerto"* — y el título.

- La pared secreta abriéndose es **el plano más vendedor** del primer acto: espectáculo y promesa.
- El epitafio sobre negro **recontextualiza** algo que el jugador ya jugó. Es el anzuelo, y no
  cuesta un asset nuevo.
- 🟡 La forma más barata y más potente del cierre es **solo el texto del epitafio sobre negro**, sin
  volver a dibujar el cementerio.

## 8. Puzzle de entrada a la tapera 🟡

📗 Palito reconoce a Tocho como **no-amnésico por la púa colgada del techo**. Leído como prueba de
identidad, es el **último puzzle del demo y el mejor**: la puerta se abre para quien **reconoce un
objeto que solo un músico reconocería**. Un amnésico ve un adorno.

🟡 Y ata el pueblo con la tapera: la púa puede salir de la **Gibson en la casa de la infancia**, lo
que convierte la escena 4 en el requisito de la escena 7.

## 9. Lo que el demo obliga a decidir ahora

| Prioridad | Decisión | Por qué el demo la arrastra |
|-----------|----------|----------------------------|
| 🔥🔥 | **La guía de arte** (`la Guía de arte` de la idea, en rojo desde R1) | Ya no es un bloque pendiente: **es el blocker**. Sin ella no se produce un solo escenario de los seis |
| 🔥🔥 | **¿Los cinco del BAR 27 son personas reales identificables?** | El demo incluye el bar y a **Kurt**. Afecta a cinco personajes y tiene capa legal. Ver `npc_kurt.md` la Guía de arte |
| 🔥 | **Maira:** el blanco del chiste (la Guía de arte de su ficha) y enfermera vs policía | Está en el hospital, o sea en el demo |
| 🔥 | **Palito:** por qué él no olvidó 🔴 | Cierra el demo |
| 🔥 | **El defecto interno de Tocho** 🔴 | Es el protagonista del demo |
| ⚪ | El nombre del bajista, el 5º miembro, Wason, el punto medio, el clímax | **Fuera del demo.** Se pueden dejar abiertos sin bloquear nada |

**Eso es la mejor noticia de esta ronda:** el modo demo **reduce la lista de decisiones urgentes de
quince a cinco**. Todo lo que pasa después de la tapera puede esperar.

## 10. Abierto

- [ ] Diseñar la cadena completa del escape del Penna (sección 4).
- [ ] Confirmar el traslado como mecanismo del viaje (sección 5), y si Maira colabora o lo persigue.
- [ ] Duración objetivo de partida del demo. 🟡 Referencia razonable: **20–30 minutos**.
- [ ] Si La Sede muestra el tablado en el demo (`npc_el_cabeza.md`) — es plant para el juego completo.
- [ ] Qué se le dice al jugador al terminar: pantalla de "el juego completo incluye…", o solo el título.
