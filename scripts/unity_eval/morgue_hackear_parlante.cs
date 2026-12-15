// Morgue: antes del rayo (caminar al marker, mirar, sacar el MP3) y después (guardarlo). Abre la escena aditiva.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var path = "Assets/ARG2026/Scenes/Morgue.unity";
var sc = UnityEngine.SceneManagement.SceneManager.GetSceneByPath(path); bool yaEstaba = sc.isLoaded;
if (yaEstaba && sc.isDirty) return "Morgue tiene cambios sin guardar del autor";
if (!yaEstaba) sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(path, UnityEditor.SceneManagement.OpenSceneMode.Additive);
ARG.ParlanteHackeable par = null; AC.Cutscene antes = null, desp = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<ARG.ParlanteHackeable>(UnityEngine.FindObjectsInactive.Include)) if (x.gameObject.scene == sc) par = x;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Cutscene>(UnityEngine.FindObjectsInactive.Include)) if (x.gameObject.scene == sc) { if (x.name == "Parlante: antes del rayo") antes = x; if (x.name == "Parlante: después del rayo") desp = x; }
System.Func<string, bool, int, AC.ActionCharAnim> Anim = (clip, idle, id) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharAnim>();
  a.isEnabled = true; a.id = id; a.isPlayer = true; a.method = AC.ActionCharAnim.AnimMethodChar.PlayCustom;
  a.clip2D = clip; a.includeDirection = false; a.layerInt = 0; a.fadeTime = 0f; a.willWait = true; a.idleAfter = idle;
  a.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd() }; return a; };
while (antes.actions.Count > 1) antes.actions.RemoveAt(antes.actions.Count - 1);
antes.actions.Add(Anim("SacarMP3_L", false, 1));   // sin volver al Idle: sostiene la pose mientras sale el rayo
if (desp == null) {
  var g = new UnityEngine.GameObject("Parlante: después del rayo"); g.transform.SetParent(antes.transform.parent, false);
  desp = g.AddComponent<AC.Cutscene>(); desp.actionListType = AC.ActionListType.PauseGameplay;
}
desp.actions = new System.Collections.Generic.List<AC.Action> { Anim("GuardarMP3_L", true, 0) };
var so = new UnityEditor.SerializedObject(par);
so.FindProperty("despuesDelRayo").objectReferenceValue = desp;
so.FindProperty("salidaDelRayo").vector2Value = new UnityEngine.Vector2(0.0207f, 0.7741f);   // punta_mp3 de info.json
so.ApplyModifiedProperties();
UnityEditor.EditorUtility.SetDirty(antes); UnityEditor.EditorUtility.SetDirty(desp);
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
bool ok = UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
if (!yaEstaba) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
return "guardada=" + ok;
