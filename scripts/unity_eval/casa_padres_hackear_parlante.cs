// Living de los padres: antes del rayo (caminar al marker, mirar a la derecha, sacar el MP3) y después (guardarlo).
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var path = "Assets/ARG2026/Scenes/CasaPadresCristianInterior.unity";
var sc = UnityEngine.SceneManagement.SceneManager.GetSceneByPath(path); bool yaEstaba = sc.isLoaded;
if (yaEstaba && sc.isDirty) return "la escena tiene cambios sin guardar del autor";
if (!yaEstaba) sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(path, UnityEditor.SceneManagement.OpenSceneMode.Additive);
ARG.ParlanteHackeable par = null; AC.Cutscene tema = null; AC.Marker plant = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<ARG.ParlanteHackeable>(UnityEngine.FindObjectsInactive.Include)) if (x.gameObject.scene == sc && x.name == "parlante_papa_cristian") par = x;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Cutscene>(UnityEngine.FindObjectsInactive.Include)) if (x.gameObject.scene == sc) { if (x.name == "Parlante: suena un tema") tema = x; if (x.name == "Parlante: antes del rayo") return "ya estaba armado"; }
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Marker>(UnityEngine.FindObjectsInactive.Include)) if (x.gameObject.scene == sc && x.name == "Marker tele") plant = x;
var m = UnityEngine.Object.Instantiate(plant.gameObject, plant.transform.parent);
m.name = "Marker hackear parlante"; m.transform.position = new UnityEngine.Vector3(0.10f, -1.49f, 0f);   // el punto pedido es -0,09: AC frena ~0,2 antes viniendo desde el sillón
 m.transform.eulerAngles = new UnityEngine.Vector3(0, 0, 270);
foreach (var cid in m.GetComponents<AC.ConstantID>()) { cid.constantID = 0; cid.AssignInitialValue(true); }
System.Func<string, AC.Action[], AC.Cutscene> Nueva = (nombre, acciones) => {
  var g = new UnityEngine.GameObject(nombre); g.transform.SetParent(tema.transform.parent, false);
  var c = g.AddComponent<AC.Cutscene>(); c.actionListType = AC.ActionListType.PauseGameplay;
  for (int i = 0; i < acciones.Length; i++) { acciones[i].isEnabled = true; acciones[i].id = i; acciones[i].willWait = true; acciones[i].endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd() }; }
  c.actions = new System.Collections.Generic.List<AC.Action>(acciones); return c; };
System.Func<string, bool, AC.ActionCharAnim> Anim = (clip, idle) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharAnim>();
  a.isPlayer = true; a.method = AC.ActionCharAnim.AnimMethodChar.PlayCustom; a.clip2D = clip; a.includeDirection = false; a.layerInt = 0; a.fadeTime = 0f; a.idleAfter = idle; return a; };
var ir = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharPathFind>();
ir.isPlayer = true; ir.marker = m.GetComponent<AC.Marker>(); ir.speed = AC.PathSpeed.Walk; ir.pathFind = true; ir.faceAfter = true;
var antes = Nueva("Parlante: antes del rayo", new AC.Action[] { ir, Anim("SacarMP3_R", false) });
var desp = Nueva("Parlante: después del rayo", new AC.Action[] { Anim("GuardarMP3_R", true) });
var so = new UnityEditor.SerializedObject(par);
so.FindProperty("antesDelRayo").objectReferenceValue = antes; so.FindProperty("despuesDelRayo").objectReferenceValue = desp;
so.FindProperty("salidaDelRayo").vector2Value = new UnityEngine.Vector2(0.9688f, 0.7713f);   // punta_mp3 de info.json
so.ApplyModifiedProperties();
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
bool ok = UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
if (!yaEstaba) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
return "guardada=" + ok;
