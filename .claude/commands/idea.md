---
description: Anota una idea suelta en el inventario sin romper la conversación, o lista las ideas pendientes
argument-hint: [la idea, o vacío para listar las pendientes]
allowed-tools: Bash(date:*), Read, Edit, Grep
---

# /idea — inventario de ideas sueltas

Fichero: `gdd/ideas/inbox.md`

## Con argumentos → capturar

La idea es: **$ARGUMENTS**

1. Obtén la fecha real con `date +%F`. **Nunca la inventes ni uses una relativa.**
2. Añádela al final de la tabla de **Pendientes** de `gdd/ideas/inbox.md`, con el siguiente
   número correlativo. **No la clasifiques ni le pongas etiqueta**: eso se decide después, con
   el contexto delante.
3. **Escríbela con las palabras del usuario.** No la mejores, no la desarrolles, no la juzgues.
   Es un buzón, no una ronda de diálogo.
4. Responde en **una sola línea**: el número que le tocó y nada más. Si estabas en medio de otra
   cosa, sigue con ella inmediatamente.

**No abras debate sobre la idea.** Si es brillante o si contradice algo cerrado, no es el
momento: eso se resuelve en el triaje. La única excepción es que la idea sea incomprensible;
entonces pide una aclaración de una línea.

## Sin argumentos → listar y triar

1. Lee `gdd/ideas/inbox.md` y la versión vigente de `gdd/ideas/` (la de número más alto).
2. Lista **todas** las pendientes y di de cada una, en una línea, si hoy es **viable** (encaja
   con lo cerrado), **contradictoria** (choca con una decisión 🟢, y con cuál), **ya absorbida**
   (una versión la incorporó) o **duplicada** de otra del buzón.
3. Propón los movimientos, **esperando confirmación del usuario antes de mover nada**:
   - a **Implementadas**, indicando dónde quedó (versión, sección o fichero).
   - a **Descartadas**, con el motivo.
