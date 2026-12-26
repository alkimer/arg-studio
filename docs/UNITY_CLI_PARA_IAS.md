# Cómo maneja una IA el Unity de La Babosa (unity-cli)

> Guía para cualquier IA con terminal (Claude Code, Codex, Gemini CLI…) que tenga que leer o cambiar
> el proyecto Unity `~/UnityProjects/ARG2026` (Unity 6 + Adventure Creator 1.82). Es lo que usó Claude
> el 2026-12-01 para armar escenas, ítems, menús, traducciones y probar en Play sin tocar el mouse.
> Antes de diseñar nada, leé también `docs/ADVENTURE_CREATOR.md`.

## 1. La conexión

No hay MCP en el medio. El Editor de Unity tiene que estar **abierto** con el proyecto; el paquete
`com.unity.pipeline` (ya instalado) levanta un servidor local, y el binario `unity` de Unity Hub le manda
código C# que se compila y se ejecuta **dentro del Editor**:

```bash
cd ~/UnityProjects/ARG2026 && \
"/Applications/Unity Hub.app/Contents/Resources/unity" command script eval \
  --code "$(cat mi_script.cs)" --result-only
```

- Devuelve JSON. Con `--result-only` sale solo el `return` (un string entre comillas, con `\n`).
  Para leerlo cómodo: `| python3 -c "import json,sys; print(json.load(sys.stdin))"`.
- Si falla, sale `{"success": false, "errors": [...]}` con el error de compilación (línea y columna) o la
  excepción.
- **El `cd` va en el mismo comando**: el shell de los agentes suele volver solo al repo.
- Conviene guardar los `.cs` en una carpeta temporal y tener un `run.sh` que haga `cat` + reemplace
  marcadores (`__SCENE__`, etc.) + llame al binario. Así se reusan los scripts.

## 2. Cómo se escribe el código

El código es **el cuerpo de un método**, no un archivo:

- Sin `using`, sin declarar clases ni structs. Nombres completos siempre: `AC.Hotspot`,
  `UnityEditor.AssetDatabase`, `System.Linq.Enumerable.Select(...)`.
- Termina con `return "<texto>";` — es la única salida. Armá un `System.Text.StringBuilder` y devolvelo.
- Para "funciones" usá lambdas: `System.Func<int,AC.ActionEnd> skip = i => {...};`
- `FindObjectsByType<T>(UnityEngine.FindObjectsInactive.Include)` (sin `SortMode`, está obsoleto).
- Miembros protegidos de AC (`Action.category`, `idPlusOne`…) → reflection
  (`GetField(..., BindingFlags.NonPublic|Instance)`).
- **Timeout de 30 s.** Si algo tarda más (reimportar hojas grandes, gather de textos), el eval da
  timeout **pero sigue corriendo**: esperá y verificá con otro eval cortito.

## 3. Reglas que no se rompen

1. **Chequeá Play primero:** `if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";` Los cambios
   hechos en Play se pierden.
2. **Nunca guardes ni cierres una escena que el autor tiene con cambios sin guardar** (`scene.isDirty`).
   Las escenas que necesites, abrilas **aditivas**:
   `EditorSceneManager.OpenScene(path, OpenSceneMode.Additive)`, cambiá, `SaveScene(esa)`, y cerrala con
   `CloseScene(esa, true)` solo si no está dirty.
3. `new GameObject()` cae en la **escena activa** (que puede ser la del autor): parentealo enseguida a
   un objeto de tu escena, o `MoveGameObjectToScene` (solo funciona con objetos raíz).
4. Solo opciones de Adventure Creator, Animator y sprites. **No escribir scripts nuevos encima de AC.**
5. Sprites/texturas con lados **múltiplos de 4** y `CompressedHQ`.
6. Al terminar: `python3 scripts/validar.py` en el repo, línea en la sección 12 de
   `gdd/historia_macro.md`, commit, y el autor hace el checkin de Unity Version Control.

## 4. Leer antes de tocar

Siempre volcar primero lo que hay. Un volcador útil de ActionLists recorre `al.actions`, imprime el tipo
y, por reflection, solo los campos interesantes (`messageText`, `lineID`, `variableID`, `obToAffect`,
`invID`, `hotspot`, `marker`, `speaker`…) más los `endings` (`Continue`, `Stop`, `→N`). Lo mismo para
hotspots: `useButtons` (iconID + interaction), `invButtons` (invID + interaction), `walkToMarker`.

IDs de verbo (iconos) en La Babosa: 0 Usar, 1 Hablar, 2 Mirar, 3 Empujar, 4 Examinar, 5 Agarrar, 6 Ir.

## 5. Recetas de Adventure Creator

**Acciones nuevas.** `AC.ActionPause.CreateNew(0.5f)` y similares, o `ScriptableObject.CreateInstance<AC.ActionX>()`.
Lo más seguro es **copiar una acción existente del mismo tipo** y cambiarle campos:

```csharp
System.Func<AC.Action,AC.Action> copiar = src => {
  var c=(AC.Action)UnityEngine.ScriptableObject.CreateInstance(src.GetType());
  UnityEditor.EditorJsonUtility.FromJsonOverwrite(UnityEditor.EditorJsonUtility.ToJson(src), c);
  c.endings=new System.Collections.Generic.List<AC.ActionEnd>{new AC.ActionEnd()}; return c; };
```

- ⚠️ La copia **pierde las referencias a objetos de escena** (`obToAffect`, `speaker`, `actionList`,
  `hotspot` quedan en null): reasignalas a mano. Las referencias a assets sí se copian.
- ⚠️ Una acción nueva **no tiene `endings`**: hay que crearlos (`new AC.ActionEnd()` = Continue;
  `resultAction = Stop`; `resultAction = Skip` + `skipAction = N`). Las acciones de chequeo (VarCheck,
  MenuCheck) llevan dos: `[0]` = verdadero, `[1]` = falso.
- **Insertar un paso sin correr índices:** agregá la acción al final, apuntá la anterior con Skip al
  índice nuevo, y la nueva con Skip al destino original.

**ActionListAssets (`.asset`).** Sus acciones son **sub-assets**. Para cada acción nueva:
`isAssetFile = true`, `hideFlags = HideInHierarchy`, `AssetDatabase.AddObjectToAsset(accion, asset)`,
después `asset.actions = lista`, `SetDirty`, `SaveAssets`. Si no, después de entrar a Play aparecen en
null. Para duplicar una lista entera: `AssetDatabase.CopyAsset(origen, destino)` (copia los sub-assets) y
editás la copia. Sobrantes: `Object.DestroyImmediate(accion, true)`.

**Listas de escena** (Interaction, Cutscene, AC_Trigger): GameObject nuevo bajo `_Interactions` /
`_Cutscenes` / `_Triggers`, `AddComponent<AC.Interaction>()`, `.actions = lista`. Hotspot: agregar un
`new AC.Button{ iconID=…, interaction=…, playerAction=AC.PlayerAction.WalkToMarker }` a `useButtons`
(o `invButtons` con `invID`; `provideUnhandledInvInteraction` + `unhandledInvButton` para "cualquier otro
ítem"). Objetos que desaparecen: `AC.RememberVisibility` / `AC.RememberHotspot` con `constantID` único.

**Inventario** (`AC.KickStarter.inventoryManager`): ítem nuevo copiando uno existente con
`JsonUtility.FromJsonOverwrite`, cambiando `id`, `label`, `tex`, `lookActionList`, `lineID` y vaciando
`combineInteractions`. Las combinaciones van en las dos direcciones (en el ítem A hacia B y en B hacia A).

**Menús** (`menuManager.menus`): los elementos son sub-assets de `ARG2026_MenuManager.asset`
(`element.DuplicateSelf(true,false)` + `AddObjectToAsset`). Los menús Unity UI se enlazan a su prefab por
`linkedUiID` = `constantID` del objeto del prefab (`PrefabUtility.LoadPrefabContents` → editar →
`SaveAsPrefabAsset` → `UnloadPrefabContents`).

**Textos e idiomas.** El juego es bilingüe: idioma 1 inglés (por defecto), 2 español. Toda frase,
etiqueta de hotspot, nombre de ítem o texto de menú nuevo necesita su `AC.SpeechLine` en
`speechManager.lines`:

```csharp
var nl = new AC.SpeechLine(id, "", "CristianPlayer2D", es, 3, AC.AC_TextType.Speech, true);
nl.translationText = new System.Collections.Generic.List<string>{ en, es };
spm.lines.Add(nl);  // y la acción con s.lineID = id; id = máximo actual + 1
```

Tipos: `Speech`, `Hotspot`, `InventoryItem`, `MenuElement`. Si cambiás el texto de una frase, cambiá
también `line.text` y sus dos traducciones. Para ubicar frases sin traducir: recorré los
ActionListAssets y buscá `ActionSpeech` con `lineID < 0` o con un ID que no esté en `speechManager.lines`.
(El "Gather text" de AC abre diálogos modales que cuelgan el CLI: ver la memoria `idiomas-ac-gather-text`.)

**Sprites animados:** importar la hoja (`TextureImporter`, `Multiple`, `spritesheet` con un rect por
cuadro, pivote custom), crear el clip con `AnimationUtility.SetObjectReferenceCurve` y el controller.
Para actualizar una animación ya usada en escenas **modificá el clip existente**, no lo borres (cambia el
GUID y las escenas pierden la referencia).

## 6. Probar en Play sin mouse

1. `EditorApplication.isPlaying = true;` y reintentar un eval corto en loop hasta que conteste
   `isPlaying && AC.KickStarter.stateHandler != null` (durante la recarga de dominio el CLI devuelve
   errores: es normal).
2. Cambiar de escena: `EditorSceneManager.LoadSceneInPlayMode(path, new LoadSceneParameters(LoadSceneMode.Single))`.
   (`KickStarter.sceneChanger.ChangeScene` se nos quedó colgado "cargando".)
3. Preparar estado: `AC.GlobalVariables.GetVariable(id).BooleanValue = true;`,
   `AC.KickStarter.runtimeInventory.Add(id,1,false,-1)`, `AC.PlayerMenus.GetMenuWithName("X").TurnOn(false)`.
4. Disparar: `interaction.Interact()`, `AC.KickStarter.playerInteraction.UseHotspot(hotspot, iconID)`,
   `AC.AdvGame.RunActionListAsset(asset)`, combinar con `ri.GetInstance(a).Combine(ri.GetInstance(b), false)`,
   caminar con `navigationManager.navigationEngine.GetPointsArray(desde, hasta, player)` +
   `player.MoveAlongPoints(puntos, false)` (`MoveToPoint` ignora la NavMesh).
5. **Registrar en el tiempo:** el eval vuelve enseguida, así que se cuelga un
   `EditorApplication.update += f` que cada 0,1 s anota lo que cambió (frase en pantalla con
   `KickStarter.dialog.GetLatestSpeech()?.log.fullText`, inventario, variables, posición, renderers
   visibles) y al final escribe un `.txt` y se desuscribe. También conviene escuchar
   `Application.logMessageReceived` para juntar warnings y errores. Después `sleep` y leer el archivo.
6. Salir: `EditorApplication.isPlaying = false;`. Las escenas vuelven como estaban.

Para **ver** algo sin Play: cámara temporal (`new Camera`, ortográfica, `targetTexture` = RenderTexture),
`Render()`, `ReadPixels`, `EncodeToPNG` a un archivo y abrir la imagen. Destruí la cámara al terminar.

## 7. Trampas que ya nos pasaron

| Síntoma | Causa / arreglo |
|---|---|
| `COMPILATION_ERROR` por un miembro que "no existe" | Los nombres de AC 1.82 difieren de la intuición: listá miembros por reflection antes de adivinar. |
| Acciones del asset en null tras Play | No estaban agregadas como sub-asset. |
| `index out of range` en `endings[0]` | Acción nueva sin endings. |
| "Gameobject is not a root in a scene" | `MoveGameObjectToScene` sobre un objeto ya parenteado: quedó un objeto huérfano, borralo. |
| El menú no aparece con `TurnOn` | Los menús *MouseOver* se apagan solos: hace falta una copia con `appearType = Manual`. |
| El validador avisa `Saberes:` | Una frase de Cristian usa una palabra que delata algo que todavía no sabe (`gdd/saberes.json`). |
| Cristian queda de espaldas al usar o hablar con algo | El botón del hotspot tiene *Walk to Marker* + **Face after** y el Marker quedó con rotación 0. En 2D AC lee la rotación Z del Marker como dirección de mirada (`-eulerZ`, 0° = fondo de la pantalla). Rotar el Marker hacia el objetivo sobre el piso (a los pies si es un personaje, a la base si es un objeto): `rotZ = -atan2(dx, dy)`. Marker nuevo = orientarlo en el momento. (Corregido en todas las escenas, 2026-12-05.) |
| `Dialogue: Toggle option` apaga otra opción | `ActionDialogOption.optionNumber` es **el ID de la opción menos uno**, no su ID ni su índice en la lista. Para apagar la opción con ID 4, `optionNumber = 3`. (Pasó con la charla de Papá, 2026-12-05.) |
| Al volver a una escena arranca con otra lista (estado mezclado, nada responde) | Un `ConstantID` agregado por código quedó con id **0**. AC guarda el OnStart de la escena por ConstantID; si el OnStart no tiene uno, guarda 0, y al volver busca el 0 y se queda con el objeto equivocado. **Después de `AddComponent<AC.ConstantID>()` llamá siempre a `AssignInitialValue()`**, y que el OnStart/OnLoad tengan su propio ConstantID. (Pasó en la estación, 2026-12-01.) |
| Cristian gigante o enano en una escena, y no se achica al ir al fondo | Le quedó la escala trabada (`player.lockScale`) por un *Change rendering → Scale: Set* de otra escena; AC 1.82 no la suelta al cambiar de escena. **El OnStart de toda escena arranca con *Change rendering* → Player, Scale: Release.** No tocar el Sorting Map. (Morgue, 2026-12-26, L-013.) |

## 8. Lo que sigue siendo del autor

Commit y push los puede hacer la IA; **el checkin de Unity Version Control lo hace el autor**. Si una
escena del autor quedó con cambios tuyos sin guardar (porque ya estaba dirty), avisale que la guarde.
