# Walkthrough · La morgue y el playón — v4

> ⚫ **SUPERADO POR UNITY (autor, 2026-12-01).** La morgue vigente es la que está en Unity (`gdd/DIALOGOS.md`, escena `Morgue`). Diferencias principales con este documento:
> - El cajón de pertenencias es el **37**, en una cajonera de **50** (no el 14 entre 10). Trae MP3, billetera vacía, servilleta del BAR 27 y mapa. No hay llaves ni celular.
> - **No hay playón.** El chofer está del otro lado del portón y se le habla por el **intercomunicador**, un portero roto que deja «voz de lata». Por eso no reconoce la voz de Cristian.
> - La placa de peso es una **plataforma con detector de carga** junto al portón: lee el chip de la ficha de la camilla y la compara con el próximo traslado de la planilla. Se toca **READY** en el intercomunicador cuando la luz está verde.
> - **No existe `pz_familia_avisada`** (descartado). Por qué Papá no se enteró lo explica el chofer en «¿Por qué le dice fumanchero?»: el camillero es el que avisa a las familias y se olvida siempre (2026-12-01).
> - Interacción con la rueda de 6 verbos, no la barra de 9.
>
> Lo que sigue queda como registro del diseño anterior.

> 📗 **CANON. Los cuatro nodos están aprobados** — nodos 1 y 2 en R18, nodos 3 y 4 más
> `esc_playon_penna` en R21. Registrado en `gdd/entidades.json`.
>
> **Decisiones del autor que lo construyeron:** R19 (dos camillas, vuelve a la suya, cambia el papel
> que identifica, **va vestido** y tapado), R20 (**la placa de peso, el smartwatch y la pelea entre el
> chofer y el camillero**), R21 (**la servilleta está en el pantalón**, y Maira **no** baja a firmar).
>
> Supera a `morgue_v2.md`, que queda como registro de lo descartado.

**4 nodos + la puerta · ~7-8 minutos · 7 de los 9 verbos · cero verbos efímeros.**

---

# ESCENARIO A · `esc_morgue_penna` 📗 aprobado

## 0 · Fade in

Cristian está **de pie** junto a su camilla, **desnudo**, con un **blureado** encima. No hay animación de
levantarse: el jugador llega cuando ya está parado.

> *"¿Qué esperaban ver? Tengan un poco de piedad."*

Radio a todo volumen: música generada. Fluorescente. **Dos camillas: la suya y la de al lado, con el
cuerpo de Juan Pérez, desnudo.** Cada camilla con **un papel pegado**. Pared de cajones de pertenencias
numerados. Escritorio con la planilla. Reloj parado. Una **puerta de servicio**.

**La barra tiene los nueve verbos.** Cero tutorial escrito.

---

## Nodo 1 · `pz_la_ropa` 📗 **APROBADO** — el bloqueante · cadena 2

Nada más funciona hasta que se vista.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`** su propio pie | Etiqueta de óbito: *Gutiérrez, Cristian* — y **un número: 14** |
| 2 | **`Mirar`** los cajones de pertenencias | Diez, numerados. Sin el número es abrir diez |
| 3 | **`Abrir`** el cajón **14** | Su ropa · la billetera **vacía** · el celular **sin batería** · **las llaves de Felipe Solá** |
| 4 | **`Usar`** la ropa | Se viste. Se va el blureado. Se desbloquea la habitación |
| 5 | *(automático, en el bolsillo)* | **La servilleta del BAR 27** 📗 *(R21)* |

**Enseña `Mirar`, `Abrir` y `Usar` sin un cartel.** Y lo primero que hace el jugador en todo el juego es
**leer su propio certificado de muerte para averiguar dónde le guardaron la vida**.

📌 **La etiqueta se le sale al calzarse** — nadie se pone un zapato sobre una etiqueta atada al dedo
gordo. Queda en el inventario, y con eso **muere sola la contradicción** de sacarle los zapatos a un
cuerpo descalzo.

📌 **La billetera vacía y el celular muerto no son color:** son el enunciado del problema. Sin plata y
sin teléfono, a 100 km.

📌 **La servilleta está en el pantalón** 📗 *(R21)*. **Un solo puzzle le devuelve la ropa, las llaves y la
misión.** Y como ese pantalón estuvo guardado bajo llave en el cajón 14 del hospital, **la servilleta no
debería estar ahí: es la prueba física de que el BAR 27 pasó de verdad** y no fue una alucinación de
agonía.

🟡 **Pide una línea de Tocho al encontrarla** — el jugador va a notar que no debería estar ahí, y esa
línea es un regalo, no un parche.

### Cómo quedó en Unity (autor, 2026-11-28) 📗

Esto **manda sobre la tabla de arriba** en lo que se contradiga:

- **Al despertar, el inventario está vacío.**
- El cajón de pertenencias de Cristian es el **37** (de 50, cajonera con teclado). Imagen:
  `output/escenarios/esc_morgue_penna/cajon-interior-pertenencias-cristian-v2.png`.
- Al abrirlo, cada objeto se muestra en grande y Cristian lo comenta *(actualizado el 2026-11-29 para agilizar ritmo)*:
  1. MP3: *«¿Y este MP3? Parece modificado. Atrás tiene un sticker… Después lo leo bien.»* *Examinar* el MP3 después: *«Tiene un sticker atrás: «Modificado en el BAR 27 — elegí un tema de verdad, apretá el rayo y apuntale al parlante infectado.»»*
  2. Billetera: *«La billetera… vacía, salvo papeles viejos.»*
  3. Mapa: *«Y el mapa de la zona. Me va a venir bien.»*
  4. Servilleta: se abre en pantalla (el jugador lee los seis pasos y la PD directamente en la imagen) y Cristian reacciona en dos líneas cortas: *«¿Una servilleta del BAR 27 adentro del cajón del hospital? Bueno… parece que no fue un sueño.»* / *«Paso uno: ir a Felipe Solá y hablar con Wipi, mi planta.»* Queda `ServilletaLeida` en sí.
- Los cuatro objetos entran **juntos** al inventario con el sonido de recoger.
- **No hay llaves ni celular** (autor, 2026-11-28). La casa de sus papás no necesita llave.
- La camilla (`Camilla derecha: Arrastrar`) ya no pide las llaves: pide la servilleta, y si falta Cristian
  dice *«Si me voy a ir de acá, no me voy sin mis cosas. La billetera, el MP3… tienen que estar guardados
  en algún lado.»* *(2026-11-30: corregido en `Morgue.unity` el `skipAction: -1` → `1` de `1297410634` para que esta pista suene siempre que se intente arrastrar la camilla antes de abrir el cajón 37, y limpiados los últimos «en principio» en `Morgue.unity` e `Intercomunicador_Ready.asset`.)*
- **`Usar` la cajonera:** Cristian camina hasta el costado del mueble (`Marker2D: cajonera`) y recién ahí dice *«¡Uff, son 50 cajones! ¿Cuál querés abrir?»* y aparece el teclado.
- **Ritmo:** cada objeto y línea corta del cajón 37 queda 1,2 s en pantalla (`[wait:1.2]`), sin recitar los seis renglones de la servilleta uno por uno.
- **Mapa grande en Bahía Blanca** (autor, 2026-11-28): Cristian está en Bahía, así que la púa naranja marca Bahía Blanca (en color) y Felipe Solá aparece habilitado; al tocarlo: *«Son 150 kilómetros. Necesito que alguien me lleve.»* Ver el paso a paso de Felipe Solá.
- Ficha de la servilleta: `output/items/item_servilleta/item_servilleta.md`.

---

## Nodo 2 · `pz_leer_la_planilla` 📗 **APROBADO** — cadena 1

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`** la planilla | 📗 *(autor, 2026-11-14)* Dos filas importan: ***Gutiérrez, Cristian* — destino Bahía Blanca.** ***Pérez, Juan* — 8:10 — destino Darregueira.** 📗 Cristian: *"A mí me dejan acá. Y Darregueira… eso queda pasando Felipe Solá."* |
| 2 | **`Mirar`** la servilleta del BAR 27 | 📗 *"Felipe Solá. Y el único que sale para ese lado es Juan Pérez."* Todavía **no** aparece el objetivo: falta saber si el traslado para en Felipe Solá (lo dice el chofer, nodo 3) |
| 4 | *(en el mismo `Mirar`)* | La planilla tiene una columna **AVISADO** 📗 *(autor, 2026-11-14)*. En las filas de los demás hay una marca. **En la de *Gutiérrez, Cristian* está vacía.** En la de Juan Pérez, un *"s/flia."* |
| — | **`Mirar`** el reloj *(opcional)* | *"Las ocho. O las ocho de ayer, andá a saber."* Da la hora y **mata la expectativa de cronómetro** |

---

# ESCENARIO B · `esc_playon_penna` 🟡 nuevo

El playón de servicio del subsuelo. La ambulancia con las puertas de atrás abiertas. El chofer fumando
al lado. Primer exterior del juego.

⚠️ **Cuesta un fondo nuevo** — el gasto más caro del demo. Sube de 9 a 10 escenarios.

---

## Nodo 3 · `pz_la_placa` 🟡 — cadena 1 · el nodo de información

🟢 **Base del autor (R20).** El mecanismo entero es suyo.

**Salir no es un puzzle: es una puerta.** Está vestido, y un hombre vestido en el subsuelo de un
hospital público no llama la atención — parece personal, o un familiar.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`** el piso de la puerta de servicio | Se nota un **desnivel**, una marca en el piso: *"No sé… esa parte se nota distinta. Como si hubiera un mecanismo abajo."* |
| 2 | **`Abrir`** la puerta | → `esc_playon_penna` |
| 3 | **`Hablar con`** el chofer | Espera el cuerpo que va a **Darregueira**. 📗 *(autor, 2026-11-14)* **Para en Felipe Solá, que queda a mitad de camino, a cargar combustible y a descansar un rato.** Se le pide que lo lleve: **no puede.** Reglamento, seguro, la lista |
| 3b | *(automático, si ya leyó la planilla)* | 📗 **Cristian se da cuenta de que tiene que hacerse pasar por Juan Pérez.** 📗 *"Si no me lleva vivo… me lleva Juan Pérez."* *(aprobado por el autor, 2026-11-14)* Objetivo: **subirse al traslado de las 8:10 como Juan Pérez** |
| 4 | Preguntarle por la marca del piso | **Y acá está todo** |

### Lo que explica el chofer, que es el puzzle entero sin resolverlo

La marca es una **placa de peso**. Detecta que hay **una camilla apoyada encima y con peso arriba** —las
dos cosas— y le manda una **alarma al smartwatch**: hay un cuerpo listo.

**Y por qué existe:** está **peleado con el camillero**. Con la placa, el camillero deja la camilla en la
puerta y se va; él entra después y la busca. **No se tienen que ver nunca.**

> **La vulnerabilidad del hospital no es incompetencia: es que dos empleados pagaron un gadget de su
> bolsillo para no saludarse.**

Y eso resuelve, sin un solo puzzle, el problema que hundió doce versiones anteriores: **el camillero no
hay que sacarlo de la habitación, porque nunca está.** No está por procedimiento.

📌 **La placa pide camilla + peso**, no solo peso: cierra solo el atajo de pararse encima.

### Lo que explica el chofer del camillero 📗 *(autor, 2026-11-14)*

Si se le pregunta por el camillero (o por la planilla): **el camillero, el fumón, es el que les avisa
a las familias de los fallecimientos.** Se droga tanto que lo anota en la columna **AVISADO** de la
planilla, para no avisar dos veces.

Con eso el jugador entiende el peligro sin que nadie lo diga: **la fila de Cristian está sin marcar,
así que alguien va a llamar a su casa.** Ver el nodo 3b.

---

## Nodo 3b · `pz_familia_avisada` — "Que nadie avise" · cadena 2

📗 **Decisión del autor (2026-11-14):** antes de irse en la ambulancia, Cristian **marca en la planilla
que su familia ya fue avisada.** Así nadie llama, nadie se entera, y **Cristian desaparece de la morgue
sin dejar rastro**: en Felipe Solá nadie sabe que murió.

🟡 **Propuesta de mecánica** (falta que el autor la apruebe):

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`** la planilla *(nodo 2)* | La columna AVISADO: su fila, vacía |
| 2 | **`Hablar con`** el chofer *(nodo 3)* | El fumón avisa a las familias y lo anota para no avisar dos veces |
| 3 | **`Mirar`** el guardapolvo del camillero, colgado en el perchero | En el bolsillo: **una birome** (y un porro, un encendedor y un cogollo: ver abajo) |
| 4 | **`Coger`** la birome | Prop de escena, como los papeles: no sale del cuarto |
| 5 | **`Usar`** la birome **con** la planilla | Marca su fila. *"Familia avisada. Técnicamente, me avisé a mí mismo."* |

- 🟡 **La marca del fumón:** las filas marcadas no tienen una tilde sino **una hojita de faso dibujada**.
  Cristian la copia igual. Es gratis, es un chiste visual y le pone cara al camillero sin mostrarlo.
- 🟡 **El bolsillo del guardapolvo** es un buen origen para `item_porro_encendedor_y_cogolo`, que está
  propuesto y sin cablear: Cristian se lo lleva, y en Felipe Solá **es el regalo de reencuentro para
  Wipi**.
- 📌 **Es obligatorio, no opcional.** Si el jugador intenta subirse a la camilla sin haber marcado la
  planilla, Tocho se frena: *"Pará. Si me voy así, a mi vieja le llaman al Negocio."* Sin dead end: no
  se pierde nada, solo no lo deja avanzar.
- 💰 **Coste:** un hotspot nuevo (el guardapolvo en el perchero) y la columna AVISADO en el arte de la
  planilla (`output/escenarios/esc_morgue_penna.md`, el asset 2.e).

---

## Nodo 4 · `pz_hacerse_cargo` 🟡 — cadena 2 · el final

**El objetivo:** hacerse pasar por Juan Pérez, subirse a su propia camilla, taparse, y que lo carguen.

### Camino A — el jugador atento, primer intento

Ya leyó *"8:10 — Juan Pérez"* en la planilla del nodo 2. Si ata los cabos, cambia el papel **antes** de
subirse a la camilla y se lo llevan de una.

| Paso | Acción |
|------|--------|
| 1 | **`Coger`** el papel de la camilla de Juan Pérez |
| 2 | **`Usar`** ese papel **con** su propia camilla |
| 3 | **`Coger`** su papel · **`Usar`** con la otra camilla *(o queda sin papel)* |
| 4 | **`Tirar`** el freno |
| 5 | **`Empujar`** la camilla hasta la placa |
| 6 | **`Usar`** la camilla — se acuesta, **vestido** |
| 7 | **`Usar`** la sábana — se tapa entero |

### Camino B — el jugador distraído: **el fracaso que enseña**

Hace todo sin cambiar el papel. Y no se traba: **el juego le muestra la regla.**

Desde abajo de la sábana, **sin ver nada**:

1. Se dispara la placa.
2. Pasos. **El pitido del smartwatch.**
3. El chofer lee el papel: *"…Gutiérrez. Acá dice **Cristian Gutiérrez**. No me figura en la lista."*
4. *"El camillero cada vez más drogón."* Putea.
5. **Las ruedas volviendo.** Él mismo devuelve la camilla a su lugar, y se va.

Y ahí el objetivo se enuncia solo, en boca de Tocho:

> *"¿Y ahora cómo hago para que me lleve?"*

**Por qué esto es mejor que hacérselo deducir:**

| | |
|---|---|
| **Cero dead end** | la camilla vuelve sola. Nada se pierde, nada se rompe |
| **Fair play por demostración** | el jugador **ve** la regla ejecutarse. Nadie tiene que adivinar una regla abstracta |
| **El atento cobra, el distraído aprende** | el fracaso es una **red de seguridad**, no un paso obligatorio |
| **La devuelve él** | el jugador no repite el tramo de empujar: el segundo intento son cuatro clics |
| **Y es una buena escena** | todo pasa **a ciegas, bajo la sábana**: se oye el smartwatch, se oye leer su propio nombre, se oye putear. No ve nada, y es mejor así |

📌 **Arregla el bug de diseño de la versión vieja.** El debate había encontrado que ahí *"el jugador
atento se trababa por entenderlo bien"*. Acá el atento **cobra** por entenderlo bien.

📌 **Ya no hace falta la firma.** Era el mecanismo que yo había inventado para forzar el cambio de papel;
la placa y la lista lo fuerzan mejor. **Una regla menos que explicar.**

**Y ahí la barra de verbos queda casi vacía.** No se puede `Hablar con`, ni `Coger`, ni caminar. Lo único
encendido es `Mirar`, y no hay nada que mirar. **La interfaz dice que ahora es carga y no persona.**

---

## Nodo 5 · `pz_el_traslado` — la puerta · no se interactúa

**Nada que hacer. Es la recompensa, y sin cronómetro:** lo disparó el jugador al terminar de estar listo.

Con el papel correcto: la placa, el smartwatch, los pasos, **el nombre que coincide**, las ruedas, la
rampa, las puertas de atrás.

**El chofer no le mira la cara. No le mira la cara a ninguno.**

→ `esc_ambulancia`

---

## La cadena

```
pz_la_ropa ──┬──→ pz_leer_la_planilla ──┐
 (aprobado)  │       (aprobado)          ├──→ pz_familia_avisada ──┐
             │                           │    (autor, 2026-11-14)   ↓
             └──→ pz_la_placa ───────────┴───────────────────────→ pz_hacerse_cargo ──→ pz_el_traslado
                  (el chofer explica         (con red de seguridad:
                   la placa y la lista)        el intento fallido enseña)
```

Profundidad máxima **3**. **Dos frentes en paralelo** desde que se viste: la planilla por un lado, la
puerta de servicio por el otro.

| | Valor |
|---|---|
| Nodos | **4** (2 aprobados + 2 nuevos) |
| Red de seguridad | **sí** — el intento con el papel equivocado enseña la regla sin trabar |
| Minutos | **~7-8** de un demo de 20-30 |
| Verbos usados | `Mirar` `Abrir` `Coger` `Usar` `Tirar` `Empujar` `Hablar con` — **7 de 9** |
| Verbos efímeros | **ninguno** |
| Items nuevos | **ninguno**. Los dos papeles son **props de escena**, no items: se cogen y se usan en el mismo cuarto y no salen (techo de 10 items) |
| Escenarios | **+1** (`esc_playon_penna`) |
| NPCs con walk cycle | **ninguno nuevo** |

---

## Lo que se cae de las versiones anteriores

| Descartado | Por qué |
|-----------|---------|
| Cortar el térmico / el silencio | **El autor:** el tablero está en la morgue, el camillero **viene** al tablero |
| Golpear las gavetas · el modo ritmo acá | Rechazado. `Golpear` no tiene trabajo en este cuarto |
| Meterse en la gaveta para enfriarse | Rechazado |
| Mover el cuerpo de Juan Pérez a una gaveta | **Error mío:** hay **dos camillas**, Cristian vuelve a la suya |
| Desvestirse | **El autor:** va vestido y tapado |
| Las baquetas de baterista | **Error mío:** Tocho es **voz y primera guitarra**; la baterista es Maira |

---

## Abierto

1. 📗 **Nodos 3 y 4 aprobados** *(R21)*.
2. 📗 **`esc_playon_penna` aprobado** *(R21)*. El demo pasa de 9 a **10 escenarios** — es el gasto más
   caro que se agregó, y compra el primer exterior del juego.
3. 📗 **Maira NO baja a firmar** *(R21)*. Con la placa y la lista no hace falta para nada del puzzle, y
   el beat emocional no vale el minuto. **Su reencuentro con Tocho queda entero para después.**
4. 🟡 **La lápida del cementerio.** Juan Pérez sale como Cristian Gutiérrez, así que en algún lado va a
   haber una tumba con el nombre de Tocho. **`esc_cementerio_felipe_sola` ya está aprobado y Tocho ya va
   a ir a buscar la lápida de Axel.** Que se encuentre con la suya: es gratis y no hay que explicarlo.
   - 🟡 Fleco: la etiqueta del dedo de Juan Pérez sigue diciendo *Pérez, Juan*. Los dos identificadores
     se contradicen y el sistema le cree al papel. O se acepta como parte del chiste —**falla el
     sistema**— o se cambian también las etiquetas, que es un clic más.
5. 📗 **La servilleta está en el pantalón** *(R21)*. Cerrado.

6. 📗 **Nadie se entera de la muerte de Cristian** *(autor, 2026-11-14)*: la planilla queda marcada
   como AVISADO (nodo 3b). En Felipe Solá nadie lo sabe.
   - 🔴 **Fleco:** el cuerpo de Juan Pérez quedó en la morgue con el papel de Cristian, y el hospital lo
     sigue registrando como Cristian Gutiérrez. ¿Qué pasa con ese cuerpo? Si se entierra con su nombre
     sin avisar a nadie, la lápida del punto 4 sigue disponible. Falta decidir.

## Lo único que queda pendiente

🟡 **La línea de Tocho al encontrar la servilleta en el bolsillo.** Es el único hueco de escritura del
escenario, y es el momento en que el juego confirma que el más allá era real.
