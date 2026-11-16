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
| **2 · Assets obligatorios** | lo que los puzzles necesitan como objeto suelto o con estados | MJ aislado + el fondo adjunto como referencia de estilo, + pase de pintura | ❌ no |
| **3 · Decorativos** | detalle que mejora la escena | MJ aislado, o pintura | ✅ **sí** |

🔴 **La capa 2 NO se genera antes de la 1.** Cada asset se genera **con el render del fondo aprobado
adjunto en la interfaz como referencia de estilo**: es lo único que hace que un prop dibujado aparte
pertenezca a esta habitación y no a otra. **Sin el fondo aprobado primero, los assets salen de otro
juego.**

⚠️ **Y ese adjunto no vive en el prompt.** En V8.2 las referencias se arrastran a la interfaz, así que
**el prompt versionado, solo, no reproduce el asset.** Por eso cada uno lleva su bloque
⚠️ ADVERTENCIA con la imagen madre — ver el arranque de la capa 2.

---

# 1 · FONDO BASE

## Prompt vigente — v6 · 2026-09-09

> ✍️ **Escrito por el autor, no reconstruido por un agente.** La v6 sale del recorte que el autor hizo
> sobre el prompt de la v5.1 —le sacó buena parte de la carga de paleta y de estilo— más tres
> elementos nuevos de puzzle que pidió agregar: **el botón del portón, la marca cuadrada del piso y
> la camilla del cadáver a la izquierda.**
>
> 🔴 **La v6 no reemplaza la doctrina del archivo, solo el prompt.** Todo lo que está más abajo —el
> `--no` explicado palabra por palabra, la distinción lockers/gavetas, los ajustes de la web que el
> prompt no puede guardar, lo que MJ va a errar— **sigue vigente y se aplica a la v6**. Lo que la v6
> reemplaza es el texto de los bloques 1.a y 1.b.
>
> ⚠️ **Y trae tres choques con el canon de este mismo archivo, sin resolver.** Están listados abajo en
> *Tres cosas que chocan con el canon*: **son decisión del autor, no errores del prompt.**

### 6.a · Base — el recorte del autor

Es el prompt tal como el autor lo dejó, **sin los tres elementos nuevos**. Sirve para resolver el
cuarto antes de pelear con la utilería de puzzle, igual que el viejo 1.a.

```
Basement morgue of an old Argentine public hospital, hand-painted 2D game background, wide
establishing shot, eye level raised 15 degrees, two steel gurneys in the center, one empty with a
rumpled sheet, the other with a draped covered form and bare feet, back wall of stainless steel
refrigerated drawers with one drawer ajar, metal desk with a clipboard in the right foreground,
electrical breaker panel on the left wall beside a swinging door, interior window on the left
glowing warm amber into a small office, wide service gate at the far right, worn linoleum,
flickering fluorescent tubes, cold teal and sickly green palette with one warm pool of light, clear
empty walkable floor across the lower third, three depth planes, muted gouache texture, soft
outlines
```

**En español — para leer y discutir, no para generar:**

```
Morgue en el sótano de un hospital público argentino viejo, fondo de videojuego 2D pintado a mano,
plano general amplio, altura de los ojos elevada 15 grados, dos camillas de acero en el centro, una
vacía con una sábana revuelta, la otra con una forma tapada por un paño y los pies descalzos
asomando, pared del fondo de gavetas refrigeradas de acero inoxidable con una gaveta entreabierta,
escritorio de metal con un portapapeles en el primer plano derecho, tablero eléctrico en la pared
izquierda junto a una puerta vaivén, ventana interior a la izquierda que brilla ámbar cálido hacia
una oficina chica, portón de servicio ancho en el extremo derecho, linóleo gastado, tubos
fluorescentes parpadeando, paleta fría de verde azulado y verde enfermizo con un solo charco de luz
cálida, piso caminable despejado y vacío en todo el tercio inferior, tres planos de profundidad,
textura de gouache apagada, contornos suaves
```

### 6.b · Ampliado — con el botón, la placa y la camilla izquierda

**Paso de diseño, no el prompt final.** Acá se decidieron el botón, la placa y el lado de la camilla; el texto que realmente se generó es el **6.c**. El 6.a queda como referencia de qué se le agregó.

```
Basement morgue of an old Argentine public hospital, hand-painted 2D game background, wide
establishing shot, eye level raised 15 degrees, two steel gurneys in the center, the left one
carrying a draped covered form with bare feet exposed, the right one empty with a rumpled sheet,
back wall of stainless steel refrigerated drawers with one drawer ajar, metal desk with a clipboard
in the right foreground, electrical breaker panel on the left wall beside a swinging door, interior
window on the left glowing warm amber into a small office, wide industrial service gate at the far
right, a chunky red push button on a boxy yellow steel housing bolted to the wall at waist height
immediately to the left of that gate, a flat square steel floor plate set flush into the linoleum
in front of the gate, its edges outlined in flaking yellow paint, worn linoleum, flickering
fluorescent tubes, cold teal and sickly green palette with one warm pool of light, clear empty
walkable floor across the lower third, three depth planes, muted gouache texture, soft outlines
```

**En español — para leer y discutir, no para generar:**

```
Morgue en el sótano de un hospital público argentino viejo, fondo de videojuego 2D pintado a mano,
plano general amplio, altura de los ojos elevada 15 grados, dos camillas de acero en el centro, la
de la izquierda con una forma tapada por un paño y los pies descalzos asomando, la de la derecha
vacía con una sábana revuelta, pared del fondo de gavetas refrigeradas de acero inoxidable con una
gaveta entreabierta, escritorio de metal con un portapapeles en el primer plano derecho, tablero
eléctrico en la pared izquierda junto a una puerta vaivén, ventana interior a la izquierda que
brilla ámbar cálido hacia una oficina chica, portón de servicio industrial ancho en el extremo
derecho, un botón pulsador rojo y macizo sobre una caja cuadrada de acero amarillo atornillada a la
pared a la altura de la cintura, inmediatamente a la izquierda de ese portón, una placa cuadrada de
acero plana embutida a ras del linóleo delante del portón, con los bordes marcados en pintura
amarilla descascarada, linóleo gastado, tubos fluorescentes parpadeando, paleta fría de verde
azulado y verde enfermizo con un solo charco de luz cálida, piso caminable despejado y vacío en todo
el tercio inferior, tres planos de profundidad, textura de gouache apagada, contornos suaves
```

**Parámetros** — el autor escribió el prompt sin ellos; van los del resto del archivo, **con una
resta deliberada**:

```
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, lettering, signage, watermark, signature, ui, faces, crowd, gore, blood, melted, drooping, photo, realistic
```

🔴 **`gurney, trolley, bed` salió del `--no`, y no es un descuido:** el prompt de la v6 pide las
camillas dentro del fondo. Es el primero de los tres choques de abajo.

### 6.c · Prompt final del autor — 🔴 **el que se generó**

**Es el que vale.** Los bloques 6.a y 6.b de arriba son la redacción larga y el paso de diseño; **este
es el texto exacto que produjo el render aprobado**, escrito por el autor sobre el resultado. Se
transcribe **tal cual**, con su puntuación.

```
Basement morgue of an old Argentine public hospital, hand painted 2D game background, wide
establishing shot, eye level raised 15 degrees. Two steel gurneys center: left has a draped form
with bare feet exposed, right is empty with rumpled sheet. Back wall of stainless steel refrigerated
drawers, one ajar. Metal desk with clipboard in right foreground. Electrical breaker panel on left
wall beside a swinging door. Interior window left glowing warm amber into a small office. Wide
industrial service gate far right. Chunky red push button on boxy yellow steel housing bolted waist
height left of gate. Flush square steel floor plate with flaking yellow painted edges in front of
gate. Worn linoleum, flickering fluorescent tubes. Cold teal and sickly green palette, one warm
light pool. Clear walkable floor across lower third. Three depth planes, muted gouache texture, soft
outlines. --chaos 15 --ar 16:9 --profile 5klhcy6 --edit https://s.mj.run/Cn38YIS7C1o --v 8.2
```

**En español — para leer y discutir, no para generar:**

```
Morgue en el sótano de un hospital público argentino viejo, fondo de videojuego 2D pintado a mano,
plano general amplio, altura de los ojos elevada 15 grados. Dos camillas de acero en el centro: la
izquierda tiene una forma tapada por un paño con los pies descalzos asomando, la derecha está vacía
con una sábana revuelta. Pared del fondo de gavetas refrigeradas de acero inoxidable, una
entreabierta. Escritorio de metal con portapapeles en el primer plano derecho. Tablero eléctrico en
la pared izquierda junto a una puerta vaivén. Ventana interior a la izquierda que brilla ámbar
cálido hacia una oficina chica. Portón de servicio industrial ancho en el extremo derecho. Botón
pulsador rojo y macizo sobre una caja cuadrada de acero amarillo, atornillado a la altura de la
cintura a la izquierda del portón. Placa cuadrada de acero a ras del piso con los bordes de pintura
amarilla descascarada, delante del portón. Linóleo gastado, tubos fluorescentes parpadeando. Paleta
fría de verde azulado y verde enfermizo, un solo charco de luz cálida. Suelo caminable despejado en
todo el tercio inferior. Tres planos de profundidad, textura de gouache apagada, contornos suaves.
```

### 🔴 Los dos parámetros que el prompt no explica solo

| Parámetro | Qué es y por qué importa |
|---|---|
| **`--profile 5klhcy6`** | 🔴 **Pasa a ser canon visual del juego.** Es lo que hace que la morgue y el playón parezcan del mismo juego, y **reemplaza a la semilla de estilo** que la Guía de arte venía esperando. ⚠️ **Da vuelta la regla** *"Personalización 🔴 apagada"* de la tabla de ajustes de la web, más abajo: el costo que esa regla nombraba —que el mismo prompt le dé distinto a otra cuenta— **sigue siendo real**, así que el `5klhcy6` hay que anotarlo al lado de cada render o el prompt solo no reproduce nada |
| **`--edit https://s.mj.run/Cn38YIS7C1o`** | Es una **edición sobre una imagen concreta**, no un parámetro de estilo. 🔴 **No se copia a otro escenario** — el playón no lo lleva. Si esa URL se cae, este prompt deja de reproducir su render |

📌 **`--chaos 15`, no 8.** La Guía de arte pedía 8 para todo prompt. Acá el autor subió a 15 y funcionó;
el playón bajó a 5. **El chaos pasó a ser por escenario, no una constante del proyecto.**

📌 **Sin `--stylize` y sin `--no`.** El prompt final no lleva ninguno de los dos, y aun así salió. La
tabla *`--no` explicado, palabra por palabra* de más abajo **deja de describir lo que se manda** y pasa
a ser lo que hay que vigilar a ojo en el render: texto inventado, caras, sangre y cosas derretidas.

### 🔴 Los dos idiomas, y cuál se manda

**Lo que se pega en Midjourney es el inglés.** El español de cada bloque es **una traducción espejo,
frase por frase, para leer y discutir el prompt sin traducir de memoria** — es donde se discute si
falta un prop o si un elemento quedó mal ubicado.

⚠️ **No son intercambiables.** V8.2 entiende castellano, pero **no igual de bien**: los términos de
oficio —`wide establishing shot`, `flat colour`, `two-tone shading`, `dry brush`, `gouache`, `flush`,
`waist height`— tienen un peso en el modelo que su traducción no tiene, y con ellos se va parte de la
precisión de encuadre y de materia. Mandar el español es **generar otro prompt**, no el mismo en otro
idioma.

📌 **Si se cambia uno, se cambia el otro en el mismo commit.** Un prompt cuya traducción quedó vieja
es peor que no tener traducción: se discute sobre un texto que ya no es el que genera la imagen.

### Qué se agregó, y por qué está escrito así

| Elemento nuevo | Cómo se pidió | Por qué no alcanzaba menos |
|---|---|---|
| **Botón del portón** | `chunky red push button on a boxy yellow steel housing bolted to the wall at waist height immediately to the left of that gate` | Sin **color de contraste contra la paleta fría**, sin **caja con volumen** y sin **altura**, MJ lo pinta como una mancha en la pared o directamente lo omite. El `immediately to the left of that gate` es lo que lo ancla al portón y no a la pared genérica |
| **Marca cuadrada del piso** (sensor de peso) | `flat square steel floor plate set flush into the linoleum in front of the gate, its edges outlined in flaking yellow paint` | `set flush` la pide **a ras**, no como baldosa dibujada; el **borde amarillo descascarado** es lo único que la hace leíble como hotspot. Es la misma placa que el archivo viene llamando *"la placa del piso"* desde la v3 — ahora anclada al portón |
| **Camilla del cadáver a la izquierda** | `the left one carrying… the right one empty` | El `one… the other` del 6.a deja el lado al azar. **La izquierda es la de Juan Pérez; la derecha, la vacía que Cristian empuja** |

📌 **`wide service gate` pasó a `wide industrial service gate`** para que el portón, el botón y la placa
se lean como **un mismo sistema de apertura** y no como tres props sueltos.

### Lo que hay que mirar en el primer render de la v6

| Riesgo | Arreglo |
|---|---|
| **La placa sale como alfombra o tapa de desagüe** | Cambiar `floor plate` por `metal pressure plate` |
| **El botón migra al otro lado del portón** | Sacarlo del cuerpo y ponerlo como frase final, repitiendo `left` |
| **El botón se pierde de escala** en un plano general tan abierto | Es el riesgo real del `wide establishing shot`: si a `--stylize 180` no se lee, va a **pase de pintura** o a capa 2 |
| Todo lo demás | Sigue mandando la tabla *Lo que MJ va a errar* de más abajo |

### 🔴 Tres cosas de la v6 que chocan con el canon de este archivo

**No las corregí en el prompt: son decisión del autor y necesitan su fallo.** Quedan acá para que no se
pierdan los motivos, que es lo que evita volver a discutirlas desde cero.

1. **Las camillas vuelven al fondo.** El archivo dice, en *Por qué el fondo NO lleva las camillas*, que
   **la camilla de Cristian se `Empujar` hasta la placa** y que un objeto que se mueve no puede estar
   pintado en el fondo: tiene que ser sprite de Adventure Creator. Con la v6 hay que **recortarlas del
   render** o **aceptar que la camilla que se empuja sea otra**. `pz_hacerse_cargo` depende de esto.
2. **Vuelven el tablero eléctrico y la ventana ámbar.** El bloque *Los dos props que MJ va a meter solo
   y hay que sacar* los tenía prohibidos con motivo: el tablero **invita a un puzzle que no existe**
   —`pz_el_silencio` está descartado— y la ventana con luz cálida **sugiere que hay alguien al lado**,
   cuando la ausencia del camillero es el mecanismo del escenario. Si se quedan, esos dos motivos hay
   que resolverlos en el diseño, no en el prompt.
3. **La pared del fondo pasó a ser de gavetas de cadáveres.** El bloque *Los lockers y las gavetas de
   cadáveres NO pueden parecerse* dice que **el primer puzzle del juego es la grilla de lockers de
   pertenencias**, chicos, tipo consigna. La v6 pide `stainless steel refrigerated drawers with one
   drawer ajar`: **es la otra pared.** Si el fondo lleva gavetas, hay que decir **dónde quedan los
   lockers**, o el primer puzzle se queda sin su prop.

📌 **Lo que sí conservó la v6 sin tocar:** el tercio inferior libre para la NavMesh, los tres planos de
profundidad, la paleta fría con un solo foco cálido y `--v 8.2`.

## Qué decidió la v5.1 · 2026-08-31 — 🟡 superada por la v6

> ✂️ **v5.1 — recorte del 19%, porque Midjourney rechazó el prompt por largo.** Mismo diseño, misma
> paleta, mismos parámetros: **no cambia nada de lo que la v5 decidió.** Los diecisiete bloques se
> acortaron de 9.689 a 7.880 caracteres, cada uno **al menos un 15%**, y el que disparó el rechazo
> —el fondo completo de 1.b— pasó de 1.820 a 1.479.
>
> **Qué se recortó, y no es al azar:**
> - **Duplicados que la v5 no había cazado.** `an enormous foreground and a fast-shrinking far wall`
>   ya lo dice *"the deformed wide angle manner of Peter Chan"*. `far too small` → `too small`.
>   `one standing open and empty` → `one open and empty`.
> - **El boilerplate compartido.** *"Hand-painted digital illustration"* → *"Hand-painted
>   illustration"* y *"Lit from directly above by one cold fluorescent source"* → *"Cold fluorescent
>   from directly above"*. Aparecen en los diecisiete bloques, así que ahí el ahorro se multiplica —
>   **y siguen siendo idénticos entre sí**, que es lo que hace que las capas pertenezcan.
> - **Redundancia gramatical**, no contenido: `bold silhouette, the volume heavy and solid` →
>   `bold silhouette, heavy and solid`.
>
> 🔴 **Lo que NO se tocó, y es deliberado:**
> - **La lista `--no` entera.** Son 17 palabras y ocupan lugar, pero **cada una tiene su motivo escrito
>   en la tabla de abajo.** Sacar una porque el prompt pesa es exactamente cómo volvieron los errores
>   de la v3. Si hace falta más recorte, **sale del cuerpo, no del `--no`.**
> - **Las cinco anclas que sostienen puzzles:** el tamaño de los lockers con su comparación,
>   `a body-shaped mound`, el chasis y las ruedas de la camilla, la placa del piso y el tercio
>   inferior libre.
> - El punto de vista verificable de cada bloque.

## Qué decidió la v5 · 2026-08-31

> 🟢 **Reescrito con el skill `midjourney-v8-directing`.** La paleta y la versión del modelo no cambian
> —siguen siendo las de la v4: saturada, fría, `--v 8.2`—. Lo que cambia es **cómo está escrito el
> prompt**, y son cinco cosas concretas:
>
> 1. **El tipo de entregable estaba mal elegido.** La v4 pedía *"wide establishing shot"*, que es una
>    **imagen de atmósfera**. La morgue es la habitación tutorial: lo que hace falta es un **diseño de
>    espacio jugable** —entradas, recorrido, nodos de interacción legibles—. El skill marca ese cruce
>    como conflicto explícito: *"la imagen de producción de escenario escrita como puro wallpaper de
>    atmósfera"*.
> 2. **Peter Chan no estaba en el prompt.** La Guía de arte llama a las cuatro reglas de forma
>    *"el estilo Peter Chan"*, y **ningún prompt lo nombraba**: las reglas viajaban como siete
>    adjetivos sueltos. Ahora va **el nombre y la traducción a rasgos visibles**, que es como el skill
>    manda usar una referencia de autor — nunca `in the style of X` a secas.
> 3. **Siete tokens decían una sola idea.** `exaggerated forced perspective` + `wide angle lens
>    distortion` + `no straight lines anywhere` + `walls leaning inward` + `skewed doorways` +
>    `aggressively tapering furniture` + `massive foreground shrinking rapidly` son **la regla 1 y la
>    regla 2 repetidas**. Diluyen el resto del prompt. Se dicen una vez.
> 4. **El punto de vista no era verificable.** *"eye level raised 15 degrees"* no dice dónde está
>    parado el observador, qué hay en cada plano ni adónde fugan las líneas. Ahora sí.
> 5. **Faltaba el paso que cierra la cámara.** Se agregó **1.c · las seis cámaras**, contenido idéntico
>    y composición realmente distinta. Es lo que fija la cámara canónica del juego entero.
>
> ⚠️ **Y una decisión que sí cambia el output:** `--style raw` **sale de las tres capas**
> (autor, 2026-08-31). Resuelve la decisión 2 de `gdd/debates/2026-08-31_version_midjourney_propuesta.md`.

### Cómo está ordenado el prompt, y por qué importa

El skill fija un **orden de información** — no son etiquetas que se escriben, es la secuencia en que
Midjourney lee mejor:

| Orden | Qué va | En este escenario |
|---|---|---|
| 1 | medio y tipo de entregable | diseño de espacio jugable de aventura gráfica 2D |
| 2 | sujeto, escena y evento | la morgue y su utilería fija |
| 3 | observación y composición | dónde está parado el observador, los tres planos, la fuga |
| 4 | evidencia de época y lugar | hospital público argentino viejo |
| 5 | tratamiento visual elegido | Peter Chan, tinta gruesa, color plano, fluorescente frío |

📌 **Los saltos de párrafo son para leer el archivo.** Midjourney colapsa el espacio en blanco: el
prompt le llega como una sola tirada. Se puede copiar entero tal cual está.

### 1.a · Exploración — empezá por acá

Resolver **el cuarto** antes de pelear con la utilería. MJ es bueno en arquitectura, azulejo, luz y
atmósfera; es malo colocando props.

```
Playable room design for a hand-painted 2D point and click adventure game, the basement morgue of
an old Argentine public hospital.

Observer on the floor at the near end, eye level raised fifteen degrees and tilted down, the far
wall filling the middle distance, vanishing lines converging right of centre, no horizon, the
lower third of the floor empty.

Cracked toxic acid green wall tiles, worn linoleum, damp stains and cracks. Nothing vertical or
square: walls leaning inward, an enormous foreground and a fast-shrinking far wall, in the
deformed wide angle manner of Peter Chan's LucasArts backgrounds, every volume still heavy and
solid.

Hand-painted illustration, flat colour, two-tone shading, thick irregular dark ink outline, dry
brush texture, hard edged triangular shadows, bold silhouettes. One dominant cold overhead
fluorescent, high contrast stylised gradients, deep violet shadows, charcoal ink and dirty bone,
saturated.
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, watermark, ui, faces, crowd, gore, blood, melted, drooping, photo, realistic
```

**En español — para leer y discutir, no para generar:**

```
Diseño de habitación jugable para una aventura gráfica point and click 2D pintada a mano, la morgue
en el sótano de un hospital público argentino viejo.

Observador parado en el piso en el extremo cercano, altura de los ojos elevada quince grados e
inclinada hacia abajo, la pared del fondo llenando la distancia media, las líneas de fuga
convergiendo a la derecha del centro, sin horizonte, el tercio inferior del piso vacío.

Azulejos de pared verde ácido tóxico agrietados, linóleo gastado, manchas de humedad y grietas. Nada
vertical ni cuadrado: paredes inclinándose hacia adentro, un primer plano enorme y una pared del
fondo que se achica rápido, a la manera deformada de gran angular de los fondos de Peter Chan para
LucasArts, cada volumen igual pesado y sólido.

Ilustración pintada a mano, color plano, sombreado a dos tonos, contorno de tinta oscura grueso e
irregular, textura de pincel seco, sombras triangulares de borde duro, siluetas contundentes. Un
único fluorescente cenital frío dominante, degradados estilizados de alto contraste, sombras violeta
profundo, tinta carbón y hueso sucio, saturado.
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, watermark, ui, faces, crowd, gore, blood, melted, drooping, photo, realistic
```

📌 **De este lote sale la semilla de estilo de todo el juego.** La Guía de arte la tiene como *"pendiente
de elegir tras la primera exploración de la morgue"*, y esta es esa exploración. Cuando haya un render
que la cumpla, **guardá su `--seed` y su referencia de estilo en la Guía de arte** y usalos en los otros
nueve escenarios y en todos los assets. Es la decisión más barata ahora y la más cara tarde.

📌 **Y de este lote salen también los hex exactos de la paleta saturada**, que la Guía de arte dejó
🟡 *"a confirmar contra el primer render saturado"*. Son las dos cosas que este lote tiene que cerrar.

### 1.b · Fondo base completo

```
Playable room design for a hand-painted 2D point and click adventure game, the basement morgue of
an old Argentine public hospital, a walkable space with readable entrances, path and interaction
points.

The far wall is a grid of small closed metal personal-effects lockers, each the size of a
cloakroom box, too small to hold a person. A plain metal desk at the right wall, a wide heavy
service door at the far right, a plain swinging door at the left, a square recessed metal plate
set into the floor before it. Cracked toxic acid green wall tiles, worn linoleum, damp stains and
cracks.

Observer on the floor at the near end, eye level raised fifteen degrees and tilted down, the
locker wall filling the middle distance, vanishing lines converging right of centre, no horizon, a
dark occluding foreground frame at the left and top edges only, three depth planes, the lower
third of the floor empty.

Nothing vertical or square: walls leaning inward, skewed doorways, the desk tapering hard toward
the back, in the deformed wide angle manner of Peter Chan's LucasArts backgrounds, every volume
still heavy and solid.

Hand-painted illustration, flat colour, two-tone shading, thick irregular dark ink outline, dry
brush texture, hard edged triangular shadows, bold silhouettes, detail on the lockers, desk and
floor plate, walls and floor plain. One dominant cold overhead fluorescent, high contrast stylised
gradients, deep violet shadows, charcoal ink and dirty bone, saturated.
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, lettering, signage, watermark, signature, ui, faces, crowd, gore, blood, gurney, trolley, bed, melted, drooping, photo, realistic
```

**En español — para leer y discutir, no para generar:**

```
Diseño de habitación jugable para una aventura gráfica point and click 2D pintada a mano, la morgue
en el sótano de un hospital público argentino viejo, un espacio caminable con entradas, recorrido y
puntos de interacción legibles.

La pared del fondo es una grilla de lockers de metal chicos y cerrados, de pertenencias personales,
cada uno del tamaño de una casilla de guardarropa, demasiado chicos para que entre una persona. Un
escritorio de metal simple contra la pared derecha, una puerta de servicio ancha y pesada en el
extremo derecho, una puerta vaivén simple a la izquierda, una placa cuadrada de metal embutida en el
piso delante de ella. Azulejos de pared verde ácido tóxico agrietados, linóleo gastado, manchas de
humedad y grietas.

Observador parado en el piso en el extremo cercano, altura de los ojos elevada quince grados e
inclinada hacia abajo, la pared de lockers llenando la distancia media, las líneas de fuga
convergiendo a la derecha del centro, sin horizonte, un marco oscuro que ocluye el primer plano solo
en los bordes izquierdo y superior, tres planos de profundidad, el tercio inferior del piso vacío.

Nada vertical ni cuadrado: paredes inclinándose hacia adentro, vanos torcidos, el escritorio
afinándose fuerte hacia el fondo, a la manera deformada de gran angular de los fondos de Peter Chan
para LucasArts, cada volumen igual pesado y sólido.

Ilustración pintada a mano, color plano, sombreado a dos tonos, contorno de tinta oscura grueso e
irregular, textura de pincel seco, sombras triangulares de borde duro, siluetas contundentes,
detalle en los lockers, el escritorio y la placa del piso, paredes y piso planos. Un único
fluorescente cenital frío dominante, degradados estilizados de alto contraste, sombras violeta
profundo, tinta carbón y hueso sucio, saturado.
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, lettering, signage, watermark, signature, ui, faces, crowd, gore, blood, gurney, trolley, bed, melted, drooping, photo, realistic
```

### 1.c · Las seis cámaras — 🔴 el paso que la v4 no tenía

**Contenido idéntico, composición realmente distinta.** No es un A/B de estilo: los seis prompts
describen **la misma habitación con la misma utilería, la misma luz y la misma paleta**, y cambian
solo dónde está parado el observador y cómo se ordena el espacio.

**Para qué sirve:** la Guía de arte fija *"plano general lateral 2.5D, cámara fija a la altura de los
ojos y elevada 10-15 grados"*, que es la **cámara 1** de abajo. Las otras cinco existen para **probar
que esa es la correcta antes de comprometer nueve escenarios más**, no para reemplazarla.

⚠️ **Lo que NO es un cambio de cámara**, y por eso la v4 no tenía este paso: cambiar un adjetivo,
mover un prop de lado, o recortar distinto. Cada una de las seis cambia **al menos tres** de altura,
dirección, inclinación, familia de perspectiva y mecanismo de encuadre.

| # | Altura | Perspectiva | Encuadre | Qué demuestra |
|---|--------|-------------|----------|---------------|
| 1 | ojos +15° | natural | abierto | **la candidata canónica** — la que manda la Guía de arte |
| 2 | cintura | expansiva | placa del piso en primer plano | si la placa se puede leer como interactiva |
| 3 | ángulo del techo, -40° | natural | abierto | **si el recorrido caminable se lee** — es el test de espacio jugable |
| 4 | rodilla | expansiva | abierto | si los tubos fluorescentes y la escala de la pared aportan |
| 5 | ojos, desde la puerta de servicio | comprimida | marco de la puerta | si el cuarto funciona mirado a lo largo |
| 6 | ojos, eje lateral estricto | comprimida | abierto | el escenario plano de aventura gráfica clásica |

📌 **El bloque de utilería y el bloque de estilo son idénticos en las seis.** Lo único que cambia es el
párrafo de observación. Si al comparar los renders cambió algo más que la composición, el lote no
sirve: repetilo.

**Bloque de utilería — va en las seis, sin tocar una palabra:**

```
The far wall is a grid of small closed metal personal-effects lockers, each the size of a
cloakroom box, too small to hold a person. A plain metal desk at the right wall, a wide heavy
service door at the far right, a plain swinging door at the left, a square recessed metal plate
set into the floor before it. Cracked toxic acid green tiles, worn linoleum, damp stains and
cracks.
```

**En español — para leer y discutir, no para generar:**

```
La pared del fondo es una grilla de lockers de metal chicos y cerrados, de pertenencias personales,
cada uno del tamaño de una casilla de guardarropa, demasiado chicos para que entre una persona. Un
escritorio de metal simple contra la pared derecha, una puerta de servicio ancha y pesada en el
extremo derecho, una puerta vaivén simple a la izquierda, una placa cuadrada de metal embutida en el
piso delante de ella. Azulejos verde ácido tóxico agrietados, linóleo gastado, manchas de humedad y
grietas.
```

**Bloque de estilo — va en las seis, sin tocar una palabra:**

```
Nothing vertical or square: walls leaning inward, skewed doorways, the desk tapering hard toward
the back, in the deformed wide angle manner of Peter Chan's LucasArts backgrounds, every volume
still heavy and solid. Hand-painted illustration, flat colour, two-tone shading, thick irregular
dark ink outline, dry brush texture, hard edged triangular shadows, bold silhouettes. One dominant
cold overhead fluorescent, high contrast stylised gradients, deep violet shadows, charcoal ink and
dirty bone, saturated.
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, lettering, signage, watermark, signature, ui, faces, crowd, gore, blood, gurney, trolley, bed, melted, drooping, photo, realistic
```

**En español — para leer y discutir, no para generar:**

```
Nada vertical ni cuadrado: paredes inclinándose hacia adentro, vanos torcidos, el escritorio
afinándose fuerte hacia el fondo, a la manera deformada de gran angular de los fondos de Peter Chan
para LucasArts, cada volumen igual pesado y sólido. Ilustración pintada a mano, color plano,
sombreado a dos tonos, contorno de tinta oscura grueso e irregular, textura de pincel seco, sombras
triangulares de borde duro, siluetas contundentes. Un único fluorescente cenital frío dominante,
degradados estilizados de alto contraste, sombras violeta profundo, tinta carbón y hueso sucio,
saturado.
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, lettering, signage, watermark, signature, ui, faces, crowd, gore, blood, gurney, trolley, bed, melted, drooping, photo, realistic
```

**Y el párrafo de observación, que es lo único que cambia:**

**Cámara 1 — la candidata canónica**
```
Observer on the floor at the near end, eye level raised fifteen degrees and tilted down, the
locker wall frontal in the middle distance, the desk right and both doors at the edges, vanishing
lines converging right of centre, no horizon, a dark occluding foreground frame at the left and
top edges, three depth planes, the lower third of the floor empty.
```

**En español — para leer y discutir, no para generar:**

```
Observador parado en el piso en el extremo cercano, altura de los ojos elevada quince grados e
inclinada hacia abajo, la pared de lockers frontal en la distancia media, el escritorio a la derecha
y las dos puertas en los bordes, las líneas de fuga convergiendo a la derecha del centro, sin
horizonte, un marco oscuro que ocluye el primer plano en los bordes izquierdo y superior, tres
planos de profundidad, el tercio inferior del piso vacío.
```

**Cámara 2 — expansiva desde el rincón**
```
Observer low in the near left corner at waist height, the recessed floor plate enlarged across the
bottom, the locker wall receding hard to a vanishing point far right, the desk small and distant,
the near corner wall enormous at the left edge.
```

**En español — para leer y discutir, no para generar:**

```
Observador bajo, en el rincón cercano de la izquierda a la altura de la cintura, la placa embutida
del piso agrandada cruzando el borde inferior, la pared de lockers alejándose fuerte hacia un punto
de fuga en el extremo derecho, el escritorio chico y lejano, la pared del rincón cercano enorme en
el borde izquierdo.
```

**Cámara 3 — desde el ángulo del techo**
```
Observer high in the near ceiling corner looking down at forty degrees, the whole floor visible as
a continuous walkable path, the locker wall seen obliquely from above, the desk and floor plate
readable in plan, no horizon.
```

**En español — para leer y discutir, no para generar:**

```
Observador alto, en el rincón cercano del techo mirando hacia abajo a cuarenta grados, todo el piso
visible como un recorrido caminable continuo, la pared de lockers vista en oblicuo desde arriba, el
escritorio y la placa del piso legibles en planta, sin horizonte.
```

**Cámara 4 — baja**
```
Observer at knee height mid-room, the locker wall towering and converging upward, the ceiling and
its fluorescent tubes across the top, the desk edge cutting the right side, the linoleum enlarged
in the foreground.
```

**En español — para leer y discutir, no para generar:**

```
Observador a la altura de la rodilla en el medio de la habitación, la pared de lockers imponente y
convergiendo hacia arriba, el techo y sus tubos fluorescentes cruzando el borde superior, el filo
del escritorio cortando el lado derecho, el linóleo agrandado en el primer plano.
```

**Cámara 5 — comprimida desde la puerta de servicio**
```
Observer in the open service doorway at the far right, looking back along the length of the room
at eye level, the doorway edges framing both sides, the desk, floor plate and locker wall stacked
as overlapping planes with little convergence.
```

**En español — para leer y discutir, no para generar:**

```
Observador en el vano abierto de la puerta de servicio del extremo derecho, mirando hacia atrás a
lo largo de la habitación a la altura de los ojos, los bordes del vano enmarcando ambos lados, el
escritorio, la placa del piso y la pared de lockers apilados como planos superpuestos con poca
convergencia.
```

**Cámara 6 — lateral estricta**
```
Observer far back on the room axis at eye level, strict side view, the locker wall, the desk and
both doors on parallel planes with minimal convergence, the floor a flat continuous strip across
the lower third.
```

**En español — para leer y discutir, no para generar:**

```
Observador bien atrás sobre el eje de la habitación a la altura de los ojos, vista lateral estricta,
la pared de lockers, el escritorio y las dos puertas en planos paralelos con convergencia mínima, el
piso como una franja plana continua cruzando el tercio inferior.
```

### ~~1.d · A/B de paleta~~ — 🟢 resuelto por decisión, ya no se genera

**La Guía de arte tenía una decisión abierta** —la paleta base apagada contra el aporte de R22 con
*"toxic greens, deep purples, fiery oranges"*— y este archivo proponía resolverla mirando dos renders.

**El autor la resolvió el 2026-08-31 sin necesidad del A/B: el juego va siempre saturado.** No hay
paleta base apagada. El A/B ya no tiene pregunta que contestar.

📌 **Lo que sí sobrevive del método, y sirve para el próximo A/B que haga falta:** para aislar una
variable de verdad **no alcanza repetir la `--seed`**. La seed reproduce la misma imagen solo con el
prompt **idéntico**; si cambiás las palabras, la composición cambia igual. Un A/B honesto se hace
generando el base, eligiendo el render, y **editando ese archivo** con el edit model de V8.2 —
inpainting o retexture— o adjuntándolo como referencia de estilo.

⚠️ **Lo que la decisión le saca al arco, y hay que compensarlo acá:** el arco tenía un eje extra —el
mundo desaturado que se saturaba cuando volvía la música— y ese eje ya no existe. La morgue ahora se
tiene que distinguir del BAR 27 por los tres que quedan: **fría contra cálido**, **vacía contra
acumulado**, **repetitiva contra asimétrico**. Por eso el fondo dice `cold overhead fluorescent` y la
grilla de lockers: **son el eje del arco, no decoración.**

### 🔴 Los ajustes de la web que el prompt no puede guardar

El skill lo dice sin vueltas: **hay controles de V8.2 que no son parámetros.** No se escriben en el
prompt, se tocan en la interfaz — y **un prompt sin ellos no reproduce la imagen.**

| Control | Valor para este escenario | Por qué |
|---|---|---|
| **Raw** | 🔴 **apagado** | Decisión del autor 2026-08-31: fuera de las tres capas. El skill recomienda Raw apagado para ilustración y CG |
| **Stylization** | 180 | Es el `--stylize` de la Guía de arte, y cae dentro del 175–250 que el skill recomienda para este medio |
| **Variety / Weirdness** | bajo | La deformación la manda el prompt, no el slider. Si sale de acá, no es reproducible |
| **Personalización** | 🔴 **apagada** | Encendida, **el mismo prompt le da distinto a dos cuentas y distinto a la misma cuenta en tres meses.** Es lo contrario de una biblia visual |
| **Modo** | Standard para explorar, HD para el render final | |

⚠️ **Anotá estos cinco junto al render**, o el archivo está afirmando una trazabilidad que no tiene.
Es la decisión 4 de `gdd/debates/2026-08-31_version_midjourney_propuesta.md`.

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
| `melted, drooping` | Es **el modo de fallo de la regla 3** de la Guía de arte: se pide deformación y MJ entrega cosas fundidas |
| `photo, realistic` | Reemplazan al `--no soft gradients` y `--no photographic perspective` de la v3, que **dejaban sueltos `gradients` y `perspective`** y se peleaban con el estilo aprobado |

⚠️ **Ninguna de estas exclusiones es genérica.** El skill avisa que no hay que apilar negativos por
costumbre: cada una de acá tiene un motivo escrito arriba, y si el motivo se cae, la palabra sale.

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
creer que está abriendo un cadáver.** Por eso el prompt de la v5 no dice solo *"small"*: dice **el
tamaño con una comparación y con una negación** —*"the size of a cloakroom box and far too small to
hold a person"*—. Un adjetivo de escala solo, MJ lo ignora; una comparación la respeta mejor.

### Lo que MJ va a errar, y cómo se arregla

| Va a errar | Arreglo |
|-----------|---------|
| **El tercio inferior no va a quedar libre** — siempre mete algo | Recortar y repintar el piso. Es el requisito de NavMesh, no es negociable |
| **La perspectiva de los lockers** | Es lo único que hay que rehacer si sale mal: es el primer puzzle |
| **La placa del piso se va a fundir con el linóleo** | Pase de pintura para el borde, o **cámara 2** del lote 1.c, que la pone en primer plano |
| **El azulejo va a quedar demasiado prolijo** | Subir `--chaos` a 12-15 en las variantes, no bajar el `--stylize` |
| **Va a interpretar "deformado" como "derretido"** | Está cubierto por `--no melted, drooping` **y** por el positivo `every volume still heavy and structurally solid`. Los dos, no uno |

---

# 2 · ASSETS OBLIGATORIOS

**Sin uno de estos, un puzzle no funciona.** Cada uno hereda el estilo del fondo aprobado, y lleva
**la misma dirección de luz que el fondo: fluorescente desde arriba.**

## 🔴 Lo que cambió en la capa 2 respecto de la v4

**1 · `--style raw` sale de los siete.** 🟢 Decisión del autor, 2026-08-31. El fondo no lo llevaba y los
assets sí: **iban a salir con otro acabado que la habitación**, y el sangrado atmosférico no arregla eso
—arregla el color de la sombra, no la textura del pincel—. Ahora las tres capas comparten los mismos
parámetros: `--stylize 180 --chaos 8 --v 8.2`, sin raw.

**2 · `--chaos 8` entra en los siete**, que la v4 le había puesto solo al fondo.

**3 · La herencia de estilo pasa a ser una imagen adjunta, no texto en el prompt.** La v4 escribía
`--sref <URL DEL FONDO APROBADO>` en los siete. ⚠️ **En V8.2 las referencias se adjuntan en la
interfaz** —hasta cuatro imágenes— y eso **no se escribe en el prompt**: es la misma clase de problema
que tenía `--cref`, que era de V6 y ya se sacó del proyecto.

> ⚠️ **ADVERTENCIA — el prompt de abajo no alcanza.**
> **Imagen madre:** el render del fondo aprobado del punto 1.b o 1.c.
> **Cómo se usa:** se adjunta en la interfaz de V8.2 **como referencia de estilo**, no como referencia
> de contenido. La referencia de estilo transfiere pincel, materia, color y luz — **no copia objetos**.
> **Sin ese adjunto, el prompt de abajo da un objeto de otro juego.** Anotalo en el `metadata.json` del
> asset, en `ui_no_versionable.referencias_adjuntas`.
>
> 🟢 **RESUELTO 2026-09-09: `--sref <url>` funciona escrito como flag en V8.2.** Lo verificó el autor
> generando el exterior con `--sref https://s.mj.run/QmCG63hvKM4` — ver la v3 de `esc_playon_penna.md`.
>
> **Lo que eso cambia acá:** la herencia de estilo de la capa 2 **se puede versionar en el prompt** en
> vez de depender de un adjunto de interfaz que el archivo no puede guardar. Era el agujero de
> trazabilidad más grande de esta ficha. La ADVERTENCIA de arriba deja de ser el único mecanismo:
> **escribí `--sref <url del fondo aprobado>` en el prompt de cada asset**, y el adjunto queda como
> refuerzo, no como sustituto.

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

📌 Y por eso cada asset lleva **el fondo adjunto como referencia de estilo** *y además* nombra la
dirección de luz del fondo: son las dos mitades del mismo problema. El adjunto da el estilo; el
sangrado da la pertenencia.

📌 **Cada prompt de esta capa lleva su espejo en español debajo.** Vale la misma regla que en el fondo
—ver *Los dos idiomas, y cuál se manda*—: **se genera con el inglés**, el español es para leer,
discutir y detectar que falta un prop. Si se toca uno, se toca el otro en el mismo commit.

### 2.a · Camilla — el asset más importante

```
Isolated 2D game asset, a single old steel hospital gurney on castors in three quarter side view
on a plain mid grey field, the frame legs, swivel castors and lower tray shelf all visible below
the top surface.

Hand-painted illustration, flat colour, two-tone shading, thick irregular dark ink outline, bold
silhouette, the metal tapering toward the back, no edge straight, heavy and solid. Cold
fluorescent from directly above, hard edged triangular shading, dull green and charcoal ink,
saturated.
--ar 4:3 --stylize 180 --chaos 8 --v 8.2 --no shadow, background scenery, room, floor, tiles, text, watermark, people, melted, drooping, photo, realistic
```

**En español — para leer y discutir, no para generar:**

```
Asset aislado de videojuego 2D, una sola camilla de hospital vieja, de acero y con ruedas, en vista
lateral de tres cuartos sobre un campo liso gris medio, con las patas del chasis, las ruedas
giratorias y la bandeja inferior todas visibles por debajo de la superficie superior.

Ilustración pintada a mano, color plano, sombreado a dos tonos, contorno de tinta oscura grueso e
irregular, silueta contundente, el metal afinándose hacia el fondo, ningún borde recto, pesado y
sólido. Fluorescente frío desde arriba a plomo, sombreado triangular de borde duro, verde apagado y
tinta carbón, saturado.
--ar 4:3 --stylize 180 --chaos 8 --v 8.2 --no shadow, background scenery, room, floor, tiles, text, watermark, people, melted, drooping, photo, realistic
```

🔴 **Tiene que leerse como camilla con ruedas, no como mesa con una sábana.** `Tirar` el freno y
`Empujar` son dos pasos del puzzle: si el jugador la lee como mesa, no se le ocurre ninguno de los dos.
**El chasis, las patas y las ruedas giratorias tienen que estar a la vista** — y por eso el prompt las
nombra las tres, y agrega *"below the top surface"*: sin eso MJ dibuja la tapa y esconde el resto. La
bandeja de abajo también sirve: es donde van los papeles.

### 2.b · Sábana

```
Isolated 2D game asset, a single crumpled white hospital sheet draped over nothing on a plain mid
grey field, folds falling into hard angular creases.

Hand-painted illustration, flat colour, two-tone shading, thick irregular dark ink outline, bold
silhouette, no fold straight, heavy and solid. Cold fluorescent from directly above, hard edged
triangular shading, dirty bone white, deep violet shadows, saturated.
--ar 1:1 --stylize 180 --chaos 8 --v 8.2 --no shadow, background scenery, bed, room, text, watermark, melted, drooping, photo, realistic
```

**En español — para leer y discutir, no para generar:**

```
Asset aislado de videojuego 2D, una sola sábana de hospital blanca y arrugada colgando sobre nada,
sobre un campo liso gris medio, los pliegues cayendo en dobleces angulosos y duros.

Ilustración pintada a mano, color plano, sombreado a dos tonos, contorno de tinta oscura grueso e
irregular, silueta contundente, ningún pliegue recto, pesado y sólido. Fluorescente frío desde
arriba a plomo, sombreado triangular de borde duro, blanco hueso sucio, sombras violeta profundo,
saturado.
--ar 1:1 --stylize 180 --chaos 8 --v 8.2 --no shadow, background scenery, bed, room, text, watermark, melted, drooping, photo, realistic
```

### 2.c · Cuerpo tapado

```
Isolated 2D game asset, a human figure lying flat under a white sheet, bare feet sticking out at
the near end, on a plain mid grey field, the sheet a body-shaped mound.

Hand-painted illustration, flat colour, two-tone shading, thick irregular dark ink outline, bold
silhouette, heavy and solid. Cold fluorescent from directly above, hard edged triangular shading,
dirty bone white, deep violet shadows, saturated.
--ar 4:3 --stylize 180 --chaos 8 --v 8.2 --no shadow, gore, blood, face, room, text, watermark, melted, drooping, photo, realistic
```

**En español — para leer y discutir, no para generar:**

```
Asset aislado de videojuego 2D, una figura humana acostada boca arriba bajo una sábana blanca, con
los pies descalzos asomando en el extremo cercano, sobre un campo liso gris medio, la sábana
formando un montículo con forma de cuerpo.

Ilustración pintada a mano, color plano, sombreado a dos tonos, contorno de tinta oscura grueso e
irregular, silueta contundente, pesado y sólido. Fluorescente frío desde arriba a plomo, sombreado
triangular de borde duro, blanco hueso sucio, sombras violeta profundo, saturado.
--ar 4:3 --stylize 180 --chaos 8 --v 8.2 --no shadow, gore, blood, face, room, text, watermark, melted, drooping, photo, realistic
```

📌 **La etiqueta del dedo va pintada encima**, no generada: lleva un nombre que se tiene que leer.

📌 **`a body-shaped mound` es deliberado y va en el prompt, no en las notas.** El `--no` de este
escenario excluye `faces` justamente para no borrar el bulto, pero la nota de producción de la v4 decía
que si el bulto desaparecía había que *"describirlo más fuerte"*. **Ya está descrito más fuerte**: no
hay que esperar a que falle.

### 2.d · Los dos papeles — 100% pintura, sin Midjourney

**No hay prompt.** Los dos papeles llevan **nombres que el jugador tiene que leer** —*GUTIÉRREZ,
CRISTIAN* y *PÉREZ, JUAN*— y de eso depende el puzzle final entero. Midjourney no escribe texto
confiable: se dibujan a mano o se componen con tipografía.

**Y tienen que ser idénticos entre sí salvo el nombre.** Si se distinguen por otra cosa —color, tamaño,
suciedad— el jugador cree que la diferencia importa.

### 2.e · Planilla

> 📌 **2026-11-14 (autor):** la planilla lleva una columna más, **AVISADO**. Las filas avisadas tienen
> una hojita de faso dibujada (🟡); la de *Gutiérrez, Cristian* está vacía; la de Juan Pérez dice
> *"s/flia."*. Va todo en el pase de pintura, como el resto del texto.

```
Isolated 2D game asset, a metal clipboard holding a blank printed form, seen from above at a
slight angle on a plain mid grey field, the clip and the ruled empty form both visible.

Hand-painted illustration, flat colour, two-tone shading, thick irregular dark ink outline, bold
silhouette, no edge straight. Cold fluorescent from directly above, hard edged triangular shading,
dirty bone paper and charcoal ink, saturated.
--ar 4:3 --stylize 180 --chaos 8 --v 8.2 --no shadow, text, lettering, handwriting, watermark, room, desk, melted, drooping, photo, realistic
```

**En español — para leer y discutir, no para generar:**

```
Asset aislado de videojuego 2D, un portapapeles de metal con un formulario impreso en blanco, visto
desde arriba en ángulo leve sobre un campo liso gris medio, con la pinza y el formulario rayado y
vacío ambos visibles.

Ilustración pintada a mano, color plano, sombreado a dos tonos, contorno de tinta oscura grueso e
irregular, silueta contundente, ningún borde recto. Fluorescente frío desde arriba a plomo,
sombreado triangular de borde duro, papel hueso sucio y tinta carbón, saturado.
--ar 4:3 --stylize 180 --chaos 8 --v 8.2 --no shadow, text, lettering, handwriting, watermark, room, desk, melted, drooping, photo, realistic
```

📌 `--no text, lettering, handwriting` **a propósito**: se quiere el objeto vacío. Las líneas *"8:10 —
Juan Pérez — Felipe Solá"* se pintan encima, porque el puzzle depende de que se lean. **`handwriting`
es nuevo en la v5:** sin él MJ llena el formulario de garabatos que después hay que borrar.

### 2.f · Reloj — pintura

Un reloj de pared redondo, de hospital público, **parado en las 8:00**. **La hora tiene que leerse**, así
que va pintado. MJ no dibuja una hora correcta ni por casualidad.

### 2.g · Números de los lockers — pintura, y es el primer puzzle

**La grilla completa numerada, con el 14 legible sin esfuerzo.** Es el primer puzzle del juego: si el
número no se lee, el juego no arranca.

Plano de detalle por si hace falta reforzar la pared:

```
Close up of a grid of small closed metal personal-effects lockers in a hospital basement, each the
size of a cloakroom box, one open and empty, seen frontally at eye level, the grid filling the
frame.

Hand-painted illustration, flat colour, two-tone shading, thick irregular dark ink outline, no
locker door square, the grid slightly out of true, heavy and solid. Cold fluorescent from directly
above, hard edged triangular shading, dull green and charcoal ink, saturated.
--ar 4:3 --stylize 180 --chaos 8 --v 8.2 --no text, numbers, lettering, watermark, people, melted, drooping, photo, realistic
```

**En español — para leer y discutir, no para generar:**

```
Plano de detalle de una grilla de lockers de metal chicos y cerrados, de pertenencias personales, en
el sótano de un hospital, cada uno del tamaño de una casilla de guardarropa, uno abierto y vacío,
visto de frente a la altura de los ojos, la grilla llenando el encuadre.

Ilustración pintada a mano, color plano, sombreado a dos tonos, contorno de tinta oscura grueso e
irregular, ninguna puerta de locker cuadrada, la grilla levemente fuera de escuadra, pesado y
sólido. Fluorescente frío desde arriba a plomo, sombreado triangular de borde duro, verde apagado y
tinta carbón, saturado.
--ar 4:3 --stylize 180 --chaos 8 --v 8.2 --no text, numbers, lettering, watermark, people, melted, drooping, photo, realistic
```

### 2.h · Etiqueta de óbito

```
Isolated 2D game inventory item, a single small blank cardboard toe tag with a string loop through
its eyelet, centred on a plain dirty bone field.

Hand-painted illustration, flat colour, two-tone shading, thick irregular dark ink outline, bold
silhouette, the card edges bent, no side straight. Front lighting from the upper left, hard edged
triangular shading, dirty bone card and charcoal ink.
--ar 1:1 --stylize 180 --chaos 8 --v 8.2 --no shadow, text, lettering, handwriting, watermark, hand, foot, body, melted, drooping, photo, realistic
```

**En español — para leer y discutir, no para generar:**

```
Item de inventario aislado de videojuego 2D, una sola etiqueta de cartón chica y en blanco, de las
que se atan al dedo del pie, con un lazo de piolín pasando por su ojal, centrada sobre un campo liso
color hueso sucio.

Ilustración pintada a mano, color plano, sombreado a dos tonos, contorno de tinta oscura grueso e
irregular, silueta contundente, los bordes de la cartulina doblados, ningún lado recto. Luz frontal
desde arriba a la izquierda, sombreado triangular de borde duro, cartulina hueso sucio y tinta
carbón.
--ar 1:1 --stylize 180 --chaos 8 --v 8.2 --no shadow, text, lettering, handwriting, watermark, hand, foot, body, melted, drooping, photo, realistic
```

📌 El nombre y **el número 14** van pintados. Es el primer objeto que lee el jugador en todo el juego.

📌 **Este es el único asset con fondo hueso y luz frontal-superior izquierda**, no gris y cenital: son
las **Reglas de items de inventario** de la Guía de arte, y aplican porque este objeto entra al
inventario. Los otros seis son props de escena y van sobre gris con luz cenital.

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
Isolated 2D game props for an old hospital basement on a plain mid grey field: a battered cleaning
trolley with a mop bucket, a dented metal waste bin, a worn office chair.

Hand-painted illustration, flat colour, two-tone shading, thick irregular dark ink outline, bold
silhouettes, everything tapering and slightly askew, no edge straight, heavy and solid. Cold
fluorescent from directly above, hard edged triangular shading, toxic acid green and charcoal ink,
saturated.
--ar 3:2 --stylize 180 --chaos 8 --v 8.2 --no shadow, room, floor, text, watermark, people, melted, drooping, photo, realistic
```

**En español — para leer y discutir, no para generar:**

```
Props aislados de videojuego 2D para el sótano de un hospital viejo, sobre un campo liso gris medio:
un carro de limpieza abollado con balde de trapeador, un tacho de basura de metal abollado, una
silla de oficina gastada.

Ilustración pintada a mano, color plano, sombreado a dos tonos, contorno de tinta oscura grueso e
irregular, siluetas contundentes, todo afinándose y levemente torcido, ningún borde recto, pesado y
sólido. Fluorescente frío desde arriba a plomo, sombreado triangular de borde duro, verde ácido
tóxico y tinta carbón, saturado.
--ar 3:2 --stylize 180 --chaos 8 --v 8.2 --no shadow, room, floor, text, watermark, people, melted, drooping, photo, realistic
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
| — | **Los cinco ajustes de web anotados junto al render** | 1 | ⏳ |

**Si falta uno de los diez, el escenario no sirve.** El único que se puede sacar del cuadro sin romper
nada es la **puerta al pasillo (8)**: es el único sin función de puzzle.

## Notas de producción

- **`--no people` está deliberadamente ausente.** El cuerpo tapado es utilería, no personaje: si se
  excluye "people", Midjourney lo borra. Por eso la exclusión se limita a `faces, crowd`.
- **Cero sangre y cero gore.** El registro es comedia negra, no terror. Va explícito en el `--no`
  porque "morgue" tira fuerte para el otro lado.
- 🔴 **Lo que la decisión de paleta le sacó a esta nota, y hay que corregir:** la v4 todavía decía que
  *"el chiste visual está en el contraste de luz: una sola ventana ámbar donde el camillero mira la
  tele"*. **Esa ventana está prohibida** por el bloque de los dos props que hay que sacar — sugiere que
  hay alguien al lado, y la ausencia del camillero es el mecanismo del escenario. **La nota se
  contradecía con el prompt.** El chiste visual de la morgue es el otro: **un cuarto entero, frío,
  repetitivo y vacío, para un solo tipo que se tiene que llevar un muerto.**
- **Suelo libre en el tercio inferior** para la NavMesh, con las camillas apoyadas en el plano medio
  y no cortando el paso.
- **Dos sprites de Tocho conviven acá:** el traje roto y —si se acepta— el paso por la gaveta. El
  escenario tiene que dejar sitio para que el personaje se lea contra las camillas: cuidado con que
  el fondo tenga tanto detalle que la silueta se pierda. Por eso el prompt dice **dónde va el detalle**
  —lockers, escritorio y placa— y **dónde no**: pared y piso planos.
- 🔴 **Pendiente de la Guía de arte:** técnica exacta, paleta con valores concretos, altura de cámara
  canónica y semilla de estilo. Hasta entonces este escenario **no se puede considerar arte final**,
  solo exploración. **El lote 1.c es el que cierra la altura de cámara**, y el 1.a los hex.

## Versiones anteriores

### v5.1 · 2026-08-31 — 🟡 **superada por la v6**

**Qué sobrevivió, y es casi todo el archivo:** la doctrina del `--no` palabra por palabra, la
distinción lockers/gavetas, los cinco ajustes de la web que el prompt no puede guardar, la tabla de
lo que MJ va a errar y el lote de seis cámaras del 1.c. **La v5.1 no se cayó por estar mal pensada.**

**Por qué se reemplazó:** el autor probó el prompt, **le sacó buena parte de la carga de paleta y de
estilo** y el render mejoró. Y hacían falta tres elementos que la v5.1 no tenía —el botón del portón,
la marca cuadrada del piso como sensor de peso y la camilla del cadáver fijada a la izquierda—, que
son props de puzzle, no decoración.

⚠️ **Lo que la v6 le debe a la v5.1 y todavía no pagó:** la v5.1 pedía **diseño de espacio jugable** y
la v6 volvió a **wide establishing shot**, que es el defecto 1 por el que se cayó la v4. Se aceptó
porque el render del autor salió mejor, pero **el riesgo sigue siendo el mismo**: en un plano general
tan abierto, los nodos de interacción chicos —el botón, sobre todo— pueden no leerse.

### v4 · 2026-08-31 — 🟡 **superada el mismo día**

**Qué sobrevivió intacto:** la paleta saturada y fría, `--v 8.2`, la lista de diez elementos
obligatorios, el bloque de los dos props que hay que sacar, la distinción lockers/gavetas y toda la
doctrina del `--no`. **La v4 tenía razón en el contenido.**

**Por qué se reemplazó — estaba mal escrita, no mal pensada.** Al reconstruirla con el skill
`midjourney-v8-directing` aparecieron cinco defectos de redacción del prompt:

1. **Tipo de entregable equivocado.** Pedía *"wide establishing shot"* —imagen de atmósfera— para la
   habitación tutorial del juego, que necesita **diseño de espacio jugable**: entradas, recorrido y
   nodos de interacción legibles. Es un conflicto que el skill nombra explícitamente.
2. **Peter Chan no aparecía.** La Guía de arte llama a las cuatro reglas de forma *"el estilo Peter
   Chan"* y ningún prompt del repo lo nombraba. Viajaban como adjetivos sueltos.
3. **Siete tokens para una idea.** `exaggerated forced perspective` + `wide angle lens distortion` +
   `no straight lines anywhere` + `walls leaning inward` + `skewed doorways` + `aggressively tapering
   furniture` + `massive foreground shrinking rapidly` son las reglas 1 y 2 repetidas, y diluyen el
   resto del prompt.
4. **Punto de vista no verificable.** *"eye level raised 15 degrees, three depth planes"* no dice dónde
   está el observador, qué hay en cada plano ni adónde fugan las líneas.
5. **No tenía el lote que cierra la cámara.** Saltaba de la exploración al fondo completo sin el paso
   de seis cámaras con contenido fijo, que es lo que fija la cámara canónica de los diez escenarios.

**Y tres cosas que la propia v4 dejó anotadas como pendientes, resueltas acá:**

- **`--style raw` en los siete assets** mientras el fondo no lo llevaba. 🟢 **Resuelto por el autor el
  2026-08-31: sale de las tres capas.** Era la decisión 2 de
  `gdd/debates/2026-08-31_version_midjourney_propuesta.md`.
- **`--chaos 8` faltaba en la capa 2.** Agregado a los siete.
- **`--sref <URL>` escrito en los siete assets.** En V8.2 las referencias se adjuntan en la interfaz;
  la v5 lo reemplaza por un bloque ⚠️ ADVERTENCIA con la imagen madre, y deja marcado que **falta
  verificar** si el flag sigue vivo.

**Un error de contenido que sí tenía, y era viejo:** la nota de producción decía que el chiste visual
era *"una sola ventana ámbar donde el camillero mira la tele"* — **la misma ventana que el propio
archivo prohibía** dos secciones más arriba, porque delata que hay alguien al lado y la ausencia del
camillero es el mecanismo del escenario. Venía heredada de la v1 y nunca se borró.

**Imágenes que salieron de esta versión:** ninguna registrada.

<details>
<summary>Prompt del fondo base de la v4, completo</summary>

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

</details>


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

