# `esc_morgue_penna` — Morgue del Hospital Penna

> Primera escena jugable del MODO DEMO. Es el puzzle tutorial y **la habitación más densa del
> juego**: sostiene 5 puzzles.
>
> ⚠️ **Estilo provisional.** `gdd/historia_macro.md §9 Guía de arte` está **vacía**, así que los
> tokens de estilo de abajo son **propuesta mía**, no contrato. Cuando §9 se cierre hay que
> regenerar este prompt con el `--sref` canónico. Lo que **sí** es definitivo es el contenido: los
> elementos imprescindibles y la composición.

## Elementos imprescindibles — verificación obligatoria

> ⚠️ **Lista REESCRITA el 2026-08-27 (R21).** La anterior se derivaba de `demo_puzzles.md` §2, que
> quedó descartado: **cinco de sus diez elementos servían a puzzles que ya no existen** (el tablero
> eléctrico, la ventana a la oficina del camillero, la pared de gavetas refrigeradas, el estante de
> efectos con zapatos, la etiqueta de la segunda camilla), **y los tres más importantes del diseño
> aprobado no estaban** (los cajones de pertenencias, los papeles de las camillas, la placa del piso).
>
> **La imagen que hay en `esc_morgue_penna/` se generó contra la lista vieja y no sirve.**
>
> Fuente única de esta lista: `gdd/walkthroughs/morgue_v4.md`. **Si falta uno, el escenario no sirve.**

| # | Elemento | Lo exige | Dónde en el cuadro | Origen | ¿Está? |
|---|----------|----------|--------------------|--------|--------|
| 1 | **Pared de ~10 cajones de pertenencias, con números legibles** | `pz_la_ropa` — **el bloqueante de apertura** | pared del fondo | MJ + **pintura** *(los números)* | ⏳ |
| 2 | **Camilla de Cristian** con **ruedas y chasis visibles**, sábana revuelta, **papel pegado al costado** | apertura · `pz_hacerse_cargo` — se le `Tirar` el freno y se `Empujar` | centro, plano medio | MJ + **pintura** *(el papel)* | ⏳ |
| 3 | **Camilla de Juan Pérez**, cuerpo tapado, pies asomando con etiqueta, **con su papel pegado** | `pz_hacerse_cargo` | centro-derecha, junto a la 1 | MJ + **pintura** | ⏳ |
| 4 | **Escritorio con portapapeles** (planilla de salida de óbitos) | `pz_leer_la_planilla` | primer plano derecha | MJ + **pintura** *(el texto)* | ⏳ |
| 5 | **Reloj de pared** legible, parado en las 8:00 | `pz_leer_la_planilla` | encima del escritorio | **pintura** | ⏳ |
| 6 | **Puerta de servicio** por donde salen las camillas | `pz_la_placa` — salida a `esc_playon_penna` | derecha del fondo | MJ | ⏳ |
| 7 | **Desnivel / marca cuadrada en el piso** delante de la puerta de servicio | `pz_la_placa` — **la placa de peso** | piso, delante del 6 | MJ + **pintura** *(el borde)* | ⏳ |
| 8 | **Puerta al pasillo del hospital** | tránsito | izquierda | MJ | ⏳ |

**Ocho, no diez.** Y dos de los que se fueron eran los más difíciles de colocar.

### 🔴 Los dos muebles que NO pueden parecerse

**Los cajones de pertenencias (1) y las gavetas de cadáveres son cosas distintas y el jugador tiene que
verlo de un vistazo.** Si la pared de cajones numerados se lee como una pared de gavetas de morgue,
**en el primer puzzle del juego el jugador va a creer que está abriendo un cadáver.**

| | Cómo se lee |
|---|---|
| **Cajones de pertenencias** ✅ obligatorio | **Chicos**, tipo casilleros o consigna de guardarropa. Caben una bolsa de ropa, no un cuerpo. Con número. Muchos y apretados |
| **Gavetas de cadáveres** 🟡 opcional | **Grandes**, del largo de una persona. Pocas y espaciadas |

**Recomendación: que las gavetas no entren en el cuadro.** No las pide ningún puzzle, y el riesgo de
confusión es mayor que lo que aportan de ambiente — la habitación ya se lee como morgue por las dos
camillas y el azulejo. Si entran, **ninguna entreabierta**, y en la pared opuesta a los cajones.

### El freno, y por qué importa el dibujo de la camilla

`Tirar` el freno es un paso del puzzle. Un pedal de freno en un plano general es de tres píxeles, así
que **no hace falta que se vea el pedal: hace falta que la camilla se lea como una camilla con ruedas**
—chasis metálico, patas, ruedas giratorias— y no como una mesa con una sábana encima. Si se lee como
mesa, el jugador no va a pensar en frenos ni en empujar.

### Lo que NO va, y hay que vigilar que Midjourney no lo meta solo

| Se fue | Por qué |
|--------|---------|
| **Tablero eléctrico** | `pz_el_silencio` descartado. Un tablero en cuadro **invita al jugador a un puzzle que no existe** |
| **Ventana a la oficina del camillero** | El camillero **no está** y su ausencia es el mecanismo del escenario. Una ventana con luz cálida sugiere que hay alguien ahí |
| **Pared de gavetas refrigeradas** | `pz_ponerse_frio` y el golpeo descartados. 🟡 **Puede quedar como fondo mudo** —es una morgue— pero **ninguna entreabierta**, porque eso es una invitación |
| **Estante de efectos con zapatos** | `pz_los_zapatos` descartado: va vestido |

⚠️ **La regla que esto deja:** en una habitación tutorial, **un objeto llamativo que no hace nada es
peor que un objeto que falta.** El jugador todavía no sabe qué es interactivo en este juego, así que
cada prop grande que no responde le enseña a desconfiar del cuadro.

### Lo que va a pase de pintura, sí o sí

**Los números de los cajones, los dos papeles de camilla, la planilla y el reloj.** Midjourney no
escribe un número legible ni una planilla creíble. **Y los cuatro son los que sostienen los puzzles**,
así que el plano general de MJ sirve para el cuarto —arquitectura, luz, azulejo, atmósfera— y toda la
utilería que se lee se pinta encima.

Si la habitación queda ilegible, **lo primero que se saca del cuadro es la puerta al pasillo (8)**: es
el único elemento sin función de puzzle.

## Prompt vigente — v2 · 2026-08-27

Sigue `historia_macro.md` §9 al pie: contorno de tinta grueso e irregular, color plano con sombreado en
dos tonos, arquitectura elástica sin ángulos rectos, fluorescente frío desde arriba, tercio inferior
libre, tres planos.

```
Basement morgue of an old Argentine public hospital, hand-painted 2D adventure game
background, wide establishing shot, eye level raised 15 degrees, thick irregular dark
ink outlines, flat colour with two-tone shading, dry brush texture, leaning verticals
and sagging curves, almost no true right angles,
two wheeled steel gurneys in the middle plane with visible frames and castors, one
with a rumpled sheet, the other with a sheet-covered shape and bare feet, back wall
of many small numbered metal personal-effects lockers, metal desk with a clipboard in
the right foreground, plain round wall clock above the desk, wide service door at the
far right with a square recessed metal plate set into the floor in front of it, cracked
pale green wall tiles, worn linoleum, cold overhead fluorescent light, charcoal ink,
petrol blue, dull hospital green and dirty bone palette, empty walkable floor across
the lower third, three depth planes, dark occluding foreground frame
--ar 16:9 --stylize 180 --chaos 8 --no text, lettering, signage, watermark, signature, ui, faces, crowd, gore, blood
```

**`--no` explicado**, porque cada palabra está por un motivo:

| Exclusión | Por qué |
|-----------|---------|
| `text, lettering, signage` | **Todo el texto va a pase de pintura.** Los números de los cajones, la planilla y los papeles sostienen los puzzles: no pueden ser garabatos de MJ |
| `gore, blood` | Es una morgue de comedia. La sangre cambia el género del juego |
| `faces, crowd` | Es una **placa de fondo**: los personajes son sprites aparte. **`faces` y no `people`**, para no arriesgar el cuerpo tapado ni los pies que asoman |
| `watermark, signature, ui` | MJ agrega firmas y elementos de interfaz por su cuenta |

⚠️ **Lo que hay que vigilar que Midjourney meta solo:** un **tablero eléctrico** y una **ventana
interior con luz cálida**. Los dos estaban en el diseño viejo y son props que MJ agrega por su cuenta a
un sótano de hospital. **Si aparecen, se descarta el render o se pintan afuera** — invitan a un puzzle
que no existe y sugieren que hay alguien en la habitación de al lado.

### v2 · prompt corto — para explorar primero

Antes de pelear con ocho props, resolver **el cuarto**. MJ es bueno en arquitectura, luz, azulejo y
atmósfera, y malo en colocar utilería.

```
Basement morgue of an old Argentine public hospital, hand-painted 2D adventure game
background, wide establishing shot, eye level raised 15 degrees, thick irregular dark
ink outlines, flat colour, two-tone shading, leaning walls, cracked pale green tiles,
worn linoleum, cold overhead fluorescent light, charcoal ink and petrol blue and dirty
bone palette, empty floor across the lower third
--ar 16:9 --stylize 180 --chaos 8 --no text, watermark, ui, faces, crowd, gore, blood
```

📌 **De este lote sale la semilla de estilo canónica de todo el juego.** §9 la tiene como *"pendiente de
elegir tras la primera exploración de la morgue"*, y esta es esa exploración: **cuando haya un render
que sirva, se guarda su `--seed` y su `--sref` y se usa en los otros nueve escenarios.** Es la decisión
más barata de tomar ahora y la más cara de tomar tarde.

## Estrategia de armado — por qué el plano general no alcanza

**Ocho props obligatorios en un plano general no los va a colocar ningún modelo.** El plan:

| Capa | Qué | Cómo |
|------|-----|------|
| 1 · **el cuarto** | arquitectura, azulejo, linóleo, luz, atmósfera | MJ, prompt corto |
| 2 · **el mobiliario grande** | camillas, cajones, escritorio, puerta de servicio | MJ, prompt base · y lo que salga mal, se compone |
| 3 · **la utilería que se lee** | los números, los dos papeles, la planilla, el reloj, el borde de la placa | **pintura encima, sí o sí** |

**Los cuatro de la capa 3 son los que sostienen los puzzles.** Ninguno puede depender de que MJ escriba.

## Planos de detalle

| Plano | Prompt | Cuándo hace falta |
|-------|--------|-------------------|
| **Escritorio** | `close up of a metal desk with a clipboard and a round wall clock above it, hand-painted 2D game art, thick dark ink outlines, flat colour, cold fluorescent light --ar 4:3 --stylize 180 --no text` | Si la planilla y el reloj no se leen en el general |
| **Pared de cajones** | `close up of a wall of many small numbered metal personal effects lockers in a hospital basement, one open and empty, hand-painted 2D game art, thick dark ink outlines, flat colour --ar 4:3 --stylize 180 --no text` | **Casi seguro que hace falta:** el número 14 es el primer puzzle del juego |
| **Placa del piso** | `close up of a square recessed metal plate set into a worn linoleum floor in front of a heavy service door, hand-painted 2D game art, thick dark ink outlines, flat colour --ar 4:3 --stylize 180 --no text` | Si el desnivel no se distingue del piso en el general |

## Variantes

| Variante | Cambio en el prompt | Para qué |
|----------|--------------------|----------|
| **Camilla en la placa** | `...one gurney standing on the metal floor plate in front of the service door...` | El estado final del escenario, para el nodo 4 |
| **Sin gavetas de cadáveres** | *(por defecto: no mencionarlas)* | **Recomendado.** Ver la advertencia de los dos muebles |

## Versiones anteriores

### v1 · anterior a 2026-08-27 — 🟡 **superada**

**Por qué se reemplazó — tres motivos:**

1. **Cinco de sus diez elementos obligatorios servían a puzzles descartados** (R18/R19/R21): el tablero
   eléctrico y la ventana a la oficina del camillero (`pz_el_silencio`), la pared de gavetas
   refrigeradas (`pz_ponerse_frio`), el estante de efectos con zapatos (`pz_los_zapatos`), y la etiqueta
   de la segunda camilla (`pz_cambio_de_etiqueta`). **Y los tres del diseño aprobado no estaban:** los
   cajones de pertenencias, los papeles de las camillas y la placa del piso.
2. **Contradecía la guía de arte aprobada.** Pedía `muted gouache texture, soft outlines`, y §9 exige
   *"contorno de tinta oscuro, grueso e irregular"* y prohíbe explícitamente el aerógrafo suave.
   **Venía de antes de que se aprobara el estilo visual V1 y nunca se actualizó.**
3. **Parámetros fuera de §9:** `--style raw --stylize 150`, cuando §9 manda `--stylize 180 --chaos 8`.

**Imágenes que salieron de esta versión:**
`esc_morgue_penna/Alkimer_Basement_morgue_of_an_old_Argentine_public.png` — **no sirve.** Se generó
contra la lista de elementos vieja: las gavetas se leen como lockers de gimnasio, el portapapeles queda
cortado en el borde, la ventana ámbar tiene un marco recursivo, y **no tiene reloj ni cajones de
pertenencias numerados**, que son los dos props del primer puzzle del juego.

**Lo que sí vale rescatar de esta versión, y ya está restaurado en la v2:**
`wide establishing shot, eye level raised 15 degrees` —que lo pide §9— y las exclusiones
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
- 🔴 **Pendiente de §9:** técnica exacta, paleta con valores concretos, altura de cámara canónica y
  `--sref`. Hasta entonces este escenario **no se puede considerar arte final**, solo exploración.
