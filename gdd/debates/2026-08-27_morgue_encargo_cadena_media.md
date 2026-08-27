# Encargo · La cadena del medio de la morgue

> Documento de encargo para pedir ideas de puzzle a una IA externa. **Lo importante de este archivo es
> la lista de lo RECHAZADO y por qué**: es lo que evita que la próxima ronda repita los siete diseños
> que ya se cayeron.

## El problema, en una frase

Cristian está vestido y sabe que a las **8:10 sale un traslado hacia Felipe Solá con parada en López
Lecube**. Necesita terminar arriba de ese traslado. **Entre esas dos cosas no hay nada diseñado.**

## Lo aprobado y intocable (R18)

1. **`pz_la_ropa`** — Despierta desnudo y no puede hacer nada hasta vestirse. `Mirar` su propio pie da
   la etiqueta de óbito con **el número 14**; `Abrir` el cajón de pertenencias 14 da su ropa y las
   llaves de Felipe Solá; `Usar` la ropa lo viste.
2. **`pz_leer_la_planilla`** — `Mirar` la planilla del escritorio (*"8:10 — Juan Pérez — destino Felipe
   Solá, con parada en López Lecube a cargar combustible"*) + `Mirar` la servilleta del BAR 27 = aparece
   el objetivo. El reloj parado da la hora: *"Las ocho. O las ocho de ayer, andá a saber."*

**Lo que sigue después de eso está completamente abierto**, incluido **si viaja como cadáver o de
cualquier otra forma**.

## El mundo, en lo que hace falta para diseñar

- **Cristian Gutiérrez / "Tocho"**, **voz y PRIMERA GUITARRA** de La Babosa, banda de rock barrial.
  ⚠️ **El encargo de la ronda 1 y 2 decía "baterista" por error mío.** La baterista es **Maira**, que ya lleva baquetas en el bolsillo del ambo. Toda idea basada en que Tocho es percusionista es inválida. Murió con un
  piano en la cabeza. Volvió del BAR 27 —el cielo de los muertos a los 27— con el encargo de salvar al
  rock.
- **La música humana está prohibida y olvidada.** La *policía del arte* confisca instrumentos y encarcela
  a quien los guarde. Kelin Duma domina el mundo con **música generada por IA que es adictiva**; la
  radio la pasa todo el día en todas partes.
- **La habilidad de Cristian es el oído y la cultura rock.** Ley de diseño del juego: *todo puzzle se
  resuelve con algo que el jugador sabe y el mundo del juego olvidó.*
- **La morgue del Hospital Penna**, subsuelo. Diez gavetas de acero, camillas, escritorio con planilla,
  cajones de pertenencias numerados, tablero eléctrico, reloj parado, **una ventana a la oficina del
  camillero**, radio a todo volumen.
- **El camillero** trabaja del otro lado de la ventana. Rutina: lee planillas, firma, **le toca la muñeca
  a un cuerpo antes de firmar**. Es un empleado, no un fanático.
- **En la otra camilla hay un cadáver: Juan Pérez.** Los dos cuerpos están desnudos.
- **Maira** es la médica, y es la persona que en vida conocía a Cristian.

## 🔴 Lo RECHAZADO por el autor, con el motivo

**No proponer nada de esto ni variantes:**

| Idea | Por qué se cayó |
|------|-----------------|
| **Cortar el térmico para apagar la refrigeración y la radio** | **El error de fondo:** el tablero está en la morgue, así que el camillero **viene al tablero** y lo encuentra parado al lado. Y cuerpos descongelándose es una **emergencia**, que suma gente en vez de sacarla. |
| Identificar el térmico correcto por el zumbido | Cae con el anterior |
| **Golpear la pared de gavetas** para encontrar la vacía por el sonido | Rechazado |
| **Meterse en la gaveta refrigerada** para bajar la temperatura del cuerpo | Rechazado |
| **Cambiar el papel pegado a la camilla** por el de Juan Pérez para hacerse pasar por él | Rechazado |
| Aflojar la **antena** para que la radio se pique y el camillero se mude a otra sala | Rechazado |
| Golpear un **caño** para que el sonido salga en otro piso | Rechazado |
| Hacer sonar **música humana**, que es delito, para que el camillero huya | Rechazado |
| Un **cadáver que tararea** para asustarlo | Rechazado |
| Desordenar la **planilla** para que suba a admisiones a que se la firmen | Rechazado |

## Las leyes que no se pueden violar

1. **Cero cronómetro.** El tiempo no dispara nada; el 8:10 no es una cuenta atrás. Un timer en la
   habitación tutorial es cruel.
2. **Cero muertes y cero dead ends.** No hay game over ni estados irrecuperables.
3. **Una emergencia trae gente; una molestia la mueve.** Descubierto al caerse el diseño anterior. Para
   sacar a alguien de una habitación hay que crear **incomodidad sin urgencia**.
4. **Es la PRIMERA habitación del juego**: tiene que enseñar a jugar sin un solo cartel de tutorial.
5. **Presupuesto de animación:** solo Cristian y Maira tienen walk cycle. **Un NPC que tenga que
   caminar en pantalla es caro.** Lo que pasa fuera de cuadro es gratis.
6. **Verbos disponibles:** Abrir, Cerrar, Dar, Coger, Mirar, Empujar, Tirar, Hablar con, Usar. Se puede
   pedir un verbo efímero para un puzzle, pero **un verbo efímero no puede ser el único tutorial de una
   mecánica posterior**, porque desaparece.
7. **Techo de 10 items de inventario** en todo el demo.
8. **Tamaño:** 3 o 4 nodos, unos 8-10 minutos. El demo entero apunta a 20-30.
9. **Nada de moon logic ni prueba y error.** Si hay varias opciones, el juego tiene que dar respuesta
   distinta a cada una.

---

## 🔑 Reformulación del problema (ronda 2)

La ronda 1 falló: la IA devolvió cuatro variantes de la tabla de rechazados. Pero al analizar **qué
tienen en común los dos puzzles que el autor SÍ aprobó**, aparece que el problema estaba mal planteado.

**Los dos puzzles aprobados son de LEER EL MUNDO,** no de engañar a nadie: leés tu propia etiqueta de
óbito, leés la planilla. Y todo lo rechazado es de dos familias: **manipular al camillero para que se
vaya**, o **hacerse pasar por el cadáver**.

**El error de raíz de los doce diseños caídos:** todos asumían que el obstáculo es *que no te vean*.
**Eso ya está resuelto por el puzzle aprobado: vestirse.** Un hombre vestido caminando por el subsuelo
de un hospital público **no es sospechoso** — parece personal o un familiar. El camillero no tiene
ningún motivo para pensar que es un cadáver levantado.

**El obstáculo real, y lo plantan los propios puzzles aprobados:**

> Cristian está vivo, vestido y no llama la atención. Pero tiene que llegar a **Felipe Solá, a unos 100
> km**, y en el cajón de pertenencias encontró **la billetera vacía y el celular sin batería**: no tiene
> plata ni con quién llamar. **El traslado de las 8:10 es el único vehículo que va para allá. Y los
> traslados no llevan pasajeros.**

**El problema correcto es: cómo conseguir que un vehículo oficial lo lleve a un pueblo a 100 km.**

Eso abre familias enteras que nadie exploró:
- Conseguir que lo lleven **legítimamente** — que le convenga al que maneja, o que sea su obligación.
- Viajar **como carga**, sin ser el cadáver.
- Que el traslado **necesite algo que solo Cristian puede dar**, y el pasaje sea el pago.
- Que **haya que provocar** que el traslado exista, o que cambie de destino.
