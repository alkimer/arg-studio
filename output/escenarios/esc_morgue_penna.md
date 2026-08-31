# `esc_morgue_penna` — Morgue del Hospital Penna

| | |
|---|---|
| **Estado** | 📗 **aprobado** (R9) · locación real |
| **Puzzles** | `pz_la_ropa` · `pz_leer_la_planilla` · `pz_hacerse_cargo` |
| **Personajes** | `npc_tocho` · `npc_juan_perez` |
| **Conecta con** | `esc_playon_penna` (puerta de servicio) |
| **Diseño** | `gdd/walkthroughs/morgue_v4.md` |

> **Primera habitación del juego.** Tiene que enseñar a jugar sin un cartel de tutorial.

## Cómo se produce este escenario — tres capas, y son también el orden

| Capa | Qué | Técnica | Se puede prescindir |
|------|-----|---------|---------------------|
| **1 · Fondo base** | arquitectura fija: paredes, piso, techo, luz, los lockers, las puertas, profundidad | MJ, plano general `--ar 16:9` | ❌ no |
| **2 · Assets obligatorios** | lo que los puzzles necesitan como objeto suelto o con estados | MJ aislado con `--sref` del fondo, + pase de pintura | ❌ no |
| **3 · Decorativos** | detalle que mejora la escena | MJ aislado, o pintura | ✅ **sí** |

🔴 **La capa 2 NO se genera antes de la 1.** El prompt de cada asset lleva `--sref <url del fondo
aprobado>`: es lo único que hace que un prop dibujado aparte pertenezca a esta habitación y no a otra.
**Sin el fondo aprobado primero, los assets salen de otro juego.**

---

# 1 · FONDO BASE

## Prompt vigente — v4 · 2026-08-31

> 🟢 **La paleta quedó decidida y este archivo ya no pregunta.** El autor resolvió el 2026-08-31 que
> **el juego va siempre en color saturado y no hay paleta base apagada.** El A/B de paleta que tenía la
> v3 —la desaturada contra la saturada— **está resuelto por decisión, no hace falta generarlo**: gana
> la saturada. El candidato saturado que ya estaba escrito en la v3 es la base de esta v4.
>
> La morgue es **institución**, así que va **saturada y fría**: verde tóxico y violeta profundo con
> fluorescente frío, no naranjas cálidos. El calor se reserva para el mundo de la música humana.

### 1.a · Exploración — empezá por acá

Resolver **el cuarto** antes de pelear con la utilería. MJ es bueno en arquitectura, azulejo, luz y
atmósfera; es malo colocando props.

```
Basement morgue of an old Argentine public hospital, hand-painted 2D adventure game
background, wide establishing shot, eye level raised 15 degrees, thick irregular dark
ink outlines, flat colour, two-tone shading, dry brush texture, exaggerated forced
perspective, wide angle lens distortion, walls leaning inward, no straight lines, cracked
toxic acid green tiles, worn linoleum, deep violet shadows, cold overhead fluorescent
light, saturated vibrant bold colours, dirty bone accents, empty floor across the lower third
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, watermark, ui, faces, crowd, gore, blood, melted, drooping, photo, realistic
```

📌 **De este lote sale la semilla de estilo de todo el juego.** La Guía de arte la tiene como *"pendiente
de elegir tras la primera exploración de la morgue"*, y esta es esa exploración. Cuando haya un render
que la cumpla, **guardá su `--seed` y su `--sref` en la Guía de arte** y usalos en los otros nueve
escenarios y en todos los assets. Es la decisión más barata ahora y la más cara tarde.

📌 **Y de este lote salen también los hex exactos de la paleta saturada**, que la Guía de arte dejó
🟡 *"a confirmar contra el primer render saturado"*. Son las dos cosas que este lote tiene que cerrar.

### 1.b · Fondo base completo

```
Basement morgue of an old Argentine public hospital, hand-painted 2D adventure game
background, wide establishing shot, eye level raised 15 degrees, thick irregular dark
ink outlines, flat colour with two-tone shading, dry brush texture, exaggerated forced
perspective, wide angle lens distortion, no straight lines anywhere, walls leaning
inward, skewed doorways, aggressively tapering furniture, massive foreground shrinking
rapidly to a small background, bold graphic silhouettes, hard edged triangular shadows,
solid heavy volumes, back wall covered by a grid of small closed metal personal-effects
lockers, a plain metal desk against the right wall, a wide heavy service door at the far
right, a plain swinging door on the left, a square
recessed metal plate set into the floor in front of the service door, cracked toxic acid
green wall tiles, worn linoleum, deep violet shadows, cold overhead fluorescent tubes,
saturated vibrant bold colours, charcoal ink and dirty bone accents, high contrast
stylised gradients, empty walkable floor across the lower
third, three depth planes, dark occluding foreground frame
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, lettering, signage, watermark, signature, ui, faces, crowd, gore, blood, gurney, trolley, bed, melted, drooping, photo, realistic
```

### ~~1.c · A/B de paleta~~ — 🟢 resuelto por decisión, ya no se genera

**La Guía de arte tenía una decisión abierta** —la paleta base apagada contra el aporte de R22 con
*"toxic greens, deep purples, fiery oranges"*— y este archivo proponía resolverla mirando dos renders.

**El autor la resolvió el 2026-08-31 sin necesidad del A/B: el juego va siempre saturado.** No hay
paleta base apagada. El A/B ya no tiene pregunta que contestar.

📌 **Lo que sí sobrevive del método, y sirve para el próximo A/B que haga falta:** para aislar una
variable de verdad **no alcanza repetir la `--seed`**. La seed reproduce la misma imagen solo con el
prompt **idéntico**; si cambiás las palabras, la composición cambia igual. Un A/B honesto se hace
generando el base, eligiendo el render, y **editando ese archivo** con el edit model de V8.2 —
inpainting o retexture— o pasándolo como `--sref`.

⚠️ **Lo que la decisión le saca al arco, y hay que compensarlo acá:** el arco tenía un eje extra —el
mundo desaturado que se saturaba cuando volvía la música— y ese eje ya no existe. La morgue ahora se
tiene que distinguir del BAR 27 por los tres que quedan: **fría contra cálido**, **vacía contra
acumulado**, **repetitiva contra asimétrico**. Por eso el fondo dice `cold overhead fluorescent` y la
grilla de lockers: **son el eje del arco, no decoración.**


### Por qué el fondo NO lleva las camillas

`--no gurney, trolley, bed` es deliberado y es la decisión técnica más importante del archivo.

**La camilla de Cristian se `Empujar` hasta la placa.** Un objeto que se mueve **no puede estar pintado
en el fondo**: tiene que ser un sprite aparte en Adventure Creator. Si MJ las mete en el fondo, hay que
recortarlas a mano o descartar el render.

Van en la **capa 2**.

### `--no` explicado, palabra por palabra

| Exclusión | Por qué |
|-----------|---------|
| `text, lettering, signage` | **Todo el texto va a pase de pintura.** Los números de los lockers, la planilla y los papeles sostienen los puzzles: no pueden ser garabatos |
| `gurney, trolley, bed` | Las camillas **se mueven**: son capa 2, no fondo |
| `faces, crowd` | Es una placa de fondo; los personajes son sprites. **`faces` y no `people`**, para no arriesgar el cuerpo tapado |
| `watermark, signature, ui` | MJ los agrega por su cuenta |
| `gore, blood` | Es una morgue de comedia. La sangre le cambia el género al juego |

### 🔴 Los dos props que MJ va a meter solo y hay que sacar

**Un tablero eléctrico y una ventana interior con luz cálida.** Los dos estaban en el diseño viejo y son
props que Midjourney agrega por su cuenta a un sótano de hospital.

**Si aparecen, se descarta el render.** No es cosmético:

- Un **tablero** invita al jugador a un puzzle que no existe — y `pz_el_silencio` está descartado.
- Una **ventana con luz cálida** sugiere que hay alguien en la habitación de al lado, y **la ausencia del
  camillero es el mecanismo del escenario.**

⚠️ **La regla general:** en una habitación tutorial, **un objeto llamativo que no hace nada es peor que
un objeto que falta.** El jugador todavía no sabe qué es interactivo en este juego, y cada prop grande
que no responde le enseña a desconfiar del cuadro.

### 🔴 Los lockers y las gavetas de cadáveres NO pueden parecerse

| | Cómo se lee |
|---|---|
| **Lockers de pertenencias** ✅ van en el fondo | **Chicos**, tipo consigna de guardarropa. Caben una bolsa de ropa, **no un cuerpo**. Muchos y apretados, en grilla |
| **Gavetas de cadáveres** ✅ prescindible, capa 3 | **Grandes**, del largo de una persona. Pocas y espaciadas |

**Si la pared de lockers se lee como gavetas de morgue, en el primer puzzle del juego el jugador va a
creer que está abriendo un cadáver.** Por eso el fondo dice *"grid of small closed metal
personal-effects lockers"* y no menciona gavetas.

### Lo que MJ va a errar, y cómo se arregla

| Va a errar | Arreglo |
|-----------|---------|
| **El tercio inferior no va a quedar libre** — siempre mete algo | Recortar y repintar el piso. Es el requisito de NavMesh, no es negociable |
| **La perspectiva de los lockers** | Es lo único que hay que rehacer si sale mal: es el primer puzzle |
| **La placa del piso se va a fundir con el linóleo** | Pase de pintura para el borde, o plano de detalle (ver 2.g) |
| **El azulejo va a quedar demasiado prolijo** | Subir `--chaos` a 12-15 en las variantes, no bajar el `--stylize` |

---

# 2 · ASSETS OBLIGATORIOS

**Sin uno de estos, un puzzle no funciona.** Cada uno lleva `--sref <fondo aprobado>` para heredar el
estilo, y **la misma dirección de luz que el fondo: fluorescente desde arriba.**

**Regla de recorte:** fondo plano gris medio y **la sombra se excluye con `--no shadow`**, no
escribiendo "no shadow" en el prompt — Midjourney ignora las negaciones en prosa.

| # | Asset | Verbo · puzzle | Estados que necesita | Origen |
|---|-------|----------------|----------------------|--------|
| a | **Camilla con ruedas** | `Tirar` freno · `Empujar` · `Usar` | vacía · con sábana revuelta · con cuerpo tapado · **con Cristian tapado** | MJ aislado |
| b | **Sábana** | `Usar` | revuelta sobre la camilla · cubriendo un cuerpo entero | MJ aislado |
| c | **Cuerpo de Juan Pérez tapado**, pies asomando | `Coger` su papel | uno solo | MJ aislado |
| d | **Papel de camilla** ×2 | `Coger` · `Usar` | *GUTIÉRREZ* · *PÉREZ* · pegado · en mano | **pintura** |
| e | **Planilla / portapapeles** | `Mirar` | uno, legible | MJ + **pintura** |
| f | **Reloj de pared** | `Mirar` | parado en 8:00 | **pintura** |
| g | **Números de los lockers** | `Abrir` el 14 | grilla completa | **pintura** |
| h | **Etiqueta de óbito del dedo** | `Mirar` — primer objeto del juego | en el dedo · en inventario | MJ + **pintura** |

### 🔴 Sangrado atmosférico — el paso que hace que las capas pertenezcan

**Los assets se generan aislados sobre gris plano, así que salen con sombras neutras** — grises o
negras. Al componerlos sobre el fondo **se ven pegoteados**, y no por el recorte: por el color de la
sombra.

La Guía de arte (R22) lo resuelve con una regla de pintura: **el color del ambiente tiñe las sombras de los objetos.**

| Mal | Bien |
|-----|------|
| El lado oscuro de la camilla es **gris o negro** | El lado oscuro va hacia el **tono dominante de la habitación** |

**Paso obligatorio antes de dar un asset por hecho:** recolorear su lado en sombra hacia el color
dominante del fondo. **Nunca a negro ni a marrón.**

📌 Y por eso el prompt de cada asset dice `--sref <fondo aprobado>` **y además** nombra la dirección de
luz del fondo: son las dos mitades del mismo problema. El `--sref` da el estilo; el sangrado da la
pertenencia.

### 2.a · Camilla — el asset más importante

```
single old steel hospital gurney on castors, three quarter side view, hand-painted 2D
game asset, thick irregular dark ink outline, flat colour with two-tone shading, dull
hospital green and charcoal ink palette, lit from directly above by cold fluorescent
light, visible frame legs and lower tray shelf, plain flat mid grey background
--ar 4:3 --style raw --stylize 180 --chaos 8 --v 8.2 --sref <URL DEL FONDO APROBADO>
--no shadow, background scenery, room, floor, tiles, text, watermark, people
```

🔴 **Tiene que leerse como camilla con ruedas, no como mesa con una sábana.** `Tirar` el freno y
`Empujar` son dos pasos del puzzle: si el jugador la lee como mesa, no se le ocurre ninguno de los dos.
**El chasis, las patas y las ruedas giratorias tienen que estar a la vista** — y por eso el prompt pide
`visible frame legs and lower tray shelf`. La bandeja de abajo también sirve: es donde van los papeles.

### 2.b · Sábana

```
single crumpled white hospital sheet draped over nothing, hand-painted 2D game asset,
thick irregular dark ink outline, flat colour with two-tone shading, dirty bone white
with deep violet shadows, saturated, lit from directly above, plain flat mid grey background
--ar 1:1 --style raw --stylize 180 --chaos 8 --v 8.2 --sref <URL DEL FONDO APROBADO>
--no shadow, background scenery, bed, room, text, watermark
```

### 2.c · Cuerpo tapado

```
a human figure lying under a white sheet on a flat surface, bare feet sticking out at
the near end, hand-painted 2D game asset, thick irregular dark ink outline, flat colour
with two-tone shading, dirty bone white with deep violet shadows, saturated, lit from directly above,
plain flat mid grey background --ar 4:3 --style raw --stylize 180 --chaos 8 --v 8.2
--sref <URL DEL FONDO APROBADO> --no shadow, gore, blood, face, room, text, watermark
```

📌 **La etiqueta del dedo va pintada encima**, no generada: lleva un nombre que se tiene que leer.

### 2.d · Los dos papeles — 100% pintura, sin Midjourney

**No hay prompt.** Los dos papeles llevan **nombres que el jugador tiene que leer** —*GUTIÉRREZ,
CRISTIAN* y *PÉREZ, JUAN*— y de eso depende el puzzle final entero. Midjourney no escribe texto
confiable: se dibujan a mano o se componen con tipografía.

**Y tienen que ser idénticos entre sí salvo el nombre.** Si se distinguen por otra cosa —color, tamaño,
suciedad— el jugador cree que la diferencia importa.

### 2.e · Planilla

```
close up of a metal clipboard with a printed form on it lying on a metal desk,
hand-painted 2D game art, thick irregular dark ink outline, flat colour with two-tone
shading, lit from directly above, plain flat mid grey background --ar 4:3 --style raw
--stylize 180 --chaos 8 --v 8.2 --sref <URL DEL FONDO APROBADO> --no shadow, text, lettering, watermark, room
```

📌 `--no text` **a propósito**: se quiere el objeto vacío. Las líneas *"8:10 — Juan Pérez — Felipe
Solá"* se pintan encima, porque el puzzle depende de que se lean.

### 2.f · Reloj — pintura

Un reloj de pared redondo, de hospital público, **parado en las 8:00**. **La hora tiene que leerse**, así
que va pintado. MJ no dibuja una hora correcta ni por casualidad.

### 2.g · Números de los lockers — pintura, y es el primer puzzle

**La grilla completa numerada, con el 14 legible sin esfuerzo.** Es el primer puzzle del juego: si el
número no se lee, el juego no arranca.

Plano de detalle por si hace falta reforzar la pared:

```
close up of a grid of small closed metal personal effects lockers in a hospital
basement, one locker open and empty, hand-painted 2D game art, thick irregular dark ink
outline, flat colour, cold light from above --ar 4:3 --style raw --stylize 180 --chaos 8 --v 8.2
--sref <URL DEL FONDO APROBADO> --no text, numbers, watermark, people
```

### 2.h · Etiqueta de óbito

```
single small cardboard toe tag with a string loop, hand-painted 2D game item, thick
irregular dark ink outline, flat colour with two-tone shading, dirty bone card,
centred, front lighting from upper left, plain bone neutral background --ar 1:1
--style raw --stylize 180 --chaos 8 --v 8.2 --sref <URL DEL FONDO APROBADO>
--no shadow, text, lettering, watermark, hand, foot
```

📌 El nombre y **el número 14** van pintados. Es el primer objeto que lee el jugador en todo el juego.

---

# 3 · ELEMENTOS DECORATIVOS — prescindibles

**Mejoran la escena y ninguno sostiene un puzzle.** Si el escenario queda cargado o ilegible, **se
sacan de acá y de ningún otro lado.**

| Elemento | Qué aporta | Riesgo |
|----------|-----------|--------|
| **Gavetas de cadáveres al fondo** | Dice "morgue" sin decirlo | 🔴 **El más alto.** Se pueden confundir con los lockers. **Si entran: grandes, pocas, en la pared opuesta, y ninguna entreabierta** |
| **Carro de limpieza con balde y trapo** | Alguien trabaja acá | Bajo |
| **Tubo de luz parpadeando** | Movimiento en una escena quieta, y es gratis en AC | Ninguno |
| **Manchas de humedad y grietas selectivas** | La textura que pide la Guía de arte | Bajo — **nunca ruido uniforme** |
| **Silla de oficina desvencijada junto al escritorio** | Escala humana | Bajo |
| **Papelera de metal** | Relleno de esquina | Bajo |
| **Cables colgando del techo** | Verticales que quiebran la grilla del azulejo | Medio: puede leerse como interactivo |

```
set of hand-painted 2D game props for an old hospital basement, isolated on a plain
flat mid grey background: a battered cleaning trolley with a mop bucket, a dented metal
waste bin, a worn office chair, thick irregular dark ink outlines, flat colour with
two-tone shading, toxic acid green and charcoal palette, saturated bold colours, lit from directly above
--ar 3:2 --style raw --stylize 180 --chaos 8 --v 8.2 --sref <URL DEL FONDO APROBADO>
--no shadow, room, floor, text, watermark, people
```

⚠️ **Ningún decorativo puede tener silueta más fuerte que un asset obligatorio.** Si el carro de
limpieza llama más la atención que la pared de lockers, el jugador va a probar con el carro primero.

---

# Verificación final — antes de dar el escenario por hecho

| # | Elemento | Capa | ¿Está? |
|---|----------|------|--------|
| 1 | Pared de lockers de pertenencias, **con números legibles** | 1 + 2.g | ⏳ |
| 2 | Camilla de Cristian, **con ruedas y chasis visibles**, papel pegado | 2.a + 2.d | ⏳ |
| 3 | Camilla de Juan Pérez con el cuerpo tapado, pies y etiqueta, papel pegado | 2.a + 2.c + 2.d | ⏳ |
| 4 | Escritorio con la planilla **legible** | 1 + 2.e | ⏳ |
| 5 | Reloj **parado en las 8:00, legible** | 2.f | ⏳ |
| 6 | Puerta de servicio | 1 | ⏳ |
| 7 | **Placa cuadrada en el piso**, distinguible del linóleo | 1 + pintura | ⏳ |
| 8 | Puerta al pasillo | 1 | ⏳ |
| 9 | Sábana | 2.b | ⏳ |
| 10 | Etiqueta de óbito del dedo | 2.h | ⏳ |
| — | **Tercio inferior libre y transitable** | 1 | ⏳ |
| — | **Sin tablero eléctrico ni ventana con luz cálida** | 1 | ⏳ |

**Si falta uno de los diez, el escenario no sirve.** El único que se puede sacar del cuadro sin romper
nada es la **puerta al pasillo (8)**: es el único sin función de puzzle.

## Notas de producción

- **`--no people` está deliberadamente ausente.** El cuerpo tapado es utilería, no personaje: si se
  excluye "people", Midjourney lo borra. Por eso la exclusión se limita a `faces, crowd`. Verificar
  en el primer lote que el bulto sobreviva; si desaparece, describirlo más fuerte
  (*"a sheet draped over a body-shaped mound"*) antes de tocar el `--no`.
- **Cero sangre y cero gore.** El registro es comedia negra, no terror. Va explícito en el `--no`
  porque "morgue" tira fuerte para el otro lado.
- **El chiste visual está en el contraste de luz:** todo el cuarto en verde enfermo y frío, y una
  sola ventana ámbar donde el camillero mira la tele con la radio puesta. El único lugar cálido de
  la habitación es donde está el obstáculo.
- **Suelo libre en el tercio inferior** para la NavMesh, con las camillas apoyadas en el plano medio
  y no cortando el paso.
- **Dos sprites de Tocho conviven acá:** el traje roto y —si se acepta— el paso por la gaveta. El
  escenario tiene que dejar sitio para que el personaje se lea contra las camillas: cuidado con que
  el fondo tenga tanto detalle que la silueta se pierda.
- 🔴 **Pendiente de la Guía de arte:** técnica exacta, paleta con valores concretos, altura de cámara canónica y
  `--sref`. Hasta entonces este escenario **no se puede considerar arte final**, solo exploración.

## Versiones anteriores

### v3 · 2026-08-28 — 🟡 **superada**

**Por qué se reemplazó — la paleta:** el 2026-08-31 el autor cerró la contradicción que la Guía de arte
tenía abierta y decidió que **el juego va siempre en color saturado, sin paleta base apagada.** Esta
versión estaba construida sobre la paleta apagada (`petrol blue`, `dull hospital green`, `pale green
tiles`) y encima **proponía un A/B para decidirla**, que ya no hace falta: la decisión lo resolvió.

**Tres cosas más que se corrigieron en el mismo salto:**

1. **`--no soft gradients` y `--no photographic perspective`.** Midjourney toma cada palabra del `--no`
   por separado, así que esas dos dejaban sueltos **`gradients`** y **`perspective`** — y la Guía de arte
   **exige** perspectiva forzada de ojo de pez y gradientes muy estilizados. **El prompt se peleaba con
   el estilo aprobado del juego.** Reemplazados por `photo, realistic`.
2. **Ningún prompt pineaba `--v`.** El default de la cuenta es V8.1, así que lo que salía de esta
   versión **no era del modelo que decía la biblia**, y no había forma de saberlo mirando el archivo.
   Ahora todos llevan `--v 8.2`.
3. **Los prompts de la capa 2 no llevaban `--chaos 8`**, que la Guía de arte manda para todo prompt.

**Imágenes que salieron de esta versión:** ninguna registrada con trazabilidad. ⚠️ El PNG
`Alkimer_Basement_morgue_of_an_old_Argentine_public_2.png` tiene un sidecar cuyo prompt **no coincide
con ninguna versión de este archivo** (dice *"leaning verticals and sagging curves"*, que no está ni en
la v1 ni en la v3) y **sin un solo parámetro guardado**. Es de una versión intermedia que nunca se
escribió acá: **no se puede reproducir y no sirve como referencia de estilo.**

⚠️ **Lo que quedó pendiente y NO se tocó en la v4:** los siete prompts de la capa 2 siguen con
`--style raw` mientras el fondo no lo lleva, así que **los assets van a salir con otro acabado que la
habitación.** Es la decisión 2 de `gdd/debates/2026-08-31_version_midjourney_propuesta.md` y **necesita
al autor** — no se resolvió por iniciativa propia.

<details>
<summary>Prompt del fondo base de la v3, completo</summary>

```
Basement morgue of an old Argentine public hospital, hand-painted 2D adventure game
background, wide establishing shot, eye level raised 15 degrees, thick irregular dark
ink outlines, flat colour with two-tone shading, dry brush texture, exaggerated forced
perspective, wide angle lens distortion, no straight lines anywhere, walls leaning
inward, skewed doorways, aggressively tapering furniture, massive foreground shrinking
rapidly to a small background, bold graphic silhouettes, hard edged triangular shadows,
solid heavy volumes, back wall covered by a grid of small closed metal personal-effects
lockers, a plain metal desk against the right wall, a wide heavy service door at the far
right, a plain swinging door on the left, a square
recessed metal plate set into the floor in front of the service door, cracked pale
green wall tiles, worn linoleum, cold overhead fluorescent tubes, charcoal ink, petrol
blue, dull hospital green and dirty bone palette, empty walkable floor across the lower
third, three depth planes, dark occluding foreground frame
--ar 16:9 --stylize 180 --chaos 8 --no text, lettering, signage, watermark, signature, ui, faces, crowd, gore, blood, gurney, trolley, bed, melted, drooping, soft gradients, photographic perspective
```

</details>

### v1 · anterior a 2026-08-27 — 🟡 **superada**

**Por qué se reemplazó — tres motivos:**

1. **Cinco de sus diez elementos obligatorios servían a puzzles descartados** (R18/R19/R21): el tablero
   eléctrico y la ventana a la oficina del camillero (`pz_el_silencio`), la pared de gavetas
   refrigeradas (`pz_ponerse_frio`), el estante de efectos con zapatos (`pz_los_zapatos`), y la etiqueta
   de la segunda camilla (`pz_cambio_de_etiqueta`). **Y los tres del diseño aprobado no estaban:** los
   cajones de pertenencias, los papeles de las camillas y la placa del piso.
2. **Contradecía la guía de arte aprobada.** Pedía `muted gouache texture, soft outlines`, y la Guía de arte exige
   *"contorno de tinta oscuro, grueso e irregular"* y prohíbe explícitamente el aerógrafo suave.
   **Venía de antes de que se aprobara el estilo visual V1 y nunca se actualizó.**
3. **Parámetros fuera de la Guía de arte:** `--style raw --stylize 150`, cuando la Guía de arte manda `--stylize 180 --chaos 8`.

**Imágenes que salieron de esta versión:**
`esc_morgue_penna/Alkimer_Basement_morgue_of_an_old_Argentine_public.png` — **no sirve.** Se generó
contra la lista de elementos vieja: las gavetas se leen como lockers de gimnasio, el portapapeles queda
cortado en el borde, la ventana ámbar tiene un marco recursivo, y **no tiene reloj ni cajones de
pertenencias numerados**, que son los dos props del primer puzzle del juego.

**Lo que sí vale rescatar de esta versión, y ya está restaurado en la v2:**
`wide establishing shot, eye level raised 15 degrees` —que lo pide la Guía de arte— y las exclusiones
`--no watermark, signature, ui, faces`. `faces` es mejor que `people`: excluye caras sin arriesgar el
cuerpo tapado ni los pies que asoman.

```
Basement morgue of an old Argentine public hospital, hand-painted 2D game background,
wide establishing shot, eye level raised 15 degrees, two steel gurneys in the center,
one empty with a rumpled sheet, the other with a draped covered form and bare feet,
back wall of stainless steel refrigerated drawers with one drawer ajar,
metal desk with a clipboard in the right foreground, electrical breaker panel on the
left wall beside a swinging door, interior window glowing warm amber into a small
office, wide service gate at the far right, cracked pale green tiles, worn linoleum,
flickering fluorescent tubes, cold teal and sickly green palette with one warm pool of
light, clear empty walkable floor across the lower third, three depth planes,
muted gouache texture, soft outlines
--ar 16:9 --style raw --stylize 150 --no faces, crowd, text, watermark, signature, ui, blood, gore
```

**v1 · prompt corto:**

```
Basement morgue of an old public hospital, hand-painted 2D game background,
wide shot, steel refrigerated drawers, cracked green tiles, flickering fluorescent,
one warm window into an office, cold teal palette, empty floor in the lower third,
muted gouache texture --ar 16:9 --style raw --stylize 150
--no faces, crowd, text, watermark, ui, blood, gore
```

**Variantes de la v1, las dos muertas:** *"Sin luz"* era el estado tras `pz_el_silencio` y *"Gaveta
abierta"* el de `pz_ponerse_frio`. Los dos puzzles están descartados.

