# `esc_playon_penna` — Playón de servicio del Hospital Penna

| | |
|---|---|
| **Estado** | 📗 **aprobado** (R21) |
| **Capítulo** | demo |
| **Locación real** | Hospital Penna, Bahía Blanca — playón de servicio del subsuelo |
| **Puzzles** | `pz_la_placa` |
| **Personajes** | `npc_tocho` · `npc_chofer_ambulancia` |
| **Conecta con** | `esc_morgue_penna` (puerta de servicio) · `esc_ambulancia` (salida) |
| **Ficha de diseño** | `gdd/walkthroughs/morgue_v4.md` |

> **Es el primer exterior del juego.** La primera vez que el jugador ve el mundo de arriba después de
> haber muerto: sale de un sótano con fluorescente frío a las ocho de la mañana. **El contraste de luz
> entre los dos escenarios es el momento, no el decorado.**

## Elementos imprescindibles — verificación obligatoria

Derivados de `gdd/walkthroughs/morgue_v4.md`. **Si falta uno, el escenario no sirve.**

| # | Elemento | Lo exige | Dónde en el cuadro | Origen | ¿Está? |
|---|----------|----------|--------------------|--------|--------|
| 1 | **La ambulancia de traslado, con las puertas de atrás abiertas** | `pz_la_placa` · `pz_el_traslado` — es el destino | plano medio izquierda | MJ | ⏳ |
| 2 | 🔴 **Rampa o borde de carga a la altura de la caja** | **`pz_el_traslado`: sin esto la camilla no puede subir** | delante de la 1 | MJ | ⏳ |
| 3 | **Puerta de servicio del edificio**, pesada, del ancho de una camilla | `pz_la_placa` — vuelta a `esc_morgue_penna` | derecha | MJ | ⏳ |
| 4 | **Sitio despejado para el chofer**, junto a la ambulancia | `Hablar con` — el sprite tiene que leerse contra el fondo | plano medio, entre 1 y 3 | composición | ⏳ |
| 5 | **Suelo libre y transitable en el tercio inferior** | NavMesh | primer plano | composición | ⏳ |

### 🔴 El elemento 2 no lo pedía ningún documento, y sin él el puzzle es imposible

**La camilla tiene que subir a la ambulancia.** Ni el walkthrough ni el registro lo decían, pero si el
playón se dibuja como un patio plano con una ambulancia parada, **el final del escenario no se puede
animar**: no hay por dónde entra la camilla.

Hace falta **una de las dos**, y las dos son verosímiles en un hospital público:

| Opción | Ventaja |
|--------|---------|
| **Rampa de hormigón** | La ambulancia se para al pie y la camilla sube empujada. Es lo más común y lo más legible |
| **Muelle de carga a la altura de la caja** | El playón está a nivel de la caja de la ambulancia. Más industrial, y explica mejor por qué el playón existe |

🟡 **Recomendación: la rampa.** Se lee de un vistazo, deja la ambulancia entera en cuadro —que es el
objetivo del jugador y conviene que se vea completo— y da una diagonal fuerte a la composición, que en
un playón vacío es lo único que la salva de ser un rectángulo.

### Lo que NO va

| No va | Por qué |
|-------|---------|
| **Gente de fondo** | Es una placa de fondo: el chofer y Tocho son sprites |
| **Otra ambulancia, otros vehículos** | Confunden cuál es la del traslado. **Un solo vehículo en cuadro** |
| **Carteles con texto** | Todo el texto va a pase de pintura |
| **Sol alto o mediodía** | Son las ocho de la mañana, y la luz baja es la mitad del efecto de salir del sótano |

## Prompt vigente — v1 · 2026-08-27

```
Service yard behind the basement of an old Argentine public hospital, early morning,
hand-painted 2D adventure game background, thick irregular dark ink outlines, flat
colour with two-tone shading, dry brush texture, leaning verticals and sagging curves,
almost no true right angles, a boxy old ambulance parked in the middle plane on the
left with its rear doors open, a short concrete loading ramp rising to the open rear
doors, a heavy wide service door into the building on the right, stained concrete,
rusted downpipe, weeds through cracked pavement, low raking dawn light from the left,
long graphic shadows, charcoal ink, petrol blue and dirty bone palette with rust
accents, empty walkable ground across the lower third, three depth planes, tall dark
wall framing the foreground
--ar 16:9 --stylize 180 --chaos 8 --no text, lettering, signage, crowd, bystanders, people, traffic
```

**`--no` explicado:**

| Exclusión | Por qué |
|-----------|---------|
| `text, lettering, signage` | Un playón de hospital invita a MJ a poner carteles y a inventar letras. Todo texto se pinta |
| `crowd, bystanders, people` | Placa de fondo |
| `traffic` | **Un solo vehículo.** Si hay dos ambulancias, el jugador no sabe cuál es la suya |

### v1 · prompt corto — para explorar primero

```
Service yard behind an old Argentine public hospital basement, early morning,
hand-painted 2D adventure game background, thick dark ink outlines, flat colour,
stained concrete, low raking dawn light, long shadows, charcoal ink and petrol blue
and dirty bone palette, empty ground across the lower third
--ar 16:9 --stylize 180 --chaos 8 --no text, people, traffic
```

## La luz es el puzzle de este escenario

**Es el único momento del demo en que el jugador pasa de un interior frío a un exterior**, y §9 da la
regla: *una fuente direccional dominante por escenario, recortada en masas gráficas de luz y sombra.*

- **La morgue:** fluorescente **desde arriba**, frío, sin dirección clara, sombras cortas y duras.
- **El playón:** sol **rasante desde un lado**, a las ocho, **sombras largas**.

**Las dos imágenes tienen que verse distintas de lejos, con los ojos entrecerrados.** Si las dos son
grises y planas, el momento de salir se pierde y con él la única recompensa emocional del tutorial.

⚠️ **Pero la paleta no cambia.** Sigue siendo tinta carbón, azul petróleo y hueso sucio: **el mundo de
arriba no es más lindo, es el mismo mundo con otra luz.** Los acentos cálidos son de **óxido**
`#C65A32` —herrumbre, no calidez— porque §9 reserva el rojo rock `#9B2937` para la música humana, y acá
todavía no hay ninguna.

## Variantes

| Variante | Cambio | Para qué |
|----------|--------|----------|
| **Con la camilla en la rampa** | `...a wheeled steel gurney standing at the foot of the ramp...` | Estado final, para `pz_el_traslado` |
| **Antenas en el horizonte** 🟡 | `...distant broadcast antennas on the skyline...` | **Decisión abierta:** sería la primera vez que el jugador ve las antenas del Evento. Muy barato y muy potente para plantar el mundo — pero es un elemento narrativo nuevo en un escenario tutorial, y hay que decidir si el demo quiere mostrarlas tan temprano |

## Versiones anteriores

*(ninguna: esta es la v1.)*

## Notas de producción

- **El chofer no necesita walk cycle.** Está de pie fumando junto a la ambulancia, y todo lo que hace
  del lado de adentro pasa **con el jugador tapado por la sábana, a ciegas**. Le alcanzan una pose de
  pie y una de hablar.
- **Escala:** adulto de pie al 42-48% de la altura útil (§9). La ambulancia tiene que estar dibujada a
  una escala donde **una camilla entre por las puertas de atrás** — es el único requisito de proporción
  del escenario, y es fácil de errar dibujando una ambulancia demasiado chica y caricaturesca.
- **Dos personajes en cuadro a la vez** —Tocho y el chofer— así que el fondo detrás del punto de
  conversación tiene que ser tranquilo. §9 pide *"detalle medio concentrado alrededor de hotspots,
  fondos y suelo respiran"*: acá el que respira es el centro.
- 🟡 **Colillas en el piso** junto a donde está parado: es gratis y dice que espera ahí todos los días.
- **Semilla de estilo:** usar la que salga de la exploración de la morgue. **No generar este escenario
  antes de tener esa semilla**, o los dos primeros escenarios del juego no van a parecer del mismo juego.
