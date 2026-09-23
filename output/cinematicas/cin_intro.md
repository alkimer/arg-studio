# `cin_intro` — Cinemática de intro: la mañana de Tocho y el piano

| | |
|---|---|
| **Estado** | 🟡 **propuesto** — en iteración, no es canon |
| **Guion fuente** | `docs/original/ARG-INTRO.pdf` · transcripción en `docs/transcritos/inicio-cinematica.md` |
| **Personajes** | `npc_tocho` |
| **Duración objetivo** | 15 segundos |
| **Alcance del corto** | desde que suena el despertador hasta que el piano le cae encima (el cielo queda afuera) |

> ⚠️ **Se aparta del guion en un punto:** el guion corta a negro *antes* de que el piano lo arrolle.
> Este corto **muestra el impacto** (versión dibujo animado: solo asoman los zapatos). Si pasa a canon,
> hay que registrarlo como cambio.

## Cómo se produce

Dos pasos, cada uno con su propio prompt y su propia herramienta:

1. **Storyboard** — una grilla 3x2 de 6 planos, generada como imagen.
2. **Video** — ⏸️ **en pausa.** El autor decidió no generarlo (2026-09-23). El prompt queda
   registrado por si se retoma.

**Cada versión registra con qué herramienta se generó** (Midjourney, GPT Image, Veo, Kling, etc.) y
sus límites, porque un mismo prompt no rinde igual en todas. Las imágenes van en
`cin_intro/storyboard/` y los videos en `cin_intro/video/`, nombrados con la versión del prompt
(`sb_v4.jpg`, `video_v1.mp4`).

**Referencias a adjuntar en la interfaz** (no viven en el prompt): `tocho-pijama-sheet.png` y
`tocho-oficinista-sheet.png` de `output/personajes/npc_tocho/`, como referencia de personaje.

---

# Storyboard

## Prompt vigente — v5 · 2026-09-23

- **Herramienta:** ❓ *a definir* — **HitPaw no**: es pago y el autor dejó de usarlo (2026-09-23)
- **Largo:** 1.992 caracteres (se ajustó al límite de 2.000 de HitPaw; con otra herramienta puede no
  hacer falta)
- **Resultado:** — *todavía no generado*

**Qué cambia respecto de la v4:** el panel 4 ya no es el reflejo en el charco; ahora son los policías
gritándole desde arriba de la calle mientras él tararea. El panel 5 dice "low angle from the ground
looking up" en vez de "worm's-eye". El panel 3 pide el piano rodando con líneas de movimiento. En todo
el prompt dice "red upright piano".

```
3x2 storyboard grid, 6 frames, thin black borders. Bold sans-serif number (1-6) top-left of each panel, short caption below.

Subject: darkly comic 15s game intro. Cristian "Tocho", tired 44-year-old office worker, shaggy dark hair with Mick Jagger fringe, lifeless heavy-lidded eyes, slumped shoulders. Pajamas in 1-2; suit, loose tie, white earbuds in 3-6. A runaway red upright piano crashes down on him.

Style: 2D hand-drawn adventure game art, Day of the Tentacle meets gritty inked graphic novel. Flat color, two-tone cel shading, thick irregular ink outlines, dry-brush texture. No straight lines or right angles: leaning walls, crooked doors. Fisheye distortion, huge foregrounds. Hard-edged triangular shadows. Saturated palette: toxic greens, deep purples, fiery oranges. One dominant light per scene, hard contrast. His world is cold blue-green and empty; real instruments are rock-red.

Scene Flow:
1. Top-down extreme close-up: phone on nightstand reads "7:30 Buen día CRISTIAN" with a reggaeton waveform; behind it, his face squashed in the pillow, one bloodshot eye opens.
2. Reverse shot from inside the TV: ticker "Kelin Duma anuncia su nuevo single" at the edge; Cristian stares blankly, cereal spoon frozen mid-air, milk dripping.
3. Extreme wide: steep street going downhill, police cars at the top. Cops carry confiscated red guitars and drums. The red upright piano rolls fast down the slope, motion lines. Tiny Cristian at the bottom, back to it, head down.
4. Medium shot: Cristian in the foreground, eyes closed, humming happily. Behind him, up the street, cops scream and wave their arms at him.
5. Low angle from the ground looking up: the red piano airborne directly above Cristian, filling the top of the frame, its shadow covering him. He looks up, eyes wide: "Oh oh".
6. Wide shot: the piano slammed down, lid cracked, jagged dust cloud, keys flying. Only his shoes stick out. A tossed earbud still plays tiny green reggaeton notes. Police frozen mid-gesture.
```

## Versiones anteriores

### v4 · 2026-09-23 — versión condensada de la v3

- **Herramienta:** HitPaw Edimakor — AI Generator › AI Image
- **Límite de la herramienta:** 2.000 caracteres
- **Largo:** 1.989 caracteres
- **Resultado:** `cin_intro/storyboard/sb_v4.jpg`

**Por qué se cayó:**
- **Panel 4 — falla del prompt.** "El charco refleja el piano que rebota en el aire al pegar en un
  pozo" son tres ideas encadenadas en una sola imagen, y los reflejos casi nunca salen. Salió un
  charco y un pedazo de piano al costado; el panel no se entiende.
- **Panel 5 — culpa compartida.** No salió el contrapicado desde el piso: la cámara quedó a la altura
  de los ojos y el piano parece flotar al lado, no encima. Al condensar se perdió "upright" y el
  piano salió de cola.
- **Panel 3.** El piano quedó quieto en el medio de la calle en lugar de venir rodando.
- **Estilo en general.** Salió bastante recto y limpio, con poca deformación y poco trazo sucio, lejos
  de la Guía de arte de `historia_macro.md`. Pendiente: probar con una referencia de estilo de un
  fondo aprobado.
- **Texto.** Los epígrafes salieron con letras mezcladas ("WAKD UP", "OBDJCUS") y el panel 3 quedó
  numerado como "4." en el epígrafe. El celular del panel 1 tampoco dice "Buen día CRISTIAN".

```
3x2 storyboard grid, 6 frames, thin black borders. Bold sans-serif number (1-6) top-left of each panel, short caption below.

Subject: darkly comic 15s game intro. Cristian "Tocho", tired 44-year-old office worker, shaggy dark hair with Mick Jagger fringe, lifeless heavy-lidded eyes, slumped shoulders. Pajamas in frames 1-2; office clothes, loose tie and white earbuds in 3-6. A runaway piano crashes down on him.

Style: 2D hand-drawn adventure game art, Day of the Tentacle meets gritty inked graphic novel. Flat color, two-tone cel shading, thick irregular ink outlines, dry-brush texture. No straight lines or right angles: leaning walls, crooked doors. Fisheye distortion, huge foregrounds. Wacky but solid shapes, never melted. Hard-edged triangular shadows. Saturated palette: toxic greens, deep purples, fiery oranges. One dominant light per scene, hard contrast. His world is cold blue-green and empty; real instruments are rock-red.

Scene Flow:
1. Top-down extreme close-up: phone on nightstand reads "7:30 Buen día CRISTIAN" with a reggaeton waveform; behind it, his face squashed in the pillow, one bloodshot eye opens.
2. Reverse shot from inside the TV: ticker "Kelin Duma anuncia su nuevo single" at the edge; Cristian stares blankly, cereal spoon frozen mid-air, milk dripping.
3. Extreme wide, low angle: steep warped street, police cars and ambulance at the top. Cops carry confiscated red guitars and drums; medics drag a man in a straitjacket. Two cops lose a red piano, which rolls downhill. Tiny Cristian walks below, head down.
4. Close-up: Cristian humming, eyes half-closed. The puddle at his feet reflects the piano bouncing airborne off a pothole.
5. Worm's-eye: the piano flies right above him, its triangular shadow swallowing him. He looks up, eyes wide: "Oh oh".
6. Wide shot: the piano slammed down, lid cracked, jagged dust cloud, keys flying. Only his shoes stick out. A tossed earbud still plays tiny green reggaeton notes. Police frozen mid-gesture.
```

### v3 · 2026-09-23 — 15 segundos, termina con el piano encima

- **Herramienta:** — *no se generó*
- **Largo:** unos 4.000 caracteres

**Por qué se cayó:** superaba el límite de 2.000 caracteres de la herramienta. Se condensó en la v4
sin cambiar los planos.

**Planos:** los mismos 6 de la v4, con más detalle de ambiente (dormitorio, cocina, 7:30 AM) y de
estilo ("wacky but solid", nubes de polvo como bloques geométricos).

### v2 · 2026-09-23 — 10 segundos, corta antes del impacto

- **Herramienta:** — *no se generó*

**Por qué se cayó:** el autor pidió volver a 15 segundos y que el piano **le caiga encima**, en vez
de cortar a negro un instante antes.

**Planos:** 1 celular a las 7:30 · 2 Cristian sentado en la cama, inerte, con notas verdes zumbando
como moscas · 3 cereal visto desde adentro de la TV · 4 la calle y el piano que se suelta · 5 el
reflejo del piano en un charco · 6 contrapicado con el "Oh oh" y corte a negro.

### v1 · 2026-09-23 — 15 segundos, llega hasta el secuestro en el cielo

- **Herramienta:** — *no se generó*

**Por qué se cayó:** el autor pidió un corto que termine en el piano. Meter el cielo en 15 segundos
obligaba a cortar demasiado.

**Planos:** 1 celular a las 7:30 · 2 cereal visto desde adentro de la TV · 3 la calle y el piano que
se suelta · 4 contrapicado con el "Oh oh" · 5 la puerta del Cielo de las Muertes Prematuras, con los
carteles de Senna vs Villeneuve y Van Gogh · 6 Poe leyendo y la sombra de la barra que golpea a
Cristian.

---

# Video

## Prompt vigente — v1 · 2026-09-23

- **Estado:** ⏸️ **en pausa** — el autor decidió no generar el video (2026-09-23)
- **Herramienta:** — *ninguna*
- **Storyboard de entrada:** v5

```
Based on this storyboard, generate a coherent and complete 15-second video corresponding to each frame, adhering to its style. Maintain the exact character design, art style, ink outlines and lighting.
- Frame 1 (0-2 s): slow push-in on the phone as the eye opens.
- Frame 2 (2-4 s): holds on Cristian's frozen spoon, then a drop of milk falls.
- Frame 3 (4-7 s): slow tilt down the steep street as the piano rolls loose toward Cristian.
- Frame 4 (7-9.5 s): Cristian hums, eyes closed, while the cops behind him scream and wave.
- Frame 5 (9.5-12 s): the camera looks up from the ground as the piano's shadow grows over him, holding one beat on 'Oh oh'.
- Frame 6 (12-15 s): the piano crashes down with a comedic bounce and a burst of dust and flying keys. The camera holds on the shoes and the still-playing earbud, then fades to black.
Smooth camera movements, snappy cartoon comedic timing. The first frame serves as the opening shot of the video.
```

> 📝 Ajustado a los paneles 4 y 5 de la v5 del storyboard. La versión que se había escrito para la v3
> hablaba del reflejo en el charco.

## Versiones anteriores

*(ninguna todavía — esta sección queda como recordatorio de que el prompt no se sobrescribe)*
