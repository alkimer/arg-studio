# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-3.6-flash` |
| **Fecha** | 2026-10-27 |
| **Contexto enviado** | gdd/walkthroughs/morgue_v4.md |

## Pregunta

## ALCANCE DE ESTE ENCARGO
- **En alcance:** el arranque de `esc_morgue_penna` (el fade in y el nodo 1 `pz_la_ropa`), sus ítems `item_etiqueta_cristian`, `item_llaves_casa`, `item_servilleta`, y el protagonista `npc_tocho` (Cristian Gutiérrez).
- **Fuera de alcance:** todo lo demás del juego. Los nodos 2–5 de la morgue (`pz_leer_la_planilla`, `pz_la_placa`, `pz_hacerse_cargo`, `pz_el_traslado`) están aprobados y NO se tocan: solo importan porque dependen de que Cristian salga del nodo 1 vestido, con las llaves y con la servilleta.
- **Ya descartado, NO lo propongas:**
  - `pz_cambio_de_etiqueta` (cambiar la etiqueta del dedo para dejar de ser Cristian): el cambio de identidad se movió al papel de la camilla y el autor rechazó también esa versión.
  - `pz_los_zapatos` (sacarle los zapatos a otro muerto): rechazado por el autor junto con el nodo que lo contenía.
  - `pz_ponerse_frio` ("estás tibio"): rechazado por el autor.
  - `pz_el_silencio` (cortar la térmica): trae al camillero en vez de alejarlo; los cuerpos descongelándose suman gente.
  - Que la ropa sea un ítem de inventario: el demo tiene techo de 10 ítems; la ropa es un cambio de estado.
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de `historia_macro.md` (9 verbos LucasArts), y las leyes de diseño — cero cronómetro, cero muertes, cero dead ends.

## El problema

El canon dice que el juego arranca con Cristian **desnudo** en la morgue, con un **blureado** encima ("¿Qué esperaban ver? Tengan un poco de piedad."), y el primer puzzle es vestirse: Mirar la etiqueta del dedo (número 14) → Abrir el cajón 14 de pertenencias → Usar la ropa. En el bolsillo del pantalón aparece la servilleta del BAR 27 (el bar donde estuvo mientras estaba muerto): como ese pantalón estuvo guardado bajo llave, la servilleta es la prueba física de que el bar pasó de verdad.

El autor ya tiene a Cristian producido **con su traje medio roto del accidente**: 8 caminatas, idle, sprites casi fotográficos sacados de video. Hacer un Cristian desnudo (diseño + 8 caminatas + idle) es demasiado trabajo para el primer minuto del juego. Quiere arrancar usando el Cristian con traje.

## Tres alternativas que propongo (Claude)

**1 · Censura de mosaico (mantiene el canon entero).** Mientras la variable "vestido" es falsa, los mismos sprites del traje se dibujan con un material que rellena la silueta del cuello para abajo con un mosaico color piel (pixelado grueso, tipo censura de TV), la cara queda normal. El chiste del blureado ya es canon; la silueta del traje entallado se lee como cuerpo. Costo: un shader y una variable. Riesgo: que se note que es el traje, o que se vea barato.

**2 · Primer plano fijo (mantiene el canon entero).** El nodo 1 se juega en una pantalla fija en primer plano, desde la camilla: el pie con la etiqueta, la pared de cajones, la mano. Cristian desnudo nunca camina: se ve en una o dos ilustraciones fijas. Al vestirse, fundido y aparece en la sala con el traje. Costo: 1–2 ilustraciones. Riesgo: el primer minuto del juego no es la sala con el personaje caminando.

**3 · Despierta vestido (cambia el canon).** Lo dejaron vestido: hospital público, víctima de accidente sin autopsia todavía, llegó en la bolsa con el traje del choque. Lo que está en el cajón 14 son sus pertenencias en una bolsa sellada por el hospital (billetera vacía, celular muerto, llaves y la servilleta). La servilleta sigue siendo prueba porque la bolsa estaba sellada. El nodo 1 pasa a ser "pz_las_pertenencias". Costo de arte: cero. Riesgo: se pierde el chiste del blureado y el bloqueante "desnudo no hace nada"; hay que inventar por qué no se va sin abrir el cajón (sin llaves no tiene a dónde ir / sin la servilleta no hay misión).

## Lo que te pido

1. Criticá las tres: qué se rompe en cada una (canon, fair play, tono, el primer minuto del juego).
2. Proponé UNA alternativa distinta de estas tres si ves una mejor, que use el Cristian con traje ya producido.
3. Decí cuál elegirías y por qué, en 5 líneas como máximo.
Respondé en español rioplatense, breve y concreto.

## Respuesta

### 1. Crítica de las tres alternativas

* **1 · Censura de mosaico:** **Falla la estética y el tono.** Un shader de mosaico aplicado sobre la silueta de un traje entallado (con solapas y pliegues) no se lee como cuerpo desnudo: parece un traje de látex pixelado o un bug gráfico. En el primer minuto del juego se ve barato y arruina la primera impresión.
* **2 · Primer plano fijo:** **Falla el ritmo y el lenguaje del género.** Un P&C estilo LucasArts necesita mostrar al avatar caminando la sala y enseñarte a usar los 9 verbos en el espacio desde el segundo uno. Arrancar con una pantalla fija tipo *escape room* o *visual novel* posterga la sensación de control espacial y no aprovecha el sprite que ya produjiste.
* **3 · Despierta vestido:** **Falla en la lógica de morgue y en el bloqueante.** Los hospitales no le vacían los bolsillos a un muerto a una bolsa para guardarla en un cajón mientras le dejan el traje puesto. Además, pierde el bloqueante natural ("desnudo no salgo"): estando vestido, lo primero que hace el jugador es cliquear la puerta para irse, y tenés que meter una línea artificial para frenarlo.

---

### 2. Alternativa propuesta: "El inventariado de la Policía"

**Arranca de pie con el traje del accidente, pero sin calzado/efectos personales.**
Llegó en la bolsa de traslado directo del choque; en la morgue pública no lo desvistieron todavía porque espera autopsia, pero la policía/enfermero empaquetó el contenido de sus bolsillos y sus zapatos en la bolsa de pertenencias del Cajón 14.

* **El bloqueante natural:** Si cliquea la puerta de salida descalzo, Tocho se frena solo: *"Ni en pedo salgo a la calle descalzo y sin las llaves de mi casa"*.
* **El flujo del nodo 1:** `Mirar` etiqueta del pie (N° 14) → `Abrir` cajón 14 → `Coger` bolsa de pertenencias (obtiene calzado, llaves, celular muerto, billetera vacía y la servilleta) → `Usar` pertenencias.
* **Por qué funciona:** Mantiene intacto el valor de la servilleta como prueba física (estaba dentro de la bolsa sellada del cajón 14), enseña `Mirar`, `Abrir`, `Coger` y `Usar`, te ahorra el 100% del arte nuevo y mantiene a Tocho caminando la sala desde el fade in.

---

### 3. Mi elección

Elijo la **Alternativa 4 (Despierta vestido + Bolso de pertenencias / Descalzo)**.
Es la única que cuida el presupuesto de arte sin meter shaders raros ni frenar la caminata LucasArts del primer minuto. Resuelve el bloqueante de forma natural (nadie sale descalzo y sin llaves de un hospital a 100 km de su casa) y mantiene la servilleta del BAR 27 como prueba incontrastable por haber estado bajo llave en el cajón 14.
