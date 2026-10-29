# Morgue: Cristian arranca vestido — propuesta 🟡

> 🟡 **PROPUESTA, no canon.** Cambia el fade in y el nodo 1 de `gdd/walkthroughs/morgue_v4.md`
> (aprobados en R18). Necesita la aprobación del autor para entrar a `entidades.json` y al walkthrough.
>
> **Por qué:** el Cristian con el traje roto del accidente ya está producido (8 caminatas e idle). Un
> Cristian desnudo serían otras 8 caminatas para el primer minuto del juego.
>
> **De dónde sale:** el autor eligió la alternativa 3 de tres (2026-10-27). Gemini la criticó y propuso una
> variante; ver `gdd/opiniones/2026-10-27_arranque_cristian_vestido_gemini.md`.

## Las tres alternativas y por qué ganó la 3

| | Alternativa | Por qué no |
|---|---|---|
| 1 | Censura de mosaico sobre los sprites del traje | Un traje con solapas pixelado no se lee como cuerpo: parece un bug (Gemini) |
| 2 | El nodo 1 en primer plano fijo, sin caminar | El primer minuto de un LucasArts es caminar la sala con los verbos (Gemini) |
| **3** | **Se despierta vestido** | ✅ Cero arte nuevo |

**Descartado de la variante de Gemini:** que Cristian esté **descalzo** con los zapatos en la bolsa.
- Los sprites llevan zapatos: descalzo serían otras 8 caminatas.
- Está demasiado cerca de `pz_los_zapatos`, rechazado en R18.

## La idea del autor: uno ya pasó por el forense, el otro todavía no

**Las dos camillas cuentan la diferencia sin una línea de texto:**

| | Camilla izquierda: **Juan Pérez** | Camilla derecha: **Cristian** |
|---|---|---|
| Forense | **Ya lo revisó** | **Todavía no** |
| Cuerpo | Desnudo, tapado con la sábana, el pie afuera | **Vestido**, con el traje del accidente |
| Etiqueta en el dedo gordo | *"Juan Perez — DNI 28372505"* | **No tiene**: todavía no lo procesaron |
| Papel pegado a la camilla | El suyo (canon, nodo 4) | El suyo, **con el número del cajón** |

📌 **El contraste explica solo por qué Cristian está vestido.** El hospital no se olvidó de desvestirlo:
simplemente no llegó a su turno.

## Fade in (reemplaza el actual)

Cristian está **de pie** junto a la camilla derecha, **con el traje roto del accidente**. Radio a todo
volumen: música generada. En la camilla de al lado, Juan Pérez bajo la sábana, con el pie y la etiqueta
afuera.

**Mirar** a Cristian (a sí mismo):

> *"¿Qué esperaban, que me despertara en bolas? Tengan un poco de piedad."*

Es la línea canon del blureado, ahora como guiño: le dice al jugador que el juego eligió vestirlo.

## Nodo 1 · `pz_las_pertenencias` 🟡 (reemplaza a `pz_la_ropa`) · cadena 2

| Paso | Acción | Resultado |
|------|--------|-----------|
| — | **Mirar** el pie de Juan Pérez *(acá es opcional; es la llave del nodo 2)* | *"Juan Perez. DNI 28372505. A este ya lo revisó el forense. A mí todavía no… y prefiero que siga así."* |
| 1 | **Mirar** el papel de su camilla | *"Gutiérrez, Cristian. Pendiente forense. Pertenencias: cajón 14."* |
| 2 | **Mirar** los cajones de pertenencias | Diez, numerados. Sin el número habría que abrir los diez |
| 3 | **Abrir** el cajón **14** | Una **bolsa de pertenencias con precinto del hospital** |
| 4 | **Abrir** la bolsa | Billetera **vacía** · celular **sin batería** · **las llaves de Felipe Solá** · y **la servilleta del BAR 27** |

**El bloqueante:** antes del paso 4, la puerta de servicio no se usa.

> *"¿Y adónde voy? Sin llaves no entro ni a mi casa."*

### Lo que se conserva del canon

- **La servilleta sigue siendo la prueba de que el BAR 27 pasó de verdad.** Estaba en una bolsa con
  precinto, guardada bajo llave en el cajón 14. No debería estar ahí.
- **Enseña Mirar y Abrir sin un cartel.** Pierde Usar, que se enseña igual en el nodo 4.
- **La billetera vacía y el celular muerto** siguen siendo el enunciado del problema: sin plata y sin
  teléfono, a 100 km.

### Lo que mejora

- **El papel de la camilla queda plantado desde el primer minuto.** Es el mismo papel que el jugador
  cambia en el nodo 4 (`pz_hacerse_cargo`). Ahora lo leyó antes y sabe que ese papel es lo que lo
  identifica.
- **Se cierra el fleco del Abierto 4 de `morgue_v4.md`.** La etiqueta del dedo de Juan Pérez sigue
  diciendo *Juan Perez* después del cambio. Ahora es deliberado: Cristian no tiene etiqueta, y el sistema
  le cree al papel. **Falla el sistema**, y es parte del chiste.
- **Libera un lugar de inventario:** `item_etiqueta_cristian` (inicial) desaparece.

## Nodo 2 · `pz_leer_la_planilla` 🟡 (se reescribe) · cadena 2: cruzar el DNI

**Base del autor (2026-10-27).** La planilla del escritorio ya no lista nombres: lista **DNI, destino y
fecha**. Tiene varias filas, y para encontrar la que importa hay que llevar el DNI de la etiqueta.

| Paso | Acción | Resultado |
|------|--------|-----------|
| 1 | **Mirar** la etiqueta del pie de Juan Pérez | *"Juan Perez. DNI 28372505."* |
| 2 | **Mirar** la planilla del escritorio | Primer plano: varias filas de DNI, destino y fecha. Una dice **28372505 — LOPEZ LECUBE — TODAY** |
| 3 | *(automático, si ya miró la etiqueta)* | *"28372505… el de al lado. A ese lo llevan hoy a López Lecube."* |
| 4 | **Mirar** la servilleta del BAR 27 | *"López Lecube. Eso lo leí hoy."* Objetivo: **irse en el traslado de Juan Pérez** |

📌 **Si mira la planilla antes que la etiqueta**, Cristian dice *"Un montón de números. Ninguno me suena."*
No hay dead end: la etiqueta está a dos pasos y es lo más llamativo del cuarto.

📌 **Es mejor puzzle que el de antes.** Antes era leer un nombre; ahora es cruzar un dato de un objeto a
otro, que es fair play puro: los dos datos están a la vista y en la misma habitación.

📌 **La planilla necesita un primer plano legible.** En Adventure Creator puede ser un Menu con la imagen
de la hoja. Al pixelado de la sala no se lee un DNI de 8 cifras.

🟡 **Opcional:** que una fila de la planilla diga *"Gutiérrez, Cristian — PENDIENTE FORENSE"*. Refuerza
por qué está vestido, y le recuerda al jugador que su turno va a llegar.

## Cambios en `entidades.json` si se aprueba

| Entidad | Cambio |
|---|---|
| `pz_la_ropa` | → `descartado`, nota: *"R22: Cristian arranca vestido, porque el forense todavía no lo revisó. Lo reemplaza pz_las_pertenencias"* |
| `pz_las_pertenencias` | Nuevo, `aprobado` |
| `item_etiqueta_cristian` | → `descartado`, nota: *"R22: no lo procesó el forense, así que no tiene etiqueta. El número del cajón está en el papel de la camilla"* |
| `item_etiqueta_juan_perez` | Se rehabilita como **prop de escena** que solo se mira (no se coge): *"Juan Perez — DNI 28372505"* |
| `pz_leer_la_planilla` | Nota nueva: cruzar el DNI de la etiqueta con la planilla (DNI, destino, fecha) |
| `item_llaves_casa` | La nota cambia de *"cajón 14"* a *"bolsa de pertenencias del cajón 14"* |
| `item_servilleta` | La nota cambia de *"en el pantalón"* a *"en la bolsa con precinto"* |
| `npc_juan_perez` | Agregar a la nota: *"Ya lo revisó el forense: desnudo, con etiqueta de traslado"* |

## Abierto: hay que decidir

1. 🟢 **El destino es López Lecube** (el autor, 2026-10-27). Cambia la planilla aprobada en R18, que decía
   *"8:10 — Juan Pérez — destino Felipe Solá, con parada en López Lecube a cargar combustible"*. Arrastra
   dos cosas:
   - 🟡 **`pz_bajarse_en_lopez_lecube`** (propuesto) se simplifica o se cae: si la ambulancia **va** a
     López Lecube, no hace falta bajarse en una parada de combustible.
   - 🔴 **La lápida de Tocho** (Abierto 4 de `morgue_v4.md`) contaba con que a Juan Pérez lo enterraran en
     Felipe Solá con el nombre de Cristian. Si va a López Lecube: o hay una tumba allá, o la lápida se
     cae, o lo llevan a López Lecube y de ahí a Felipe Solá.
2. 🟡 **El idioma de la planilla.** *"TODAY"* está en inglés. Sirve si el juego sale en inglés; en
   castellano sería *"HOY"*.
3. 🟡 **Arte:** la camilla izquierda necesita a Juan Pérez bajo la sábana con el pie y la etiqueta
   afuera, legible como hotspot.
