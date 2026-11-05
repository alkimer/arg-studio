# Bandas en el juego

> **Qué es.** La mecánica por la que bandas reales, de cualquier país, suenan en los parlantes del
> juego en lugar de Kelin Duma. Viene del buzón (idea #006) y la charla con el autor del
> 2026-11-04. El registro de bandas vive en la pestaña **Bandas** del visor (`gdd/bandas.json`,
> archivos en `output/bandas/<id>/`).

## Aprobado por el autor (2026-11-04)

- 📗 **Nombre de la mecánica:** "Bandas en el juego".
- 📗 **En cada escenario hay un parlante** pasando una canción de Kelin Duma. Cristian lo apaga y
  pone música real en su lugar.
- 📗 **Dos usos, según el parlante:**
  - **Misión secundaria:** sacar a Kelin y poner música de verdad, nada más.
  - **Hacer recordar:** la música real le devuelve algo a un NPC y **destraba un diálogo**.
- 📗 **Cada banda sube un QR** a su web o playlist, que aparece **en las paredes** del juego o **en
  el reproductor**, para que cualquiera llegue a la banda real.
- 📗 **Apartado propio en el visor** (`arg-studio` web, pestaña Bandas).
- 📗 **Las cuatro reglas de entrada:**
  1. **Licencia por escrito:** no exclusiva, para siempre dentro del juego, y que permita
     explícitamente que streamers y YouTubers la usen. Un tema con reclamos de Content ID mata la
     difusión del juego.
  2. **Solo música hecha por humanos.** Es la premisa del juego: si se descubre que un tema es
     generado, no entra.
  3. **Que no pese de más:** un catálogo base dentro del juego y el resto descargable.
  4. **Arrancar chico:** para la demo, 10 a 20 bandas de Bahía Blanca, con la convocatoria desde el
     devlog.

El visor hace cumplir las reglas 1 y 2: una banda no pasa a *aprobada* ni a *en el juego* sin
licencia firmada, música hecha por humanos y el mp3. Una banda *rechazada* lleva el motivo en notas.

## Piezas

| Pieza | Qué es | Dónde está |
|-------|--------|-----------|
| `item_mp3` | El reproductor de Cristian, desde el arranque: con el rayo saca a Kelin y pone música real | Registro, aprobado; funcionando en Unity |
| `item_mp4` | MP4 de Palito: aparato aparte, función por definir | Registro, ítem propuesto |
| `item_tarjeta_memoria` | microSD o pendrive con temas de bandas; coleccionable que carga temas nuevos en el MP4 | Registro, ítem propuesto |
| El parlante kelindumático | Objeto del escenario, un hotspot por escenario | Arte compartido en `output/bandas/parlante/` |
| Afiches con QR | Uno por banda, texturas en las paredes | Pendiente |
| El puntaje (Vúmetro u otro nombre) | Va en la interfaz, no en el inventario | Pendiente |

## Leyes de diseño que aplican

- **Cero dead ends:** todo parlante que bloquee el avance tiene una canción garantizada en el
  juego base. Ningún puzzle depende de una banda descargable.
- **Cero cronómetro:** cambiar la música nunca corre contra reloj.

## Abierto 🟡

- **Para qué sirve el MP4 de Palito.** Decidido por el autor el 2026-11-05: Cristian arranca con su MP3 y el
  MP4 es otro aparato, con función por definir. Tampoco está decidido si las tarjetas de memoria cargan temas
  en el MP3 o en el MP4.
- **El puntaje.** Nombre (Vúmetro, Decibeles de memoria, Amperaje…) y si se ve todo el tiempo o se
  descubre al final.
- **La canción correcta para cada NPC** según el género (tango, cumbia, punk…), como puzzle de
  elección.
- **Cómo se hackea cada parlante:** cable pelado, casete rebobinado con birome, wifi "kelin123".

## Plan de implementación

Las tareas viven en la pestaña **Bandas** del visor (`gdd/bandas_tareas.json`): ahí se tildan como
hechas, se editan y se comentan. No se copian acá para que no haya dos listas que se desfasen.

Primero va la **rebanada vertical**: un solo parlante en el demo con un tema de Kelin, una banda
real, el reproductor básico y el rayo, funcionando de punta a punta en Unity. Recién con eso
andando se multiplica a otros escenarios y se suman el puntaje, los QR y la carga de bandas.

## Banco de ideas de la charla 🔵 (sin aprobar)

La radio pirata contra IMPACTO FM con un dial de ciudades · ARG como *Alternate Reality Game*:
afiches #SAVETHEMUSIC con QR y afiches de shows reales como texturas · un riff de La Babosa en las
canciones de Kelin pasadas al revés (choca con R6: Axel *encontró* el modelo) · un hidden track al
estilo "Endless, Nameless" · playlists de Garchify ("Para concentrarte (vos no)") · letras de Kelin
con señales de IA · logros *Desenchufado*, *Apagaste a Kelin*, *Lado B*, *Bis* · créditos de la
resistencia con todas las bandas · recompensa de campaña "tu banda suena en un parlante de Bahía
Blanca".
