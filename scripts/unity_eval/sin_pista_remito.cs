// «Llamada: corta» (CasaJimExterior): Cristian ya no dice «(Tengo que decirle exactamente lo que dice el remito…)»
// después de que el chofer le corta. Lo hacía demasiado fácil (autor, 2026-12-14). La acción queda desactivada,
// no borrada. La pista sigue siendo el remito (pedido 3421, gasoil), que Cristian leyó en la estación.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
string escena = "Assets/ARG2026/Scenes/CasaJimExterior.unity";
var sc = UnityEngine.SceneManagement.SceneManager.GetSceneByPath(escena);
bool yaAbierta = sc.isLoaded;
if (yaAbierta && sc.isDirty) return "CasaJimExterior está abierta con cambios sin guardar: no la toco";
if (!yaAbierta) sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(escena, UnityEditor.SceneManagement.OpenSceneMode.Additive);
int n = 0;
foreach (var r in sc.GetRootGameObjects()) foreach (var al in r.GetComponentsInChildren<AC.ActionList>(true)) {
  if (al.name != "Llamada: corta") continue;
  foreach (var a in al.actions) { var s = a as AC.ActionSpeech; if (s != null && s.messageText.Contains("exactamente lo que dice el remito")) { s.isEnabled = false; n++; } }
  UnityEditor.EditorUtility.SetDirty(al);
}
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
if (!yaAbierta) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
return "desactivadas " + n;
