# Revisión de diálogos implementados — tramo Felipe Solá 🟡

> 2026-11-26. Volcado de los 460 diálogos de las escenas y assets de Unity, cruzado con
> `gdd/walkthroughs/felipe_sola_gasoil_paso_a_paso.md`. Segunda opinión de Gemini en
> `gdd/opiniones/2026-11-26_revision_dialogos_felipe_sola_gemini.md`. Nada de esto es canon hasta que
> lo apruebe el autor.

## Inconsistencias (para corregir)

| # | Dónde | Problema | Propuesta |
|---|-------|----------|-----------|
| 1 | Wipi: Agarrar | Cristian dice «¿Kelin qué?» pero ya vio a Kelin en la tele y le dijo a Papá «Kelin Duma te pasó, pa». | «¿Kelin Duma? ¿El de la tele de papá? Cuando pase por ahí los despierto de una cachetada.» |
| 2 | Opción Jim: La Babosa | «¿Kelin Duma? ¿Vos? ¿El de los Guns N' Roses?» — Cristian ya sabe quién es. | «¿Kelin Duma? ¿Ustedes también? ¿Ese que canta con autotune?» |
| 3 | Wipi: Agarrar | «¿…haciendo guardia con el mate en la vereda de Jim?» — están adentro, en el taller. | «…en el taller de Jim?» |
| 4 | Opción: tango del caballo | Cristian dice «Un tango. Gardel.» antes de que nadie nombre a Gardel. | «Un tango, pa. Uno de un caballo.» |
| 5 | Opción: tango del caballo | Las líneas de Wipi («¡Esa! Esa dijo Palito», «Tenía un pendrive en ese cajón») las dice la Wipi de la maceta, oculta si ya la recogió. | Que hable la Wipi de pantalla (voz HUD) cuando ya la recogió. |
| 6 | Opción Jim: moto / prestame la moto | Jim dice «Usada» y en la otra Cristian pregunta «¿No era nueva?». | «¿Y esa moto tan linda?» — «De pinta. Vino rota. Por eso estaba en oferta.» |
| 7 | Bomba: Examinar + Examinar_bomba | «la bomba de succión de la pecera de Jim» — el chiste es que no tiene pecera. | «Una bomba de pecera. Qué hace en lo de Jim, que no tiene pecera, es un misterio.» |
| 8 | Wipi: Agarrar [15] | «Antes de meterlo en el bolsillo…» — Wipi ya no va al bolsillo. | «Antes de llevármelo de gira, charlemos.» |
| 9 | Tele: rebota el rayo / Tele: Usar reproductor | «El rayo rebota en la tele» — el MP3 no tira rayos. | «La tele no tiene dónde enchufarlo. El parlante de papá, en cambio…» |
| 10 | Teléfono público: Mirar | La pista de la «repisa azul… esperando que alguien apoye algo» era para dejar a Wipi: hoy apunta a nada. | Depende del rediseño del paso 40. |
| 11 | Celular | Cristian tiene celular y usa un teléfono público. Nadie dice que está muerto. | Examinar/Usar celular: «Murió en la morgue y no resucitó como yo. Pisapapeles con pantalla.» |
| 12 | Wipi (3 veces) | «Ya me dejaste una vez» se repite en Hablar, Agarrar y la puerta. | Puerta: «¡Ey! ¿Te vas sin mí? No me dejes solo con Kelin, hermano.» · Agarrar: «¡Por fin! Años mirando la pared desde esta maceta. Necesito calle.» |
| 13 | Restos | `Usar_wipi`, `Examinar_wipi` y `WipiHUD_Hablar` quedaron sin uso. | Borrarlos. |

Descartado de la opinión de Gemini: cambiar el Examinar de la pata (el autor pidió que diga siempre lo
mismo) · que la puerta de la casa no tiene la llave (sí la tiene: «Puerta: Usar Llaves») · que
`Usar_wipi` tiene código de la morgue (leyó mal el volcado).

## Paso 40 — tres rediseños para sostener la llamada falsa

1. **El MP3 como música de espera.** Cristian llama, dice «lo paso con despacho, aguarde» y apoya el MP3 con los tangos sonando en la repisa, junto al tubo. Pista: el chofer se queja de que la música de espera de La Reserva lo tuvo veinte minutos colgado. Usa un ítem que ya existe y le da sentido a la repisa.
2. **Frames atiende.** Frames, el más educado del pueblo, sostiene la llamada pidiendo disculpas. Usa un personaje, pero exige que Frames, que está "lavado", colabore.
3. **Un contestador roto de Jim**, comprado por internet, que repite «su llamada es muy importante». Agrega un ítem nuevo.

## Respuesta del autor (2026-11-26) — aplicada

Aprobados y aplicados en Unity: 1, 2 (se sacaron las líneas), 3 (*«¿Siguen juntándose en lo de Jim a escuchar The Doors?»* / *«Ahora se juntan a escuchar a Kelin»*), 4, 5, 6 (moto), 7 (pecera fuera), 8 (bolsillo fuera), 11 (celular con pantalla rota por el piano), 12 (variantes con frases de rock). **9 (el rayo) se queda: el MP3 tira rayos.** Los restos sin uso no se tocaron.

Decisiones: la llamada la sostiene **Wipi hablando con el chofer**; el radiograbador está roto y Jim no lo arregla por ahora (sin resistencia); el pasillo queda sin función por ahora.
