# Cristian (npc_tocho) — model sheet con el traje roto

Fuente de verdad del aspecto de Cristian con el traje del accidente del piano, para generar las imágenes quietas y las
caminatas de las 8 direcciones. Canon cerrado el 2026-12-07 (autor): ver la sección 12 de `gdd/historia_macro.md`.

- **Roturas:** rodilla derecha (pantalón) y omóplato derecho (saco). Nada más. **Sin codos rotos.**
- **Gesto:** media sonrisa leve, boca cerrada, igual caminando y quieto.
- **Referencias aprobadas:** 1, 2, 3 y 4 de `~/Downloads/Person in Suit.jpg` (frente, espalda, espalda caminando, frente
  caminando), recortadas y sin los trazos naranjas del autor.
- **Aprobado por el autor (2026-12-07):** la cara y el gesto de `model_sheet/cristian_model_sheet_v2a.png`.
- **Cámara:** la v2a está a la altura de los ojos (0°). Los fondos se ven desde más arriba (Guía de arte: cámara elevada
  10-15°; medido en el piso: iglesia y frentes ~5-10°, morgue y pasillo de Jim ~15-17°, living de los papás ~23°, taller
  de Jim ~28°). Prueba `model_sheet/cristian_model_sheet_v2b_12grados.png`: la misma hoja con la cámara a 12°; los pies
  apoyan en el piso de todos los escenarios. Pendiente de aprobación del autor.
- **Herramienta:** AIMLAPI, `openai/gpt-image-2`, edición con las 4 referencias, 1536×1024, calidad alta.
- **Diagonales (2026-12-07):** el cuerpo girado ~20° respecto de la cámara, no 45° (con 45° el pie apoyado avanza en
  otra dirección que la que AC mueve a Cristian y patina). En las dos de abajo **la cabeza y la mirada van hacia el
  rumbo** (autor): imágenes quietas `idle_v2/cabeza_al_rumbo/`. Las de 45° quedaron en `idle_v2/diagonales_45/`.
- **Animaciones en Unity:** `animaciones_v2/` (generadas con `scripts/sprites_v2.py`, paleta igualada con
  `scripts/paleta_v2.py`, importadas con `scripts/unity_v2_import.py`). Registro de cada video en el visor.
- **Videos generados con IA (autor, 2026-12-17).** Tomar la proporción entre cabeza y cuerpo de los videos compartidos por el autor, sin agrandar la cabeza. Evitar las variantes `*_cab115` como referencia para esos planos.
- **Unity y grabaciones de gameplay real (cabeza +15%, 2026-12-08, autor).** la cabeza de la hoja quedaba chica (cara 8,5% del alto). Las animaciones de Unity
  son las carpetas `animaciones_v2/*_cab115/`, hechas con `scripts/cabeza_grande.py` sobre las originales (que quedan
  como fuente: si se regenera una caminata, volver a pasarla por ese script). Perfiles corregidos (sin encorvarse,
  muslos finos) en `idle_v2/perfil_v2/`, pendientes: las caminatas R y L todavía salen de los perfiles viejos.

## Prompt vigente — v2 · 2026-12-07

```
Character turnaround model sheet for a hand-painted 2D point-and-click adventure game. Images 1-4 are the approved references of the SAME man, Cristian: image 1 front standing, image 2 back standing, image 3 back walking, image 4 front walking. Copy his identity, proportions, face, hair, clothing and painted rendering style exactly from them.

Draw EIGHT full-body standing poses of Cristian in TWO ROWS OF FOUR, evenly spaced, all exactly the same height, each figure complete from hair to shoes with margin, on a flat plain neutral mid-gray background, no floor, no shadows, no text, no labels, no arrows, no dividing lines.
Top row, left to right:
1. front, facing the viewer
2. three-quarter front, body turned toward screen right
3. full side profile facing screen right
4. three-quarter back, body turned toward screen right (we see mostly his back)
Bottom row, left to right:
5. back, facing away from the viewer
6. three-quarter back, body turned toward screen left (we see mostly his back)
7. full side profile facing screen left
8. three-quarter front, body turned toward screen left

Same relaxed idle stance in all eight: standing still, both feet planted, arms resting loosely at his sides, slight tired slouch. Identical lighting in all eight: soft neutral even light from the front, same colors and same values in every pose.

Character: slim man in his forties, tousled dark curly hair, light warm skin, light stubble, angular friendly face. Expression in every pose where the face is visible: the same faint closed-mouth half-smile as in image 1 — calm and wry, lips closed, no teeth, no grin, no laughing.

Clothing: worn black suit (jacket and trousers), white shirt with open collar partly untucked, loose thin black tie with a small silver tie clip, black belt, black leather dress shoes.

Damage — follow exactly, it is anatomical (the character's own right and left, not the viewer's):
- ONE torn hole on the trousers at his RIGHT KNEE only, showing a little skin. His left knee is intact.
- Diagonal torn slashes on the jacket over his RIGHT SHOULDER BLADE only, on the upper back.
- BOTH jacket sleeves and BOTH elbows are completely intact: no tears, no holes, no patches, no stains on the arms. Ignore any smudge near the elbows in the reference images; it is an artifact.
- No other damage, no blood.
Show each damage only where it is visible from that angle: the right-knee tear is on the screen-left leg in the front view and on the screen-right leg in the back view; the shoulder-blade slashes are on the screen-right side of his back in the back view and are hidden in the front views.

Consistent model sheet quality: clean dark contours, soft painterly shading, same style as the references, no photorealism, no 3D render look.
```

## Versiones anteriores

### v1 · antes del 2026-12-07 — `output/personajes/cristian/idle/prompts.txt` (ImageGen)
Se cayó porque: pedía **«tear at anatomical LEFT elbow»** (el autor sacó los codos rotos del canon) y una «calm faint wry
smile» que, generada imagen por imagen, salió distinta en cada dirección. Además las imágenes quietas se hacían aparte
de los videos de caminata, y al frenar Cristian cambiaba de color y de gesto. Las de izquierda y derecha salieron con la
cara rara.
