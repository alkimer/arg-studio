---
description: Pedirle a otra IA (Gemini u otra configurada) opinión de diseño, o diálogos y chistes para iterar
argument-hint: [sobre qué querés la opinión]
allowed-tools: Bash(scripts/askai.sh:*), Read, Glob, Grep, Write
---

# /opinion — segunda opinión de otra IA

El usuario quiere opinión externa sobre: **$ARGUMENTS**

## Gemini ya sabe de qué va el juego

`scripts/askai.sh` le manda en **cada** llamada `.claude/gemini_biblia.md`: el juego, el mundo, las
reglas que no se rompen y **el tono** (ácido, humor negro, transgresión, actitud rocker y punk, sátira
política que les pega a todos). **No repitas eso en la pregunta**: usá la pregunta para lo específico.
Si cambia el canon o el tono, actualizá la biblia, que es lo único que Gemini ve del proyecto.

## Elegí el modelo según el caso: `-m rapido` o `-m profundo`

| Modo | Modelo | Usalo para |
|------|--------|------------|
| `rapido` | Gemini Flash (temp 1.0) | **Iterar**: sacar muchas opciones de diálogo, chistes, insultos, remates, nombres, textos de carteles y descripciones de `Mirar`. Lo que importa es la variedad y la velocidad. |
| `profundo` *(default)* | Gemini 4 Argon (temp 0.7) | **Auditar y cerrar**: coherencia de la trama, lógica de puzzles (moon logic, dead ends), críticas de `/debatir`, revisar un documento maestro antes de proponerlo como canon. Lo que importa es el razonamiento. |

**La estrategia híbrida es lo normal:** primero `rapido` para abrir el abanico, vos elegís las mejores
con el autor, y si la pieza tiene peso en la trama o en un puzzle, pasa por `profundo` para
verificar que encaje. **En la duda, `profundo`.** Los modelos de cada modo se cambian en
`.claude/ai_providers.json`, sin tocar el script.

## Tu trabajo es elegir y armar el contexto

El usuario no tiene que decidir qué archivos mandar. **Vos elegís.** Es la parte que le da valor a
esto: una IA externa sin contexto opina genérico y no sirve para nada.

1. **Si no hay argumentos**, corré `scripts/askai.sh --list`, mostrá las IA disponibles y preguntá
   sobre qué quiere la opinión.

2. **Elegí los archivos de contexto** según el tema. Guía:

   | Si pregunta sobre… | Mandá |
   |--------------------|-------|
   | Puzzles, dificultad, alcance | `gdd/demo_puzzles.md` + `gdd/referencias/benchmark.md` |
   | Un personaje | su ficha de `gdd/personajes/` + la versión vigente de `gdd/ideas/` |
   | La historia, el mundo, el tono | la versión vigente de `gdd/ideas/` (número más alto) |
   | El demo, su tamaño, el fundraising | `gdd/modo_demo.md` + `gdd/referencias/benchmark.md` |
   | Locaciones o arte | `gdd/locaciones.md` + el `output/escenarios/*.md` que corresponda |
   | Diálogos, chistes, remates *(rapido)* | la ficha de cada personaje que habla + el walkthrough o puzzle donde ocurre la charla, si existe |
   | Coherencia global de la trama *(profundo)* | la versión vigente de `gdd/ideas/` + `gdd/lista_capitulos.md` + las fichas que toque |

   **Con `rapido`, máximo 3 archivos.** Más contexto diluye la pregunta.
   **Con `profundo`, hasta 6** cuando la pregunta es de coherencia global: Argon tiene una ventana de
   contexto de un millón de tokens y los detalles sutiles son justo lo que tiene que cruzar. Igual,
   **nunca el proyecto entero** ni los índices globales (`ESTADO.md`, `RELACIONES.md`).

3. **Convertí el pedido en una pregunta concreta y falsable.** *"¿Qué opinás de los puzzles?"* no
   sirve. *"¿El puzzle del ritmo de Maira se entiende sin tutorial, o hace falta enseñar el verbo
   TOCAR antes?"* sí. Si el pedido del usuario es vago, hacelo concreto vos y decile cómo lo
   reformulaste.

4. **Ejecutá:**
   ```
   scripts/askai.sh gemini "<la pregunta concreta>" -m <rapido|profundo> -c <archivo1> -c <archivo2> -t <slug>
   ```

5. **Al volver la respuesta:**
   - Se guarda sola en `gdd/opiniones/<fecha>_<tema>_<ia>.md`, marcada 🟡 como externa.
   - **Resumí lo útil en 3–5 puntos.** No pegues la respuesta entera. Si fue `rapido` con
     diálogos o chistes, mostrá las mejores líneas textuales: ahí el texto *es* lo útil.
   - **Y decí con qué estás de acuerdo y con qué no, y por qué.** Vos conocés el proyecto y la IA
     externa no: si algo choca con una decisión ya cerrada, señalalo con la ronda en que se cerró.
   - Si algo vale la pena adoptar, **proponelo como cambio y esperá aprobación**. Nunca lo escribas
     en `gdd/` por tu cuenta.

## Regla dura

**Una opinión externa no es autoridad.** Que una IA diga algo no lo vuelve canon, y el proyecto
tiene una disciplina de procedencia (📗 canon / 🟡 propuesta) que esto no puede saltarse. Todo lo
que venga de acá entra como 🟡 y necesita el visto bueno del autor.

## Paso 0 obligatorio · declarar el alcance

**Antes de mandar nada a nadie, armá el bloque de alcance y pegalo al principio del encargo.**
Sin este bloque, el encargo no sale.

```markdown
## ALCANCE DE ESTE ENCARGO
- **En alcance:** <ids concretos: esc_*, npc_*, pz_*, item_*>
- **Fuera de alcance:** todo lo demás del juego.
- **Ya descartado, NO lo propongas:** <lista, con el motivo de cada uno>
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de `historia_macro.md`, y las leyes de
  diseño — cero cronómetro, cero muertes, cero dead ends.
```

**De dónde sale cada línea, sin inventar:**

| Línea | De dónde |
|-------|----------|
| En alcance | los `hotspots`, `personajes` y `puzzles` que declara el escenario en `gdd/entidades.json` |
| Ya descartado | las entidades con `estado: descartado` que toquen el alcance, **con su campo `nota`, que dice el motivo** |
| | y las `## Versiones anteriores` de las fichas de `output/`, si el encargo es de arte |

⚠️ **La línea de "ya descartado" es la que más ahorra y la que es más fácil de saltear.** Sin ella el
experto propone lo que ya se cayó. Pasó: **doce diseños de puzzle de la morgue murieron**, varios por lo
mismo, y la segunda ronda a la IA externa solo mejoró cuando el encargo llevó la tabla de rechazados con
sus motivos.

⚠️ **Y no le pases el proyecto entero.** `gdd/ESTADO.md` y `gdd/RELACIONES.md` son índices globales:
sacá de ahí lo que toca el alcance y mandá eso, no el archivo.
