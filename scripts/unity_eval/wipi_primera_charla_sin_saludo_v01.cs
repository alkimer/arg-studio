// Marco, 25/12/2026: la primera charla con Wipi arranca por el traje. Saca «Mirá quién volvió…» (línea 372), que repetía el
// reclamo y el «sin rencores, all green» de la cinemática del reencuentro. Idempotente. NO guarda la escena.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
AC.ActionList al = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.ActionList>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Wipi: Hablar") al = x;
if (al == null) return "no está «Wipi: Hablar»";
int i = al.actions.FindIndex(a => a is AC.ActionSpeech s && s.lineID == 372);
if (i < 0) return "ya estaba sacada";
al.actions.RemoveAt(i);
foreach (var a in al.actions) foreach (var e in a.endings) if (e.resultAction == AC.ResultAction.Skip) {
  if (e.skipAction > i) e.skipAction--;
  e.skipActionActual = al.actions[e.skipAction]; }
UnityEditor.EditorUtility.SetDirty(al);
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(al.gameObject.scene);
var sb = new System.Text.StringBuilder(); int n = 0;
foreach (var a in al.actions) { sb.Append(n++ + " " + a.GetType().Name + (a is AC.ActionSpeech s ? " " + s.lineID + " " + s.messageText : "")); foreach (var e in a.endings) sb.Append(" → " + e.resultAction + " " + e.skipAction); sb.Append("\n"); }
return sb.ToString();
