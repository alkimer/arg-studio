# ESTADO — qué está aprobado y qué se está discutiendo

> ⚙️ **Archivo generado por `scripts/validar.py`. No editar a mano.**

- **Versión vigente de la idea:** `gdd/ideas/idea_v06.md`
- **Última actualización del registro:** 2026-08-27

🟢 aprobado · 🟡 propuesto · 🔵 banco · ⚫ descartado o archivado

## Resumen

| Dominio | 🟢 | 🟡 | 🔵 | ⚫ | total |
|---|---|---|---|---|---|
| escenarios | 9 | 6 | 0 | 3 | 18 |
| personajes | 11 | 3 | 1 | 1 | 16 |
| items | 6 | 7 | 0 | 11 | 24 |
| puzzles | 5 | 14 | 0 | 6 | 25 |
| mapas | 1 | 2 | 0 | 0 | 3 |
| cinematicas | 0 | 2 | 0 | 0 | 2 |

## Escenarios

**🟢 Aprobado — la última versión aprobada**

- `esc_bar_27` — BAR 27 — el bar de los muertos a los 27 · *R2*
- `esc_casa_padres_cristian` — Casa de los papás de Cristian — Felipe Solá
- `esc_cementerio_felipe_sola` — Cementerio de Felipe Solá · *R6*
- `esc_felipe_sola_estacion_servicio` — Estación de servicio de Felipe Solá
- `esc_impacto_fm` — IMPACTO FM — la antena y el modelo
- `esc_la_sede` — La Sede — club de Felipe Solá · *R7*
- `esc_la_tapera` — La tapera de Palito
- `esc_morgue_penna` — Morgue del Hospital Penna · *R9*
- `esc_playon_penna` — Playón de servicio del Hospital Penna

**🟡 En discusión — estado actual según la última charla**

- `esc_calle_cielo` — Calle principal del cielo de las muertes prematuras · De Inicio.pdf. En el demo es cinemática; si se hace jugable, es un escenario más.
- `esc_hospital_penna` — Hospital Penna — terapia intensiva · Quedó fuera del demo cuando la apertura pasó a la morgue (R9). Se conserva para el juego completo.
- `esc_iglesia_lopez_lecube` — Iglesia de López Lecube — el portal · Órgano + tablilla de himnos como portal al BAR 27. Sin votar.
- `esc_sierra_ventana` — Sierra de la Ventana — el debut mundial
- `esc_teatro_municipal` — Teatro Municipal de Bahía Blanca
- `esc_uns` — Universidad Nacional del Sur

## Personajes

**🟢 Aprobado — la última versión aprobada**

- `npc_captador` — El captador del BAR 27 · *R3*
- `npc_chofer_ambulancia` — El chofer de la ambulancia
- `npc_el_cabeza` — El Cabeza — dueño de La Sede · *R7*
- `npc_juan_perez` — Juan Pérez — el cuerpo de la camilla de al lado
- `npc_kelin_duma` — Axel Kirchof / "Kelin Duma" · *R6*
- `npc_kurt` — Kurt
- `npc_maira` — Maira Menduca
- `npc_palito` — Palito — el REMEMORANTE
- `npc_pincho` — Pincho
- `npc_tocho` — Cristian Gutiérrez, "Tocho" · *R25*
- `npc_wip` — WIP — la planta de faso de Cristian

**🟡 En discusión — estado actual según la última charla**

- `npc_bajista` — (sin nombre) — bajista de La Babosa · 🔴 sin nombre. Rescate 2 del juego completo. R24/R25: FUNCIÓN NARRATIVA NUEVA — es el que le tira a Tocho la línea del Evento ('igual te vino bien, ya no te quedaban excusas para no subir a tocar'). Golpe bajo, no diagnóstico: el Evento fue un golpe para todos y el juego no valida la línea. Paga la envidia vieja (del que tenía la voz y no la gastaba) y es la única fricción de La Babosa que sobrevive a la amnesia. Va en el tercer acto, después de su rescate, cerca del tramo en que Tocho toca en vivo. Le tiene que costar decirlo: le teme al conflicto directo y nunca dice 'me equivoqué'.
- `npc_melo` — MELO — el asistente · Interfaz del modelo. Solo voz. Nace de la línea 1 de Inicio.pdf.
- `npc_quinto` — (sin definir) — 5º miembro de La Babosa · 🔴 vacío. Es un rescate entero del juego completo.

## Items

**🟢 Aprobado — la última versión aprobada**

- `item_etiqueta_cristian` — Etiqueta de óbito — CRISTIAN GUTIÉRREZ
- `item_la_babosa_banda` — la_babosa_banda
- `item_llaves_casa` — Llaves de la casa de los padres
- `item_mp3` — Reproductor MP3 de Cristian (también "el MP4": mismo aparato)
- `item_parlante1` — parlante1
- `item_servilleta` — Servilleta del BAR 27 — el diario de misión

**🟡 En discusión — estado actual según la última charla**

- `item_disco_la_babosa` — Disco de La Babosa con las letras impresas · El objeto con el que se coteja el epitafio.
- `item_gibson` — Gibson Les Paul de Tocho · Los instrumentos de Palito son de otros; esta es la suya.
- `item_material_babosa` — Material de La Babosa — pósters, fotos, créditos
- `item_pin_guitarra_electrica` — pin guitarra electrica · es el pin que viaja por el mapa. 2026-11-13 (autor): implementado en Unity: tras el video de la camilla, viaja por el mapa de Bahía Blanca a Felipe Solá (ViajeMapa, hijo de MainCamera en Morgue).
- `item_porro_encendedor_y_cogolo` — porro encendedor y cogolo
- `item_ropa_rockero` — Ropa de rockero — remeras del archivo de Palito · Acá pasa el cambio de voz de Tocho (R10).
- `item_tarjeta_memoria` — Tarjeta de memoria con temas de bandas · 2026-11-04, Bandas en el juego (gdd/bandas_en_el_juego.md). microSD o pendrive con los temas de una o varias bandas reales. Se encuentran en los escenarios como coleccionables: cada una es una misión secundaria y carga temas nuevos en item_mp3. Las bandas que se suman después del lanzamiento llegan como tarjetas nuevas. Ninguna tarjeta es necesaria para avanzar: los parlantes que bloquean tienen su tema garantizado en el reproductor (cero dead ends). 2026-11-05: MP3 y MP4 son el mismo aparato, así que las tarjetas cargan en item_mp3.

## Puzzles

**🟢 Aprobado — la última versión aprobada**

- `pz_el_traslado` — Subirse al viaje
- `pz_hacerse_cargo` — Hacerse cargo — hacerse pasar por Juan Pérez
- `pz_la_placa` — La placa de peso
- `pz_la_ropa` — La ropa — el bloqueante de apertura
- `pz_leer_la_planilla` — 8:10, Juan Pérez

**🟡 En discusión — estado actual según la última charla**

- `pz_el_apellido` — El pibe de los Kirchof
- `pz_el_golpe_ritmico` — La puerta que solo abre a tiempo
- `pz_el_portal` — Todavía no
- `pz_el_tablado` — Para qué es esa madera
- `pz_entrar_a_la_casa` — Entrar a la casa
- `pz_escapar_de_la_ambulancia` — Escapar de la ambulancia sin que el chofer lo vea · 2026-11-13 (autor): el chofer carga nafta y la ambulancia está parada. Hay que distraerlo para salir sin que lo vea. Los puzzles están a definir.
- `pz_la_camioneta` — La Kelin
- `pz_la_pared_secreta` — La pared secreta · 🟡 2026-11-05: se sacó item_mp4 de lo que otorga, porque MP3 y MP4 son el mismo aparato y Cristian lo tiene desde el arranque. Falta decidir qué entrega Palito en su lugar.
- `pz_la_prueba_de_palito` — ¿Y vos qué sabés de rock?
- `pz_la_tablatura` — El código es un riff
- `pz_la_tablilla` — Números que son música
- `pz_la_tumba_cuidada` — El único con flores
- `pz_los_camilleros` — ¿No vio pasar un óbito?
- `pz_prueba_de_kurt` — Completá la estrofa

## Mapas

**🟢 Aprobado — la última versión aprobada**

- `mapa_general` — Mapa general — Bahía Blanca y zona de influencia · *R12*

**🟡 En discusión — estado actual según la última charla**

- `mapa_bahia_blanca` — Mapa de Bahía Blanca · 🔴 Fuera del demo. Haría falta cuando entren el Teatro Municipal, la UNS y la oficina de Tocho.
- `mapa_felipe_sola` — Mapa de Felipe Solá · 🔴 Sin decidir si hace falta. Felipe Solá tiene cuatro escenarios (La Sede, la casa, el cementerio, IMPACTO FM): si moverse entre ellos necesita un mapa propio o se resuelve con salidas laterales, es una decisión de producción sin tomar.

## Cinematicas

**🟢 Aprobado — la última versión aprobada**

- *(nada aprobado todavía)*

**🟡 En discusión — estado actual según la última charla**

- `cin_intro` — Intro, parte 1: la mañana de Tocho y el piano · ~26 s, basado en docs/original/ARG-INTRO.pdf: despertador, espejo, desayuno, confiscación, el piano baja rodando la calle y choca a Cristian de atrás. Sin el hombre de la camisa de fuerza ni el "Oh oh" (decisión del autor, 2026-09-30). Sigue en cin_intro_cielo.
- `cin_intro_cielo` — Intro, parte 2: el cielo · ~40 s. Puerta del cielo ('HEAVEN OF PREMATURE DEATHS'), calle principal (Sena vs Villanova, Van Gogh sin verse), el BAR 27 apagado, Poe recitando, el palazo del captador y la bolsa. Sin diálogo generado: voces aparte. Viene de cin_intro.

## 🔥 Bloqueantes

1. 🎨 LA SEMILLA DE ESTILO no está elegida. La Guía de arte está COMPLETA y aprobada (Estilo visual V1), pero falta el `--sref`/`--seed` canónico, que es lo que hace que los 10 escenarios parezcan el mismo juego. La Guía de arte lo deja 'pendiente tras la primera exploración de la morgue'. ⚠️ Los 2 renders que hay en output/escenarios/esc_morgue_penna/ NO SIRVEN para elegirla: salieron del prompt v1, que pedía `soft outlines` y `--stylize 150`, contra lo que manda la Guía de arte. Tomar la semilla de ahí congelaría el estilo equivocado en los 10 escenarios.
2. Los cinco del BAR 27 son personas reales. Sin decisión sobre nombre y cara, no se puede producir su arte.
3. `gdd/historia_macro.md` completo sigue con los placeholders originales: el canon formal no existe, lo que hay es `idea_v06.md`.
4. Las dos interfaces de ritmo y melodía, por dentro: cuántos golpes, con qué se golpea, cómo se muestra el patrón a imitar. Bloquea 4 puzzles. Ya resuelto por R15/R16/R17: el punto de entrada es un verbo y la barra se convierte en el instrumento (modo Loom).
5. El defecto interno de Tocho.
