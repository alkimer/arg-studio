# Walkthrough · La morgue (`esc_morgue_penna`) — v2

> ⚫ **SUPERADO.** Lo reemplazó `morgue_v4.md`, y a ese, la morgue de Unity (2026-12-01). Historial.

> 🟡 **Es la propuesta v2, no canon.** El registro (`entidades.json`) todavía tiene la v1: 6 puzzles con
> `pz_cambio_de_etiqueta` y los dos bugs del debate sin arreglar. Nada de esto se aplica hasta que el
> autor lo apruebe.
>
> **Fuentes:** R14 (los cuerpos desnudos, el papel de la camilla), R15 (barra de 9 verbos), R17
> (`Golpear` efímero), y `gdd/debates/2026-08-27_morgue_puzzles_v2_propuesta.md`.

**7 nodos + la puerta.** Verbos usados: `Mirar`, `Abrir`, `Coger`, `Usar`, `Tirar`, y `Golpear` (efímero).

---

## 0 · Fade in

Cristian está **de pie** junto a una camilla, **desnudo**, con **un blureado** que lo acompaña. No hay
animación de levantarse: el jugador llega cuando ya está parado.

> *"¿Qué esperaban ver? Tengan un poco de piedad."*

Radio a todo volumen: música generada. Luz fluorescente. Diez gavetas de acero en la pared. Un
escritorio con una planilla. Un tablero eléctrico. Una ventana a la oficina del camillero. Un reloj.

**La barra tiene los nueve verbos.** No hay tutorial escrito.

---

## 1 · `pz_la_ropa` — el bloqueante · cadena 2

No se puede hacer nada más hasta vestirse. Cualquier otra acción devuelve la negativa.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`** su propio pie | Una etiqueta de óbito atada al dedo gordo: *Gutiérrez, Cristian* — y **un número: 14** |
| 2 | **`Mirar`** la pared de cajones de pertenencias | Diez cajones numerados. Sin el número, es abrir diez |
| 3 | **`Abrir`** el cajón **14** | Su ropa. La billetera vacía. El celular sin batería. **Las llaves de la casa de Felipe Solá** |
| 4 | **`Usar`** la ropa | Se viste. Se va el blureado. **Se desbloquea el resto de la habitación** |

**Lo que enseña sin un cartel:** `Mirar` da información, `Abrir` abre, `Usar` ejecuta. Y lo primero que
hace el jugador en todo el juego es **leer su propio certificado de muerte para averiguar dónde
guardaron su vida**.

---

## 2 · `pz_leer_la_planilla` — cadena 1

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`** la planilla del escritorio | *"8:10 — Juan Pérez — destino Felipe Solá, con parada en López Lecube a cargar combustible."* |
| 2 | **`Mirar`** la servilleta del BAR 27 *(inventario)* | *"López Lecube. Eso lo leí hoy."* |
| 3 | *(automático)* | Aparece el objetivo: **subirse al traslado de las 8:10** |
| — | **`Mirar`** el reloj *(opcional)* | *"Las ocho. O las ocho de ayer, andá a saber."* Da la hora y **mata la expectativa de cronómetro** |

---

## 3 · `pz_el_circuito` — cadena 3 · ⭐ enseña que escuchar sirve

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`** el tablero | Diez térmicos, **etiquetas borradas**. Bajar el que no es apaga el pasillo, o el cartel de la entrada, o nada |
| 2 | **`Mirar`** la pared de gavetas | Sale un caño. **Se puede seguir con la vista hasta el tablero** → quedan **3 candidatos**, no 10 |
| 3 | **`Tirar`** el candidato 1 | Tocho: *"No. Ese es el pasillo."* |
| 4 | **`Tirar`** el candidato 2 | Tocho: *"El zumbido sigue igual."* |
| 5 | **`Tirar`** el candidato 3 | Tocho: **"Ahí está. Se calló la heladera."** |

**Un térmico es una palanca: `Tirar` es el verbo correcto y no hubo que inventar ninguno.**

**Y no es prueba y error por dos motivos a la vez:** la observación bajó diez a tres, y **los tres
contestan**. El que oye es Tocho, no el jugador — por eso funciona con los parlantes apagados.

---

## 4 · `pz_el_silencio` — cadena 1 · el corazón de la habitación

Con el térmico correcto abajo: **se apaga la refrigeración y se apaga la radio.**

Los cuerpos empiezan a descongelarse —emergencia real— y **por primera vez en diez años hay silencio**.
El camillero sale disparado por los dos motivos a la vez.

**Ahora la habitación es de Cristian.**

---

## 5 · `pz_la_gaveta_hueca` — cadena 2

⚠️ **R17 le quitó la función de tutorial.** `Golpear` no existe fuera de esta habitación, así que lo que
se aprende acá muere acá. Es el mejor candidato de recorte.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | *(automático)* | **Aparece `Golpear` en la barra** — verbo efímero |
| 2 | **`Golpear`** la pared de gavetas | La barra se reemplaza por **el modo ritmo** |
| 3 | Golpear gaveta por gaveta | Las ocupadas suenan **sordas**. Una **resuena** |
| 4 | **`Abrir`** la gaveta hueca | Vacía. Y todavía fría |

⚠️ *Corregido:* esto se justificaba como "el truco de un baterista" y **Tocho no es baterista** —
es voz y primera guitarra. La baterista es Maira. El argumento era falso.

---

## 6 · `pz_ponerse_frio` — cadena 2

**El obstáculo:** taparse no alcanza. **Está tibio**, y el que lo toque se da cuenta.

**Cómo lo aprende el jugador** — el telégrafo: por la ventana, **antes** del apagón, ve al camillero
en su rutina **tocarle la muñeca a un cuerpo** antes de firmar. Se aprende el test mirando a otro
hacerlo.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Usar`** la gaveta hueca | Se mete. Y dice la línea que arregla el bug A1 del debate: |

> *"Todavía está fría. Por un rato. Después de eso, este lugar va a ser problema de otro."*

Una gaveta de acero cerrada **retiene frío mucho después del corte** — por eso en un apagón no se abre
el freezer. La emergencia sigue siendo real y el puzzle funciona.

---

## 7 · `pz_el_papel_de_la_camilla` — el final · cadena 3

**El obstáculo:** para salir tiene que **ser** el cuerpo que sale a las 8:10.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`** la camilla de al lado | Un papel pegado: *Pérez, Juan* |
| 2 | **`Coger`** el papel de Juan Pérez | Lo despega |
| 3 | **`Coger`** su propio papel | Ahora tiene los dos |
| 4 | **`Usar`** el papel de Juan Pérez **con** su camilla | Su camilla dice **Juan Pérez** |
| 5 | **`Usar`** su papel **con** la camilla de al lado | La otra dice **Cristian Gutiérrez** |
| 6 | **`Usar`** los zapatos *(beat)* | Se los saca. **Los cadáveres están descalzos.** Peleó por vestirse y ahora deshace una parte |
| 7 | **`Usar`** su camilla | Se acuesta. *(Antes del paso 4: "Así no. Todavía soy yo.")* |
| 8 | **`Usar`** la sábana | Se tapa **entero** — si no, se le ve la ropa |

**Y ahí la barra de verbos queda casi vacía.** No se puede Hablar, ni Coger, ni caminar. Lo único
encendido es `Mirar`, y no hay nada que mirar. **La interfaz dice que ahora es carga y no persona.**

---

## 8 · La puerta — `pz_el_traslado`

**Nada que hacer. Es la recompensa.** Sin cronómetro: el mundo esperaba a que estuviera listo.

Desde abajo de la sábana, a ciegas:

1. La puerta se abre.
2. **La luz se prende.**
3. **La radio vuelve a todo volumen** — el camillero la prende él, maldiciendo el apagón.
4. Las ruedas de la camilla.

**Cero animación de NPC: el jugador no ve nada porque está tapado.** Y la música generada volviendo es
lo último que se escucha en la morgue — **el mundo se la impone, no la eligió él.**

🟡 *Sin decidir:* si **Maira** baja a firmar el papeleo, lee el papel y escribe *"Juan Pérez"*. La única
persona que debería reconocerlo lo certifica como otro hombre.

→ `esc_ambulancia`

---

## El grafo

```
pz_la_ropa ──┬─→ pz_leer_la_planilla ──────────────────┐
             │                                          │
             └─→ pz_el_circuito → pz_el_silencio ──┬───┤
                                                    │   │
                              pz_la_gaveta_hueca ←──┘   │
                                       │                │
                                 pz_ponerse_frio ───────┤
                                                        ↓
                                       pz_el_papel_de_la_camilla → pz_el_traslado
```

**Dos frentes en paralelo** desde que se viste: la planilla por un lado, el tablero por el otro. Eso es
el arreglo A2 del debate — borrar la arista falsa que hacía de la habitación una fila india.

---

## 🔴 Dos agujeros que encontró este walkthrough

### 1 · ¿De dónde sale la servilleta del BAR 27?

`pz_leer_la_planilla` necesita **`item_servilleta`** para cerrar. Pero **R14 dice que despierta
desnudo**, y la servilleta se la dieron **en el otro mundo**, después de morir. No puede estar en el
cajón de pertenencias: el hospital no catalogó una servilleta del más allá.

🟡 **Propuesta: despierta desnudo con una sola cosa en la mano.** Lo que volvió con él del otro lado no
es su ropa, **es el encargo**. Y es un chiste que se escribe solo: desnudo, blureado, con una servilleta
de bar en la mano. Además, agarra el primer objeto del inventario antes de tener inventario.

### 2 · La etiqueta del dedo todavía dice *Cristian Gutiérrez*

Cambia el papel de la camilla, pero **sigue teniendo su propia etiqueta de óbito atada al dedo** — la
misma que usó para encontrar el cajón 14. Si alguien la lee, la suplantación se cae.

Hoy lo tapa que **se cubre entero, incluidos los pies**, que es un motivo más para el paso 8. Pero es
frágil: depende de que nadie levante la sábana. Y si Maira baja a firmar, **la levanta**.

🟡 **Propuesta: se saca la etiqueta y se la guarda en el bolsillo.** Un paso más en el nodo 7, gratis, y
es el mejor beat del cuarto: **guardarse en el bolsillo el papel que dice que estás muerto.** Cierra el
agujero y le da al jugador un objeto que va a volver a importar.
