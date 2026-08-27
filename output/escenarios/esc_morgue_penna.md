# `esc_morgue_penna` — Morgue del Hospital Penna

> Primera escena jugable del MODO DEMO. Es el puzzle tutorial y **la habitación más densa del
> juego**: sostiene 5 puzzles.
>
> ⚠️ **Estilo provisional.** `gdd/historia_macro.md §9 Guía de arte` está **vacía**, así que los
> tokens de estilo de abajo son **propuesta mía**, no contrato. Cuando §9 se cierre hay que
> regenerar este prompt con el `--sref` canónico. Lo que **sí** es definitivo es el contenido: los
> elementos imprescindibles y la composición.

## Elementos imprescindibles — verificación obligatoria

Derivados de los puzzles de `gdd/demo_puzzles.md` §2. **Si falta uno, el escenario no sirve.**

| # | Elemento | Lo exige | Dónde en el cuadro | Origen | ¿Está? |
|---|----------|----------|--------------------|--------|--------|
| 1 | **Camilla vacía con sábana revuelta** — de la que se bajó | apertura de la escena | centro, plano medio | MJ | ⏳ |
| 2 | **Segunda camilla con cuerpo tapado**, pies asomando con etiqueta | `pz_cambio_de_etiqueta` | centro-derecha, junto a la 1 | MJ + pintura *(la etiqueta)* | ⏳ |
| 3 | **Pared de gavetas refrigeradas**, una entreabierta | `pz_ponerse_frio` · descubrimiento de `TOCAR` | pared del fondo | MJ | ⏳ |
| 4 | **Escritorio con portapapeles** (planilla de salida de óbitos) | `pz_leer_la_planilla` | primer plano derecha | MJ + pintura *(el texto)* | ⏳ |
| 5 | **Reloj de pared** legible | `pz_leer_la_planilla` — marca 8:00 | encima del escritorio | **pintura** | ⏳ |
| 6 | **Tablero eléctrico** (caja de térmicos) | `pz_el_silencio` | pared izquierda, junto a la puerta | MJ | ⏳ |
| 7 | **Ventana interior a la oficina del camillero**, con luz cálida | `pz_el_silencio` — ahí está él y la radio | izquierda, plano medio | MJ | ⏳ |
| 8 | **Estante de efectos personales** con zapatos | `pz_los_zapatos` | derecha, detrás del escritorio | MJ + pintura | ⏳ |
| 9 | **Puerta al pasillo del hospital** | tránsito | izquierda | MJ | ⏳ |
| 10 | **Portón de servicio** (por donde entran las cocherías) | `pz_el_traslado` — salida | derecha del fondo | MJ | ⏳ |

⚠️ **Diez elementos en un plano general es mucho.** Midjourney no los va a colocar todos donde
corresponde: sirve para el cuarto —arquitectura, luz, azulejo, atmósfera— y falla en la utilería
precisa. **El reloj y los textos van a pase de pintura sí o sí**: MJ no escribe una hora legible ni
una planilla creíble. Si en el primer lote la habitación queda ilegible, lo primero que se saca del
cuadro es el estante de efectos personales, que puede vivir en un plano de detalle.

## Prompt base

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

## Prompt corto — para explorar primero

Antes de pelear con la versión completa conviene encontrar **el cuarto**. Este busca la
arquitectura y la luz; la utilería se agrega después.

```
Basement morgue of an old public hospital, hand-painted 2D game background,
wide shot, steel refrigerated drawers, cracked green tiles, flickering fluorescent,
one warm window into an office, cold teal palette, empty floor in the lower third,
muted gouache texture --ar 16:9 --style raw --stylize 150
--no faces, crowd, text, watermark, ui, blood, gore
```

## Variantes

| Variante | Cambio en el prompt | Para qué |
|----------|--------------------|----------|
| **Sin luz** | `all fluorescent tubes dark, only the amber office window lit, deep shadows` | Estado tras `pz_el_silencio`: se cortó el térmico. **Hace falta**, es un estado de escena real |
| **Gaveta abierta** | `one refrigerated drawer pulled fully open, empty tray extended` | Estado durante `pz_ponerse_frio` |
| **Plano de detalle: escritorio** | `close up of a metal desk with clipboard and wall clock, same style` `--ar 4:3` | Si la planilla y el reloj no se leen en el plano general |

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
