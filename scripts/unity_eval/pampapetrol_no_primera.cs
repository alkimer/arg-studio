// «Llamada: quién» (CasaJimExterior): «…PampaPetrol.» deja de ser la primera opción (autor, 2026-12-14).
// Si era la primera, la respuesta se adivinaba sin leer. Pasa al tercer lugar. AC usa los IDs de las opciones,
// no su posición, así que no cambian ni las acciones ni las traducciones.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
string escena = "Assets/ARG2026/Scenes/CasaJimExterior.unity";
var sc = UnityEngine.SceneManagement.SceneManager.GetSceneByPath(escena);
bool yaAbierta = sc.isLoaded;
if (yaAbierta && sc.isDirty) return "CasaJimExterior tiene cambios sin guardar: no la toco";
if (!yaAbierta) sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(escena, UnityEditor.SceneManagement.OpenSceneMode.Additive);
string r = "";
foreach (var g in sc.GetRootGameObjects()) foreach (var c in g.GetComponentsInChildren<AC.Conversation>(true)) {
  if (c.name != "Llamada: quién") continue;
  var op = c.options.Find(o => o.label.Contains("PampaPetrol"));
  if (op == null) return "sin opción PampaPetrol";
  c.options.Remove(op);
  c.options.Insert(System.Math.Min(2, c.options.Count), op);
  UnityEditor.EditorUtility.SetDirty(c);
  foreach (var o in c.options) r += o.ID + ":" + o.label + " | ";
}
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
if (!yaAbierta) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
return r;
