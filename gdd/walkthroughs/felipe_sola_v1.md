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

📗 **Alternativa 1 aprobada.** Cristian acciona el fuelle con el pie al usar el órgano. El jugador
reconstruye el remate de *Por una cabeza* y la frase completa abre la entrada a La Tapera.

#### Qué trae el jugador y qué encuentra

| Elemento | Dónde está | Para qué sirve |
|---|---|---|
| **MP3 de Cristian** (`item_mp3`) | En el inventario desde el cajón 37 | Preescuchar la grabación de *Por una cabeza* cargada desde el pendrive de Papá en Felipe Solá. El pendrive ya cumplió su función en el living. |
| **Partitura numerada** | En el atril del órgano | Identifica el tango y muestra el comienzo de la frase. El libro queda en el atril y se ve también en el primer plano del teclado. |
| **Órgano y pedal** | En la iglesia | El órgano permite probar, anotar y tocar las notas. El pedal queda al alcance del pie de Cristian. |
| **Wipi** | Acompaña a Cristian | Puede dar pistas a pedido. |

El MP3 es el único ítem de inventario que interviene. Tampoco es indispensable si el jugador
reconoce la melodía o consulta las pistas de Wipi. En la iglesia no hay que recoger ningún objeto.

#### Paso a paso del prototipo 🟡

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Examinar`** la partitura del atril | Aparece el título, *Por una cabeza*, y ocho casilleros de la frase. Se leen seis cifras. Un chorreado de cera tapa las dos últimas, con el contorno de ambas posiciones todavía visible. **Cristian:** *«El tango de papá. Acá le falta el final.»* |
| 2 | **`Usar`** el órgano | Cristian se sienta, apoya el pie y empieza a accionar el fuelle. Abre el primer plano con la partitura, el teclado numerado y el primer hueco seleccionado. Si el jugador llegó al órgano antes de examinar el atril, ve el mismo papel al sentarse. |
| 3 | Pulsar **Escuchar lo escrito** *(opcional)* | Cristian toca de corrido las seis notas visibles y se detiene donde empieza la cera. El jugador puede repetirlo o saltar directo a completar el remate. |
| 4 | Pulsar **Comparar con el MP3** *(opcional)* | Se abre una preescucha breve de la grabación cargada. Repite la **última nota legible y las dos que faltan**, con una marca sobre cada posición mientras suena. La versión visual coloca esos tres puntos en una cuadrícula que sigue el orden de las teclas y deja la primera nota como ancla. |
| 5 | Clic en una **tecla** y luego en **Anotar** | El clic solo prueba el sonido y muestra la tecla elegida en el hueco actual. `Anotar` valida esa propuesta. Si es correcta, queda escrita y se selecciona el segundo hueco. Si es incorrecta, queda el hueco abierto para probar otra tecla. La partitura ya resuelta se conserva. |
| 6 | Repetir para la **última nota** | Al anotar la segunda nota correcta, Cristian toca las ocho notas de corrido y completa el acorde final. Los intentos son ilimitados. Se puede cerrar el primer plano o volver a la preescucha sin perder una nota ya anotada. |
| 7 | *(Automático)* | Retumba el mecanismo de la entrada secreta a La Tapera. Como puesta en escena propuesta, cede una compuerta en el piso y aparece luz ámbar. Cristian y Wipi se asoman. Desde abajo responde un acorde corto de guitarra eléctrica. |
| 8 | *(Automático)* | **Corte a negro → «TO BE CONTINUED — #SAVETHEMUSIC» → botón de Wishlist en Steam / Kickstarter.** El cartel va en inglés en todos los idiomas. |

**Cómo sale sin audio.** Ejemplo de interfaz con números de muestra: si la sexta nota es la tecla `4`
y la preescucha visual muestra un salto de una tecla hacia arriba y luego dos hacia abajo, el jugador
prueba `5` y después `3`. Las teclas se ordenan por altura y la cuadrícula usa el mismo orden. El
tamaño del salto importa tanto como su dirección. Los números definitivos salen de la frase de ocho
notas de la toma del juego, alineada con el teclado del órgano. El ejemplo solo ilustra la regla.

**Pistas de Wipi, a pedido.** Primer escalón: *«¿Estás seguro, hermano?»*. Segundo: *«En el MP3 está
entera. Enganchá el final con la última que todavía se lee.»*. Tercero: señala la tecla correcta del
hueco activo y deja que el jugador la toque. Los intentos fallidos por sí solos no interrumpen la escena.

**Producción.** Hacen falta una partitura con seis cifras visibles y dos huecos, un teclado que emita
una nota por tecla, un recorte de tres notas del tema con su guía visual, una animación o gesto de pie
al comenzar y el plano de apertura con su audio. La selección exacta de las ocho notas y la forma de
la entrada se fijan con el audio y el arte de la escena.

#### ⚫ Histórico: maceta sobre el pedal

La maceta de Wipi hacía peso sobre el pedal. El autor eligió la alternativa 1 porque Cristian puede
accionarlo con el pie desde el banco. La dificultad jugable se concentra en el remate del tango.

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
