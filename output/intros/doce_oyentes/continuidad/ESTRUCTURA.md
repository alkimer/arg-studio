# INTRO-12 OYENTES · Mapa local

**Abrí esta carpeta como proyecto** para trabajar en la intro de La Babosa en ARG — A Rock Game, `doce_oyentes` (también «12 oyentes» o «propuesta A»). Los cuatro archivos de relevo se mantienen juntos en `/Users/marcoustarroz/PycharmProjects/arg-studio/output/intros/doce_oyentes/continuidad`. Los originales de producción conservan sus rutas.

| En esta raíz | Para qué sirve |
| --- | --- |
| `ESTRUCTURA.md` | Este mapa. Leelo primero. |
| `ESTADO_ACTUAL.md` | Última conversación, aprobaciones, descartes y siguiente acción. Leelo segundo. |
| `CLAUDE.md` y `AGENTS.md` | Protocolo idéntico para Claude Code y Antigravity. Aplicalo una sola vez por sesión. |

## Rutas de trabajo

Los nombres de la izquierda son abreviaturas de este mapa. Para usarlas en una terminal de esta Mac, ejecutá este bloque en la misma sesión.

```sh
INICIO="/Users/marcoustarroz/PycharmProjects/arg-studio/output/intros/doce_oyentes/continuidad"
REPO="/Users/marcoustarroz/PycharmProjects/arg-studio"
INTRO="$REPO/output/intros/doce_oyentes"
BLENDER="/Users/marcoustarroz/Documents/BlenderProjects"
MONTAJE="$BLENDER/intros/doce_oyentes"
EXPORTS="$BLENDER/exports/doce_oyentes"
UNITY="/Users/marcoustarroz/UnityProjects/ARG2026"
```

**02B aprobado el 18/12** · `revisiones/02B-Pub-y-telon-v07.mp4` (5 s) y `revisiones/02B-Ensayo-pub-telon-v07.mp4` (9 s con ensayo de referencia). Distribución aprobada. El pub I5B entra a 01:01,750 y corta a I6 a 01:03,750. La continuación con Jim está en 03B / I7.

## Producción dentro de `$INTRO`

| Ruta relativa | Contenido y uso |
| --- | --- |
| `seguimiento/Doce-Oyentes-Tablero-de-produccion-v01.md` | Paso activo, tareas, decisiones, referencias e historial. Empezá por «Para retomar». El HTML del mismo nombre es la vista para Marco. |
| `plan_produccion_07.md` | Borrador de trabajo. Secciones 03–05 identidad y arte, 06–08 planos, 09–10 diálogo EN/ES, 11 alternativas y sonido, 12–13 proveedores y costos, 14–15 ejecución y control. |
| `Doce-Oyentes-07-Planos.csv` | 28 planos. B = composición en Blender, I = video generado, G = captura de juego. Buscar por ID. Cuadros desde cero, salida excluida. Incluye tomas, intentos y costos. |
| `guion.md` | Traslado al Bar 27 aprobado y antecedentes de los cortes. Para el orden propuesto del 07 usá el plan y el CSV. |
| `README.md` | Índice, decisiones anteriores, montaje y mezcla. `plan_produccion_06.md` es histórico. `Doce-Oyentes-07-Plan.pdf` es anterior a las últimas decisiones de arte. |
| `BlenderProjects/intros/doce_oyentes/doce_oyentes - corte 06.blend` | Montaje completo vigente, en revisión. Tomas y mezcla en `media/corte06`. Generadores `scripts/mezcla06.py` y `scripts/montaje06.py`. |
| `revisiones/05-G5-G7-v01/05-G5-G7-v01.mp4` | G5, G6 y G7 aprobados el 19/12. 6 s. También por separado, con `ES.srt`. Generador `scripts/g5g7_05_v01.py`. |
| `revisiones/05-G4-v02/05-G4-Living-v02.mp4` | G4 aprobado el 19/12, tele apagada. 2 s. Generador `scripts/g4_05_v02.py`. |
| `revisiones/05-G3-G4-v01/05-G3-G4-Casa-v01.mp4` | G3 aprobado el 19/12, G4 v01 descartado. 4 s. También por separado. Generador `scripts/g3g4_05_v01.py`. |
| `revisiones/05-G2-v01/05-G2-Hackeo-v01.mp4` | G2 aprobado el 19/12. 8 s. Generador `scripts/g2_05_v01.py`. |
| `revisiones/05-G1-v01/05-G1-Camilla-v01.mp4` | G1 aprobado el 19/12. 3 s. Generador `scripts/g1_05_v01.py`. |
| `revisiones/04C-B13-v01/04C-B13-Cierre-v01.mp4` | B13 aprobado el 19/12. 1 s. Generador `scripts/b13_04c_v01.py`. |
| `revisiones/04C-B12-v01/04C-B12-Confesion-v01.mp4` | B12 aprobado el 19/12. 6 s. Generador `scripts/b12_04c_v01.py`. |
| `revisiones/04C-B11-v01/04C-B11-Afiche-v01.mp4` | B11 aprobado el 19/12. 4 s. Generador `scripts/b11_04c_v01.py`. |
| `revisiones/04C-B10-v01/04C-B10-Living-v01.mp4` | B10 aprobado el 19/12. 9 s. `04C-B10-con-voz-previa-v01.mp4` suma los 4 s de voz previos. Generador `scripts/b10_04c_v01.py`. |
| `revisiones/04B-B1-v02/04B-B1-Intercom-Despertar-v02.mp4` | B1 aprobado el 19/12, con corte a I1 v01. 45 s, el arranque completo hasta I4. Generador `scripts/b1_04b_v02.py`. |
| `revisiones/04B-B1-v01/04B-B1-Intercom-Despertar-v01.mp4` | B1 descartado por la sincronía de labios. Generador `scripts/b1_04b_v01.py`. |
| `revisiones/04B-I1-v01/04B-I1-Despertar-Cafe-v01.mp4` | I1 aprobado el 19/12, con corte a B2 v02. 35 s. Generador `scripts/i1_04b_v01.py`. |
| `revisiones/04B-B2-v02/04B-B2-Cafe-Canales-v02.mp4` | B2 con el café, aprobado el 19/12. Dibujo aprobado en `arte/B2/v02/`. Original de Google, prompt y consumo en la misma carpeta. `revisiones/04B-B2-v01/` quedó descartado. |
| `revisiones/04B-B3-v01/04B-B3-Canales-Piano-v01.mp4` | B3 aprobado el 19/12, con corte directo a B4 v01. 28 s. Generador `scripts/b3_04b_v01.py`. |
| `revisiones/04B-I2-v01/` | ⚫ I2 descartado por Marco. La toma de costado está de más. |
| `revisiones/04B-I4-v01/04B-I4-Poses-Morrison-v01.mp4` | Prueba de poses con Morrison, sin inserto. Cambio en el cuadro 100 de 144. |
| `arte/I4/v01/` | Poses 1 y 2 de Cristian en el bar, en revisión, e inserto de la púa v01 que no se usa. Incluye prompts y referencia del bar. Generador `scripts/i4_04b_v01.py`. |
| `revisiones/04A-Sincronia-v02/` | Versión aprobada el 18/12 de I5 y B8 con la banda a unos 95 BPM y voz natural. Ensayo de 4 s, prueba de 14,75 s y oferta de 32,75 s. Pista Janis-B8-natural-v02.wav y correspondencia de cuadros en `origen.json`. Montaje local con `scripts/sincronia_04a_v02.py`. |
| `revisiones/04A-Musica-v01/` | I5 v01B con «I don't look back». A desde 0,100 s y B desde 60,690 s. Cortes de 4, 13 y 31 s, pistas de 4 s y registro en `origen.json`. Reconstruir con `scripts/musica_i5_04a_v01.py` y el MP3 de Unity. |
| `revisiones/04A-Janis-v01/` | Antecedente acelerado descartado. Pista Janis-B8-v01.wav de 00:56 a 00:58, corte de 13 s, subtítulos y registro en `fuentes/origen.json`. Generador `scripts/janis_04a_v01.py`. |
| `revisiones/04A-Hendrix-v01/` | Voz de B7 aprobada. Usar Hendrix-B7-v01.wav desde 00:49. Pista de voz, cortes de 13 y 31 s, subtítulos y `fuentes/origen.json`. Montaje con `scripts/hendrix_04a_v01.py`. |
| `revisiones/04A-Morrison-v01/` | Oferta v01 aprobada. Usar Morrison-I4-v01.wav desde 00:43. Cortes de 11 y 31 s, pista de I4, subtítulos y registro en `fuentes/origen.json`. Montaje local con `scripts/morrison_04a_v01.py`. |
| `revisiones/04A-Jim-v01/Jim-A2.mp4` | I7 vigente de 4 s. J Thomas A2 y animación v04. |
| `revisiones/04A-Jim-A2/` | Pub de 9 s y oferta de 31 s con Jim A2, subtítulos y placas de 04A v02B. Generador `scripts/jim_04a_a2.py`. |
| `revisiones/04A-Jim-v01/Revision.md` | Dos rondas de tres voces para Jim, seis MP4 individuales, fuentes y registro. Reconstruir con `scripts/jim_04a_v01.py`. |
| `revisiones/04A-Oferta-v02B.mp4` y `revisiones/04A-Oferta-v02B/04A-Condicion-v02B.mp4` | B aprobada de 31 s y recorte de 13 s. Texto y separación de placas aprobados. Tres voces pendientes. Generador local `scripts/oferta_04a_v02b.py` a partir de v01A y v01B. |
| `revisiones/04A-Oferta-v01A.mp4` y `revisiones/04A-Oferta-v01B.mp4` | Pruebas de 31 s. A usa voces originales y B presenta las nuevas réplicas en pantalla. Ver `revisiones/04A-Oferta-v01/Revision.md` y `scripts/oferta_04a_v01.py`. |
| `revisiones/03B-I5-Ensayo-v01A.mp4` y `revisiones/03B-I5-Ensayo-v01B.mp4` | Para I5 usar B, montaje aprobado de 4 s con cortes a Jim y Cristian. A queda como referencia del plano general. |
| `revisiones/03B-I5-v01/Revision.md` | Fuente de 720p, prompt, registro y riff guía. Para reconstruir ambos MP4 desde la intro ejecutar `bash scripts/i5_03b_v01.sh`. |
| `revisiones/03B-Pub-tras-el-telon-v04.mp4` | Secuencia aprobada con I5B, I6 e I7 v04. Antecedente con voz A1. |
| `revisiones/03B-I7-Tras-el-telon-v04.mp4` | Referencia visual de I7 v04 con voz anterior A1. Para el montaje usar Jim-A2.mp4. |
| `arte/I7/v04/` | Planchas de Jim, Cristian y Frames con prompts. Base de v03. |
| `revisiones/03B-I7-v04/Banda-47f.mp4` | Contraplano de 47 cuadros. Ejecutar `node scripts/banda_03b_v04.js` y después `sh scripts/i7_03b_v04.sh` desde la carpeta de la intro. |
| `arte/I7/v03/03B-I7-Banda-tras-el-telon-v03.png` | Contraplano de los cuatro músicos en el pub. Referencia del montaje aprobado I7 v03B tras I6. |
| `revisiones/03B-Pub-tras-el-telon-v03A.mp4` | Antecedente descartado por cortar durante la pregunta. |
| `revisiones/03B-Pub-tras-el-telon-v03B.mp4` | Montaje aprobado por Marco el 18/12. Corte al terminar la pregunta. |
| `revisiones/03B-I7-v03/B/03B-I7-Tras-el-telon-v03B.mp4` | I7 aislado aprobado en montaje. 47 cuadros de banda y 49 de micrófono. |
| `revisiones/03B-I7-v03/` | I7 aislado de 4 s, mezcla, efectos y subtítulos de A y B. Generador `scripts/i7_03b_v03.py` con argumento A o B. |
| `revisiones/03B-Pub-telon-y-Jim-v02.mp4` | Antecedente de animación facial en el garaje. Ubicación descartada para I7. |
| `revisiones/03B-I7-Jim-y-microfono-v02.mp4` | 4 s con parpadeo y boca animados. Generador local `scripts/i7_03b_v02.js`. Reutiliza el audio y subtítulos de v01. |
| `arte/I7/v02/03B-I7-Jim-expresiones-v02.png` | Dibujos de ojos y boca para la reacción de Jim. |
| `revisiones/03B-Pub-telon-y-Jim-v01.mp4` | Prueba de 9 s con pub y telón v07 más I7 v01. Remate aprobado el 18/12. |
| `revisiones/03B-I7-Jim-y-microfono-v01.mp4` | I7 v01 de 4 s. Generador local `scripts/i7_03b_v01.py`. Mezcla, efecto y subtítulos en `revisiones/03B-I7-v01/`. |
| `arte/I7/v01/03B-I7-Jim-v01.png` | Reacción en el garaje, con baqueta en alto. Referencia de I7 v01. |
| `arte/I7/v01/03B-I7-Microfono-v01.png` | Micrófono solo y telón cerrado. Referencia de I7 v01. |
| `arte/ESC-GARAJE/v03/03B-Garaje-vacio-v03.png` | Garaje vacío de ensayo sobre el taller de Jim, con flyer de gira con fechas, poster ROCK AND ROLL, graffitis, botellas y colillas. Aprobado por Marco el 18/12 para 03B / I5. |
| `arte/ESC-GARAJE/banda-v01/03B-Garaje-banda-v01.png` | Encuadre de la banda completa ensayando en el garaje (`I5`) con Frames, Cristian, Jim, Axel, amplis, pedaleras, guitarras en soporte y pies de mic. Aprobado por Marco el 18/12. |
| `arte/ESC-GARAJE/v02/03B-Garaje-vacio-v02.png` | Antecedente de v03 sobre el taller de Jim, con botellas y colillas a escala real y posters gastados variados. |
| `arte/ESC-GARAJE/v01/03B-Garaje-vacio-v01.png` | ⚫ Descartado por botellas y ceniceros gigantes. |
| `arte/A-GIRA/v03/03A-Axel-bajo-v03.png` | Axel de espaldas y en tres cuartos posterior con torso desnudo, pantalones de cuero negro, pelo rubio y bajo de cuatro cuerdas. Hoja aprobada por Marco el 18/12 para I5. |
| `arte/A-GIRA/v02/03A-Axel-bajo-v02.png` | Antecedente con campera de jean oscura, jean lavado y pelo castaño oscuro ocultando el rostro. |
| `arte/A-GIRA/v01/03A-Axel-bajo-v01.png` | Primer intento. Se insinuaba el perfil en la segunda pose. |
| `arte/J-GIRA/v05/03A-Jim-bateria-jeans-claros-v05.png` | Jim con batería y jeans claros para I5 e I7. Cuenta, golpe y pausa. Hoja aprobada por Marco el 18/12. |
| `arte/J-GIRA/v04/03A-Jim-bateria-v04.png` | Jim con batería y jeans oscuros. Antecedente de v05. |
| `arte/J-GIRA/v03/03A-Jim-ojos-verdes-v03.png` | Retrato aprobado de Jim de gira con melena, afeitado y de ojos verdes. |
| `arte/J-GIRA/v02/03A-Jim-melena-afeitado-v02.png` | Retrato base de Jim de gira sin barba y más joven. |
| `arte/J-GIRA/v01/03A-Jim-gorra-rapado-y-melena-v01.png` | Comparación de Jim. Marco eligió la melena de la derecha para la gira. |
| `arte/F-GIRA/v02/03A-Frames-gira-v02.png` | Frames más joven, afeitado y con ojos avellana. Aprobado por Marco el 18/12. La muestra de color y la prueba v02a están en la misma carpeta. |
| `arte/F-GIRA/v01/03A-Frames-gira-v01.png` | Primera hoja de Frames de gira, conservada para comparar. |
| `arte/C-GIRA/v06/01C-Cristian-poses-anteojos-negros-v06.png` | Referencia de anteojos para el ensayo. |
| `arte/C-GIRA/01D/v02/01D-I5-Cristian-tocando-Strato-anteojos-v02.png` | Pose aprobada para el ensayo con anteojos. |
| `arte/C-GIRA/01D/v03/01D-I6-Cristian-panico-entre-bambalinas-v03.png` | Alternativa conservada. Marco eligió la frontal v02. |
| `arte/C-GIRA/01D/v02/01D-I6-Cristian-telon-entreabierto-sin-anteojos-v02.png` | I6 aprobado. Cristian espía sin anteojos desde atrás del telón. |
| `arte/C-GIRA/01D/v01/01D-I5-Cristian-entrada-ensayo-v01.png` | ⚫ I5 descartado por la púa en alto. |
| `arte/C-GIRA/01D/v01/01D-I6-Cristian-bloqueo-telon-v01.png` | ⚫ I6 descartado por repetir la púa en alto. |
| `arte/C-CINE/01B-Cristian-44-B2-frente-tres-cuartos-perfil-v01.png` | Hoja aprobada del presente. |
| `arte/C-GIRA/v05/01C-Cristian-rockero-poses-y-expresiones-v05.png` | Hoja aprobada de gira. Las carpetas v01 a v04 documentan pruebas anteriores. |
| `arte/C-GIRA/instrumentos/01C-Stratocaster-roja-y-Telecaster-negra-relic-v02.png` | Referencia de ambas guitarras. Strato arriba, Tele abajo. |
| `arte/C-GIRA/instrumentos/01C-Guitarra-Les-Paul-roja-y-pua-naranja-v01.png` | Solo antecedente de la púa. Descartar la guitarra de esta imagen. |
| `revisiones/02B-Pub-v07/` | Público enojado, chiflidos, botellas y lata. `scripts/pub_animado_02b_v07.sh` integra brazos, objetos y sonido. Originales y controles en Revision.md. |
| `revisiones/02B-Pub-v06/` | Toma del público mirando al escenario, prompt, consumo y revisión. Montaje en `scripts/pub_animado_02b_v06.sh`. |
| `revisiones/02B-Pub-v05/` | Nueva base de espaldas y prueba local en `scripts/publico_02b_v05.py` y `scripts/pub_animado_02b_v05.sh`. |
| `revisiones/02B-Pub-v04/` | Público animado. Base v03, prompt, original, consumo y Revision.md. `scripts/pub_animado_02b_v04.sh` usa ambos cortes v03. |
| `revisiones/02B-Pub-v03/` | Corrección de escala. `scripts/pub_escala_02b_v03.sh` usa los dos MP4 v02 y ambos dibujos del pub. |
| `revisiones/02B-Pub-v02/` | Ilustraciones, prompts y gritos. Cortes de prueba en `scripts/pub_02b_v02.py`. |
| `revisiones/02B-I6-v01/` | Original, trabajo, prompt y revisión. `scripts/piloto_02b_v01.sh` genera los dos cortes locales. |
| `revisiones/02A-Ensayo-y-telon-v02.mp4` | Prueba aprobada con silbidos, murmullo y silencio. Generador en `scripts/prueba_02a_v02.py`. |
| `revisiones/02A-Ensayo-y-telon-v01.mp4` | Antecedente con aplausos. Conservar como fuente de video de v02. Generador en `scripts/prueba_02a_v01.py`. |
| `revisiones/02A-Bar-A-v06.mp4` | Segundo ajuste del sello. Generador `scripts/sello_02a_v06.sh` desde v04. |
| `revisiones/02A-Bar-A-v05.mp4` | Sello más fuerte en B5. Generador `scripts/sello_02a_v05.sh` a partir de v04. |
| `revisiones/02A-Janis-v04/` | Respuesta de Janis y procedencia en origen.json. El script `scripts/janis_02a_v04.py` usa v03 y la toma Janis-policy.wav. |
| `revisiones/02A-Cristian-v03/` | Orus, audio convertido con Seed-VC y registro de la prueba. El script `scripts/cristian_02a_v03.py` usa el MP4 v02 para producir v03. |
| `revisiones/02A-Lectura-bar-v01/` | Pruebas A/B del trámite y del bar, notas de tiempos y voces guía. Generador en `scripts/lectura_bar_02a_v01.py`. |
| `revisiones/02A-Tiempos-del-guion-v01.md` | Medición parcial y propuestas de ajuste sin aprobar. |
| `revisiones/Doce-Oyentes-Maqueta-06.mp4` | Última maqueta completa. `scripts/maqueta06.py` documenta cómo se armó. |
| `scripts/` | Mezclas, montajes y revisiones históricas. `quitar_skip_05b.py` registra el cambio de 05 a 05b. Los scripts de reconstrucción pueden borrar el secuenciador. |

## Recursos compartidos dentro de `$REPO`

- **Prompts.** Primero abrí el archivo `<imagen>.png.prompt.json` junto al PNG y leé el campo `prompt`. El historial está en `gdd/prompts.json` y las asociaciones en `gdd/imagenes.json`. Buscá por nombre exacto de imagen. Registrá las nuevas generaciones con `scripts/prompts_registro.py`.
- **Púa aprobada.** `$REPO/output/items/item_pua_lababosa/item_pua_lababosa.png` es una copia idéntica de `$INTRO/arte/C-GIRA/instrumentos/01C-Pua-naranja-B-blanca-desgaste-leve-v05.png`. Usá `$INTRO/arte/C-GIRA/instrumentos/01C-Pua-naranja-B-La-Babosa-v03.png` para comparar la tinta original. En esa carpeta se conservan la del rayo v02 y la B negra v04 descartada. Para la versión histórica con rayo usá `$INTRO/arte/C-GIRA/instrumentos/01C-Pua-naranja-rayo-negro-v02.png`. El pin de ARG-Studio muestra una guitarra roja.
- **Arte y sonido.** `output/personajes/`, `output/escenarios/`, `output/items/`, `output/mapas/`, `output/ui/`, `output/canciones/` y `output/sonidos/`. Consultá `output/audio/voces.json` antes de tocar voces. Wipi está en `output/personajes/npc_wip/voz_pruebas/Wipi-Andre-teasing-B.mp3`.
- **Canon del juego.** Si afecta al juego, contrastá Unity y `gdd/DIALOGOS.md`, luego `gdd/historia_macro.md` y el paso a paso del tramo. Consultá `gdd/terminos_vetados.json`. Una propuesta del tráiler no cambia el canon.
- **Registro.** `output/intros/intros.json` identifica el montaje vigente. Antes de editar en el repositorio leé sus propias reglas `AGENTS.md`, `CLAUDE.md`, el manual `output/intros/README.md` y la ficha de esta intro.

## Montaje, capturas y entregas

| Ruta | Uso |
| --- | --- |
| `$MONTAJE/doce_oyentes - corte 05b.blend` | Escena `Edit` al preparar este mapa. Verificá la variante en el registro antes de editar. Leé también las reglas de BlenderProjects e intros. |
| `$MONTAJE/media/` | Medios propios, incluidos `corte03/` y `corte05/`. El plan prevé crear `media/corte07/` al producir. `$BLENDER/intro_media/` es compartida y de solo lectura. |
| `$UNITY/Assets/ARG2026/Scenes/` | Escenas para G1–G7. En `Visuals/` están los recursos por escena. Grabar desde Play. |
| `$EXPORTS/ARG intro doce_oyentes corte 05b_EN_subES_2026-12-16.mp4` | Export del 05b. Los nuevos exports llevan variante, idioma y fecha. Conservar cada versión. |

### Consultas de solo lectura desde la terminal

```sh
(cd "$REPO" && python3 scripts/intro.py info doce_oyentes)
(cd "$REPO" && /opt/anaconda3/bin/python3 scripts/tablero_intro_v01.py doce_oyentes --resumen)
```

Tras editar el tablero o CSV, regenerá el HTML con el segundo comando sin `--resumen`. Para modificar el montaje, creá una variante con `python3 scripts/intro.py variante doce_oyentes "nombre nuevo"` desde el repositorio. Esto cambia la variante vigente. Exportá con `python3 scripts/intro.py export doce_oyentes` solo cuando corresponda.

**Al cambiar de máquina**, trasladá también los originales y comprobá los enlaces. Al preparar este mapa, Git todavía no seguía `arte/`, `seguimiento/` ni `scripts/tablero_intro_v01.py` del repositorio. Un clon por sí solo puede quedar incompleto.
