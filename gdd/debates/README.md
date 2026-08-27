# gdd/debates/

Histórico de los debates entre cada agente y su crítico. **Es el registro de por qué el juego es
como es**, del lado de las objeciones: qué se cuestionó, qué se defendió y qué se cambió.

Un archivo por debate: `<fecha>_<tema>.md`. Los escribe `/debatir`.

## Cómo funciona un debate

Los subagentes **no pueden hablar entre ellos**: cada invocación corre aislada. El debate lo
orquesta el hilo principal en **tres pasos acotados**, no en una charla abierta:

| Paso | Quién | Qué hace |
|------|-------|----------|
| 1 · Ataque | **El crítico** — IA externa (Gemini por defecto) o subagente local | Audita el material y emite hasta 8 hallazgos con caso concreto de fallo, más lo que hay que defender |
| 2 · Defensa | **El autor** — el subagente del dominio | Acepta, rechaza con motivo, o contrapropone cada hallazgo. Puede decir "el crítico se equivoca, y esto está cerrado en la ronda X" |
| 3 · Síntesis | **El hilo principal** | Clasifica cada punto y escribe el registro |

**El crítico va primero, siempre.** Criticar material existente rinde mucho más que generar y
después revisar.

**Por defecto el crítico es una IA externa.** Un subagente de Claude criticando trabajo de Claude
comparte los puntos ciegos; un modelo distinto es crítica de verdad independiente. El autor que se
defiende es siempre local, porque es el que conoce el canon y las convenciones del repo.

## Los pares

| Dominio | Autor | Crítico |
|---------|-------|---------|
| Historia, mundo, estructura | `agente-orquestador` | `critico-historia` |
| Puzzles y mecánicas | `agente-puzzles` | `critico-puzzles` |
| Escenarios y prompts de arte | `agente-escenarios` | `critico-escenarios` |
| Personajes e items | `agente-personajes` | `critico-personajes` |

Las definiciones de los críticos viven en `.claude/agents/critico-*.md` y son **una sola fuente de
verdad**: el mismo archivo se ejecuta como subagente local o se le pasa a una IA externa como
system prompt con `scripts/askai.sh -r`.

> **`agente-referencias` no tiene crítico a propósito.** Su disciplina de crítica ya está adentro:
> las marcas de confianza 🟢🟡🟠🔴 y la regla de no inventar cifras. Auditarlo sería volver a
> comprobar números, y para eso conviene volver a correrlo, no debatirlo.

## Regla dura

**Ningún debate modifica el proyecto.** La síntesis clasifica cada punto en:

- ✅ **Aplicar** — el autor lo aceptó y no toca canon cerrado.
- ❌ **Rechazado** — con el motivo, para no rediscutirlo en tres meses.
- ⚖️ **Decide el autor humano** — hay desacuerdo, o toca una decisión 📗 cerrada.

**Los ✅ tampoco se aplican solos.** Se aplican cuando el usuario aprueba, y ahí se registra en el
archivo del debate qué se aplicó y dónde.
