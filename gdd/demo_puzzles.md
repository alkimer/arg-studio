# Puzzles del MODO DEMO — diseño

> 📗 **CORTE OFICIAL DE LA DEMO (autor, 2026-11-30):** La demo jugable actual va desde la Morgue del Penna, pasa por todo el tramo de Felipe Solá (`gdd/walkthroughs/felipe_sola_gasoil_paso_a_paso.md`) y **termina en la Iglesia de López Lecube (`esc_iglesia_lopez_lecube`) justo cuando Cristian toca correctamente las notas en el órgano (`pz_el_organo`) y se abre la puerta secreta**. Los tramos de La Tapera, La Sede y el Cementerio descritos más abajo pasan al juego completo después del corte de la demo.
>
> 📗 **Cómo es el cierre (autor, 2026-12-01):** a la partitura numerada de *Por una cabeza* le faltan las últimas 2 o 3 notas; se sacan probando sin penalidad, de oído o comparando con la preescucha del MP3, con pistas de Wipi. En la alternativa 1 aprobada, Cristian acciona el fuelle con el pie al usar el órgano y el jugador completa el remate con ayuda sonora o visual. Al acertar, acorde triunfal, se abre la entrada secreta a La Tapera con luz cálida, guitarra eléctrica lejana y corte a negro: «TO BE CONTINUED — #SAVETHEMUSIC» + Wishlist/Kickstarter. Detalle en `gdd/walkthroughs/felipe_sola_v1.md` sección 4.
>
> 📗 **Interacción vigente (autor, 2026-11-12):** rueda punk de **6 verbos** (Mirar, Examinar, Usar, Empujar, Hablar, Agarrar) en modo *Choose Hotspot Then Interaction*. Todo lo que este documento dice de la barra de 9 verbos o de verbos efímeros (`Golpear`) es histórico. Ver el Sistema de interacción de `historia_macro.md`.
>
> Calibrado contra `gdd/referencias/benchmark.md`.
> Estado: 🟡 **propuesta completa, sin aprobar.** Para discutir e iterar.
>
> **Reordenado en R10** con la ruta definitiva del autor: la tapera va en el medio, no al final, y
> el demo cierra en la tumba de Axel.
>
> 🔴 **La sección "2 · Morgue del Penna" quedó superada por el rediseño de R18-R21** — ver el
> aviso al inicio de esa sección y el canon en `gdd/walkthroughs/morgue_v4.md`. El resto del
> documento (BAR 27, ambulancia, portal, tapera, pueblo, casa, cementerio) sigue vigente. Los
> totales de escenarios/puzzles de abajo **no están recalculados** contra el rediseño: son los de
> R10, no los actuales.

## La ley de diseño

> **Todo puzzle se resuelve con algo que el jugador sabe y el mundo del juego olvidó.**

La asimetría central: **el superpoder no es el inventario, es la alfabetización musical.** Tocho y el
jugador reconocen un objeto musical, un ritmo, una notación; nadie más en el planeta puede.

1. **Las referencias rock son mecánica, no adorno.** Un chiste que todo el mundo reconoce **es la
   pista que resuelve el puzzle**. El que tiene la cultura avanza más rápido; el que no, la aprende.
2. **Los NPCs no pueden ayudar.** Son amnésicos. Eso elimina el vicio de resolver por diálogo.
3. **Nada de *moon logic*.** Si la solución depende de un dato real del rock, es verificable fuera
   del juego. Es lo contrario de arbitrario.

## Ruta y escenarios

| # | Escena | Escenario | Puzzles |
|---|--------|-----------|---------|
| 0 | Intro | cinemática | — |
| 1 | El trato | `esc_bar_27` (estado 0) | 1 |
| 2 | El escape | `esc_morgue_penna` (+ `esc_playon_penna`, R21)* | 5* |
| 3 | El traslado | `esc_ambulancia` | 2 |
| 4 | El portal | `esc_lopez_lecube` + `esc_iglesia_lopez_lecube` | 2 |
| 5 | El arsenal | `esc_la_tapera` | 4 |
| 6 | El pueblo | `esc_la_sede` | 2 |
| 7 | La casa | `esc_casa_infancia` | 2 |
| 8 | La tumba | `esc_cementerio_felipe_sola` | 2 |
| | **Total** | **9 escenarios** (10 con `esc_playon_penna`)* | **20*** |

**\* fila y total sin recalcular tras R18-R21** — ver el aviso de la sección 2 y
`gdd/walkthroughs/morgue_v4.md` para el desglose real.

**Tres de los nueve comparten el kit de arte de pueblo** (La Sede, la casa, el cementerio), y la
ambulancia es un interior mínimo. Coste real ≈ 7 escenarios.

---

## 1 · BAR 27 — tutorial

### `pz_prueba_de_kurt` — "Completá la estrofa" · Tutorial · cadena 2

El BAR 27 solo negocia con músicos y Tocho, amnésico, no puede probar que lo es. Kurt canta media
línea; hay que completarla con lo que hay en la sala — fotos, un setlist clavado en la pared,
etiquetas de botellas.

**Enseña `MIRAR` y `HABLAR`, y el puzzle *es* la recuperación de la memoria:** cuando el jugador
completa la estrofa, Tocho recuerda todo. Mecánica y relato son la misma cosa, sin cutscene.

**Se va con:** `item_servilleta` — la cuenta del bar con la letra de Kurt al dorso: la misión, el
nombre de **Palito**, y *"cerca de la iglesia de López Lecube"*.

> 📗 **Actualizado (autor, 2026-11-14):** la servilleta dice que **en la casa de sus papás en Felipe
> Solá está Wipi, que no fue afectado por el Evento y es el único que puede ayudarlo a encontrar la
> tapera.** Es el motivo del viaje a Felipe Solá. **Nombra solo a Wipi**: Palito y López Lecube ya no
> están escritos ahí. Ver `gdd/personajes/npc_wip.md`.
 **Es el diario de misión del juego**,
y de paso activa el contrato-servilleta que estaba propuesto sin función desde R2.

---

## 2 · Morgue del Penna — el escape

> 🔴 **SUPERADO (R18-R21).** Los cinco puzzles de esta sección son el diseño *anterior* al
> rediseño de la morgue y el playón. El diseño vigente es 📗 **`gdd/walkthroughs/morgue_v4.md`**
> (canon). Cayeron `pz_cambio_de_etiqueta`, `pz_los_zapatos`, `pz_el_silencio` y `pz_ponerse_frio`
> — el motivo de cada uno está en su campo `nota` de `gdd/entidades.json`. Los reemplazan
> `pz_la_ropa`, `pz_leer_la_planilla`, `pz_la_placa` y `pz_hacerse_cargo` → `pz_el_traslado`, y se
> agrega el escenario `esc_playon_penna`. Se conserva esta sección como registro de por qué se
> intentó así primero; no usarla para diseñar ni para producir arte.

Despierta **de pie** al lado de la camilla, con su traje roto y la etiqueta en el dedo del pie.
El camillero **no está en la sala**: está en la oficina de al lado, con la radio, visible por una
ventanita. Amenaza blanda — puede volver.

### `pz_leer_la_planilla` — "8:10, Juan Pérez" · Fácil · cadena 1

En el escritorio, la orden de salida de óbitos y un reloj: **8:00**. *"Próxima salida de óbito 8:10 —
Juan Pérez — destino Felipe Solá, con parada en López Lecube a cargar combustible."*

Cruzado con la servilleta, el jugador ata el plan solo: **hay que subirse a ese traslado.**

⚠️ **Que el reloj NO sea un cronómetro real.** La política es cero dead ends y un timer en el puzzle
tutorial es cruel. Urgencia sentida, salida cuando el jugador está listo. Es la trampa clásica del
género y nadie la nota.

**Referencia:** *Juan Pérez* es el NN argentino. El cuerpo de al lado no es un desconocido: es **un**
desconocido. Mejora el chiste y resuelve que nadie lo reclame.

### `pz_cambio_de_etiqueta` — "Dejar de ser Cristian" · Fácil · cadena 2 · 🖤

Intercambia su etiqueta con la de Juan Pérez. Ahora la orden de retiro coincide con él. Se disculpa
con el cuerpo antes de hacerlo.

**La etiqueta dice `CRISTIAN GUTIÉRREZ`** — es el primer objeto que el jugador lee en el juego, y le
da el nombre completo del protagonista sin que nadie lo presente.

**Consecuencia para todo el juego:** a Juan Pérez lo entierran como **Cristian Gutiérrez**. Cristian
queda **oficialmente muerto y con tumba**, sin documentos ni identidad para el resto de la partida.
Y lo pone en espejo exacto con Axel: **dos hombres con lápidas falsas**. Uno la montó para
esconderse; al otro le pasó de casualidad y le convino.

> 🟡 **Y hay una simetría de cierre disponible para el juego completo:** el demo termina en la lápida
> falsa de **Axel Kirchof**, en Felipe Solá. En algún cementerio de Bahía Blanca hay otra con el
> nombre de **Cristian Gutiérrez**. Visitar la propia tumba es un beat que el juego se ganó sin
> pedirlo.

### `pz_los_zapatos` — Fácil · cadena 2

La etiqueta en el dedo del pie significa que está **descalzo**. A López Lecube no se llega en patas,
y los zapatos hay que sacárselos a un muerto.

### `pz_el_silencio` — "Nadie escuchó silencio en diez años" · **Media · cadena 2 · ⭐**

Para moverse sin que el camillero vuelva, hay que sacarlo del edificio. Cortar el térmico apaga dos
cosas: **la refrigeración** —los cuerpos se descongelan, emergencia real— y **la radio**. Y en este
mundo la música no paró desde el Evento: **nadie escuchó silencio en diez años.** El camillero sale
disparado por los dos motivos a la vez, uno real y uno psicológico.

**Por qué es el mejor primer puzzle posible:** el demo **empieza sacando una canción del aire y el
juego completo termina poniendo una**. El primer acto y el clímax son la misma acción invertida.

### `pz_ponerse_frio` — "Estás tibio" · Media · cadena 2 · 🖤

Taparse con la sábana no alcanza: cualquiera que lo toque se da cuenta de que **está caliente**. Hay
que meterse un rato en la gaveta refrigerada.

**Es el beat más incómodo del demo y el que la gente va a contar cuando hable del juego.**

### 🟡 Descubrimiento opcional en la fila de gavetas
`Golpear` sobre la fila de gavetas metálicas da una nota. Tocho lo comenta. Es gratis y es audio.

⚠️ **R17 le quitó la función de tutorial.** `Golpear` es un verbo **efímero**: no existe fuera de la
morgue, así que esto ya **no prepara** los puzzles de ritmo posteriores. Sigue siendo color, no
pedagogía. Ver el **Sistema de interacción** de `historia_macro.md`, ley 2.

---

## 3 · La ambulancia

Interior mínimo. Tocho haciéndose el muerto; los camilleros hablan adelante, y **esa charla es toda
la exposición del mundo**: el Evento, el debut de Kelin, la policía del arte. Exposición sin
cutscene y sin que nadie le explique nada al protagonista.

### `pz_seguir_muerto` — Media · cadena 2

Hay que reaccionar a lo que pasa arriba —un frenazo, una manta que se corre, uno que se da vuelta a
comentar algo— sin romper la pose. Puzzle de reacción, no de inventario.

### `pz_bajarse_en_lopez_lecube` — Media · cadena 3

Paran a cargar combustible. Hay una ventana corta para bajarse sin que lo vean.

**Y esto arma el gag largo del demo:** el óbito iba a enterrarse **en Felipe Solá**. Si Tocho se
baja, los camilleros llegan al cementerio **sin cuerpo** — y aparecen en la escena final buscando el
óbito que se les caminó. **El chiste del primer puzzle se cobra en el último.**

---

## 4 · López Lecube — el portal

> ⚫ **Histórico (autor, 2026-12-01):** el órgano **no** es la puerta al BAR 27 y no hay tablilla de himnos. El órgano abre la **entrada secreta a La Tapera** (`pz_el_organo`, con el libro de partituras fáciles) y ahí corta la demo. `pz_la_tablilla` y `pz_el_portal` quedan descartados; cómo se viaja al BAR 27 vuelve a estar abierto.

Una iglesia imponente sola en medio del campo. Y una iglesia tiene dos cosas que este juego necesita:
**un órgano** y **la tablilla de himnos** — ese tablero con números que indica qué se canta. En un
mundo que olvidó la música, sigue colgado con **los números de canciones que nadie puede recordar**.

### `pz_la_tablilla` — "Números que son música" · **Media-alta · cadena 3 · ⭐ minijuego numérico**

Los números de la tablilla son la secuencia que hay que **tocar en el órgano**. El puzzle numérico va
en un objeto real, específico y siniestro, en el único edificio del mundo que todavía exhibe números
musicales sin saber para qué son.

### `pz_el_portal` — "Todavía no" · Fácil · cadena 1

Al tocarlo, se entiende qué es: **el órgano es la puerta al BAR 27.** Cristian lo prueba, ve que
funciona, y decide que **todavía no tiene sentido volver si no hizo nada relevante**.

**Esto cierra una contradicción abierta desde R2** — cómo se viaja al BAR 27 en cada visita. Sin
alucinógeno, sin problema de clasificación por edad, y con una imagen que no se olvida: se va al
cielo tocando un órgano en una iglesia sola en medio del campo.

---

## 5 · La tapera — el arsenal

### `pz_el_golpe_ritmico` — "La puerta que solo abre a tiempo" · Media · cadena 2 · ⭐

No hay timbre: hay **una púa colgando del alero** —es de Palito, la prueba está en reconocer qué es—
y una cuerda tensada que suena al tirarla. Un desconocido tira una vez. **Un músico contesta.**
Palito golpea un patrón desde adentro y hay que **responder la continuación correcta**: llamada y
respuesta, la estructura del blues y del rock, que el jugador entiende sin que nadie la nombre.

### `pz_la_prueba_de_palito` — "¿Y vos qué sabés de rock?" · **Difícil · cadena 3**

Años escondiéndose de la policía del arte no se sueltan por una púa. Tres preguntas, y **las
respuestas están en lo que el jugador ya vio**: el setlist del BAR 27, la tablilla de la iglesia.
**No es un puzzle de inventario: es un examen de atención.**

**Referencia:** la cláusula de los **M&M's marrones** del contrato de Van Halen — una exigencia
absurda en la letra chica para detectar si alguien lo había leído. Es exactamente lo que Palito hace.

### `pz_la_pared_secreta` — Fácil · cadena 1 — **el pico visual del demo**

Aprieta el botón y se abre la pared: guitarras, bajos, amplificadores, baterías, discos, revistas,
remeras. Toda la música escondida desde el Evento.

**Y acá pasa la transformación.** Palito lo viste con sus propias remeras 📗: entra un oficinista con
un traje destruido y **sale un rockero**. Le da el **MP4 con una sola canción**, se pone los
auriculares, y **suena el primer rock del juego**.

📗 **Nota de canon (2026-11-29, del autor):** Cristian mantiene **un solo tono de voz en todo el juego** porque ya recuperó la memoria en el BAR 27; en la tapera cambia de vestuario (deja el traje roto y manchado del piano), no de voz. Ver `npc_tocho.md` sección 3.

**Se va con:** instrumentos · `item_disco_la_babosa` (con las letras impresas — el objeto que
después permite cotejar el epitafio) · material de la banda como munición · el MP4.

🟡 **MP4 y MP3 son el mismo aparato** (`item_mp3`, ver `CLAUDE.md`) y Cristian lo tiene desde el arranque: falta decidir qué entrega Palito en su lugar (¿la primera canción?).

### `pz_la_camioneta` — "La Kelin" · Media · cadena 3 · ⭐ plant

De la tapera a Felipe Solá hay distancia real. Palito tiene guardada **la vieja camioneta de La
Babosa**, que no usa porque no sale. Hay que ponerla en marcha.

**Y en la puerta está pintado el nombre que le puso Axel: `KELIN DUMA`.** Tocho lo comenta al pasar
—*"mirá, la Kelin"*— y no significa nada. Lo va a tener en carteles gigantes durante todo el juego
completo (`npc_kelin_duma.md` el Sistema de interacción D).

**Un asset, tres funciones:** transporte, pista plantada, y Tocho llegando a su pueblo natal
manejando la camioneta de su propia banda.

---

## 6 · La Sede — el pueblo

### `pz_el_apellido` — "El pibe de los Kirchof" · Media · cadena 2

El Cabeza ubica a la gente **por la familia y por la casa, nunca por el nombre**. Preguntar por
"Axel" no da nada. El apellido está en el material de Palito — una foto, un crédito de tapa. Con
"Kirchof" en la mano suelta todo: *"El pibe de los Kirchof. Sí. Se murió, eh. Andá al cementerio."*

**Puzzle de información, no de inventario.** Y enseña cómo funciona la memoria del mundo: **la gente
se acuerda de la gente, no de lo que hacía.**

### `pz_el_tablado` — "Para qué es esa madera" · Media · cadena 2

Detrás del tablado del fondo, tapado por las sillas apiladas que El Cabeza guarda ahí porque *"vino
con el salón"*, hay algo. 🟡 Abierto qué: un flyer, una foto de la banda, un cable.

**Su beat, y conviene guardarlo:** si suena música de verdad en su salón, El Cabeza entiende para
qué era esa madera. Es su único momento emocional.

---

## 7 · La casa de la infancia

### `pz_entrar_a_la_casa` — Fácil · cadena 2

🟡 Abierto: si los padres viven, si están, y si aparecen.

### `pz_la_tablatura` — "El código es un riff" · **Difícil · cadena 3 · ⭐**

Un **estuche con candado numérico** de cuando guardaba las cosas para que nadie se las revisara. El
código está en un póster de la pared: una **tablatura**. Una tab de guitarra **ya es notación musical
en números** — cuerda y traste. No hay que inventar un sistema: existe y es real.

**Doble vía:** el que lee tab lo resuelve mirando; el que no, empareja el audio con una de tres tabs
del cuarto.

**El riff: los primeros compases de *Smoke on the Water*** — el primer riff que aprende todo
guitarrista del mundo. Un jugador con cultura rock **lo resuelve antes de leer el póster**.

**Y acá se planta la bomba:** el riff pertenece a **"No estoy muerto"**, canción de La Babosa. El
jugador ve ese título y lo olvida. **Una escena después lo lee en una lápida.**

**Adentro:** su **Gibson Les Paul**. Los instrumentos de Palito son de otros; **esta es la suya.**

> 💡 **Diferenciación deliberada entre los dos puzzles numéricos:** la tablilla de la iglesia se
> **toca** (ejecución), la tablatura del candado se **lee** (decodificación). Mismo material, dos
> operaciones mentales distintas.

---

## 8 · El cementerio de Felipe Solá — cierre

### `pz_los_camilleros` — "¿No vio pasar un óbito?" · Media · cadena 2 · 🖤

Los dos camilleros de la ambulancia están en el cementerio buscando el cuerpo que se les perdió,
discutiendo de quién es la culpa. **Son el obstáculo**, y hay que pasarlos o distraerlos.

**El gag del primer puzzle cobrado en el último**, cuarenta minutos después.

### `pz_la_tumba_cuidada` — "El único con flores" · Fácil · cadena 2 — **cierre del demo**

No hay índice y el encargado no está. La de Axel es **la única impecable**: mármol limpio, flores
frescas, en un pueblo donde nadie visita a nadie. Y nadie sabe quién paga.

**Referencia:** las tumbas de rockeros llenas de ofrendas — Morrison en Père-Lachaise. Acá el gesto
existe **sin que nadie recuerde por qué se hace**.

**La recompensa es la pista.** Debajo del nombre, un verso. *"Esa frase me suena."* Con
`item_disco_la_babosa` resulta ser de **"No estoy muerto"** — el mismo título del candado, una escena
antes. Lo lee como un gesto lindo de alguien que quería a la banda, cierra con *"Nirvana eran tres.
Arreglate."* y sigue.

**La coartada es real:** los epitafios sobre no estar muerto son **una convención de cementerio**. El
jugador lo racionaliza sin esfuerzo.

**Corte a negro. El verso en pantalla. Título.**

---

## Verificación contra el benchmark

| Métrica | Objetivo | Este diseño | ¿Cumple? |
|---------|----------|-------------|----------|
| Escenarios | 6 | **9** (≈7 de coste real) | ⚠️ +50% |
| Puzzles | 12 | **20** | ⚠️ +67% |
| Puzzles/escenario | 2,0 | 2,2 | ✅ |
| Profundidad máxima | 4 | **3** | ✅ mejor que el objetivo |
| Cadenas de 1–2 | mayoría | 13 de 20 | ✅ curva de MI1: corta-corta-corta-larga |
| Items | 10 | 🟡 por contar | ⏳ |
| Verbos | 9 | ~~**9 base** (R15) + **`Golpear`** efímero (R17)~~ → 📗 **rueda de 6 verbos** (Mirar, Examinar, Usar, Empujar, Hablar, Agarrar), autor 2026-11-12 | ✅ |
| Dead ends · muertes | 0 · 0 | 0 · 0 | ✅ |
| Proporción audio/ritmo | ≤25% | **4 de 20 = 20%** | ✅ |
| Duración | 20–30 min | 🟠 **35–45 min** | ⚠️ |

## Lo que hay que decidir sobre el tamaño

**No es corto. Es un 60% más grande de lo que calibramos esta mañana**, y creció en una sola
conversación. A 20 puzzles y 9 escenarios el demo son **35–45 minutos**, no 20–30.

**Eso no está mal en sí** —para un Kickstarter, 40 minutos es un demo generoso y se termina en una
sentada— pero hay que decirlo con números: a **2 días por fondo** (dato de Day of the Tentacle), 9
escenarios son **≈18 días solo de arte de fondo**, antes de personajes, animación y programación.

**Mi recomendación: no agregar más escenarios. Si algo, cortar.** Los dos candidatos, por orden:

1. **`esc_casa_infancia`.** Sus funciones se pueden mudar: la Gibson la puede tener Palito, y la
   tablatura puede ir en el estuche de la camioneta. Ahorra un escenario entero. **Coste:** se
   pierde el único lugar de su vida anterior, y con él el plant de *"No estoy muerto"* pierde su
   mejor sitio.
2. **`esc_ambulancia`.** Se puede resolver como transición. **Coste:** se pierde la exposición del
   mundo por boca de los camilleros, que es la forma más elegante de contarlo, y el gag largo de los
   camilleros sin cuerpo pierde su primer eslabón.

**Yo no cortaría ninguno de los dos y aceptaría los 40 minutos**, porque los dos aportan cosas que
no se pueden replicar más baratas. Pero es una decisión de presupuesto, no de guion, y la tenés que
tomar vos con el número de días a la vista.

## Abierto

- [ ] **El apellido de Tocho.** Ahora es urgente: va en la etiqueta del pie, en la planilla y en una
      lápida. 🔴
- [ ] La estrofa de la prueba de Kurt (inventada, deducible del escenario).
- [ ] Las tres preguntas de Palito.
- [ ] Si los padres de Tocho viven / aparecen.
- [ ] Qué hay detrás del tablado de La Sede.
- [ ] Recuento de items, para no pasar de 10.
- [ ] **Cómo se ingresa un ritmo y una melodía en la interfaz.** Bloquea cuatro puzzles: el golpe de
      la tapera, la tablilla, el órgano y el descubrimiento de las gavetas. **Es la decisión técnica
      más importante del demo.**
      - **R15/R16/R17 lo achicaron a lo mínimo.** Resuelto: el punto de entrada es un verbo
        (`Golpear` para ritmo, `Usar` para el órgano) y **la barra se convierte en el instrumento**
        (modo Loom). Abierto: cómo son esas dos interfaces por dentro — cuántos golpes, con qué se
        golpea, cómo se ve el patrón a imitar.
- [ ] Si la tapera está cerca de **Pelicurá** o de **López Lecube** — `locaciones.md` dice Pelicurá.
