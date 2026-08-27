# Propuesta · La morgue y el playón, v3 — desde la base del autor (R19)

> 🟡 **Los nodos 3 a 6 son propuesta.** Los nodos 1 y 2 están **aprobados** (R18) y no se tocan.
> La base —puerta de servicio, el playón como segundo escenario, el chofer que no puede llevarlo, y que
> el final es hacerse pasar por Juan Pérez, acostarse y taparse— es **canon del autor (R19)**.

## Lo que hace que esta versión funcione y las otras no

**Los dos puzzles aprobados ya contenían todo.** No hace falta inventar props: hace falta usar dos veces
los que ya están.

**La etiqueta del dedo hace tres trabajos, y son tres trabajos distintos:**

| # | Cuándo | Qué hace | Dirección |
|---|--------|----------|-----------|
| 1 | Nodo 1 · **aprobado** | Le dice **quién es**, para recuperar su vida: el número 14, su ropa, sus llaves | le devuelve la identidad |
| 2 | Nodo 5 | Le dice al mundo que **es otro** | le quita la identidad |
| 3 | Nodo 7 | Es lo que **Maira lee** para certificarlo | la identidad la firma un tercero |

**Un solo prop, tres funciones, y la segunda es la inversa exacta de la primera.** Eso es lo que la
versión del papel pegado a la camilla no tenía: el papel era un objeto nuevo que el jugador no había
aprendido a leer.

**Y el primer puzzle del juego y el último son el mismo puzzle al revés:** el bloqueante de apertura es
**vestirse**, y el bloqueante de salida es **desvestirse**.

---

## ESCENARIO A · `esc_morgue_penna` — interior 📗 aprobado

## ESCENARIO B · `esc_playon_penna` — 🟡 nuevo

El playón de servicio del subsuelo, afuera de la puerta por donde sacan a los muertos. La ambulancia de
traslado esperando con las puertas de atrás abiertas. El chofer, fumando, al lado.

⚠️ **Cuesta un fondo nuevo**, que es lo más caro del demo. Lo que compra: el vehículo, el chofer, el
primer exterior del juego y la primera vez que se ve el mundo de arriba.

---

## Nodo 3 · `pz_la_puerta_de_servicio` — cadena 1 · el nodo de información

**Está vestido, así que salir no es un puzzle: es una puerta.** Un hombre vestido en el subsuelo de un
hospital público no es sospechoso — parece personal, o un familiar.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`** la puerta de servicio | *"Por acá los sacan. Y por acá salen."* |
| 2 | **`Abrir`** la puerta | → `esc_playon_penna` |
| 3 | **`Hablar con`** el chofer | Está esperando que le carguen **el cuerpo que va a Felipe Solá**. Se le pide que lo lleve. **No puede.** Reglamento, seguro, la lista |

**La línea que planta todo el final sin regalarlo** — el chofer se queja, no explica:

> *"Yo cargo lo que dice el papel. Quince años haciendo esto y no le vi la cara a ninguno."*

**Eso es la regla de dos vías:** el jugador ya leyó en la planilla que a las 8:10 sale **Juan Pérez**.
El chofer acaba de decir que **carga papeles, no personas, y que nunca ve una cara.** Las dos piezas
estaban separadas y el jugador las junta solo. **Nadie le dijo el plan.**

---

## Nodo 4 · `pz_el_verdadero_juan_perez` — cadena 2 · el problema que nadie había visto

**El obstáculo.** Para ser el cuerpo de las 8:10 hay que ocupar esa camilla. **Y ya hay alguien en
ella.** No es un detalle: es el problema central y ninguna versión anterior lo había planteado.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Mirar`** la planilla *(segundo uso del objeto aprobado)* | Además del traslado, la planilla lleva **la ocupación de las gavetas**. Hay un número libre |
| 2 | **`Tirar`** el freno de la camilla | Se suelta. **Es una palanca: `Tirar` encuentra por fin su trabajo** |
| 3 | **`Empujar`** la camilla | **A un muerto no se lo alza: se lo rueda.** Hasta la gaveta libre |
| 4 | **`Abrir`** la gaveta libre + **`Empujar`** el cuerpo | Juan Pérez adentro |

**Y acá está el peso que le faltaba a la habitación.** Cuando en el nodo 5 le ponga su propia etiqueta,
**Juan Pérez va a ser enterrado como Cristian Gutiérrez.** Va a haber una tumba en algún lado con el
nombre de Tocho.

🟡 **Y eso se cobra solo, gratis, dos escenas después:** `esc_cementerio_felipe_sola` ya está aprobado y
Tocho ya va a ir a buscar la lápida de Axel. **Que se encuentre con la suya.** El juego no tiene que
decir nada; el jugador ya sabe de dónde salió.

**Por qué la solución no es adivinable y sí deducible:** no hay que golpear gavetas ni probar diez. La
información está **escrita en el objeto que el jugador ya sabe leer** — la planilla, que en el nodo 2 le
dio el objetivo. **El mismo documento resuelve dos puzzles con dos datos distintos.**

---

## Nodo 5 · `pz_las_dos_etiquetas` — cadena 2 · la inversión

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Coger`** su propia etiqueta | **Se saca del dedo su propio certificado de muerte** |
| 2 | **`Coger`** la etiqueta de Juan Pérez | |
| 3 | **`Usar`** su etiqueta **con** el pie de Juan Pérez | Ahora el de la gaveta es *Gutiérrez, Cristian* |
| 4 | **`Usar`** la etiqueta de Juan Pérez **con** su propio pie | Ahora él es *Pérez, Juan* |

**El objeto que en el primer puzzle le devolvió la ropa, las llaves y el nombre, en el último se lo
quita.** Y el gesto físico —atarse en el dedo el nombre de un desconocido— es la renuncia entera del
personaje en una acción, sin una línea de diálogo.

🟡 **Guardarse la propia etiqueta un momento antes de entregarla** es el mejor beat del cuarto: tener en
la mano el papel que dice que estás muerto, y elegir dárselo a otro.

---

## Nodo 6 · `pz_hacerse_cargo` — cadena 3 · el final

**Dos obstáculos, y los dos tienen causa visible en el mundo. Ninguno es adivinanza.**

| Obstáculo | Dónde lo aprendió el jugador |
|-----------|------------------------------|
| **Está vestido, y los muertos están desnudos** | Lo vio: **Juan Pérez estaba desnudo en la camilla de al lado** desde el fade in (R14) |
| **El chofer le acaba de ver la cara** | Pasó hace dos minutos, en el nodo 3. **Por eso hay que taparse ENTERO** — no por la ropa: por la cara |

**Ese segundo obstáculo es el que le da sentido a taparse.** No es una precaución genérica: es que el
tipo que lo va a cargar acaba de hablar con él.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **`Usar`** la ropa | Se desviste. **El primer puzzle del juego, al revés** |
| 2 | **`Usar`** la ropa **con** la camilla | La deja hecha un bulto **en la bandeja de abajo de la camilla**, donde van los papeles y el equipo. La necesita en Felipe Solá |
| 3 | **`Usar`** la camilla | Se acuesta |
| 4 | **`Usar`** la sábana | Se tapa entero |

**Y ahí la barra de verbos queda casi vacía.** No se puede `Hablar con`, ni `Coger`, ni caminar. Lo
único encendido es `Mirar`, y no hay nada que mirar. **La interfaz dice que ahora es carga y no
persona.**

---

## Nodo 7 · `pz_el_traslado` — la puerta · no se interactúa

**Nada que hacer. Es la recompensa, y sin cronómetro:** el mundo esperaba a que estuviera listo.

Desde abajo de la sábana, a ciegas:

1. **Maira baja a firmar.** Le levanta la sábana del pie —lo único que asoma— **lee la etiqueta**, escribe
   *Juan Pérez*, firma y se va. 🟡 *sigue sin decidir, pero acá tiene su lugar exacto.*
   - **La única persona que debería reconocerlo lo certifica como otro hombre**, usando el papel que él
     acaba de falsificar. Y **no la hace incompetente**: hizo el procedimiento correcto. Falla el
     sistema, no ella.
2. Entra el chofer. **No le mira la cara, porque no le mira la cara a ninguno** — lo dijo él mismo.
3. Las ruedas. La rampa. Las puertas.

→ `esc_ambulancia`

---

## La cadena

```
pz_la_ropa ─────┬──→ pz_leer_la_planilla ──→ pz_la_puerta_de_servicio ──┐
   (aprobado)   │        (aprobado)              (habla con el chofer)   │
                │                                                        ↓
                └────────────────────────→ pz_el_verdadero_juan_perez ──┤
                                                       │                 │
                                            pz_las_dos_etiquetas ────────┤
                                                       │                 │
                                                pz_hacerse_cargo ────────┤
                                                                         ↓
                                                              pz_el_traslado
```

**5 nodos + la puerta.** Profundidad máxima 3. Dos frentes en paralelo desde que se viste.

| | Valor |
|---|---|
| Nodos | **5** (2 aprobados + 3 nuevos) |
| Minutos estimados | **~10** |
| Items nuevos | **1** (`item_etiqueta_juan_perez`, que ya está en el registro) |
| Verbos usados | `Mirar` `Abrir` `Coger` `Usar` `Tirar` `Empujar` `Hablar con` — **7 de 9** |
| Verbos efímeros | **ninguno** |
| Escenarios | **+1** (`esc_playon_penna`) |

**Siete de los nueve verbos se enseñan en la primera habitación, cada uno haciendo lo que dice que
hace.** `Cerrar` y `Dar` quedan sin estrenar — y `Dar` no tiene a quién en este cuarto.

---

## Lo que hay que decidir

1. ⚖️ **¿Se aprueba la cadena?** Nodos 4, 5 y 6.
2. ⚖️ **¿Entra `esc_playon_penna`?** Es un fondo nuevo, el gasto más caro del demo. Sube el demo de 9 a
   10 escenarios.
3. ⚖️ **¿Maira firma leyendo la etiqueta?** Toca su ficha.
4. 🟡 **¿Se cobra la lápida en el cementerio?** Es gratis y el escenario ya está aprobado.
5. 🔴 **¿De dónde sale la servilleta del BAR 27?** Sigue abierto: `pz_leer_la_planilla` la necesita y
   R14 dice que despierta desnudo. Propuesta: **despierta con ella en la mano** — lo que volvió con él
   del otro lado no es su ropa, es el encargo.
