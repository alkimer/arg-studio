# `esc_playon_penna` — Playón de servicio del Hospital Penna

| | |
|---|---|
| **Estado** | 📗 **aprobado** (R21) · locación real |
| **Puzzles** | `pz_la_placa` |
| **Personajes** | `npc_tocho` · `npc_chofer_ambulancia` |
| **Conecta con** | `esc_morgue_penna` (puerta de servicio) · `esc_ambulancia` (salida) |
| **Diseño** | `gdd/walkthroughs/morgue_v4.md` |

> **Primer exterior del juego.** La primera vez que el jugador ve el mundo de arriba después de haber
> muerto: sale de un sótano con fluorescente frío a las ocho de la mañana. **El contraste de luz entre
> los dos escenarios es el momento, no el decorado.**

🔴 **No generar este escenario antes de tener la semilla de estilo de la morgue**, o los dos primeros
escenarios del juego no van a parecer del mismo juego.

## Las tres capas

| Capa | Qué | Se puede prescindir |
|------|-----|---------------------|
| **1 · Fondo base** | el playón: muros, hormigón, la rampa, la puerta de servicio, luz, profundidad | ❌ no |
| **2 · Assets obligatorios** | la ambulancia | ❌ no |
| **3 · Decorativos** | lo que dice que el chofer espera acá todos los días | ✅ **sí** |

---

# 1 · FONDO BASE

## Prompt vigente — v1 · 2026-08-28

### 1.a · Exploración

```
Service yard behind an old Argentine public hospital basement, early morning,
hand-painted 2D adventure game background, thick irregular dark ink outlines, flat
colour, two-tone shading, exaggerated forced perspective, wide angle lens distortion,
no straight lines, stained concrete, low raking dawn light from the left, long
graphic shadows, charcoal ink and petrol blue and dirty bone palette, empty ground
across the lower third
--ar 16:9 --stylize 180 --chaos 8 --no text, watermark, ui, faces, crowd, traffic, vehicles, melted, drooping, soft gradients, photographic perspective
```

### 1.b · Fondo base completo

```
Service yard behind the basement of an old Argentine public hospital, early morning,
hand-painted 2D adventure game background, wide establishing shot, eye level raised 15
degrees, thick irregular dark ink outlines, flat colour with two-tone shading, dry brush
texture, exaggerated forced perspective, wide angle lens distortion, no straight lines
anywhere, walls leaning inward, massive foreground shrinking rapidly to a small
background, bold graphic silhouettes, hard edged triangular shadows, solid heavy volumes, a short
concrete loading ramp rising on the left, a heavy wide service door into the building on
the right, stained concrete walls, rusted downpipe, weeds through cracked pavement, low
raking dawn light from the left, long graphic shadows, charcoal ink, petrol blue and
dirty bone palette with rust accents, empty walkable ground across the lower third,
three depth planes, tall dark wall framing the foreground
--ar 16:9 --stylize 180 --chaos 8 --no text, lettering, signage, watermark, signature, ui, faces, crowd, people, traffic, ambulance, van, car, melted, drooping, soft gradients, photographic perspective
```

### 1.c · A/B de paleta — la desaturada contra la saturada

Mismo procedimiento que en la morgue: generá **1.b**, anotá el `--seed`, y volvé a correr con **ese mismo
seed** cambiando **solo las palabras de paleta**. Sin el mismo seed no comparás paletas, comparás
imágenes.

**Y este escenario es el mejor candidato del demo para la saturación**, por un motivo que la morgue no
tiene: **son las ocho de la mañana y hay un amanecer.** Un cielo naranja ardiente es verosímil acá y en
la morgue no hay ni ventana. Si la saturación va a entrar en algún lado del tutorial, entra por acá.

```
Service yard behind the basement of an old Argentine public hospital, early morning,
hand-painted 2D adventure game background, wide establishing shot, eye level raised 15
degrees, thick irregular dark ink outlines, flat colour with two-tone shading, dry brush
texture, exaggerated forced perspective, wide angle lens distortion, no straight lines
anywhere, walls leaning inward, massive foreground shrinking rapidly to a small
background, bold graphic silhouettes, hard edged triangular shadows, solid heavy volumes,
a short concrete loading ramp rising on the left, a heavy wide service door into the
building on the right, stained concrete walls, rusted downpipe, weeds through cracked
pavement, fiery orange dawn sky, deep violet shadows, toxic green weeds, saturated
vibrant bold colours, high contrast stylised gradients, low raking light from the left,
long graphic shadows, empty walkable ground across the lower third, three depth planes,
tall dark wall framing the foreground
--ar 16:9 --stylize 180 --chaos 8 --seed <EL MISMO DE 1.b> --no text, lettering, signage, watermark, signature, ui, faces, crowd, people, traffic, ambulance, van, car, melted, drooping, soft gradients, photographic perspective
```

### La pregunta específica de este escenario

⚠️ **Cuidado con ganar el A/B y perder el escenario.** El playón tiene un trabajo dramático concreto:
**es la primera bocanada de aire después de morir.** Si sale demasiado hermoso, el contraste con la
morgue se vuelve *"salí de un sótano y el mundo es lindo"* — y **el mundo no es lindo, es un mundo al que
le sacaron la música.**

**La versión que buscás no es "amanecer bonito": es "amanecer que no te alegra".** Naranja fuerte y frío
al mismo tiempo, hormigón manchado, sin nada verde vivo salvo la maleza que nadie corta.


### Por qué el fondo NO lleva la ambulancia

`--no ambulance, van, car` es deliberado, por el mismo motivo que las camillas en la morgue: **la
ambulancia se va al final de la escena**, y un objeto que cambia de estado no puede estar pintado en el
fondo. Va en la **capa 2**.

Y hay un segundo motivo: **`--no traffic` evita que MJ ponga dos vehículos.** Con dos ambulancias en
cuadro el jugador no sabe cuál es la suya.

### 🔴 La rampa: sin esto el puzzle es imposible

**La camilla tiene que subir a la ambulancia.** Si el playón se dibuja como un patio plano, **el final
del escenario no se puede animar**: no hay por dónde entra la camilla. No lo pedía ningún documento
antes de esta ficha.

| Opción | Ventaja |
|--------|---------|
| **Rampa de hormigón** 🟡 *recomendada* | Se lee de un vistazo, deja la ambulancia entera en cuadro —que es el objetivo del jugador— y da una **diagonal fuerte**, que en un playón vacío es lo único que lo salva de ser un rectángulo |
| **Muelle a la altura de la caja** | Más industrial, y explica mejor por qué el playón existe |

### La luz es el puzzle de este escenario

La Guía de arte pide *una fuente direccional dominante por escenario, recortada en masas gráficas de luz y sombra.*

- **La morgue:** fluorescente **desde arriba**, frío, sin dirección clara, sombras cortas y duras.
- **El playón:** sol **rasante desde un lado**, a las ocho, **sombras largas**.

**Las dos imágenes tienen que verse distintas de lejos, con los ojos entrecerrados.** Si las dos quedan
grises y planas, el momento de salir se pierde — y es la única recompensa emocional del tutorial.

⚠️ **Pero la paleta no cambia.** Sigue siendo tinta carbón, azul petróleo y hueso sucio: **el mundo de
arriba no es más lindo, es el mismo mundo con otra luz.** Los acentos son de **óxido** `#C65A32`
—herrumbre, no calidez— porque la Guía de arte reserva el rojo rock `#9B2937` para la música humana, y acá todavía no
hay ninguna.

### Lo que MJ va a errar

| Va a errar | Arreglo |
|-----------|---------|
| **Va a meter un vehículo** aunque esté en `--no` | Descartar el render o recortarlo: la ambulancia es capa 2 |
| **La rampa va a quedar decorativa** — sin llegar a ninguna altura útil | Es lo único que hay que rehacer si sale mal |
| **Va a poner carteles con letras inventadas** | `--no signage` y pase de pintura si hace falta un cartel |
| **El tercio inferior no va a quedar libre** | Recortar y repintar el suelo |

---

# 2 · ASSETS OBLIGATORIOS

| # | Asset | Verbo · puzzle | Estados | Origen |
|---|-------|----------------|---------|--------|
| a | **Ambulancia de traslado** | `Mirar` · destino de `pz_el_traslado` | puertas de atrás **abiertas** · cerradas · vacía y con la camilla dentro | MJ aislado |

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

### 2.a · La ambulancia

```
single boxy old Argentine ambulance van, three quarter rear view with both rear doors
open, hand-painted 2D game asset, thick irregular dark ink outline, flat colour with
two-tone shading, dirty bone white body with rust accents and petrol blue shadows, low
raking light from the left, plain flat mid grey background --ar 3:2 --style raw
--stylize 180 --sref <URL DEL FONDO APROBADO>
--no shadow, background scenery, street, road, buildings, text, lettering, logos, watermark, people
```

🔴 **El único requisito de proporción del escenario: que una camilla entre por las puertas de atrás.**
Es fácil de errar dibujando una ambulancia demasiado chica y caricaturesca — la deformación que pide la Guía de arte
tiene que respetar esa escala jugable.

📌 `--no logos, lettering`: una ambulancia real lleva cruces, números y el nombre del hospital. **Todo
eso se pinta**, o MJ inventa un idioma.

---

# 3 · ELEMENTOS DECORATIVOS — prescindibles

| Elemento | Qué aporta | Riesgo |
|----------|-----------|--------|
| **Colillas de cigarrillo** donde está parado el chofer | Gratis, y dice que espera ahí **todos los días** | Ninguno |
| **Contenedor de residuos patológicos** | Dice "hospital" sin un cartel | Bajo |
| **Malezas entre las grietas del hormigón** | Nadie mantiene esto | Ninguno — ya está en el base |
| **Bidones y una manguera enrollada** | Relleno de esquina con textura | Bajo |
| **Antenas de transmisión en el horizonte** 🟡 | **La primera vez que el jugador ve las antenas del Evento.** Baratísimo y planta el mundo entero | ⚖️ **Decisión abierta:** es un elemento narrativo nuevo en un escenario tutorial. Hay que decidir si el demo quiere mostrarlas tan temprano |

```
set of hand-painted 2D game props for a hospital service yard, isolated on a plain flat
mid grey background: a battered clinical waste bin on wheels, two plastic jerrycans, a
coiled hose, thick irregular dark ink outlines, flat colour with two-tone shading,
charcoal and rust palette, low raking light from the left --ar 3:2 --style raw
--stylize 180 --sref <URL DEL FONDO APROBADO>
--no shadow, ground, wall, text, watermark, people
```

**Variante con antenas**, si se aprueba: agregar al fondo base `distant broadcast antennas on the
skyline`.

---

# Verificación final

| # | Elemento | Capa | ¿Está? |
|---|----------|------|--------|
| 1 | Ambulancia con las **puertas de atrás abiertas** | 2.a | ⏳ |
| 2 | 🔴 **Rampa o muelle de carga** a la altura de la caja | 1 | ⏳ |
| 3 | Puerta de servicio, **del ancho de una camilla** | 1 | ⏳ |
| 4 | **Sitio despejado para el chofer**, que se lea contra el fondo | 1 | ⏳ |
| 5 | **Suelo libre y transitable en el tercio inferior** | 1 | ⏳ |
| — | **Un solo vehículo en cuadro** | 1 + 2.a | ⏳ |
| — | **Luz rasante y sombras largas**, distinta de la morgue | 1 | ⏳ |

## Notas de producción

- **El chofer no necesita walk cycle.** Está de pie fumando junto a la ambulancia, y todo lo que hace del
  lado de adentro pasa **con el jugador tapado por la sábana, a ciegas**. Le alcanzan una pose de pie y
  una de hablar.
- **Escala:** adulto de pie al 42-48% de la altura útil (la Guía de arte).
- **Dos personajes en cuadro a la vez** —Tocho y el chofer—, así que el fondo detrás del punto de
  conversación tiene que estar tranquilo. La Guía de arte pide *"detalle medio concentrado alrededor de hotspots,
  fondos y suelo respiran"*: acá el que respira es el centro.

## Versiones anteriores

*(ninguna: el fondo base es v1. La ficha se reorganizó en tres capas el 2026-08-28, pero el prompt no
había cambiado desde que se escribió.)*
