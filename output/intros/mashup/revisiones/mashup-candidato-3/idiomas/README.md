# Candidato 3 · Idiomas

24/12/2026 · [Inglés · estándar](MASHUP-CANDIDATO-3-EN-v04.mp4) · [Español · subtitulada](MASHUP-CANDIDATO-3-ES-v06.mp4)

Marco eligió las placas A de afiche de recital. Futura Condensed ExtraBold, tinta gastada sobre fondo petróleo y naranja reservado para LIVE y EN VIVO.

Marco eligió el estilo 1 para los cuatro textos sobre gameplay. Se usan dos líneas en tinta crema sobre la escena, con la tipografía de la placa A y sin franja negra.

El mapa lleva REAL WORLD LOCATIONS en inglés y LOCACIONES REALES en español con el estilo 1, sin recuadro.

Usar siempre **#SAVETHEMUSIC** en ambos idiomas. En español conservar el afiche inicial con **COMING SOON** y los botones **SPEAK** y **READY** del intercomunicador. Conservar en inglés el zócalo original de la televisión «KELIN DUMA ANNOUNCES NEW SINGLE» en ambas versiones. Mantener los subtítulos de la narración.

La versión estándar es la inglesa, sin placas bilingües ni subtítulos en español. La edición en español conserva las voces en inglés con subtítulos en español y traduce las placas, las opciones de diálogo y la charla escrita con la banda.

Los nombres propios, los artistas y el título de la canción se conservan. Las traducciones de interfaz son de montaje. No cambian Unity ni Blender. La fuente bilingüe original se conserva como archivo de trabajo.

Se usaron tomas sin subtítulos del borrador 20, la toma del portón y capturas de póster y mapa. En el último plano de Wipi se repuso la franja bajo la cara desde un cuadro limpio. Se adaptó la gráfica del teléfono, el expediente, el reproductor, el mapa, el taller y el cierre. Algunos textos incidentales del decorado conservan su idioma original.

Las dos versiones se decodificaron completas. Ambas tienen 3424 cuadros a 24 fps, 1920 × 1080 y el mismo audio AAC que el candidato 3. Para reconstruir en una carpeta hermana vacía, copiar localizar.py y ejecutar con /opt/anaconda3/bin/python3 una vez con EN y otra con ES.

Para EN v02 y ES v04, ejecutar placas_a.py con /opt/anaconda3/bin/python3 tras generar las bases con localizar.py. Se reemplazan exclusivamente los cuadros 1474–1515, 2210–2275, 2918–3019 y 3020–3039, contando desde cero. Se verifican por hash los demás cuadros y el audio.

Para EN v03 y ES v05 ejecutar textos_1.py sobre EN v02 y ES v04. Solo cambian los cuadros 1046–1147, 1252–1473 y 1954–2049, contando desde cero. Se verifica el audio y el resto de los cuadros por hash.

Para EN v04 y ES v06 ejecutar mapa_1.py sobre EN v03 y ES v05. Se reemplaza el rótulo en los cuadros 1842–1895, con recodificación del plano hasta el cuadro 1953 inclusive.
