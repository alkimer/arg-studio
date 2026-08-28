# Debate · Los puzzles de la morgue (`esc_morgue_penna`)

| | |
|---|---|
| **Fecha** | 2026-08-27 |
| **Autor** | `agente-puzzles` (subagente local) |
| **Crítico** | Gemini `gemini-3.1-flash-lite-preview` |
| **Contexto enviado** | `gdd/demo_puzzles.md`, `gdd/referencias/benchmark.md`, `gdd/RELACIONES.md` |
| **Alcance** | Diseño de puzzles. **Sin arte**: el crítico no vio imágenes, por pedido del autor humano |

> **Nota.** El registro del debate anterior sobre el **escenario** de la morgue se escribió y
> desapareció del disco. Su hallazgo grave se arrastra acá en sección Heredado, porque sigue esperando
> decisión.

## Lo que las dos partes defienden

- **`pz_el_silencio`.** El crítico lo llama "la joya del demo" y el autor lo sostiene: condiciona al
  jugador —*acá el silencio es poder*— y es la metáfora del juego en una acción.
- **La premisa de identidad de `pz_cambio_de_etiqueta`.** El autor la defiende sola: el crítico la
  atacó por dos lados a la vez y **quedó sin defensor del lado externo**.

## Resoluciones

| # | Hallazgo | Crítico | Autor | Resolución |
|---|----------|---------|-------|------------|
| **A1** | **`pz_el_silencio` rompe `pz_ponerse_frio`, y el grafo obliga a ese orden** | no lo vio | lo encontró | 🔥 ✅ **aplicar** — verificado |
| **A2** | **Arista falsa: `pz_cambio_de_etiqueta` → `pz_el_silencio`** | no la vio | la encontró | ✅ **aplicar** — verificado |
| H1 | El tutorial no enseña los verbos | verb-check en la etiqueta del pie | premisa sin resolver (el Sistema de interacción vacío) **y caso factualmente errado**; pero hay un bug mayor debajo | ⚖️ **bloqueado por el Sistema de interacción** · ✅ el bug real sí se arregla |
| H2 | Cuello de botella de la información | *"tengo diez minutos"* | acepta el problema, **rechaza la línea: promete un timer que el diseño prohíbe** | ✅ **aplicar** con las 3 piezas del autor |
| H3 | Moon logic en el cambio de identidad | el camillero entra y confirma | no es moon logic; y meter al camillero **desarma `pz_el_silencio`** | ✅ **aplicar** la contrapropuesta: **la que confirma es Maira** |
| H4 | Pixel hunting en la ventana | comentario al acercarse | **premisa falsa** (game over prohibido) y **fuera de alcance** (composición) | ✅ aviso automático, con **otro disparador** |
| H5 | Densidad excesiva: "7 puzzles" | fusionar planilla + etiqueta | los números están mal; y la fusión **borra la rampa de entrada** | ❌ rechazada · ✅ **cortar `pz_los_zapatos`** en su lugar |

---

## A1 · 🔥 El puzzle estrella rompe al de al lado, y el grafo fuerza ese orden

**Verificado de forma independiente** en el registro y en la prosa:

```
pz_el_silencio → desbloquea → ['pz_los_zapatos', 'pz_ponerse_frio']
```

- `pz_el_silencio` corta el térmico, y `demo_puzzles.md` dice qué apaga: *"la refrigeración —los
  cuerpos se descongelan, emergencia real— y la radio"*.
- `pz_ponerse_frio` pide *"meterse un rato en la **gaveta refrigerada**"*.

**La única secuencia permitida es la que no funciona.** Y es peor por la ley de diseño del juego: la
habitación le pide al jugador creer que el mundo tiene física real —cortar la luz descongela cuerpos,
el metal suena, estar tibio te delata— y dos minutos después le pide meterse en una heladera que él
mismo desenchufó. **El jugador atento se traba por entenderlo bien** y el distraído lo resuelve: eso
invierte el premio del juego.

**Arreglo aprobado — una línea, y no es un parche, es la descripción correcta.** Una gaveta de morgue
cerrada, de acero y aislada, **retiene frío mucho después del corte** — la misma razón por la que en
un apagón te dicen que no abras el freezer. Y la emergencia sigue siendo real, porque en una hora eso
es un desastre. Las dos cosas son verdad a la vez. Tocho lo dice al meterse, en su registro de irse
a un detalle logístico cuando algo le duele:

> *"Todavía está fría. Por un rato. Después de eso, este lugar va a ser problema de otro."*

Se sostiene el motivo del camillero, se sostiene el puzzle, se premia al que prestaba atención, y **la
urgencia del traslado queda narrada sin un solo cronómetro** — que es lo que H2 buscaba y pedía mal.

## A2 · ✅ Una arista de la cadena es falsa

`pz_cambio_de_etiqueta → desbloquea → pz_el_silencio`, verificado. **Cambiarle la etiqueta a un
cadáver no habilita cortar un térmico:** no hay relación causal, es orden impuesto.

Y con esa arista la morgue es una **fila india estricta** —planilla → etiqueta → silencio →
{zapatos, frío} → traslado— sin nada en paralelo. Borrarla deja al jugador con **dos frentes abiertos
desde el minuto uno**, y una habitación con dos frentes se siente más chica que una con seis tareas
en orden fijo. Es, exactamente, por qué los 26 puzzles de Monkey Island se sienten livianos.

## H1 · ⚖️ Bloqueado por el Sistema de interacción, con un bug real debajo

**El caso del crítico es factualmente errado:** `pz_ponerse_frio` no usa `TOCAR` — la gaveta se abre
con `USAR`. `TOCAR` sobre las gavetas es el descubrimiento *opcional*, y la pista de la temperatura
es que **taparse no alcanza porque está caliente**. Nadie se traba ahí por no conocer `TOCAR`.

**Y su premisa no se puede resolver:** el **Sistema de interacción** de `historia_macro.md` *"Sistema de interacción"* **está
vacío** (verificado). Los cuatro juegos del benchmark muestran los verbos en pantalla siempre; si ARG
tiene barra de verbos, "el jugador no sabe que `TOCAR` existe" es imposible por construcción.

**Pero hay un bug peor, y es del autor:** el único lugar del demo donde se enseña `TOCAR` es
**opcional**, y `TOCAR` es **obligatorio en cuatro puzzles posteriores** — `pz_el_golpe_ritmico`,
`pz_la_tablilla`, `pz_el_portal`, y la mecánica en la que se apoya el juego entero. Un tutorial
saltable para un verbo obligatorio falla dos horas después, en la tapera, donde ya no hay quién lo
arregle.

**Arreglo aprobado, sin agregar un puzzle: `TOCAR` es cómo se encuentra la gaveta vacía.** Golpear la
pared: las ocupadas suenan sordas, la hueca resuena. Mismo nodo, `TOCAR` obligatorio dentro de la
morgue, percusión real —golpear para encontrar un vacío es práctica de verdad y es **el truco de un
baterista** ⚠️ *falso: Tocho es voz y primera guitarra; la baterista es Maira*— y el puzzle sube de "meterse en la caja" a
"encontrar qué caja".

🔴 **Y se rechaza el verb-check en la etiqueta del pie:** la etiqueta se lee con `MIRAR` y es canon que
es "el primer objeto que el jugador lee en el juego". Forzar `TOCAR` ahí enseña el verbo equivocado —
quedaría leído como *palpar para inspeccionar*, sinónimo de `MIRAR`. En este juego `TOCAR` significa
**hacer sonar**. Enseñarlo sobre un papel envenena el verbo para el resto de la partida.

## H2 · ✅ El problema es real, la solución del crítico lo empeora

El diagnóstico invoca un mecanismo prohibido: *"el tiempo es un disparador de eventos"*. **El tiempo
no dispara nada** — `demo_puzzles.md` sección 2 lo veta: *"Que el reloj NO sea un cronómetro real. Un timer
en el puzzle tutorial es cruel."* Su línea —*"tengo diez minutos"*— **promete una cuenta atrás que no
existe**: el que la cree juega mal el tutorial, y cuando descubre que no había reloj, el juego le
mintió en su primera habitación.

El problema de fondo sí es real pero es otro: **el objetivo del cuarto no se enuncia nunca.** Tres
piezas aprobadas:

1. **La planilla se ata a la servilleta, no al reloj.** *"…con parada en López Lecube."* → *"López
   Lecube. Eso lo leí hoy."* Cumple la regla de dos vías con el item que ya carga, y la servilleta
   hace por fin su trabajo de diario de misión.
2. **El reloj da la hora sin prometer un timer:** *"Las ocho. O las ocho de ayer, andá a saber."* Un
   reloj parado en un hospital público es verosímil, entrega el número, mata la expectativa de
   cronómetro, y convierte en chiste el "parece decorativo" que señaló el crítico.
3. **El objetivo se dice una vez, por bandera y no por tiempo.** Cuando la planilla y la servilleta
   están leídas: una línea y un `Objective` — *"Subirse al traslado de las 8:10"*.

## H3 · ✅ Maira firma el papeleo usando la etiqueta

No es moon logic: la cadena es *"a las 8:10 sale un cuerpo hacia Felipe Solá → quiero ir → tengo que
ser ese cuerpo"*, dos pasos escritos en pantalla. Y la pregunta *"¿por qué se lo llevarían?"* está
contestada en los primeros treinta segundos: **despierta con una etiqueta de óbito en el pie**. La
institución ya lo procesó como cadáver sin notar que estaba tibio; el jugador **está usando** esa
ceguera desde el fade in.

Lo que el crítico intuye sin nombrarlo sí es real: **el jugador hace la cosa más audaz del cuarto y
el mundo no le contesta nada.** Pero su solución mete al camillero en la sala, y eso **desarma
`pz_el_silencio`** —el chiste es que está al lado y el puzzle es sacarlo del edificio— y paga un walk
cycle donde `modo_demo.md` dice que solo Tocho y Maira lo necesitan.

**La contrapropuesta es mejor que las dos versiones:** Maira ya tiene que bajar a firmar el papeleo
del difunto. Que **la firma use la etiqueta**: lee la etiqueta del pie, escribe "Juan Pérez" en la
planilla, y se va. Cero NPC nuevo, cero animación nueva, y es más cruel — **la única persona que
debería reconocerlo lo certifica como otro hombre.** Fusiona el beat emocional del demo con el
feedback del puzzle, y el papeleo que entierra a Juan Pérez como Cristian Gutiérrez **se firma en
cámara**.

Riesgo vigilado: no la hace incompetente. Ella hace el procedimiento correcto —leer la etiqueta—; la
que está mal es la etiqueta. **Falla el sistema, no ella**, que es el chiste del hospital entero.

## H4 · ✅ El aviso sí, la premisa no

*"Un **game over** porque no sabía que el camillero estaba mirando"* — **el game over está
prohibido**: cero muertes y cero dead ends, política registrada. Y *"la ventana es chica"* es una
afirmación de composición: **el crítico se fue del alcance** que el propio encargo le fijó.

Se acepta el aviso automático, pero **por telégrafo de la necesidad**, no por pixel hunting: el
jugador tiene que conocer el obstáculo antes de tener la herramienta. Mejor disparador: **el primer
intento de salir por el portón**, porque una línea se lee cuando contesta una pregunta que el jugador
acaba de hacer.

Y la segunda vía es gratis y ya está en la ficción: **la radio se oye desde la oficina.** Eso no es
accesibilidad, **es el setup de `pz_el_silencio`**: no se puede construir "nadie escuchó silencio en
diez años" sin establecer primero el sonido.

## H5 · ❌ La fusión no · ✅ Cortar `pz_los_zapatos`

Los números del crítico están mal: auditó el recuento de un documento y la prosa de otro sin notar
que se contradicen. Y comparar 5 puzzles en un cuarto contra MI1 1,3 / DOTT 1,0 / FT 1,4 no dice
nada, porque el propio benchmark avisa que esos promedios *"incluyen pantallas de tránsito"*. **La
métrica correcta son minutos: 5 puzzles a ~2 min son 10-12 minutos en el primer cuarto, de un
objetivo de 20-30. Entre 40% y 50% del demo en una habitación.** Eso es ritmo, no densidad.

**Se rechaza fusionar planilla + etiqueta:** fusiona el puzzle de **información** con el de **acción**,
que son las dos cosas distintas que el tutorial tiene que enseñar; borra la única cadena 1 del
cuarto, que es la rampa de entrada de la curva *corta-corta-corta-larga*; toca canon de R11, donde
`npc_tocho.md` nombra la etiqueta y la planilla **como dos objetos**; y ahorra un minuto de diez.

**En su lugar se degrada `pz_los_zapatos` a beat dentro de `pz_cambio_de_etiqueta`.** Ya está en la
camilla de Juan Pérez pidiéndole perdón: llevarse los zapatos es la misma acción, el mismo lugar y la
misma incomodidad moral. Es el instinto del crítico —fusionar— aplicado al par correcto: **se fusiona
lo que pasa en el mismo cuerpo, no lo que pasa en dos extremos del cuarto.** Neto: 4 puzzles más la
puerta, un item menos, y el beat de corazón se agranda.

---

## Heredado del debate del escenario · ⚖️ sigue esperando decisión

**El GDD se contradice sobre cuántos puzzles tiene la morgue:** el registro dice **7**,
`demo_puzzles.md` sección 2 dice **5**, `modo_demo.md` dice **6**. Origen: el reordenamiento de R10.

**Este debate lo resuelve para abajo**, y el autor aporta el argumento que faltaba:

- **`pz_el_hombre_del_piano` no va en la morgue.** El hombre está vivo, `modo_demo.md` sección 6 lo usa como
  **el vehículo del viaje**, y su NPC figura también en `esc_ambulancia`. Parece **error de registro**,
  no decisión de guion.
- **`pz_el_traslado` es la puerta de salida**, cadena 4: la acción de subirse, no una tarea del cuarto.

O sea: **lo que el jugador resuelve dentro de la morgue son 5 cosas más una puerta** — y con el corte
de H5, **4 más la puerta**.

## Lo que necesita decidir el autor humano

1. ⚖️ **el **Sistema de interacción** de `historia_macro.md` — sistema de interacción.** Barra de verbos, cursor contextual o dos
   clics. **Sin eso H1 no se cierra**, y condiciona los cuatro puzzles de ritmo.
2. ⚖️ **¿`pz_el_hombre_del_piano` sale de la morgue?** Si sale, se corrige el registro y la
   contradicción del conteo desaparece.
3. ⚖️ **¿Maira firma el papeleo usando la etiqueta?** Es el arreglo de H3 y toca su ficha.
4. ⚖️ **¿`pz_los_zapatos` se degrada a beat?** Es el arreglo de H5.

## Nota sobre el crítico

Dos veces fuera de alcance: la composición de la ventana, y dedicar dos de sus tres defensas a
`pz_la_tablilla` y `pz_la_tablatura`, **que no están en la morgue**. Consecuencia práctica: el beat
que sostiene la habitación quedó sin defensor externo mientras **dos de sus cinco hallazgos lo
atacaban**.

Y un acierto que hay que reconocerle: su *"no pude evaluar la interfaz de `TOCAR`"* es, palabra por
palabra, el **bloqueante #4 del proyecto**. Lo encontró desde afuera y sin verlo escrito, lo que
confirma su prioridad.

## Aplicado

*(vacío — nada se toca hasta que el autor humano apruebe)*
