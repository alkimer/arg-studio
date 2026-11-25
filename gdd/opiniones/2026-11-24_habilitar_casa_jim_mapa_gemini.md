# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | sí (`.claude/gemini_biblia.md`) |
| **Fecha** | 2026-11-24 |
| **Contexto enviado** | gdd/walkthroughs/felipe_sola_gasoil_walkthrough_completo.md gdd/personajes/npc_jim.md gdd/personajes/npc_frames.md |

## Pregunta

## ALCANCE DE ESTE ENCARGO
- **En alcance:** esc_casa_jim_exterior (lo de Jim, Felipe Solá) y SU HABILITACIÓN COMO DESTINO en el mapa del pueblo de Felipe Solá. Personajes npc_jim, npc_frames, npc_wipi. Puzzles que tocan: pz_el_control_de_la_mesa, pz_la_llamada_falsa. Destinos del mapa ya existentes: casa de los padres de Cristian (frente/interior) y la estación de servicio (esc_felipe_sola_estacion_servicio).
- **Fuera de alcance:** todo lo demás del juego (no rediseñes los puzzles de la bomba ni de la llamada, ya están aprobados).
- **Ya descartado, NO lo propongas:** pz_el_muerto_que_habla (fantasma de Wipi en la puerta trasera; el autor eligió la llamada falsa); npc_maira (la batería pasó a Jim); npc_quinto (La Babosa son 4, 2 rescates: Frames y Jim); esc_ambulancia jugable (el viaje es un video del mapa); que el pueblo sepa que Cristian murió (rompe Felipe Solá).
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de historia_macro.md, y las leyes de diseño — cero cronómetro, cero muertes, cero dead ends. Además: TODO puzzle necesita motivación lógica y deducible, y SIEMPRE hay que dar pistas de todo (nunca hacer adivinar).

## LA PREGUNTA
¿En qué momento exacto del recorrido de Felipe Solá conviene que "Lo de Jim" aparezca como destino en el mapa del pueblo, y por qué?

Hoy el walkthrough dice: "Lo de Jim se puede habilitar cuando Wipi lo nombra (paso 18: '¿Quién puede tener una bomba?' → 'Preguntale a Jim. Si lo venden por internet, lo compró'). Si el diseño del mapa deja entrar desde el comienzo, también se aceptan las visitas anticipadas."

Evaluá estas opciones y elegí UNA (o una combinación justificada):
A) Desde el comienzo: Cristian es del pueblo y lo de Jim es donde siempre se juntaban los amigos; Jim es el baterista de su banda.
B) Cuando Wipi habla de instrumentos/la tapera (paso 5) o al subirse Wipi al inventario: la misión de la servilleta es recuperar la banda, y Jim y Frames son de La Babosa.
C) Paso 18 (actual): cuando Wipi lo nombra por la bomba.
D) Otra que propongas.

Para la que elijas respondé concretamente:
1. Qué sabe el jugador en ese momento y qué motivo tiene Cristian para ir (en sus palabras).
2. Qué pasa si el jugador llega a lo de Jim ANTES de necesitar la bomba: ¿qué opciones de diálogo deben estar bloqueadas para que Cristian no pida una bomba que todavía no necesita? ¿Ver la bomba bajo la pata antes de tiempo sirve como pista plantada o arruina el puzzle?
3. Riesgo de que el jugador deambule sin rumbo o rompa la secuencia (p. ej. canjear el control antes de saber para qué), y cómo evitarlo sin dead ends.
4. La línea exacta (o dos) que dispara la habilitación en el mapa, con el tono del juego.
Sé breve: máximo 400 palabras.

## Respuesta

Mi recomendación es la **Opción B: habilitar lo de Jim en el Paso 6 (al agarrar a Wipi)**.

**¿Por qué fallan A y C?**
- **La A falla por foco:** al llegar, Cristian viene con la urgencia de la servilleta ("buscá a Wipi en lo de tus viejos"). Si abrís el mapa de entrada, el jugador se dispersa visitando amigos o la estación sin haber hablado con su guía.
- **La C falla por verosimilitud y diseño:** es absurdo que Cristian "descubra" dónde vive su propio baterista y mejor amigo recién cuando necesita una bomba. Además, que la solución aparezca mágicamente en el mapa justo al encontrar el problema se siente artificial y te priva de plantar las pistas antes.

---

### 1. Qué sabe el jugador y motivo de Cristian
El jugador acaba de hablar con Wipi: sabe que los instrumentos están en López Lecube y que el Evento borró la memoria musical del pueblo, pero todavía tiene el objetivo macro de rearmar La Babosa. Al sumar a Wipi al inventario, el pueblo se abre.
- **Motivo de Cristian:** *"Vamos a ver cómo andan Jim y Frames. Si vamos a rearmar La Babosa, necesito saber si el Evento también los dejó tarados."*

### 2. Visita anticipada: bloqueos y la bomba como pista
Ver la bomba y el teléfono público antes de necesitarlos **no arruina nada; al contrario, es excelente diseño Point & Click**. Planta los objetos en la cabeza del jugador para que, al ver el tanque en la estación, haga el "¡Ajá!" solo (y el Paso 18 de Wipi queda solo como pista de respaldo para distraídos).
- **Diálogo disponible:** al mirar la bomba, se habilita la charla inocente: *"¿Eso no es una bomba?" → "La compré para una pecera" / "Tengo mesa"*.
- **Diálogo bloqueado:** queda oculta la línea *"Necesito la bomba para llenar el bidón"* (y la respuesta de Jim pidiendo una calza) hasta que Cristian haya mirado el tanque de la ambulancia (Paso 17). Si intenta `Agarrar` la bomba sin motivo: *"Mejor no les tiro el mate si no la necesito"*.

### 3. Riesgo de romper la secuencia o deambular
El flujo está naturalmente protegido: el jugador no puede conseguir el control remoto hasta resolver el puzzle del tango en la casa.
¿Qué pasa si resuelve el tango, agarra el control y va a lo de Jim *antes* de pisar la estación? Si intenta `Usar` el control con la pata de la mesa sin haber activado la necesidad del gasoil, Cristian lo frena: *"Calzaría justo, pero no les voy a andar cambiando las patas de la mesa gratis"*. Cero dead ends, secuencia intacta y motivación lógica asegurada.

### 4. Líneas que disparan la habilitación (Paso 6, tras agarrar a Wipi)
> **Cristian** — Che, ¿y Jim y Frames? ¿Todavía se juntan en lo de Jim?
>
> **Wipi** — Firme con el mate en la vereda. Pero ni les hables de La Babosa: están a puro Kelin Duma. *(Se habilita "Lo de Jim" en el mapa).*
