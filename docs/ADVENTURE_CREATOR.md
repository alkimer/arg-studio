# Guía Técnica de Adventure Creator (v1.82.0) — Manual Anti-Cagadas para IA

> 📌 **LECTURA OBLIGATORIA ANTES DE DISEÑAR PUZZLES, ESCRIBIR SCRIPTS DE UNITY, PREPARAR ASSETS O TOCAR INTERFACES.**
>
> Este documento resume la arquitectura oficial de **Adventure Creator (AC) v1.82.0** (por Chris Burton) aplicada directamente a **La Babosa: save the music**. Su propósito es **evitar que cualquier IA invente código a medida, duplique sistemas que ya vienen integrados en AC, o proponga mecánicas incompatibles con cómo funciona el paquete por dentro.**

---

## 1. Regla de Oro: NO reinventes lo que Adventure Creator ya trae hecho

El error número uno de una IA al trabajar con Unity es escribir un `MonoBehaviour` desde cero para resolver algo que Adventure Creator ya resuelve sin código o con un componente nativo.

| ❌ PROHIBIDO hacer a mano (Cagada típica de IA) | ✅ CÓMO SE HACE EN ADVENTURE CREATOR |
|---|---|
| Escribir un `InventoryManager.cs` o listas de items en C# | Usar el **Inventory Manager** nativo (`InvItem`, `InvInstance`) y las Actions `Inventory: Add or remove` y `Inventory: Check`. |
| Crear un `GameStateManager.cs` o `PlayerPrefs` sueltos para guardar flags de puzzles | Usar el **Variables Manager** (**Global**, **Local** o **Component Variables**) y las Actions `Variable: Set` y `Variable: Check`. |
| Programar un sistema de guardado (`JsonUtility`, serialización propia) | Usar el **Save System** nativo de AC + componentes **`Remember ...`** y **`Constant ID`** en los objetos de escena. |
| Hacer raycasts manuales (`Physics2D.Raycast`) en `Update()` para detectar clics en objetos | Usar el componente **`Hotspot`** (2D) en la capa `Default` (activo) o `Ignore Raycast` (inactivo). |
| Programar pathfinding A* propio o mover `transform.position` en corrutinas para caminar | Usar **`Polygon Collider`** o **`A* 2D`** de AC con un prefab **`NavMesh 2D`**, y mover personajes con `Character: Move to point`. |
| Escalar personajes por script según su posición `Y` o cambiar su `sortingOrder` en `Update()` | Usar el **`Sorting Map`** de la escena + el componente **`Follow Sorting Map`** en el hijo Sprite del personaje. |
| Teñir sprites por código según las luces de la habitación | Usar un **`Tint Map`** en la escena + el componente **`Follow Tint Map`** en el Sprite del personaje. |
| Armar la barra de 9 verbos con botones de Unity UI cableados a scripts propios | Usar el modo **`Choose Interaction Then Hotspot`**, definir los verbos en **`Cursor Manager → Interaction icons`**, e instalar el **Nine Verbs Template** oficial (o elementos `Interaction` en el **Menu Manager**). |
| Programar árboles de diálogo o sistemas de subtítulos propios | Usar **`Conversation`** + `Dialogue: Start conversation` y `Dialogue: Play speech` con el **Speech Manager**. |
| Usar `SceneManager.LoadScene()` de Unity para cambiar de pantalla | **PROHIBIDO.** Si usás `SceneManager.LoadScene`, AC **pierde los datos de guardado de la escena**. Usar siempre la Action **`Scene: Switch`** (o `AC.KickStarter.sceneChanger.PrepareSceneForExit()`). |
| Mover o apagar la `MainCamera` de Unity con scripts propios durante el juego | La `MainCamera` de AC **no se toca**: ella copia automáticamente a la `GameCamera 2D` activa. Cambiar de cámara con `Camera: Switch` o `Camera: Crossfade`. |
| Crear timers con `Update()` y `Time.deltaTime` para secuencias o puzzles | Usar **Timers** del Variables Manager (`Variable: Set Timer`) o un **Cutscene en Background** (`When running: Run In Background`) con `Engine: Wait`. |
| Escribir código para espejar animaciones izquierda/derecha | En `Sprites Unity`, activar **`Frame flipping: Left Mirrors Right`** (o `Right Mirrors Left`) y opcionalmente `Flip custom animations?`. |

---

## 2. Atención: "2D" vs "2.5D" en la jerga de Adventure Creator

En el GDD de La Babosa a veces se habla de *"composición 2.5D"* para referirse a fondos ilustrados con profundidad visual donde caminan sprites 2D. **Cuidado con confundir eso con el modo técnico `2.5D` de Adventure Creator:**

- En Adventure Creator, **`2.5D`** significa **personajes 3D** (modelos Skinned Mesh con Mecanim) caminando sobre fondos pre-renderizados con mallas 3D invisibles (`GameCamera 2.5D`, `BackgroundImage`).
- Nuestro juego (**fondos 2D ilustrados + personajes en sprites 2D**) usa en Adventure Creator:
  - **Camera perspective:** `2D`
  - **Moving and turning:** `Unity 2D`
  - **Cámaras:** `GameCamera 2D` (o `GameCamera 2D Drag`)
  - **Navegación:** `NavMesh 2D` (con `Polygon Collider 2D` o `A* 2D`)
  - **Profundidad y escala:** `Sorting Map` + `Follow Sorting Map`

> ⚠️ **Regla para IAs:** Nunca configures ni propongas componentes de `2.5D` de AC (`GameCamera 2.5D`, `BackgroundImage`, `Scene sprite` con `Align To Camera`) ni colisionadores 3D (`BoxCollider`, `MeshCollider`, `Rigidbody` 3D) para escenas de sprites 2D. En `Unity 2D` todo usa física y colisionadores **2D** (`PolygonCollider2D`, `BoxCollider2D`, `CircleCollider2D`).

---

## 3. Los 8 Managers (La columna vertebral de AC)

Todo juego de AC se gobierna desde 8 archivos Asset (`Managers`) accesibles en `Adventure Creator → Editors → Game Editor`. **Antes de crear un script o prefab, verificá en qué Manager vive ya esa configuración:**

1. **`Scene Manager`**: Convierte una escena de Unity en escena de AC agregando el prefab `GameEngine` y las carpetas organizadoras (`_Cameras`, `_Cutscenes`, `_Dialogue`, `_Hotspots`, `_Logic`, `_Moveables`, `_Navigation`, `_NPCs`, `_SetGeometry`, `_Sounds`). Define el `Default PlayerStart`, `Default Camera`, `Default NavMesh`, `Default Sorting Map`, `Default Tint Map`, y los cutscenes automáticos **`On start`**, **`On load`** y **`On variable change`**.
2. **`Settings Manager`**: Configuración global del proyecto (Save game, Cutscene on start game, Player prefabs y Player-switching, Interface settings, Inventory settings, Movement settings, Camera perspective, Hotspot detection, Audio, Raycast settings, Scene loading, Options y Debug).
3. **`Actions Manager`**: Lista las +100 Actions estándar de AC y conecta la carpeta de `Custom Actions` si hiciera falta alguna propia.
4. **`Variables Manager`**: Define las **Global Variables** (persisten en todo el juego) y **Local Variables** (propias de la escena abierta). Soporta `Boolean`, `Integer`, `Float`, `String`, `PopUp` (enums de etiquetas), `Vector3`, `GameObject` y `Unity Object`, además de **Variable Presets** y **Timers**.
5. **`Inventory Manager`**: Define todos los **Items**, **Categories**, recetas de **Crafting**, **Properties** (atributos por item), **Documents** (textos multipágina como diarios/cartas) y **Objectives** (misiones/objetivos y sub-objetivos).
6. **`Speech Manager`**: Controla subtítulos, audio de voces, lip-sync, traducciones (CSV) y recolecta todo el texto del juego con **`Gather text`** asignándole un Line ID único.
7. **`Cursor Manager`**: Define el cursor principal, cursor de caminar, cursor de cutscene y los **Interaction icons** (nuestros **verbos**), incluyendo la gramática del texto de acción (*"Usar X con Y"*, *"Dar X a Y"*) y las *Unhandled interactions* por verbo.
8. **`Menu Manager`**: Construye toda la interfaz (Inventario, Barra de Verbos, Subtítulos, Conversación, Pausa, Guardado/Carga, Documentos, Contenedores). Puede renderizar con el sistema interno de AC (`OnGUI`, ideal para prototipar rápido) o enlazarse a prefabs de **Unity UI** (`Unity Ui Prefab` / `Unity Ui In Scene`).

### Capas (Layers) e Inputs obligatorios de Unity
AC exige que existan en Unity:
- **Layers:** `NavMesh` (para el suelo caminable activo), `BackgroundImage`, `DistantHotspot`, `Default` (donde viven los Hotspots y Triggers **encendidos**) e `Ignore Raycast` (donde AC mueve automáticamente los Hotspots cuando están **apagados**).
- **Inputs básicos:** `Menu` (abre pausa, por defecto `Escape`), `InteractionA` (clic izquierdo), `InteractionB` (clic derecho), `FlashHotspots`, `SkipSpeech`, `EndCutscene`.

---

## 4. Sistema de Interacción de La Babosa en Adventure Creator (Barra de 9 Verbos + Modo Instrumento)

Según la constitución del juego (`gdd/historia_macro.md` → **el Sistema de interacción**), el juego usa la **barra de 9 verbos estilo LucasArts / Thimbleweed Park** (*Abrir, Cerrar, Dar, Coger, Mirar, Empujar, Tirar, Hablar con, Usar*), más verbos efímeros puntuales (ej. *Golpear* en las gavetas) y el **Modo Instrumento** (donde la barra de verbos se reemplaza por la interfaz de Ritmo o Melodía).

### 4.1. Configuración exacta en AC (Cero código custom)
- **Movement method:** `Point And Click` (clic directo en el `NavMesh` hace caminar al personaje sin verbo *"Ir a"*).
- **Input method:** `Mouse And Keyboard`.
- **Interaction method:** **`Choose Hotspot Then Interaction`** (decisión del autor, 2026-11-12; reemplaza `Choose Interaction Then Hotspot`). `Select interactions by: Clicking Menu` y `See interactions with: Click On Hotspot`: clic en el hotspot → se abre el menú `Interaction` con un `Interaction element` por verbo, y AC muestra solo los que ese hotspot tiene definidos.
  - **La rueda de acciones (2026-11-12):** el menú de AC `RuedaAcciones` (Unity UI, prefab `Assets/ARG2026/UI/RuedaAccionesUI.prefab`, `Appear type: On Interaction`, `Appear at cursor and freeze`) reemplaza al menú `Interaction` de fábrica, que quedó en `Manual`. Un `Interaction element` por gajo, con `Hide style: Disable interactability` para que los verbos que el objeto no acepta queden en gris en vez de desaparecer; el `Button` de cada gajo usa `Sprite Swap` (crema / rojo al pasar el mouse / gris deshabilitado) y `alphaHitTestMinimumThreshold` para que el clic respete la forma del gajo (por eso las texturas van con `Read/Write` prendido). Las piezas se regeneran con los scripts de `output/ui/rueda-acciones/unity/`.
  - **El inventario es Unity UI, no OnGUI (2026-11-12):** el menú `Inventory` usa el prefab `Assets/ARG2026/UI/InventarioUI.prefab`. Con `Source: Adventure Creator` (OnGUI) AC dibuja cada ícono con `ScaleMode.StretchToFill` en un casillero medido en % del ancho y % del alto de la pantalla, así que los ítems se estiraban según la proporción del monitor. En Unity UI cada casillero es una `Image` con `Preserve Aspect` prendido. Los casilleros se enlazan por `ConstantID` 705310–705322, las flechas 705302/705303 y la barra (límite del `Mouse over`) 705300. El prefab viejo `InventoryUI.prefab` es la plantilla de fábrica y no se usa.
  - **El inventario se abre solo desde el flight case cerrado (autor, 2026-12-07):** abajo a la izquierda hay un menú `InventarioIcono` (`DuringGameplay`, prefab `InventarioIconoUI.prefab`, no recibe clics) con el sprite `flight-case-cerrado-pequeno.png`. El menú `Inventory` sigue siendo `Mouse over` de AC, pero su borde es la «Zona» de `InventarioUI` (ConstantID 1084093679), que mide `ARG.IconoInventario`: con el inventario cerrado la Zona es el ícono; abierto, ícono + estuche. Sin ítems no se ve el ícono y la Zona queda en cero. Antes el borde era el Estuche, que oculto conservaba su ancho y abría el inventario apenas el mouse bajaba.
  - **`Mirar` va también como `Use interaction`.** En este modo AC arma el menú solo con las `Use interactions` del hotspot; la `Examine` (`lookButton`) no aparece. Cada hotspot con algo para mirar lleva un `Use` con el ícono Mirar que apunta a la misma Interaction. Se agrega **al final** de la lista: las acciones `Hotspot: Change interaction` apuntan a las interacciones por posición.
  - **El elemento se enlaza por `linkedUiID`** (el `ConstantID` del botón dentro del prefab), no por la referencia al objeto: si se crea por código hay que completarlo o AC dice "Cannot find UnityEngine.UI.Button".
  - **Al agregar un verbo nuevo** (icono en `Cursor Manager`), hay que sumarle su `Interaction element` al menú `Interaction` del `Menu Manager`; si no, el verbo no aparece. Si se agrega por código, el elemento tiene que guardarse como sub-asset del Menu Manager (`AssetDatabase.AddObjectToAsset`) o queda nulo al recargar.
- **Template oficial incluido:** AC trae de fábrica el template **`Nine Verbs interface`** en el *New Game Wizard* (`Modify existing`), que ya configura la barra inferior de 9 verbos + inventario + línea de texto de acción (`Hotspot menu`) y baja el offset vertical de la cámara para compensar el alto de la barra.
- **Cómo se definen los 9 verbos (+ efímeros):**
  - Cada verbo es un **Interaction icon** en `Cursor Manager → Interaction icons` (`Abrir`, `Cerrar`, `Dar`, `Coger`, `Mirar`, `Empujar`, `Tirar`, `Hablar con`, `Usar`, y `Golpear`).
  - Cada icono en el `Cursor Manager` tiene su slot de **`Unhandled interaction`** (un `ActionList asset` de fallback que dice p. ej. *"No puedo abrir eso"* cuando el Hotspot no tiene una interacción específica para ese verbo).
- **Hotspots con múltiples verbos:**
  - En el Inspector de cada `Hotspot`, en la sección **`Use interactions`**, se agregan tantos slots como verbos acepte ese objeto, eligiendo el verbo en el desplegable `Cursor / Icon`.
  - **Excepción útil para salidas de habitación:** Si un Hotspot (como una puerta abierta o salida de mapa) debe activarse con un solo clic sin pedir verbo, basta con marcar **`Single 'Use' interaction?`** en el Inspector de ese Hotspot (sección 5.1.2 del Manual).
- **Diferencia entre `Usar` y `Dar` un item a un NPC:**
  - AC lo soporta **nativamente** (sección 6.2 del Manual): cuando un `Hotspot` tiene un componente `NPC`, en sus `Inventory interactions` aparece un desplegable **`Use / Give`**. No hace falta inventar variables ni hacks para distinguir *"Usar item con NPC"* de *"Dar item a NPC"*.

### 4.2. Cómo hacer Verbos Efímeros, Apagado por Estado y el Modo Instrumento en AC
En `gdd/historia_macro.md` definimos tres comportamientos dinámicos de la barra:
1. **Apagado por estado** (ej. acostado y tapado en la camilla, donde casi todos los verbos están apagados salvo `Mirar`).
2. **Verbo efímero** (ej. `Golpear` aparece solo donde corresponde).
3. **La barra se convierte en el instrumento** (al tocar el órgano o hacer un patrón rítmico, el menú de verbos se oculta y en ese mismo espacio inferior aparece el menú del instrumento: **Modo Ritmo** o **Modo Melodía**).

**Cómo se construye esto con las herramientas nativas de AC:**
- Cada botón de verbo en el menú de la barra es un **`Interaction element`** con `For fixed icon?` activado.
- Para mostrar u ocultar un verbo efímero (como `Golpear`) o apagar botones, se usa la Action nativa **`Menu: Change state → Show / Hide Menu Element`** (o si el menú está enlazado a `Unity UI`, cambiando `interactable` del `UI.Button` para ponerlo en gris sin ocultarlo).
- Para el **Modo Instrumento**, se crea un segundo `Menu` en el **Menu Manager** (ej. `Instrument_Organ` o `Instrument_Rhythm`) ubicado en la misma franja inferior, con **`Appear type: Manual`**.
  - Al usar el instrumento, un `ActionList` ejecuta **`Menu: Change state`** para **bloquear/apagar** (`Lock menu`) la barra de verbos e inventario y **encender** (`Turn on menu`) el menú del instrumento, y opcionalmente **`Engine: Manage systems`** para deshabilitar `Movement` e `Interaction` con la escena mientras se toca.
  - Los botones del instrumento son `Button elements` del `Menu Manager` con `Click type: Run Action List` (pasando la nota o el golpe como **Integer parameter** a un único `ActionList asset` evaluador) o `Custom Script` escuchando `OnMenuElementClick`.

---

## 5. Escenarios 2D, Cámaras, Navegación y Capas

Cómo se monta una escena jugable en AC (sección 1.6 del Manual) y cómo se conecta con lo que produce `agente-escenarios`:

1. **Inicializar la escena:** En `Scene Manager`, clic en **`With folders`**. Esto crea el `GameEngine` y las carpetas base.
2. **Escala de Sprites y Pixels Per Unit (PPU):**
   - AC trabaja asumiendo que **1 unidad de Unity ≈ 1 metro**.
   - Si el `NavMesh 2D` queda demasiado diminuto respecto a los píxeles, el pathfinding falla o tironea (se ve porque los cuadraditos blancos de la ruta en la ventana Scene se ven gigantes en vez de puntitos). Ajustar el `Pixels Per Unit` de los sprites o la escala de la escena.
3. **Orden de capas de fondo (`Order in Layer`):**
   - Los elementos de escenario que el personaje puede cruzar por delante y por detrás deben ser sprites separados con sus `Order in Layer` espaciados (ej. `Background: -10`, `Ground: -5`, `Mid-foreground: 5`, `Foreground: 10`), dejando huecos numéricos en el medio para que el `Sorting Map` intercale al jugador y a los NPCs.
4. **Suelo caminable (`NavMesh 2D`):**
   - Se crea desde `Scene Manager → Navigation → NavMesh 2D` y se asigna como `Default NavMesh`.
   - Usa un `Polygon Collider 2D` para dibujar el polígono del piso (mantener la menor cantidad de vértices posible por rendimiento).
   - **Agujeros dinámicos (`NavMesh Holes`):** Si un objeto o NPC bloquea el paso y luego se mueve, se crea otro `Polygon Collider 2D` y se agrega como *Hole* en el `NavMesh 2D`. Con la Action **`Scene: Change setting`** se pueden agregar o quitar agujeros en tiempo real o cambiar el `NavMesh` entero.
   - Si el `NavMesh` es muy complejo, se puede cambiar el método de la escena de `Polygon Collider` a **`A* 2D`** (mucho más rápido).
5. **`Sorting Map` (Escala y Orden de Profundidad):**
   - En 2D plano, todos los sprites están a la misma distancia de la cámara. El **`Sorting Map`** divide la pantalla en franjas verticales (`Areas`), definiendo para cada una el **`Order in Layer`** y el **`Scale %`** (interpolado linealmente o por `Animation Curve`).
   - Como nuestro juego tiene perspectiva forzada estilo *Day of the Tentacle* (primer plano grande y fondo que se encoge rápido), el `Sorting Map` (o su modo `Animation Curve`) es **el componente que hace que Cristian se achique al caminar hacia el fondo**.
   - ⚠️ **Escala trabada entre escenas (`L-013`):** si una lista fija la escala con `Character: Change rendering` y la escena cambia antes del *Release*, Cristian sigue con esa escala en la siguiente. El `OnStart` de **toda** escena, también las nuevas, empieza con `Change rendering` → Player, Scale: *Release*.
   - Para que la caminata vertical no parezca más rápida que la horizontal por la perspectiva, ajustar el slider **`Vertical movement factor`** (ej. `0.7`) en el `Settings Manager` o en el `Scene Manager`.
6. **Cámaras 2D y Parallax:**
   - Siempre se usa **`GameCamera 2D`** (nunca toques la `MainCamera` directamente).
   - Si la habitación es fija (`16:9`), se dejan bloqueados `Horizontal` y `Vertical movement`. Si la habitación scrollea, se desbloquea `Horizontal movement` y se activa `Constrain?` con los límites del fondo.
   - **Detalle importante de AC:** La `GameCamera 2D` no mueve su `transform.position` al hacer pan, sino su matriz de proyección. Para capas con parallax (cielo, primer plano oclusor), adjuntar el componente nativo **`Parallax 2D`** de AC (sección 8.4 del Manual) configurado en `Reacts to: Camera` con un `Depth` entre `-1` y `+1` (solo en elementos decorativos, nunca en objetos navegables o Hotspots).

---

## 6. Personajes, Sprites y Animaciones (`Sprites Unity` vs `Sprites Unity Complex`)

Esta sección conecta directamente con `gdd/animaciones.json`, `scripts/cortar_spritesheet.py` y la lección `L-001`.

### 6.1. Jerarquía obligatoria de un Personaje 2D en AC
En Adventure Creator (sección 3.1 y 3.4.2 del Manual), **el Sprite NUNCA va en el GameObject raíz**:
- **GameObject Raíz** (ej. `Tocho` o `NPC_Camillero`):
  - Componente `Player` o `NPC`.
  - `AudioSource` (para la voz).
  - `Rigidbody2D` (opcional, si se usa poner `Body Type: Kinematic` en Point & Click) + `CircleCollider2D` en la base de los pies (para evasión de NavMesh y Triggers).
  - `Paths` (lo usa AC para pathfinding).
- **GameObject Hijo (`Sprite child`)**:
  - `SpriteRenderer`.
  - `Animator`.
  - **`Follow Sorting Map`** (¡debe ir en el hijo Sprite, no en la raíz!).
  - **`Follow Tint Map`** (si la escena usa `TintMap` para integrar color/sombras).
  - Si es un **NPC interactivo**: el componente **`Hotspot`** y su **`BoxCollider2D` (con `Is Trigger` activado y en la capa `Default`) van en el hijo Sprite**, para que el área clicable acompañe la escala del `Sorting Map` (sección 3.1.4 del Manual).

> 💡 Usar siempre el **Character Wizard** (`Adventure Creator → Editors → Character wizard`) pasando el objeto con el `SpriteRenderer` en escena: arma toda esta jerarquía sola sin errores.

### 6.2. Reglas de Pivote y Escala de Sprites
1. **Pivote en los pies (`Bottom Center`, `0.5, 0`):** El Manual de AC (pág. 115 y 118) advierte explícitamente: *"A 2D character's animations should all pivot around their feet."* Nuestro script `cortar_spritesheet.py` y `gdd/animaciones.json` ya alinean todos los recortes abajo al centro (`0.5, 0`). **Al importar los sprites en Unity, el Sprite Mode debe tener `Pivot: Bottom`.**
2. **Escala consistente entre direcciones (`L-001`):** AC cambia de clip de animación según el ángulo de movimiento. Si `walk_down_right` tiene otra escala en píxeles que `walk_down`, el personaje pega un salto de tamaño en pantalla. Eso se corrige en el corte de sprites antes de importar a Unity, nunca escalando el transform por código en cada dirección.

### 6.3. Motor de Animación 2D: `Sprites Unity` (Recomendado para nuestro pipeline)
AC ofrece dos motores para sprites 2D:
- **`Sprites Unity`** (sección 3.4.2): Reproduce las animaciones **automáticamente por convención de nombres de estado en el `Animator Controller`**, sin que tengas que cablear un solo `Transition` ni parámetros en Mecanim.
  - Estados estándar: `Idle`, `Walk`, `Run`, `Talk`.
  - Sufijos direccionales que AC agrega solo cuando `Facing directions` está en `Four` o `Eight`:
    - `_D` (Down / S)
    - `_DR` (Down-Right / SE)
    - `_R` (Right / E)
    - `_UR` (Up-Right / NE)
    - `_U` (Up / N)
    - `_UL` (Up-Left / NW)
    - `_L` (Left / W)
    - `_DL` (Down-Left / SW)
  - Ejemplo: los estados dentro de la ventana `Animator` de Unity deben llamarse **`Idle_D`**, **`Walk_D`**, **`Walk_DR`**, **`Walk_R`**, **`Walk_UR`**, **`Walk_U`**, **`Walk_UL`**, **`Walk_L`**, **`Walk_DL`**. (Hacé clic en **`List expected animations?`** en el Inspector del `Player`/`NPC` y AC te lista exactamente qué nombres busca).
  - **Espejado automático (`Frame flipping`):** Si las vistas izquierdas (`_L`, `_DL`, `_UL`) son espejos de las derechas, podés activar `Frame flipping: Left Mirrors Right` en AC, o usar las hojas ya espejadas si tienen retoques manuales de asimetría (corbata, roturas del traje).
  - **Movimiento Retro (`Retro-style movement?`):** En el Inspector del personaje (`Movement settings`), activar `Retro-style movement?` elimina la desaceleración patinosa de física 3D, hace que el giro sea instantáneo y que el personaje clave su posición exacta en el destino como en *Monkey Island* y *Thimbleweed Park* (sección 3.3.1 del Manual).
- **`Sprites Unity Complex`** (sección 3.4.3): En vez de llamar estados por nombre, AC alimenta parámetros del `Animator` (`Move speed float`, `Direction integer` de `0` a `7`, `Body angle float`, `Talk bool`) para que armes tus propios `Blend Trees` y transiciones. Solo usarlo si un personaje requiere transiciones intermedias complejas al girar.

---

## 7. ActionLists, Parámetros y Lógica de Puzzles

Toda consecuencia en AC (un clic en un Hotspot, usar un item, entrar a un Trigger, elegir una opción de diálogo, empezar una escena) ejecuta un **ActionList**.

### 7.1. Los 5 tipos de ActionList y cuándo usar **`ActionList Asset`**
1. **`Interaction`**: Respuesta de un Hotspot en la escena.
2. **`Cutscene`**: Secuencia en la escena (puede bloquear el gameplay con `When running: Pause Gameplay`, o correr en paralelo sin bloquear con **`When running: Run In Background`**).
3. **`Trigger`**: Volumen 2D (`Trigger 2D`) que dispara acciones cuando el jugador o un objeto entra/sale/permanece. (Tip: en 2D es más preciso usar `Detection method: Transform Position` en el Trigger).
4. **`DialogOption`**: Respuesta de una opción de `Conversation`.
5. **`ActionList Asset`** (archivos `.asset` en el proyecto):
   - **Obligatorios** para interacciones de items de inventario, eventos de Menús y *Unhandled interactions*.
   - **Recomendados para control de versiones (Git) y trabajo con IA (sección 14.3 del Manual):** En cualquier `Hotspot`, `Trigger`, `Cutscene` o `Conversation` de escena podés cambiar `Actions source: In Scene` a **`Asset File`**. Así la lógica vive en un archivo `.asset` fuera del archivo `.unity` de la escena, evitando conflictos al tocar escenas.
   - Cuando un `ActionList asset` referencia un objeto de la escena, AC le adjunta automáticamente un componente **`Constant ID`** con un número único para encontrarlo al abrir la escena.

### 7.2. `ActionList Parameters` (Cómo no repetir 20 veces el mismo ActionList)
Si tenés 10 gavetas en la morgue o 15 items para agarrar del piso, **no crees 15 ActionLists distintos a mano**:
- Activá **`Use parameters?`** en el ActionList y creá parámetros (`GameObject`, `Inventory Item`, `Global Variable`, `Integer`, `String`, etc.) (sección 5.16 del Manual).
- Adjuntá el componente **`Set Interaction Parameters`** al Hotspot para pasarle qué item agregar, qué sprite apagar y qué texto decir en ese Hotspot puntual.

### 7.3. Regla crítica para Cutscenes Saltables (`Is skippable?`)
Cuando un ActionList tiene `Is skippable?` activado y el jugador presiona `EndCutscene`, AC ejecuta todas las Actions de lógica (variables, inventario, teleports) instantáneamente en un solo frame. **PERO las animaciones custom pueden quedar a mitad de camino.**
- **Regla del Manual (sección 5.6):** Todo Cutscene saltable que haya reproducido una animación especial con `Character: Animate` o `Object: Animate` **debe cerrar al final con una Action explícita que devuelva al personaje/objeto a su estado `Idle` o final**.

### 7.4. Diccionario rápido de Actions estándar de AC (para `agente-puzzles` y scripts)
Nunca inventes nombres de Actions que no existen en AC. Las categorías oficiales (sección 5.2.1 del Manual) son:
- **`ActionList:`** `Run`, `Run in parallel`, `Check running`, `Kill`, `Pause or resume`, `Set parameter`, `Check parameter`, `Wait for preceding`, `Comment`.
- **`Camera:`** `Switch`, `Crossfade`, `Fade`, `Shake`, `Split-screen`, `Check active`.
- **`Character:`** `Move to point`, `Move along path`, `Face object`, `Face direction`, `Animate`, `Change rendering` (cambia escala, sorting order o bloquea dirección en 2D), `Hold object`, `NPC follow`, `Rename`, `Switch portrait`.
- **`Container:`** `Open`, `Add or remove`, `Check`.
- **`Dialogue:`** `Play speech`, `Stop speech`, `Wait for speech`, `Start conversation`, `Toggle option` (prende/apaga/lockea una opción de diálogo), `Rename option`.
- **`Document:`** `Open`, `Add or remove`, `Check`.
- **`Engine:`** `Wait`, `Manage systems` (prende/apaga sistemas de AC en caliente), `Change timescale`, `Control Timeline`, `Play movie clip`, `Check platform`, `End game`.
- **`Hotspot:`** `Enable or disable`, `Change interaction` (habilita/deshabilita un verbo o item específico en un Hotspot), `Check interaction enabled`, `Check selected`, `Rename`, `Run interaction`.
- **`Input:`** `Check`, `Simulate`, `QTE`, `Toggle active`.
- **`Inventory:`** `Add or remove`, `Check`, `Check selected`, `Select`, `Change interaction`, `Crafting`, `Property to Variable`, `Scene item`.
- **`Menu:`** `Change state` (muestra/oculta/lockea menús o elementos individuales, o agrega páginas a un Journal), `Check state`, `Check num slots`, `Update content`, `Select element`, `Set Journal page`.
- **`Moveable:`** `Check held by player`, `Check track position`, `Set track position`, `Toggle Track region`.
- **`Object:`** `Visibility` (muestra/oculta GameObjects o hijos), `Fade sprite` (requiere componente `Sprite Fader`), `Transform` (requiere componente `Moveable`), `Teleport`, `Animate`, `Send message` (`Turn On`, `Turn Off`, `Interact` o método custom), `Call event`, `Add or remove`, `Change material`, `Change Tint map`, `Highlight`, `Set parent`, `Record transform`, `Check presence`, `Check visibility`, `Check tag`.
- **`Objective:`** `Set state`, `Check state`, `Check state type`.
- **`Player:`** `Switch` (cambia de personaje jugable), `Check`, `Constrain` (bloquea movimiento, giro de cabeza o free-aim), `Lock to Path`, `Teleport inactive`.
- **`Save:`** `Save or load`, `Check`, `Manage saves`, `Manage profiles`, `Set Option`.
- **`Scene:`** `Switch`, `Switch previous`, `Add or remove` (sub-scenes), `Change setting` (cambia NavMesh, SortingMap, TintMap, PlayerStart o agujeros de NavMesh), `Check`, `Check attribute`.
- **`Sound:`** `Play`, `Play one-shot`, `Play music`, `Play ambience`, `Change footsteps`, `Change volume`, `Set Mixer snapshot`.
- **`Variable:`** `Set`, `Check`, `Copy`, `Check random number`, `Pop Up switch`, `Run sequence` (ejecuta una salida distinta cada vez que el jugador examina o usa el mismo Hotspot), `Assign preset`, `Set Timer`.

---

## 8. Diálogos, Tokens de Texto, Expresiones y Documentos

1. **Tokens dinámicos dentro de los textos de `Dialogue: Play speech` (sección 10.6 del Manual):**
   - `[var:ID]` / `[localvar:ID]` / `[compvar:CID:VID]` → inserta el valor actual de una variable en el texto.
   - `[wait]` → pausa la línea hasta que el jugador haga clic; `[wait:1.5]` → espera 1.5 segundos antes de seguir hablando en la misma línea.
   - `[continue]` → hace que el ActionList siga ejecutando los nodos siguientes en ese punto exacto de la frase sin esperar a que termine el subtítulo.
   - `[hold]` → mantiene el subtítulo en pantalla indefinidamente hasta llamar a `Dialogue: Stop speech`.
   - **`[expression:Nombre]`** → cambia en mitad de la frase el retrato de expresión facial del personaje (definido en el Inspector del `Player`/`NPC` marcando `Use expressions?`, sección 10.8). Esto calza directo con las hojas de expresiones que produce `agente-personajes`.
   - **Speech Event Tokens (`[clave:valor]`):** Registrando claves en `KickStarter.dialog.SpeechEventTokenKeys` y escuchando `EventManager.OnSpeechToken`, se pueden disparar gestos o eventos directamente desde el texto del diálogo (ej. `[gesto:acomodar_saco]`).
2. **Documentos y Diarios (`Documents`, sección 6.8 del Manual):**
   - Items de lectura como **`item_servilleta`** (la servilleta del BAR 27 con la misión y las pistas al dorso) o la planilla de óbitos pueden implementarse combinando un `Inventory Item` cuya interacción `Mirar` / `Usar` ejecute `Document: Open`, abriendo un menú con el texto e ilustración paginada sin programar una UI nueva.
3. **Recolección de texto (`Gather text`):**
   - Para que las líneas de voz, traducciones y páginas dinámicas de `Journal` funcionen y se guarden en las partidas, la escena debe estar en `Build Settings` y hay que correr `Gather text` en el `Speech Manager`.

---

## 9. Guardado y Persistencia: Qué se guarda solo y qué requiere `Remember`

Esta es otra fuente clásica de bugs graves cuando una IA modifica una escena de Unity con AC (sección 9.1 del Manual):

- **Se guarda AUTOMÁTICAMENTE (`Main data`):**
  - Todas las **Global Variables** y **Local Variables**.
  - Todo el **Inventario** del jugador (`Items`, `Documents`, `Objectives`).
  - La escena actual, la posición del `Player` activo (y de los `Players` inactivos si hay *Player-switching*), qué menús están abiertos y qué pista de `Music` / `Ambience` está sonando.
- **NO se guarda solo en la escena (`Scene data`) — REQUIERE componente `Remember`:**
  - Si un puzzle oculta o muestra un sprite en la escena con `Object: Visibility` o `Object: Fade sprite` → **Ese GameObject DEBE tener el componente `Remember Visibility`**. Si no lo tiene, al salir de la habitación y volver (o al cargar partida), el sprite vuelve a su estado original.
  - Si un puzzle prende/apaga un `Hotspot` o habilita/deshabilita uno de sus verbos → **El Hotspot DEBE tener `Remember Hotspot`**.
  - Si un puzzle mueve un objeto en la escena → **`Remember Transform`** (o `Remember Moveable`).
  - Si cambia la animación o parámetro de un `Animator` de escena → **`Remember Animator`**.
  - Si un NPC se mueve, cambia de estado o de Hotspot en la escena → **`Remember NPC`** (a menos que sea un *inactive Player* registrado en el `Settings Manager`, que se trackea solo).
  - Si se apaga o prende un `Collider` o un `Trigger` → **`Remember Collider`** / **`Remember Trigger`**.
  - Si se modifica un `NavMesh 2D` agregando o quitando agujeros → **`Remember NavMesh2D`**.
  - *(Nota: `Conversation` y `Container` ya traen `Remember Conversation` y `Remember Container` puestos de fábrica en sus prefabs).*
- **Cuándo se puede guardar:** AC bloquea el guardado mientras corre un `ActionList` que bloquea el gameplay (`Pause Gameplay`) o durante una `Conversation` activa.

---

## 10. Si REALMENTE hace falta código C#: Cómo integrarse con AC sin romperlo

Solo se escribe C# cuando una mecánica (por ejemplo, la lógica interna del minijuego de **Modo Ritmo** o **Modo Melodía** si excede un `ActionList`) realmente lo necesita. Y cuando se escribe C#, se siguen estas **5 reglas estrictas** (Capítulo III del Manual):

1. **Usar el namespace `using AC;` y el punto de entrada `KickStarter`:**
   - Jugador activo: `KickStarter.player`
   - Estado del juego: `KickStarter.stateHandler.IsInGameplay()`, `IsInCutscene()`, `IsPaused()`
   - Variables globales: `GlobalVariables.GetVariable("var_nombre")` → `.BooleanValue`, `.IntegerValue`, `.TextValue` (o sincronizar variables automáticamente con `Link to: Custom Script` y los eventos `OnVariableUpload` / `OnVariableDownload`).
   - Inventario en runtime: `KickStarter.runtimeInventory.PlayerInvCollection`, `KickStarter.runtimeInventory.SelectedItem`.
   - Menús: `PlayerMenus.GetMenuWithName("NombreMenu")`, `PlayerMenus.GetElementWithName("NombreMenu", "NombreElemento")`.
2. **Preferir `Custom Events` (`EventManager`) antes que hacer polling en `Update()`:**
   - Suscribirse en `OnEnable()` y desuscribirse en `OnDisable()` a `AC.EventManager` (ej. `OnEnterGameState`, `OnHotspotInteract`, `OnMenuElementClick`, `OnVariableChange`, `OnInventoryAdd`, `OnStartSpeech`, `OnFinishLoading`).
   - O mejor aún, sin código: usar el **Events Editor** (`Adventure Creator → Editors → Events Editor`) o el componente **`Event Runner`** para disparar un `ActionList` cuando ocurre un evento de AC.
3. **Preferir una `Custom Action` reutilizable antes que scripts sueltos con `SendMessage`:**
   - Si creás una mecánica nueva (ej. validar un patrón rítmico), podés heredar de `AC.Action` (usando `ActionTemplate.cs` o `ActionCheckTemplate.cs`, sección 5.2.2 del Manual) para que aparezca como un nodo más dentro del **ActionList Editor** con salidas `Continue` o `True / False`.
4. **Cuidado con modificar Managers por código en runtime:**
   - Los 8 Managers son `ScriptableObjects` (archivos asset). Cualquier cambio que un script o `Engine: Manage systems` haga sobre un campo de un Manager **queda grabado en el archivo en disco al salir de Play Mode y no se guarda en los savegames**. Si alterás algo de un Manager en runtime, debés restaurar su valor por defecto en el `ActionList on start game` del `Settings Manager`.
5. **Respetar el ciclo de inicialización de AC:**
   - AC inicializa la escena y restaura los datos de guardado en `Start()`. Si un script propio necesita leer el estado de la escena al arrancar, no uses `Start()` a ciegas: suscribite al evento `EventManager.OnInitialiseScene` o `OnAfterChangeScene`.
