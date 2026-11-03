# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-3.6-flash` |
| **Fecha** | 2026-11-01 |
| **Contexto enviado** | gdd/debates/2026-11-01_intro_clip_mision.md |

## Pregunta

## ALCANCE DE ESTE ENCARGO
- **En alcance:** cin_intro_cielo, solo el clip nuevo de la misión entre CLIP_3 y CLIP-4 (diálogo en inglés de Hendrix, Janis Joplin y Morrison en subjetiva de Cristian/npc_tocho).
- **Fuera de alcance:** todo lo demás del juego y del video (placas, storyboard, puzzles de la morgue).
- **Ya descartado, NO lo propongas:** la versión C del diálogo (Morrison: 'Averiguá qué desató el Evento', Cristian recordando 'La Babosa… el rock…'): se cayó porque el autor eligió la versión clásica con el chiste del zurdo. La alternativa 1 ('Bienvenido de vuelta, querido. Lástima que estés muerto.' / 'Salvá la música.' dicho por Janis): reemplazada. No cambies las líneas de los clips 1 a 4 existentes salvo mover 'And what if I say no?'.
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de historia_macro.md, y las leyes de diseño — cero cronómetro, cero muertes, cero dead ends. Todo lo que va en pantalla es inglés americano. Tono ácido, rockero, irreverente, estilo Monkey Island / Sam & Max / Full Throttle. Se dice 'la música real', no solo 'el rock'.

PREGUNTA: Es el video de fundraising de la intro (2:32). El archivo adjunto tiene tres propuestas (A, B, C) del clip nuevo donde los músicos le explican la misión a Cristian. Contestá concreto:
1. ¿Cuál de las tres comunica la misión completa (banda La Babosa, canción, radio de Kelin Duma 24h, antena del Evento, pasar la canción para que recuerden la música real, morgue + mapa + MP3 + instrucciones) en UN visionado, sin perder ritmo ni gracia? Rankeá las tres con un motivo de una línea cada una.
2. ¿Hay algún dato de la misión que alguna se olvide o deje confuso?
3. Para la que elijas: ¿qué líneas en inglés reescribirías para que suenen más naturales y más graciosas, sin pasar de ~3 palabras por segundo en clips de 8 s? Dame las líneas finales.
4. ¿El remate 'And what if I say no?' → 'There's a heaven for office workers. You'll love it.' sigue funcionando después del clip nuevo?

## Respuesta

Acá va mi evaluación de diseño para el clip nuevo.

---

### 1. Ranking de las propuestas

1. **Propuesta B ("El poeta y el traductor") — GANADORA:** Es la única con el ritmo cómico correcto estilo LucasArts. El contraste entre la solemnidad absurda de Morrison y la traducción seca de Hendrix es comedia de diálogo pura. Se sostiene sola.
2. **Propuesta A ("La lista de mandados"):** Comunica impecable pero es un infodump plano. Parece un tutorial de juego moderno, no una escena de *Monkey Island*.
3. **Propuesta C ("La madrina"):** No funciona. Traba la exposición metiendo un dato de lore no verificado (*"We haven't spoken in years"*) que te obliga a explicar un conflicto secundario antes de plantear la misión principal.

---

### 2. Datos faltantes o confusos

* **En B y C falta el "para qué":** Se olvidan de explicitar la consecuencia directa de transmitir el tema (que la gente **recuerde** la música real). Te dicen qué hacer (romper antena, pasar tema), pero no qué genera en el mundo. Hay que ajustar la línea de Hendrix para cerrarlo.
* **En C hay ruido de lore:** Afirma que La Babosa está peleada. Si el juego todavía no estableció esa premisa en el canon, te comprás un problema gratis.

---

### 3. Reescritura de líneas (Sobre Propuesta B)

Ajusté las líneas para incluir la consecuencia ("hacerlos recordar"), usar "real music" (regla de Constitución) y mantener la densidad por debajo de las 3 palabras por segundo (~24 palabras máx por clip de 8s).

#### `CLIP-3B` (17 palabras Total / ~2.1 wps)
* **Morrison:** *Reunite the lost tribe! Forge a hymn of fire!* (9 palabras)
* **Hendrix:** *Get La Babosa back together. Record real music.* (8 palabras)

#### `CLIP-3C` (23 palabras Total / ~2.8 wps)
* **Morrison:** *Storm the tower of the plastic prophet! Topple the spire!* (10 palabras)
* **Hendrix:** *Kelin Duma's radio. Break the antenna, play your song. Make them remember.* (13 palabras)

#### `CLIP-3D` (19 palabras Total / ~2.3 wps)
* **Janis:** *Don't panic, sugar. You'll wake up in a morgue. Map, MP3, instructions included.* (13 palabras)
* **Cristian (off):** *And what if I say no?* (6 palabras)

---

### 4. ¿Sigue funcionando el remate hacia CLIP-4?

**Sí, y funciona MEJOR que antes.**

Antes, Cristian decía *"And what if I say no?"* apenas le ofrecían devolverle la vida. Ahora lo dice **después** de que le encajan una lista de tareas demencial (juntar la banda, grabar, asaltar una radio, romper una antena y despertarse en una morgue). 

Que pregunte "¿Y si digo que no?" justo después del combo de la morgue y las instrucciones le da a su línea un peso cómico de resignación perfecto. El remate de Hendrix (*"There's a heaven for office workers. You'll love it."*) entra con el doble de fuerza porque la alternativa a hacer todo ese trabajo es el infierno de la rutina corporativa.
