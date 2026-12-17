---
name: continuar-intro
description: Retoma una intro del juego donde la dejó la última IA. Lista las intros con carpeta de continuidad, el autor elige una y se sigue desde su ESTADO_ACTUAL.md. Usar cuando el autor escribe /continuar-intro o pide retomar o seguir una intro (12 oyentes, doce oyentes).
argument-hint: "[nombre de la intro, o vacío para elegir de la lista]"
---

# /continuar-intro: relevo entre IAs

Varias IAs trabajan por turnos en la misma intro y se pasan la posta por archivos. Pedido: $ARGUMENTS

## 1. Elegir la intro

Desde la raíz del repo, listá las que tienen continuidad:

```sh
grep -HE '^(Fecha y hora|IA anterior|Foco actual|Próximo paso inmediato):' output/intros/*/continuidad/ESTADO_ACTUAL.md
```

La carpeta que sigue a `output/intros/` es el `<id>`. El nombre y los alias están en `output/intros/intros.json`.

- **Sin argumento:** mostrá una lista numerada (nombre, última IA, fecha, foco) y preguntá cuál. Esperá la respuesta, aunque haya una sola.
- **Con argumento:** buscalo por id, nombre o alias y pasá directo al paso 2. Si no coincide con ninguna, mostrá la lista.
- Una intro del registro sin carpeta `continuidad/` no se lista. Si el autor la pide, decile que le falta y ofrecé crearla. No inventes su estado.

## 2. Retomar

La fuente de verdad es `output/intros/<id>/continuidad/`.

1. Leé en silencio `ESTRUCTURA.md` (qué hay en cada directorio) y después `ESTADO_ACTUAL.md` (el progreso). Leé también el `CLAUDE.md` de esa carpeta, que es el protocolo completo de esa intro. No escanees carpetas a ciegas.
2. Respondé **solo** esta línea, con los valores reales del estado:

   > Veo que tu última charla fue con **[IA anterior]** el **[Fecha y hora]** sobre **[Foco actual]**. ¿Querés retomar desde **[Próximo paso inmediato]**?

3. Esperá la respuesta. No empieces a producir por tu cuenta. Si falta un dato, decí cuál, sin inventarlo.

## 3. Mientras se trabaja

- Si tu memoria del chat contradice `ESTADO_ACTUAL.md`, **manda el archivo**.
- No vuelvas a proponer nada que figure como descartado ni reescribas lo aprobado, salvo indicación expresa del autor. Solo el autor aprueba.
- Abrí únicamente los archivos del paso activo, ubicándolos con `ESTRUCTURA.md`. Trabajá solo sobre la intro elegida.

## 4. Guardar el estado

Reescribí `output/intros/<id>/continuidad/ESTADO_ACTUAL.md` cuando:

1. Se cierre una decisión importante, aunque la charla siga.
2. El autor escriba «guardá estado», «pausa», «cambio de IA» o «cerrá» (sin importar mayúsculas ni tildes).
3. Detectes que el contexto está cerca del límite: frená, guardá y avisale.

Cómo:

1. **Releé el archivo justo antes de escribir.** Otra IA pudo cambiarlo: si la fecha no es la que leíste, incorporá sus cambios y avisá.
2. Sacá la hora del sistema con `date '+%Y-%m-%d %H:%M:%S %z'`.
3. Mantené estos cuatro campos, en este orden y uno por línea, porque de ahí salen la lista y la línea de inicio:

   ```text
   Fecha y hora: AAAA-MM-DD HH:MM:SS ±HHMM
   IA anterior: Claude Code
   Foco actual: frase breve que encaje después de «sobre»
   Próximo paso inmediato: paso concreto que encaje después de «desde»
   ```

4. En el cuerpo, conservá las decisiones aprobadas y los descartes con su motivo, y actualizá borrador vigente con rutas, pendientes y bloqueos. Separá las propuestas de lo aprobado.
5. Seguí lo que pida el protocolo de la intro sobre tablero y planos. Lo que quede sin sincronizar se anota en el estado. Si cambiaron rutas, actualizá `ESTRUCTURA.md`.
6. Verificá lo escrito y confirmá en una línea. Ante «pausa», «cambio de IA» o «cerrá», detenete ahí.
