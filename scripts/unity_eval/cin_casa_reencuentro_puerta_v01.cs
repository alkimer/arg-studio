// Puerta de calle de CasaPadresCristianFrente (23/12/2026): deja de pasar el video viejo del primer ingreso
// (cin_casa_padres_reencuentro.mp4, Cinematica_ReencuentroPapa) porque lo reemplaza la cutscene en tiempo real del interior
// (scripts/unity_eval/cin_casa_reencuentro_v01.cs), que ahora prende CasaPadresReencuentroVisto. No se borra nada: el
// chequeo de la variable salta siempre al cambio de escena y las acciones del video quedan en la lista, sin uso, por si se vuelve.
// Abre la escena en forma ADITIVA (no toca la escena abierta ni sus cambios sin guardar), la guarda si estaba limpia y la cierra.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var path = "Assets/ARG2026/Scenes/CasaPadresCristianFrente.unity";
var activa = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (activa.path == path) return "la escena del frente está abierta como activa: hacerlo a mano";
var sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(path, UnityEditor.SceneManagement.OpenSceneMode.Additive);
var vm = AC.KickStarter.variablesManager; var sb = new System.Text.StringBuilder();
try {
  if (sc.isDirty) return "la escena del frente quedó sucia al abrirla: no la toco";
  AC.ActionList puerta = null;
  foreach (var root in sc.GetRootGameObjects()) foreach (var al in root.GetComponentsInChildren<AC.ActionList>(true)) if (al.name == "Puerta: Abrir") puerta = al;
  if (puerta == null) return "no está Puerta: Abrir";
  var chk = puerta.actions[0] as AC.ActionVarCheck;
  int iEscena = -1; for (int i = 0; i < puerta.actions.Count; i++) if (puerta.actions[i] is AC.ActionScene) iEscena = i;
  if (chk == null || chk.variableID != 12 || iEscena < 0) return "Puerta: Abrir distinta de la esperada: no la toco";
  foreach (var e in chk.endings) { e.resultAction = AC.ResultAction.Skip; e.skipAction = iEscena; }
  chk.comment = "23/12/2026: el primer ingreso ahora es la cutscene en tiempo real del interior («Reencuentro en casa: primera vez»); el video viejo (acciones 1-5) quedó sin uso";
  UnityEditor.EditorUtility.SetDirty(puerta);
  var nombres = new System.Collections.Generic.HashSet<string>(); foreach (var r in sc.GetRootGameObjects()) if (!nombres.Add(r.name)) return "RAÍZ DUPLICADA " + r.name + ": no guardo";
  UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
  bool ok = UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
  sb.Append("guardada " + ok + "\n");
  for (int i = 0; i < puerta.actions.Count; i++) { var a = puerta.actions[i]; sb.Append(i + " " + a.GetType().Name + " → "); foreach (var e in a.endings) sb.Append(e.resultAction + "/" + e.skipAction + " "); sb.Append("\n"); }
} finally { UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true); }
sb.Append("activa " + UnityEngine.SceneManagement.SceneManager.GetActiveScene().name + " sucia " + UnityEngine.SceneManagement.SceneManager.GetActiveScene().isDirty);
return sb.ToString();
