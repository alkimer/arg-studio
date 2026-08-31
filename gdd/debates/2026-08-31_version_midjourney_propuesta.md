# 🟡 PROPUESTA · La versión de Midjourney y lo que arrastra

> **Estado: 🟢 la decisión 1 está aprobada y ya está en el canon. Las decisiones 2 a 5 siguen 🟡.**
>
> El autor eligió **Midjourney V8.2** el 2026-08-31 y eso ya está escrito en la **Guía de arte** de
> `historia_macro.md`. Lo demás de este archivo es propuesta y no entró a ningún lado.
>
> **Origen:** auditoría de `agente-escenarios` y `agente-personajes` del 2026-08-31, pedida por el
> autor. La auditoría verificó las versiones contra las release notes oficiales de Midjourney.

## El hecho que dispara todo

La Guía de arte dice, en *Semilla de estilo canónica*:

> *"Hasta entonces: Midjourney V7, `--stylize 180`, `--chaos 8`; no inventar `--sref` ni `--seed`."*

**V7 salió en abril de 2025. Hoy hay tres versiones más:**

| Versión | Fecha | Qué es |
|---|---|---|
| V8.0 alpha | 2026-03-17 | |
| **V8.1** | 2026-04-14 | 🔴 **es el modelo por defecto de la cuenta desde el 2026-06-11** |
| **V8.2** | 2026-07-24 | el último. Apunta a estética, calidad de imagen y personalización |
| *Edit model de V8.2* | 2026-08-27 | edición por instrucciones, inpainting, outpainting y **hasta 4 imágenes de referencia, que reemplazan omni-reference** |

Y el agujero: **ningún prompt del repo escribe `--v`.** Consecuencia directa —

🔴 **Todo lo que se generó hasta hoy salió de V8.1, no del V7 que manda la biblia**, y no hay forma de
saberlo mirando el archivo. El PNG que está en `output/escenarios/esc_morgue_penna/` es de una versión
del modelo que nadie registró, con un prompt que **no coincide con ninguna versión de la ficha**.

## Decisión 1 — qué versión se fija 🟢 RESUELTA

**El autor eligió V8.2, la más nueva** (2026-08-31). Ya está escrito en la Guía de arte y aplicado en
los dos agentes. **Todo prompt escribe `--v 8.2`.**

Mi recomendación había sido fijar V7 por trazabilidad; **el autor priorizó la calidad del modelo, que
es una decisión razonable y es la suya.** Queda registrado el costo que se asumió, porque es real:

| | **V7** (no elegida) | **V8.2** ✅ **elegida** |
|---|---|---|
| Consistencia de personaje | `--oref <url> --ow 0-1000` | edit model, hasta 4 imágenes adjuntas |
| ¿Vive dentro del prompt? | ✅ sí | ❌ **no, es interfaz** |
| Calidad de imagen | la de 2025 | mejor, y es casi el default |

**Cómo se cubre el costo — y esto es lo que pidió el autor:** todo `.md` de personaje lleva arriba un
bloque **`⚠️ ADVERTENCIA`** que dice, con todas las letras, que el prompt de abajo **no alcanza**, cuál
es la imagen madre, en qué orden se adjunta y qué referencias se usaron. Más el bloque
`ui_no_versionable.referencias_adjuntas` en el `metadata.json`. La plantilla completa está en
`agente-personajes.md`, sección B.

Sin eso el repo estaría afirmando una trazabilidad que no tiene: alguien pega el prompt, le sale otro
personaje, y no hay nada en el archivo que explique por qué.

⚠️ **Dos cosas quedaron sin verificar** porque `docs.midjourney.com` está detrás de Cloudflare: el
token exacto `--v 8.2`, y si `--chaos` sigue funcionando como flag en V8 o quedó solo como el slider
*Variety*. Los agentes tienen orden de escribirlos, verificar en el primer lote y **avisar en vez de
cambiarlos en silencio.**

## Decisión 2 — `--style raw` en los assets: sí o no, pero una sola

Hoy `esc_morgue_penna.md` está en las dos posiciones a la vez:

- El **fondo** (capa 1) va **sin** `--style raw`, con `--chaos 8`.
- Los **siete assets** (capa 2) van **con** `--style raw` y **sin** `--chaos 8`.
- Y la **v1 se dio de baja** acusándola de *"parámetros fuera de la Guía de arte: `--style raw --stylize 150`"*.

**Los assets van a salir con otro acabado que el fondo**, y el sangrado atmosférico no arregla eso:
arregla el color de la sombra, no la textura del pincel.

Dato externo que apoya sacarlo: el skill al día con V8.2 recomienda, para CG e ilustración,
**Raw apagado** y *Stylization* 175–250. El proyecto está en 180. **Propuesta: sacar `--style raw` de
todos los assets y agregarles `--chaos 8`,** para que las tres capas compartan los mismos parámetros.

## Decisión 3 — apagar la personalización, y escribirlo

V8.2 mejoró la personalización y **está encendida por defecto**. Eso significa que **el mismo prompt le
da distinto a dos cuentas distintas**, y distinto a la misma cuenta dentro de tres meses cuando tenga
más ratings.

Para una biblia visual que tiene que sobrevivir un desarrollo entero, eso es lo contrario de lo que se
quiere. **Propuesta: personalización apagada, y que la Guía de arte lo diga.** Si alguna vez se
enciende a propósito, el código de perfil se registra en el `metadata.json` del asset.

## Decisión 4 — los controles de V8 que no tienen flag

**Standard/HD** y **Variety** son sliders de la web: no se pueden escribir en el prompt. Igual que las
imágenes de referencia que se arrastran.

**Propuesta:** que el entregable de todo asset incluya un bloque `ui_no_versionable` en su
`metadata.json` con modo, Variety, estado de la personalización y las referencias adjuntas. **Un prompt
sin eso no reproduce el asset**, y el repo estaría afirmando una trazabilidad que no tiene.

## Decisión 5 — la semilla de estilo, y por qué conviene un moodboard

La Guía de arte la dejó *"pendiente de elegir tras la primera exploración de la morgue"*, y prohibió
inventar `--sref`. **Eso estuvo bien y hay que mantenerlo** — los agentes lo estaban violando con un
`--sref 5000` en sus propias plantillas, que ya está corregido.

**Propuesta para cuando llegue el momento de elegirla: usar un moodboard, no un `--sref` numérico.**
Un código de estilo es un número opaco que puede cambiar de significado entre versiones del modelo; un
moodboard es un conjunto de imágenes que el proyecto controla, sobrevive a los cambios de versión y se
puede documentar. Y sigue soportado por el edit model de V8.2.

## Qué cambiaría en la Guía de arte si se aprueba

En *Semilla de estilo canónica*, reemplazar la línea de parámetros por:

```markdown
- **Parámetros canónicos:** `--v 8.2` 🟢 *(ya aplicado)*, `--stylize 180`, `--chaos 8`.
  **Todo prompt escribe su `--v`.** Sin `--sref` ni `--seed` hasta que se elija la semilla, que va a
  ser un **moodboard**, no un código numérico.
- **`--style raw` no se usa** en ninguna capa: ni fondos, ni assets, ni items.
- **Personalización apagada.** Si se enciende, su código va en el `metadata.json` del asset.
- **Controles sin flag** (Standard/HD, Variety, referencias adjuntas): se anotan en
  `ui_no_versionable` del `metadata.json`, o el asset no es reproducible.
```

## Lo que ya se aplicó sin tocar la biblia

Esto está hecho en `.claude/agents/` y `.claude/skills/`, porque son herramientas y no canon:

- `--cref` eliminado de `agente-personajes` — **era V6 y estaba roto**; nunca generó una imagen mala
  solo porque `output/personajes/` todavía está vacío.
- La contradicción de composición: `agente-escenarios` decía *"evita gran angular deformante"* cuando
  la Guía de arte **exige** perspectiva forzada de ojo de pez (R22). Corregido a favor de la biblia.
- `--sref 5000` inventado, sacado de las dos plantillas.
- `--chaos 8` agregado a las plantillas, donde faltaba.
- El `--no` de dos palabras: `--no photographic perspective` deja suelto **`perspective`** y
  `--no soft gradients` deja suelto **`gradients`** — los dos peleaban contra el estilo aprobado.
  ⚠️ **Los dos siguen en el prompt vigente de `esc_morgue_penna.md`**, que es canon y no toqué.
- La creencia de que `--seed` aísla variables. No lo hace: reproduce la misma imagen solo con el prompt
  idéntico. **El A/B de paleta de la morgue, como está escrito, no compara paletas.**
- Rutas muertas (`output/capitulo_XX/`) y textos roto de un reemplazo mecánico de `§9`.

## Pendiente, y necesita al autor

| # | Qué | Quién decide |
|---|---|---|
| 1 | ~~La versión~~ | 🟢 **resuelta: V8.2**, 2026-08-31 |
| 2 | `--style raw` en assets | el autor |
| 3 | Personalización apagada | el autor |
| 4 | Bloque `ui_no_versionable` | el autor |
| 5 | Moodboard como semilla | el autor, cuando haya render |
| 6 | Corregir el `--no` del prompt vigente de la morgue | 🔴 **el autor** — es canon |

## Dos archivos de canon que nombran un parámetro muerto

No los toqué porque están en `gdd/`. Los dos hablan de `--cref`, que es de Midjourney V6:

- **`gdd/personajes/_plantilla.md`** línea 78: *"**Referencia canónica:** `--cref <URL>` · `--cw <valor>` — el ancla de consistencia entre imágenes."* 🔴 **Es la plantilla**, así que cada ficha nueva de personaje va a heredar el campo muerto. Propuesta: reemplazar por *"**Imagen madre:** `<ruta o URL>` · **mecanismo:** `oref | edit_model | solo_texto`"*.
- **`gdd/personajes/npc_tocho.md`** línea 95: *"el `--cref` canónico, pendiente de la guía de arte"*. Como está pendiente y nunca se llenó, alcanza con renombrarlo a "imagen madre".

Los dos dependen de la decisión 1: el nombre del mecanismo sale de la versión que se fije.
