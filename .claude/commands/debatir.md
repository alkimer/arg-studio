---
description: Poner a debatir un agente contra su crítico sobre una parte del juego, y registrar las conclusiones
argument-hint: [qué debatir] [--critico gemini|local|<ia>]
allowed-tools: Task, Bash(scripts/askai.sh:*), Read, Write, Edit, Glob, Grep
---

# /debatir — el autor contra su crítico

Tema a debatir: **$ARGUMENTS**

## Antes de empezar

**Elegí el par** según el tema. Si el pedido abarca dos dominios, elegí el dominante y decilo.

| Si el tema es… | Autor | Crítico | Contexto |
|----------------|-------|---------|----------|
| Puzzles, dificultad, alcance | `agente-puzzles` | `.claude/agents/critico-puzzles.md` | `gdd/demo_puzzles.md` + `gdd/referencias/benchmark.md` |
| Historia, mundo, consistencia, ritmo | `agente-orquestador` | `.claude/agents/critico-historia.md` | versión vigente de `gdd/ideas/` + `gdd/modo_demo.md` |
| Escenarios, prompts de arte | `agente-escenarios` | `.claude/agents/critico-escenarios.md` | el `output/escenarios/*.md` + los puzzles de esa escena + `gdd/locaciones.md` |
| Personajes, voces, reparto | `agente-personajes` | `.claude/agents/critico-personajes.md` | las fichas de `gdd/personajes/` + `gdd/demo_puzzles.md` |

**Elegí el crítico.** Por defecto **`gemini`**. El usuario puede pedir otro con `--critico <ia>`, o
`--critico local` para usar el subagente de Claude.

- **Externo (default):** `scripts/askai.sh <ia> "<el pedido>" -m profundo -r .claude/agents/critico-X.md -c <ctx>… -t debate_<tema> --no-save` (criticar es auditar: siempre `profundo`; la biblia del juego va sola, el `-r` se suma encima)
  Usá `--no-save` porque el registro del debate ya guarda todo; no hace falta duplicarlo en `gdd/opiniones/`.
  **Si falla por red o por clave, decilo y ofrecé seguir con `--critico local`.** No inventes la crítica.
- **Local:** invocá el subagente crítico con la herramienta Task.

**Máximo 3 archivos de contexto.** Más diluye la crítica.

## Los tres pasos

**1 · Ataque.** El crítico audita y devuelve hasta 8 hallazgos con caso concreto de fallo, más la
lista de lo que hay que defender. El crítico va **primero**, siempre.

**2 · Defensa.** Invocá al **subagente autor** con la herramienta Task, pasándole la crítica entera
y el contexto. Su encargo, literal:

> Recibís una auditoría adversarial de tu propio trabajo. Para **cada hallazgo**, respondé una de
> tres cosas y nada más:
> - **Acepto** — y cómo lo arreglarías, concretamente.
> - **Rechazo** — y por qué la crítica se equivoca. Si contradice una decisión 📗 cerrada, citá la
>   ronda.
> - **Contrapropongo** — una tercera opción mejor que la del crítico y que la original.
>
> No defiendas por defender: si el crítico tiene razón, decilo. Y si un hallazgo mejora algo que
> vos no habías visto, decilo también.

**3 · Síntesis.** La hacés vos, el hilo principal. **Una sola ronda de ida y vuelta: no hay paso 4.**
Si queda desacuerdo, no se resuelve con más debate — se marca ⚖️ y decide el autor humano.

## El registro

Escribí `gdd/debates/<fecha>_<tema>.md`:

```markdown
# Debate · <tema>

| | |
|---|---|
| **Fecha** | <YYYY-MM-DD> |
| **Autor** | `agente-X` |
| **Crítico** | Gemini `gemini-2.5-pro` / `critico-X` local |
| **Contexto** | archivos enviados |

## Lo que las dos partes defienden
Donde coinciden. Es lo más valioso del debate: material blindado.

## Resoluciones

| # | Hallazgo | Postura del crítico | Postura del autor | Resolución |
|---|----------|--------------------|-------------------|------------|
| H1 | | | | ✅ aplicar / ❌ rechazado / ⚖️ decide el autor humano |

## Aplicado
*(vacío hasta que el usuario apruebe. Después: qué se cambió y en qué archivo.)*
```

## Barrida de vigencia — al aplicar un ✅ que descarta algo

**Si un ✅ hace que un `esc_/npc_/item_/pz_` pase a `descartado` o `archivado` en `entidades.json`,
corré `python3 scripts/validar.py` después de guardarlo.** Va a listar como aviso cada documento
que todavía cita ese id (`` `{id}` está *descartado*... se sigue citando en <archivo> ``) — es la
lista exacta de qué más hay que tocar o marcar como superado. **Doce diseños de puzzle de la
morgue murieron** en distintas rondas y `gdd/demo_puzzles.md` siguió describiéndolos durante
varias rondas más porque nadie volvió a barrer quién los citaba todavía; ese aviso existe para que
no se repita. Anotá en **Aplicado** qué documentos quedaron corregidos y cuáles quedaron con un
aviso a propósito (por ejemplo, una sección "Versiones anteriores" que cita el id justamente para
explicar por qué se cayó).

## Qué le decís al usuario

Corto y accionable, en este orden:

1. **En qué coincidieron** — el material que quedó blindado.
2. **Los desacuerdos reales**, con las dos posturas en una línea cada una.
3. **Lo que propongo aplicar**, numerado, con el archivo que tocaría cada cambio.
4. **Lo que necesita que decida él** (⚖️), y por qué no lo puede decidir un agente.
5. **Tu propia lectura.** Vos leíste las dos partes: decí con quién estás de acuerdo y por qué. No
   te limites a hacer de secretario.

## Reglas duras

- **Ningún debate modifica el proyecto.** Ni siquiera los ✅. Se aplican cuando el usuario aprueba, y
  ahí se completa la sección **Aplicado** del registro.
- **Una ronda y cierre.** El valor de un debate cae en picada después del primer intercambio: el
  segundo ya es repetición con más palabras.
- **Si el crítico propone reabrir algo 📗 cerrado**, eso va directo a ⚖️. Un agente no reabre canon.
- **Si el crítico devuelve vaguedades** —"podría mejorarse", "considerar agregar"— descartá esos
  hallazgos y decilo. Un crítico sin caso concreto de fallo no aporta.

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
