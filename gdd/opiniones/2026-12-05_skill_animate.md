# 🟡 Propuesta de /animate para La Babosa

## Entrada en Claude Code

Skill de proyecto en `.claude/skills/animate/SKILL.md`. Una pregunta por turno, en español. Aceptar personaje, acción, dirección, escena o síntoma en el comando y aprovechar lo ya dicho. Leer solo la ficha, los assets, las lecciones y las recetas pertinentes. Usar el registro de animaciones existente. Las opciones principales son crear, mejorar o diagnosticar. Ejemplos de entrada:

- `/animate` → preguntar por el personaje y buscar sus alias.
- `/animate Pincho` → ofrecer la pose sentada y el turnaround disponible, o aceptar otra imagen.
- `/animate revisar Cristian Walk_D morgue` → localizar primero el clip que realmente reproduce Unity.

Mostrar la descripción vigente con su fuente y distinguir una corrección de toma de una modificación aprobada de ficha. Identificar el estado visual, la cámara, la pose inicial y la pose al terminar. La revisión de una toma existente puede empezar con su reproducción.

## Decisiones de animación

| Acción | Decisión del autor | Comprobación |
|---|---|---|
| Caminar | Una o varias de N, NE, E, SE, S, SO, O, NO, respecto de la pantalla. Traducir una actitud en zancada, cadencia, postura y balanceo. | Dos pasos en el lugar, continuidad del ciclo, contacto de cada pie en movimiento en Unity. |
| Idle y diálogo | Pose de reposo, gesto persistente u ocasional, qué mueve al hablar y cómo vuelve al silencio. | Transiciones al hablar y callarse desde cada postura permitida. |
| Recoger o interactuar | Objeto, altura, mano, cuadro de contacto y destino del objeto. | Mano y objeto coinciden en la escena en el momento de la interacción. |
| Acción libre | Qué la dispara, qué se ve y cómo termina. | Reproducir la entrada y salida desde los estados reales del personaje. |

## Recetas visuales y costo

Para turnaround, especificar una fila, vistas enumeradas con orientación de pantalla, escala y base comunes, margen, pose de construcción y fondo de extracción. Para una animación, seleccionar la vista individual o la pose integrada en escena. Conservar asimetrías, contorno y paleta. Elegir alpha o un fondo plano que contraste con el personaje. Revisar halos y recorte a tamaño de juego.

En imagen a video, describir movimiento, apoyos, ritmo, cámara y estado final. Si el modelo acepta ambos extremos, usar imágenes aprobadas para la transición. Guardar el prompt exacto mediante el registro de prompts y asociar modelo, referencia e intento. Reusar la referencia aprobada. Al iterar, cambiar una variable y registrar el motivo.

Consultar capacidades reales de la conexión (generación, modo de referencia, consulta de saldo), modelo, fecha y fuente de precios. Aceptar tablas pegadas por el autor, normalizar duración, resolución, unidad de cobro y moneda. Mostrar saldo consultado o desconocido y estimación por intento. Admitir generación manual con importación del resultado. Respetar el presupuesto acordado incluidos reintentos. Comparar costo por toma aceptada cuando haya historial.

## Pilotos

1. Pincho. Usar como referencia candidata `output/personajes/npc_papa_cristian/referencias/papa-cristian-sentado-sillon.png` y como contexto el living. Probar dos posturas estables, una transición para cruzar las piernas y una boca independiente si se lee a escala de juego. Al comenzar o terminar una línea se debe conservar la postura. La ficha indica 75 años y el prompt visual v2 pide representarlo de 70 por decisión artística del autor.
2. Cristian. Reproducir Walk_D y una lateral en Play Mode mediante Unity CLI. Comparar recorrido y configuración entre la morgue y otro escenario con profundidad. Medir desplazamiento del pie apoyado respecto de un punto fijo del suelo, corregido por movimiento de cámara. Comparar en proporción a la altura visible del personaje. Revisar cierre, pivote, velocidad, escala, cambio de dirección y perspectiva. Si el pie no se distingue, marcar el diagnóstico como inconcluso. Para recomendar una variante por escena, adjuntar recorridos comparables y explicar qué diferencia persiste después de revisar la configuración.

Entregar original y candidata identificables, vista previa, PNG o sheet, FPS, pivote y resultado por escena. Mostrar el antes y el después en el mismo recorrido. Registrar aprobación antes de sustituir el clip en uso.

## Referencias técnicas

- [Claude Code, skills y archivos de apoyo](https://code.claude.com/docs/en/skills)
- [Runway, guiar movimiento con una imagen inicial](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide)
- [Google, recomendaciones de imagen a video](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice)
- [Google, generación entre dos cuadros](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames)
- Guías locales de Adventure Creator y Unity CLI, registro de animaciones y lección L-001.
