# Reconstrucción de Mashup

> **26/12/2026 · Limpieza pedida por Marco.** Se retiraron del disco los MP4 y las bases MOV de las maquetas v01–v13, de los candidatos 1 y 2, de los idiomas intermedios del candidato 3 y del tráiler v02. Sus recetas ya no se pueden verificar contra la entrega original. Se conservan Steam c4, tráiler v05, v04 y v03, el candidato 3 original EN/ES, `MASHUP-CANDIDATO-3.mp4`, `Base-v15.mov` y las capturas. Los MOV siguen en el historial de git (LFS).

25/12/2026. Las entregas se conservan donde fueron creadas. El registro de Intros indica el motor y las fuentes de cada exportación. El proyecto Blender borrador 20 es una fuente histórica, mientras que los candidatos posteriores tienen sus propios scripts.

## Versiones actuales

| Pieza | Motor | Última revisión | Fuente |
|---|---|---|---|
| Steam | FFmpeg | candidato 4 EN/ES, 75 s | Candidato 3 original localizado, **sin** las revisiones v02–v05 |
| Tráiler narrativo | FFmpeg | candidato 3 v05 EN/ES, 128,125 s | v03, reclamo mudo de la captura larga de Unity, mezcla ALAC v15 y voz G1 |
| Teaser | | candidato 1 | Montaje pendiente |
| Microtráiler | | candidato 1 | Montaje pendiente |

Ambos cortes están en revisión. El estado de aprobación se mantiene independiente de la versión más reciente.

## Reconstruir en una carpeta nueva

Ejecutar desde la raíz de arg-studio. El programa comprueba SHA-256 de los insumos, conserva los originales, reconstruye en una carpeta hermana temporal y compara SHA-256 de todos los resultados. Si un resultado difiere, se conserva en el destino y se informa el fallo. No se borran ni sustituyen originales. El destino debe ser nuevo.

```sh
/opt/anaconda3/bin/python3 scripts/reproducir_intro.py
/opt/anaconda3/bin/python3 scripts/reproducir_intro.py trailer-candidato-3-v05 --solo-verificar
/opt/anaconda3/bin/python3 scripts/reproducir_intro.py trailer-candidato-3-v05 --destino /tmp/mashup-v05-reconstruido
/opt/anaconda3/bin/python3 scripts/reproducir_intro.py steam-candidato-4 --destino /tmp/steam-c4-reconstruido
```

Para las revisiones v02, v03 y v04, usar el ID correspondiente en el mismo comando.

[Manifiesto de reconstrucción](reproduccion.json) · rutas, tamaño y SHA-256 de entregas e insumos, dependencias de scripts, comandos, versiones de Python/FFmpeg/Pillow/NumPy/OpenCV. Los insumos están distribuidos entre arg-studio, Unity y BlenderProjects. Conservarlos o respaldarlos antes de mover archivos, actualizar la canción, cambiar fuentes o editar una captura. Los hashes permiten detectar cambios; no sustituyen una copia de seguridad.

## Cadena de montaje

| Revisión | Script principal | Base o insumo clave |
|---|---|---|
| Candidato 3 original EN/ES | localizar.py, placas_a.py, textos_1.py y mapa de estilo 1 | Candidato 3 bilingüe, capturas y borrador 20. Ver los pasos en revisiones/mashup-candidato-3/idiomas/README.md. Las copias trailer-candidato-3.mp4 y trailer-candidato-3-ES.mp4 son EN v04 / ES v06. |
| v02 | montaje_v02.py | EN/ES originales y captura ray-v03.mp4, eliminación de selección MP3 |
| v03 | montaje_v03.py | v02, pregunta de Cristian en el taller |
| v04 | montaje_v04.py | v03, omisión de la estación |
| v05 | montaje_v05.py | v03, omisión de estación y nueva toma de Wipi hablando sin voz con texto |
| Steam | montaje.py y montaje_es.py | EN/ES originales, son_B1.wav, fuente Arial Bold |

Para las primeras maquetas v01–v13 y candidatos 1–3, el registro conserva cada MP4 histórico y el script de montaje de su carpeta. Consultar el README/Montaje/Tiempos de esa versión antes de ejecutar. Las bases intermedias MOV deben conservarse. Algunos scripts antiguos sobrescriben archivos de salida o tienen dependencias de otras carpetas, por lo que requieren una copia de trabajo con la estructura de rutas original. No se certificó todavía la reconstrucción byte por byte de todas las maquetas históricas. Las exportaciones de Blender se reconstruyen eligiendo su variante original en la pestaña Intros y conservando sus medios asociados. El render puede variar con la versión del motor.

## Verificación realizada

La v05 se reconstruyó en una carpeta temporal el 25/12/2026. Los dos tráilers y los dos fragmentos de prueba coincidieron byte por byte (SHA-256) con los originales. No se modificaron las entregas.

Steam candidato 4 también se reconstruyó en ambos idiomas el 25/12/2026 con coincidencia SHA-256 exacta.

Las revisiones v02, v03 y v04 también pasaron la reconstrucción SHA-256 exacta en ambos idiomas y en el fragmento v04. En total se comprobaron 13 MP4. El comando admite además las maquetas v01–v13, candidatos 1–3 y las etapas de placas, textos y mapa de las localizaciones del candidato 3 a partir de las bases MOV conservadas. Estas últimas recetas se registraron pero todavía no se certificaron por reconstrucción independiente.

Las primeras exportaciones de la localización española (base, v02 y v03) conservan los MP4 y el script de localización más reciente. No se dispone de una copia certificada de cada estado intermedio de ese script. Para ellas la referencia exacta es el MP4 original; no afirmar que el script actual las reconstruye exactamente.
