# HUECOS PENDIENTES — la información base del arte

> **Qué es esto.** Diagnóstico del 2026-08-31: ¿tiene la información base lo suficiente para que un
> skill arme un prompt completo de Midjourney, o faltan datos?
>
> **Estado: el hueco 3 está 🟢 resuelto y aplicado** (decisión del autor del 2026-08-31: siempre color
> saturado). **Los otros cinco siguen abiertos** — los que tocan la Guía de arte necesitan aprobación,
> los mecánicos esperan el OK.
>
> **Qué se auditó:** la **Guía de arte** de `gdd/historia_macro.md` (el contrato global) y las fichas
> por escenario de `output/escenarios/` (`esc_morgue_penna.md`, `esc_playon_penna.md`).
>
> **Origen:** viene de la auditoría de `agente-escenarios` y `agente-personajes` del mismo día. Los
> arreglos de esa auditoría ya están aplicados; **esto es lo que quedó afuera porque no es un bug de
> los agentes, es información que falta.**

---

## Veredicto, primero

**Alcanza para armar un prompt bueno de un escenario suelto.** Técnica, lenguaje de formas,
iluminación, composición y cámara salen directo del texto de la biblia.

🔴 **No alcanza para que el escenario 4 sea coherente con el 1** — que es exactamente la función que
la Guía de arte se asigna a sí misma ("contrato de estilo").

**Y la causa no es artística.** El criterio está y es bueno. Faltan dos cosas de formato:

1. **La capa de traducción a inglés** (huecos 1, 2 y 4 → son tres tablas).
2. **Un lugar donde anotar cuatro datos por escenario** (hueco 5 → cambio de esquema en
   `gdd/entidades.json`).

---

## Lo que SÍ está, y está sólido

De los ~12 casilleros que necesita un prompt completo, la Guía de arte cubre nueve con detalle
accionable:

| Casillero | Estado |
|---|---|
| Medio y técnica | ✅ con prohibiciones explícitas (nada de volumen 3D, fotográfico ni aerógrafo) |
| Lenguaje de formas | ✅ **las cuatro reglas de Peter Chan (R22)** — la parte más valiosa y la más traducible a prompt |
| Paleta | 🟢 **decidida el 2026-08-31: siempre saturada.** 3 colores fijos con hex + familias saturadas sin hex todavía (ver huecos 2 y 3) |
| Iluminación | ✅ una fuente dominante, gradientes duros, fluorescente institucional |
| Sangrado atmosférico | ✅ y está bien explicado como paso de composición obligatorio |
| Composición y cámara | ✅ `--ar 16:9`, 2.5D, 10–15°, tres planos, marco oclusivo, 30% de piso libre |
| Nivel de detalle y textura | ✅ detalle medio alrededor de hotspots, nunca ruido uniforme |
| Escala de personaje | ✅ 42–48% de la altura útil |
| Referencias visuales | ✅ *Day of the Tentacle* y *Jengo*, con qué se toma de cada una |

**Esto es más de lo que tiene la mayoría de los proyectos.** Los huecos de abajo no son de criterio.

---

## Hueco 1 🔴 — el bloque de estilo en inglés no existe, y la regla exige repetirlo literalmente

La regla, que está en los agentes y en `CLAUDE.md`, dice:

> *"Repetí literalmente el mismo bloque de estilo (medio + técnica + paleta) en todos los prompts.
> Variar la redacción varía el resultado."*

**Pero la biblia está toda en castellano y en prosa: no hay ningún bloque literal que repetir.**
Medición: frases de prompt en inglés dentro de la sección Guía de arte = **cero**.

Así que cada agente traduce por su cuenta, y deriva. **No es hipotético — está medido. Solo en el
archivo de la morgue, la frase del medio aparece de seis formas distintas:**

```
hand-painted 2D adventure game
hand-painted 2D game background
hand-painted 2D game asset
hand-painted 2D game art
hand-painted 2D game item
hand-painted 2D game props for an old hospital basement
```

Y el contorno alterna entre `thick irregular dark ink outline` y `outlines`.

**Para Midjourney cada variante es una instrucción de estilo distinta.** La biblia manda repetir y no
da qué repetir.

**Cómo se cierra:** un bloque canónico en inglés dentro de la Guía de arte, marcado como literal, que
se copia y se pega sin tocar. 🟢 **La resolución del hueco 3 lo simplificó: hay una sola paleta, no dos.** Con una variante por tipo de asset (fondo / prop de escena / item de
inventario / personaje), porque hoy esas cuatro se están escribiendo distinto sin que nadie lo decidiera.

---

## Hueco 2 🔴 — la paleta no tiene palabras de prompt

*(Reescrito el 2026-08-31 después de resolverse el hueco 3. Se achicó, pero no desapareció.)*

Después de la decisión, la paleta tiene **dos mitades con problemas distintos:**

**Mitad 1 — los tres colores fijos, que sí tienen hex y no tienen palabra canónica:**

| Hex | Qué es | morgue | playón |
|---|---|---|---|
| `#211E1A` tinta carbón | el contorno | `charcoal ink` | `charcoal ink` ✅ coinciden |
| `#E4DCC8` hueso sucio | el neutro | `dirty bone palette` · `dirty bone white` · `dirty bone card` | `dirty bone palette` |
| `#C65A32` óxido | material | *(no aparecía)* | `rust` · `rust accents` |

Coinciden **por suerte, no por sistema**: nada garantiza que el próximo escenario diga `charcoal ink` y
no `dark charcoal` o `ink black`.

**Mitad 2 — las familias saturadas, que no tienen hex ni palabra fija.** La biblia las nombra con las
palabras del autor: *verdes tóxicos, púrpuras profundos, naranjas ardientes, primarios y secundarios
audaces*. En los prompts ya aparecen como `toxic acid green`, `deep violet`, `fiery orange`,
`saturated vibrant bold colours` — **pero eso lo elegí al aplicar la decisión, no está en la biblia.**

⚠️ **Evidencia de que el problema es real, y es de antes de la decisión:** el verde apagado que se cayó
había derivado a **cuatro nombres distintos en un solo archivo** — `dull hospital green`,
`hospital green`, `sickly green` y `teal`. Dos de ellos son colores diferentes del que decía el hex. Si
pasó con un color definido, va a pasar con los saturados que **todavía no tienen número.**

**Cómo se cierra:** una tabla en la biblia con **una fila por color y una sola palabra de prompt
aprobada** — las tres fijas ahora, y las saturadas cuando el primer render dé sus hex. Es la tabla más
barata de escribir y la que más deriva evita.

---

## Hueco 3 🟢 — RESUELTO · el juego va siempre saturado

**Decisión del autor, 2026-08-31: no hay paleta base apagada. Siempre color saturado.**

Ya está aplicado en:

| Archivo | Qué cambió |
|---|---|
| `gdd/historia_macro.md` → Guía de arte | la 🟡 propuesta pasó a 🟢 regla. Se caen los tres apagados (`#07566C`, `#789487`, `#696579`); sobreviven tinta carbón `#211E1A`, hueso sucio `#E4DCC8` y óxido `#C65A32` **porque son estructura y material, no saturación** |
| `output/escenarios/esc_morgue_penna.md` | **v3 → v4.** El A/B de paleta se cerró sin generarlo, y el candidato saturado que ya estaba escrito pasó a ser la base |
| `output/escenarios/esc_playon_penna.md` | **v1 → v2.** Igual |

**Las dos versiones viejas bajaron a `## Versiones anteriores` con su motivo**, como manda la regla del
repo, y con el prompt completo en un `<details>`.

### Dos consecuencias que la decisión arrastra, y quedaron anotadas

**1. 🔴 El arco perdió un eje.** La propuesta vieja hacía que el mundo estuviera desaturado *porque le
sacaron la música*, y **se saturara cuando volvía**. Eso ya no existe. El arco ahora viaja entero sobre
los tres ejes que quedan, todos ya aprobados en el Contraste temático:

**frío ↔ cálido** · **vacío ↔ acumulado** · **repetitivo ↔ asimétrico**

Hay que exagerarlos para que la morgue y el BAR 27 sigan leyéndose como dos mundos. En la morgue eso
significa que `cold overhead fluorescent` y la grilla de lockers **son el eje del arco, no decoración.**

**2. 🔴 El playón quedó en riesgo.** Su ficha ya advertía que *"si sale demasiado hermoso, el contraste
con la morgue se vuelve «salí de un sótano y el mundo es lindo»"*. **Antes la paleta apagada frenaba ese
error sola; ahora no.** Se le agregó una tabla de aceptación del render — naranja duro sí, naranja de
postal no — y un test: **si el render da ganas de vivir ahí, está mal.**

✅ **Lo que la decisión gana:** desaparece el riesgo de fundraising que anotaba la propuesta vieja. El
demo ya no queda casi todo desaturado.

### Lo que sigue pendiente de esto

🟡 **Los hex exactos de la paleta saturada.** Se fijan contra el primer render saturado de la morgue,
igual que la semilla de estilo — son las dos cosas que ese lote tiene que cerrar. Hasta entonces se
nombran por palabra (*toxic green, deep violet, fiery orange, saturated bold primaries*), **no por
número.** No inventar hex y darlos por canon.

**Y esto desbloquea el hueco 1:** ya no hacen falta dos bloques de paleta. Hay **uno solo**, saturado,
con el registro institución/música humana resuelto por luz y densidad en vez de por saturación.

---

## Hueco 4 — no hay `--no` canónico

La biblia dice *"sin texto crítico generado dentro de la imagen: carteles y documentos se agregan como
assets controlados"*, pero **no da los tokens de exclusión.**

Cada escenario arma su propia lista, y ahí se cuelan errores. Los dos que ya están detectados **siguen
vivos en el prompt vigente de `esc_morgue_penna.md`**, que es canon y no se tocó:

| En el prompt | Qué token queda suelto | Contra qué choca |
|---|---|---|
| `--no ... photographic perspective` | **`perspective`** | la regla 2 de la Guía de arte **exige** perspectiva forzada de ojo de pez |
| `--no ... soft gradients` | **`gradients`** | la biblia pide *"gradientes muy estilizados y de alto contraste"* |

(Midjourney interpreta cada palabra del `--no` por separado.)

**Cómo se cierra:** un `--no` canónico de **palabras de una sola pieza** en la biblia, más la variante
para assets aislados. Se arregla una vez y para todos los escenarios.

---

## Hueco 5 🔴 — cuatro datos que son *por escenario* y no tienen dónde vivir

Los campos de escenario en `gdd/entidades.json` son hoy:

```
capitulo · en_demo · estado · ficha · hotspots · imagen · locacion_real
nombre · nota · personajes · puzzles · ronda
```

**Ninguno guarda esto:**

| Dato que falta | Por qué duele |
|---|---|
| **Dirección de la luz** | 🔴 la regla exige que la luz sea coherente entre escenarios contiguos, y **no hay dónde consultarla.** Hoy solo se sabe leyendo la prosa de la otra ficha — y si son diez escenarios, nadie lo hace |
| **Tipo de plano y posición de cámara** | es lo que se agregó a la ronda de encuadre de `agente-escenarios`, **y la respuesta no tiene dónde anotarse.** Se decide y se pierde |
| **Si la sala scrollea** | cambia el `--ar`, y la biblia lo fija en `16:9` para todos sin contemplar el caso. Adventure Creator soporta salas con scroll |
| **Registro de paleta** (institución / música humana) | decide qué paleta aplica; hoy hay que deducirlo del nombre del escenario |

**Cómo se cierra:** cuatro campos nuevos en el esquema de escenario de `entidades.json`, y que
`scripts/validar.py` los chequee — por ejemplo, avisar cuando dos escenarios conectados declaran luz
incompatible. Eso convierte una regla que hoy es un buen deseo en algo verificable.

---

## Hueco 6 — dos ambigüedades del propio texto

### 6.a — "plano general lateral 2.5D": ¿*lateral* fija la toma?

La biblia dice **"plano general lateral 2.5D"**. *Lateral* es una elección concreta, no un genérico.

🔴 **Si la biblia ya fijó la toma de perfil, entonces el plano de esquina está fuera de norma** — y el
de esquina es el más *DOTT* de todos y uno de los cinco que ofrece el menú de la ronda de encuadre que
se acaba de agregar al agente.

**Hay que resolverlo**, porque si no el agente y la biblia se contradicen justo en la decisión que el
autor señaló como importante para el arte de los escenarios.

### 6.b — cuánta deformación

*"Ojo de pez"* y *"perspectiva forzada"* **no tienen perilla.** La referencia a *Day of the Tentacle*
ayuda, pero no hay calibración: ni una focal equivalente, ni una imagen patrón, ni un "hasta acá sí,
de acá en más es demasiado".

Es el parámetro con más riesgo, porque **la biblia misma marca el modo de fallo:** *"pide deformación y
entrega cosas fundidas"*. Sin una medida, cada lote se juega a ojo.

---

## Una ley de nivel biblia que vive en un solo escenario

**"Todo lo que se mueve es sprite, no fondo."**

Es la regla de las camillas de la morgue: un objeto que el jugador `Empuja` no puede estar pintado en el
fondo, porque habría que recortarlo a mano o descartar el render. Está razonada y bien explicada — pero
**vive dentro de `esc_morgue_penna.md`**, así que el próximo escenario con un objeto móvil la va a
redescubrir a golpes.

Debería estar en la Guía de arte o en `agente-escenarios`.

---

## Prioridad

| # | Hueco | Cuesta | Quién |
|---|---|---|---|
| 1 | Bloque de estilo canónico en inglés | una tabla | propuesta mía → aprueba el autor |
| 2 | Tabla hex → palabra de prompt | una tabla | propuesta mía → aprueba el autor |
| 4 | `--no` canónico | una tabla | propuesta mía → aprueba el autor |
| ~~3~~ | ~~Arco de saturación~~ | — | 🟢 **resuelto 2026-08-31: siempre saturado** |
| 6.a | ¿*lateral* fija la toma? | una decisión | 🔴 **solo el autor** |
| 5 | Cuatro campos en `entidades.json` + chequeo en `validar.py` | cambio de esquema | mecánico, con OK |
| 6.b | Calibrar la deformación | una imagen patrón | el autor, cuando haya render |
| — | Subir la ley del sprite a la biblia | un párrafo | mecánico, con OK |

**Los tres primeros son los más baratos y los que más rinden:** son tablas, y cierran la deriva que ya
está medida en los huecos 1 y 2.

**El 3 ya está resuelto.** Queda **el 6.a como único bloqueante**: deja al agente y a la biblia en
contradicción sobre el encuadre, que es justo lo que el autor señaló como importante para el arte.
