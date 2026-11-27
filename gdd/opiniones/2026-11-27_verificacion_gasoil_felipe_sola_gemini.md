# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | sí (`.claude/gemini_biblia.md`) |
| **Fecha** | 2026-11-27 |
| **Contexto enviado** | /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/33941187-fef6-49b3-b989-1459127aa992/scratchpad/estado_unity_estacion.md gdd/DIALOGOS.md gdd/saberes.json gdd/walkthroughs/felipe_sola_gasoil_paso_a_paso.md |

## Pregunta

## ALCANCE DE ESTE ENCARGO
- **En alcance:** esc_felipe_sola_estacion_servicio, esc_casa_padres_cristian, esc_casa_jim_exterior; npc_chofer_ambulancia, npc_wip; pz_la_camioneta, pz_la_llamada_falsa; el mapa grande del inventario.
- **Fuera de alcance:** todo lo demás del juego, y el cuerpo viejo de felipe_sola_gasoil_walkthrough_completo.md (ya marcado como desactualizado con un aviso de vigencia).
- **Ya descartado, NO lo propongas:** pz_el_muerto_que_habla (se eligió la llamada falsa); Wipi en el inventario (vive en la pantalla); el control como calza (es la billetera); cambiar el intervalo de 20 s del teléfono (lo fijó el autor).
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de historia_macro.md, y las leyes de diseño — cero cronómetro, cero muertes, cero dead ends.

Segunda pasada de verificación. Ya se corrigió: el paso a paso (YPF/remito en vez de La Reserva/pizarra, llamada con cuatro preguntas, Wipi sale de la repisa con Agarrar, aviso de vigencia), «tu viejo» → «tu papá», y el orden de la escalera de pistas. Confirmá si el paso a paso ahora coincide con estado_unity_estacion.md y DIALOGOS.md en el tramo estación → tanque → Wipi a Jim → teléfono del kiosco → llamada → gasoil, y en la charla de López Lecube → camioneta. Listá SOLO contradicciones que sigan en pie (máx. 8, tabla: dónde | qué dice cada lado | arreglo). Si no queda ninguna, decí «Sin contradicciones» y nada más.

## Respuesta

| Dónde | Qué dice cada lado | Arreglo |
|---|---|---|
| **Paso 10 vs. Ajuste de interfaz (2026-11-27)** | **Paso 10:** al abrirse el mapa grande con López Lecube resaltado, Cristian dice *«López Lecube. Queda lejos, pero ya está en el mapa.»*<br>**Sección Ajustes de interfaz (2026-11-27):** *«Se quitó la frase "López Lecube. Queda lejos, pero ya está en el mapa." al revelar López Lecube.»* (y se sumó la flecha naranja, confirmada en `estado_unity_estacion.md`). | Borrar esa línea de diálogo de Cristian en el paso 10 y mencionar la flecha naranja a La Tapera. |
| **Paso 10 y Paso 18 vs. `estado_unity_estacion.md` y `DIALOGOS.md`** | **Paso 10 y 18:** separan la charla de Wipi; el paso 18 ubica el diálogo de *«¿Y no puedo ir caminando?»* y el pedido de la camioneta como algo que pasa en *"paso 11 y siguientes"* / después de recuperar la memoria de Papá.<br>**`estado_unity_estacion.md` y `DIALOGOS.md`:** ocurre todo junto adentro de `Wipi: cuenta la tapera` (paso 10), que prende `LopezLecubeEnMapa`, `NecesitaTransporte` y `WipiContoTapera` en la misma secuencia. | Mover el diálogo de *«¿Y no puedo ir caminando?»* / *«Tu papá tiene la camioneta…»* (`NecesitaTransporte`) directo al paso 10. En el paso 19 aclarar que la opción de pedir la camioneta ya estaba visible desde el paso 10, pero requería `PapaRecuerda` para que Papá la preste. |
| **Paso 19 vs. `DIALOGOS.md`** | **Paso 19:** para pedir la camioneta dice *«(aparece recién ahora)»* (después del paso 18 / después de que Papá recupera la memoria en el paso 15).<br>**`DIALOGOS.md`:** la opción *«Pa, ¿me prestás la camioneta?»* aparece cuando `NecesitaTransporte` = sí (que se prendió en la charla con Wipi del paso 10, antes de curar a Papá). Si la elegís antes de `PapaRecuerda`, Papá te contesta que está hablando Kelin (como bien dice la nota al pie del paso 19). | Cambiar *«(aparece recién ahora)»* en el paso 19 por *«(habilitada desde la charla con Wipi; ahora que Papá recuperó la memoria, te hace caso)»*. |
| **Paso 40 vs. Nota "Remito en el surtidor" y `DIALOGOS.md`** | **Paso 40:** lista las cuatro preguntas de la llamada en orden: *quién habla (…YPF.), de qué (gasoil), cuánto (dos mil litros) y el pedido 3421*.<br>**Subsección "Remito en el surtidor" y `DIALOGOS.md`:** el orden del remito es *quién (YPF) → cuánto (2.000 litros) → qué (gasoil) → pedido (3421)*. | Invertir *«de qué»* y *«cuánto»* en el paso 40 para que quede: quién (**…YPF.**), cuánto (**dos mil litros**), de qué (**gasoil**) y el **pedido 3421**. |
| **Paso 4 vs. Subsección "Bidón antes de tiempo" y `DIALOGOS.md`** | **Paso 4:** indica `Agarrar` el bidón en el frente de la casa antes de entrar (*«"Un bidón de combustible vacío."»*) como acción directa.<br>**`DIALOGOS.md` (`CasaPadresCristianFrente`) y nota "Bidón antes de tiempo":** si `NO PapaPrestoCamioncito`, `Agarrar` el bidón dispara el diálogo meta de cuarta pared con dos opciones antes de dártelo. | Aclarar en el paso 4 que, como todavía no te prestaron la camioneta, agarrarlo ahí dispara el diálogo de cuarta pared (y que hay que elegir la opción 1 para llevárselo). |
| **Subsección "Estación y llamada — diseño del autor 2026-11-26" vs. `estado_unity_estacion.md` y Paso a paso** | **Subsección "Estación y llamada" (al final del mismo archivo):** dice *«Reemplaza los pasos 23–28 y 40–44 donde choquen»*, pero adentro todavía describe la versión vieja con **La Reserva**, **la pizarra**, el cartel del teléfono y **tres preguntas** en la llamada (que recién se desmiente dos subtítulos más abajo). | Ponerle aviso de deprecado a ese bloque o actualizarlo a YPF / remito / 4 preguntas para que no pise a los pasos 23–28 y 40–44 que ya están corregidos arriba. |
