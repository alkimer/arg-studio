# Walkthrough · Felipe Solá → la tapera · v1

> **Tramo del gasoil actualizado.** El autor eligió desarrollar la distracción telefónica en lugar
> del fantasma. Ver el [walkthrough completo de la casa al bidón lleno](felipe_sola_gasoil_walkthrough_completo.md).
> Las menciones a «El muerto que habla» de este documento conservan el desarrollo anterior.

> Paso a paso, verbo y objeto. 📗 decisión del autor · 🟡 propuesta de Claude, sin aprobar · 🔴 vacío.
> Sale de la charla del 2026-11-14. El historial de cómo se llegó está en
> `gdd/debates/2026-11-14_hilo_felipe_sola.md`, que queda como archivo de debate.

## El motor del tramo 📗

- **La muerte no se sabe.** Se resolvió en la morgue: Cristian marcó su fila como **AVISADO** en la
  planilla de traslados (`pz_familia_avisada`, `morgue_v4.md`). Nadie llama, nadie se entera.
- **El móvil.** La servilleta del BAR 27 **nombra solo a Wipi**: está en la casa de los papás de
  Cristian, en Felipe Solá; **el Evento no lo afectó**, y es el único que puede ayudarlo a conseguir
  instrumentos y a recuperar su vieja banda, el requisito para grabar LA CANCIÓN.
- **El destino.** Wipi le dice que el único lugar que conoce donde quedan instrumentos, equipos y algo
  de material es **la tapera**, y los ayuda a llegar.
- **Papá Cristian no sabe que Cristian murió.** Cristian no se lo cuenta.

## Inventario al llegar

`item_servilleta` · `item_llaves_casa` · `item_mp3` · 🟡 `item_porro_encendedor_y_cogolo` (del
guardapolvo del camillero, regalo para Wipi)

---

## 1 · `esc_felipe_sola_estacion_servicio` — la llegada

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | 🔴 `pz_escapar_de_la_ambulancia` | Sale sin que lo vea el chofer, que está cargando nafta. **La estación es del chofer**: tiene dos trabajos porque no hay tantos muertos para trasladar 📗 |
| 2 | *(caminando)* | A la casa de sus papás |

## 2 · La casa: dos escenarios 📗

**`esc_casa_padres_cristian_frente`** — de frente: la puerta de entrada y, estacionado afuera, el
camioncito F-4000. **`esc_casa_padres_cristian`** — el interior: Papá Cristian mirando tele, Wipi y lo demás.

### 2a · Frente

| Paso | Acción | Resultado |
|------|--------|-----------|
| — | **`Usar`** el timbre *(opcional)* | 📗 Papá Cristian no escucha: tiene la tele fuertísima. 🟡 Se oye la tele a todo volumen desde afuera |
| — | **`Mirar`** el camioncito | 🟡 *"El camioncito del viejo."* |
| 1 | `pz_entrar_a_la_casa` · **`Usar`** llaves con la puerta | 📗 Se entra con llave |

### 2b · Interior — Wipi, Papá Cristian, el tango

**Fondo del living v4.** Desde la entrada se ve de espaldas un sillón de dos cuerpos, del mismo
cuero oscuro que el sillón individual de la izquierda. La mesita ratona queda detrás del sillón de
dos cuerpos. En el lateral derecho, el hogar encendido queda más cerca de la entrada y la tele LED
más al fondo, sobre el mueble con la radio en el estante y el cajón abajo.
[Fondo](../../output/escenarios/esc_casa_padres_cristian/living-entrada-v4.png)

**Variante pictórica del living.** La versión basada en el interior de Alkimer abre la vista desde
la entrada y deja un paso visible a la derecha del sillón hacia el comedor y el mueble de la tele.
La luz fría de la ventana se distingue del ámbar del hogar y el comedor. La radio y el cajón
quedan visibles bajo la pantalla. Vistas desde adentro, la ventana tiene cortina blanca de encaje y
persiana enrollable de madera a media altura. La puerta de entrada es de madera oscura con paño de
vidrio y un dibujo curvo en rombo en la mitad superior. Arriba de la tele hay un cuadro de un
caballo alazán con una lista blanca en la cara. Los planos angulares, los contornos quebrados y
el claroscuro ámbar con azul petróleo siguen el interior original de Alkimer.
[Fondo](../../output/escenarios/esc_casa_padres_cristian/living-trazo-alkimer.png)

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | *(al entrar)* | Papá Cristian mirando la tele, que pasa **Kelin Duma** 📗 *(autor, 2026-11-18: por la tele, no la radio)*. La putea sin saber por qué 📗 |
| 2 | **`Hablar con`** Papá Cristian | Callado, seco, cariñoso sin decirlo. Papá Cristian **es amnésico** 📗: siente que le falta algo y no sabe qué |
| 3 | **`Hablar con`** Wipi | El reencuentro. Le recrimina el abandono 📗. 🟡 **`Dar`** el porro a Wipi para que se ablande |
| 4 | **`Hablar con`** Wipi sobre la tapera | 📗 Vio desde la pieza cuando Papá Cristian le dio las cajas de La Babosa a Palito. 📗 **Wipi sabe que la clave es "un tango sobre una carrera de caballos", pero no sabe cuál** es el que nombró Palito para entrar a la tapera por la iglesia |
| 5 | **`Coger`** a Wipi | Wipi en el inventario. Desde acá va siempre con Cristian 📗 |
| 6 | **`Hablar con`** Papá Cristian sobre "un tango sobre una carrera de caballos" | 📗 **No sabe qué es un tango. No lo recuerda.** Objetivo: devolverle la memoria |
| 7 | **`Abrir`** el cajón · **`Coger`** el pendrive | 📗 **Un pendrive con muchos tangos** guardado en un cajón *(autor, 2026-11-14; reemplaza "el mp3 del cajón" y "el pendrive atrás del parlante")* |
| 8 | **`Usar`** pendrive con el reproductor | 📗 Se cargan todos los tangos en el reproductor, **entre ellos *Por una cabeza*** |
| 9 | **`Usar`** reproductor con **el parlante kelindumizado de Papá Cristian** | `pz_por_una_cabeza` 📗: **tiene que ser un tango. Con cualquier tango del pendrive Papá Cristian recupera TODA la memoria** y queda **rememorante**. 📗 **Con otra música no se destraba.** 🟡 Reacción si no es tango (sin dead end): rock → *"Apagá eso, nene."*; otra cosa → mira el parlante, frunce, vuelve a la tele |
| 10 | **`Hablar con`** Papá Cristian sobre "un tango sobre una carrera de caballos" | 📗 *"Por una cabeza, de Gardel."* Ya está en el reproductor. Objetivo: **el órgano de la iglesia de López Lecube** |
| 11 | **`Hablar con`** Papá Cristian → *"Necesito ir a López Lecube."* | 📗 El camioncito. 🟡 Le da las llaves: *"Llevalo. Pero no tiene una gota de gasoil."* |
| 12 | 📗 El gasoil, sin plata | **Resuelto (autor, 2026-11-18): `pz_el_muerto_que_habla`**, ver `gasoil_felipe_sola_v1.md`. Al terminar el tango Papá Cristian apaga la tele y suelta el control (las pilas). *Historial:* ⚫ *Descartado por el autor (2026-11-14): que Papá Cristian recuerde dónde escondió la plata, "muy forzado".* 🟡 Candidata: la cartera de Nancy, tirada en cualquier lado con los lentes. Otras en `gdd/opiniones/2026-11-14_papa_cristian_memoria_plata_gemini.md` |

### 🟡 Para qué sirve que Papá Cristian quede rememorante (propuesta de Claude)

1. **Misión principal, en este tramo.** Es la bisagra: sin la memoria de Papá Cristian no se descifra "el
   un tango sobre una carrera de caballos" (la llave del órgano). 🔴 Lo otro que destraba, a decidir (la plata quedó descartada).
2. **Vúmetro.** Es el primer "Hacer recordar" grande del juego, y el más personal: el que más suma.
3. **Después, misiones secundarias en Felipe Solá.** Papá Cristian conoce a todo el pueblo (muy querido) y
   sabe de historia: ahora que recuerda la música, **sabe qué canción le hace falta a cada vecino**
   para recordar. **`Hablar con` Papá Cristian** sobre un vecino → *"Ese era de Sandro."* Resuelve el abierto
   de "la canción correcta para cada NPC" de `gdd/bandas_en_el_juego.md`, sin moon logic.
4. **Final** 📗: va al show a ver a su hijo tocar en vivo.

🟡 **Papá Cristian rememorante tiene que esconderlo:** deja la radio con Kelin prendida de camuflaje, con
algodón en los oídos, tarareando bajito. Gag recurrente cada vez que Cristian vuelve a la casa.

## 3 · `pz_el_camioncito` — sin una gota de gasoil 📗

> 📗 **Reemplazado (2026-11-18)** por el walkthrough `gasoil_felipe_sola_v1.md`, propuesta 1: la
> estación no tiene gasoil y se sifonea la ambulancia. La tabla de abajo queda como historial.

El camioncito: **Ford 4000 gasolero, blanco, con caja térmica**, como una F-100 con caja grande 📗.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Usar`** llaves con el camioncito | No arranca. 🟡 *"Tenía razón el viejo."* |
| 2 | 🟡 **`Abrir`** la caja térmica · **`Coger`** el bidón | Bidón vacío |
| 3 | Caminar a la estación | 📗 Atiende **el chofer de la ambulancia**. 🟡 *"Se me perdió un muerto."* — *"¿Cómo era?"* — *"Qué sé yo. No les miro la cara."* |
| 4 | **`Dar`** bidón y plata al chofer | 🟡 Árbol: **"¿Nafta o gasoil?"** Si elige nafta, Wipi: *"Hermano, el viejo dijo gasoil."* Sin dead end. Remate: *"¿Vos no eras el que quería que te trajera a Felipe Solá?"* — *"Me trajo uno."* |
| 5 | Volver · **`Usar`** bidón con el camioncito · **`Usar`** llaves | Arranca. **Video del mapa** a López Lecube |

## 4 · `esc_iglesia_lopez_lecube` — el tango de la carrera de caballos

📗 Wipi sabe que la tapera queda cerca de la iglesia, pero entre los campos no se ve: **en la iglesia
se descubre la entrada**.

### Cierre de la demo — diseño vigente (autor, 2026-12-01) 📗

Musical, accesible sin oído musical y sin «copiar números». La demo termina acá.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`/`Examinar`** la partitura del atril | 📗 Notación numérica de ***Por una cabeza***, **8 notas**. **Las últimas 2 o 3 cifras están borradas.** 🟡 Por qué: cera de vela (recomendado: se ve el chorreado) o humedad; alternativa, a 2 teclas se les salió la etiqueta del número |
| 2 | **`Mirar`** el teclado del órgano | 📗 Las teclas tienen números |
| 3 | **`Mirar`** el pedal del fuelle | 📗 El fuelle es un **micro-puzzle de un paso, sin destreza**: el pedal está duro y necesita **peso constante**. Pista (autor, 2026-12-01): *«Duro como una piedra. Hay que tenerlo apretado todo el tiempo… con algo de peso encima alcanzaría.»* |
| 4 | Resolver el fuelle | 📗 Le pide a Wipi que bombee — *«Dale, hermano, hacé un poco de pierna.»* — **Wipi:** *«¿Qué piernas, man?»* — y la solución es **dejar la maceta de Wipi arriba del pedal**. 🟡 Alternativa descartable: un misal grueso de la iglesia |
| 5 | **`Usar`** el órgano | Se toca la frase con las teclas numeradas. Las notas borradas se sacan **probando, sin penalidad**. 📗 Doble vía: el que tiene oído la saca de oído; el que no, **abre el MP3 y preescucha *Por una cabeza*** para comparar qué tecla suena igual, y **Wipi** tira pistas al errar (*«Más arriba, hermano, esa sonó a gato pisado.»*) |
| 6 | *(automático)* al acertar la última nota | 📗 El órgano completa el **acorde triunfal**, retumba un mecanismo antiguo y **se abre la entrada secreta** (🟡 se corre el altar o se abre una compuerta en el piso) con **luz cálida roja/ámbar** (Guía de arte: la música humana trae los acentos cálidos). Cristian y Wipi se asoman; se oye **un acorde de guitarra eléctrica lejano** |
| 7 | *(automático)* | 📗 **Corte a negro → «TO BE CONTINUED — #SAVETHEMUSIC» → botón de Wishlist en Steam / Kickstarter.** Fin de la demo. El cartel va **en inglés en todos los idiomas** (autor, 2026-12-01) |

#### ⚫ Histórico: el diseño del 2026-11-14

Libro de partituras con la melodía entera en números, teclas numeradas y una tecla de fuelle que había
que apretar mientras se tocaba. Se cambió porque repetía por tercera vez «leer un número y copiarlo»
(después del cajón 37 y del remito) y porque el fuelle en tiempo real pedía destreza.

## 5 · `esc_la_tapera`

Sigue `pz_el_golpe_ritmico` (propuesto, sin revisar contra este hilo).

---

## Lo que queda fuera 📗

- ⚫ La Gibson **no está en la casa** → `pz_la_tablatura` descartado. Dónde está, a definir.
- ⚫ La estampita de Palito con números: la reemplaza la frase que recuerda Wipi.
- ⚫ El llamado del Penna a la casa y "—¿Quién se murió? —Yo. —Ah.": la muerte se resolvió en la morgue.
- ⚫ Vaciar el bidón regando a Wipi: forzado.
- ⚫ Papá Cristian en peligro por ser rememorante.

## Para el final del juego 📗

**Papá Cristian va al show final** a ver a su hijo tocar en vivo por primera vez.

## Abierto 🔴

1. `pz_escapar_de_la_ambulancia`: cómo sale sin que lo vea el chofer.
2. Qué se abre en la iglesia (¿una laja, un pasadizo bajo el altar, una puerta en el campo?).
3. ~~`pz_la_tablilla` y `pz_el_portal` (el portal al BAR 27): si siguen, con este órgano.~~ ⚫ *Cerrado (autor, 2026-12-01): no siguen. El órgano abre La Tapera y no lleva al BAR 27.*
4. Dónde está la Gibson.
5. `pz_el_golpe_ritmico`: si sigue igual.
