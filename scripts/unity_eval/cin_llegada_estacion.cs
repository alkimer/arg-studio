// Cinemática de llegada a la estación (2026-12-15): video cin_llegada_estacion.mp4 al entrar por primera vez.
// Crea la global VioLlegadaEstacion, el GameObject Cinematica_LlegadaEstacion (VideoPlayer en la cámara)
// y antepone al Cutscene: OnStart: Variable: Check → Engine: Play movie clip → Variable: Set.
// Idempotente: si ya está, no duplica. Correr fuera de Play con EstacionFelipeSola abierta.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (s.name != "EstacionFelipeSola") return "ESCENA " + s.name;
bool estabaSucia = s.isDirty;
var sb = new System.Text.StringBuilder();
// 1) global
var vm = AC.KickStarter.variablesManager;
AC.GVar gv = null;
foreach (var v in vm.vars) if (v.label == "VioLlegadaEstacion") gv = v;
if (gv == null) {
  var ids = new System.Collections.Generic.List<int>(); foreach (var v in vm.vars) ids.Add(v.id);
  gv = new AC.GVar(ids.ToArray()); gv.label = "VioLlegadaEstacion"; gv.type = AC.VariableType.Boolean; gv.BooleanValue = false;
  gv.description = "Ya vio la cinemática de Cristian bajando de la ambulancia en la estación (primera llegada).";
  vm.vars.Add(gv); UnityEditor.EditorUtility.SetDirty(vm); sb.Append("global nueva id=" + gv.id + "\n");
} else sb.Append("global ya existía id=" + gv.id + "\n");
// 2) VideoPlayer
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Video.VideoClip>("Assets/ARG2026/Cinematicas/cin_llegada_estacion.mp4");
var go = UnityEngine.GameObject.Find("Cinematica_LlegadaEstacion");
if (go == null) {
  go = new UnityEngine.GameObject("Cinematica_LlegadaEstacion");
  var cid = go.AddComponent<AC.ConstantID>(); cid.AssignInitialValue(true);
  var vp0 = go.AddComponent<UnityEngine.Video.VideoPlayer>();
  sb.Append("GameObject nuevo\n");
}
var vp = go.GetComponent<UnityEngine.Video.VideoPlayer>();
vp.clip = clip; vp.playOnAwake = false; vp.isLooping = false; vp.waitForFirstFrame = true; vp.skipOnDrop = true;
vp.renderMode = UnityEngine.Video.VideoRenderMode.CameraNearPlane; vp.targetCamera = UnityEngine.Camera.main; vp.targetCameraAlpha = 1f;
vp.aspectRatio = UnityEngine.Video.VideoAspectRatio.FitInside; vp.audioOutputMode = UnityEngine.Video.VideoAudioOutputMode.None;
vp.timeUpdateMode = UnityEngine.Video.VideoTimeUpdateMode.GameTime;
// 3) acciones al principio del OnStart
var cs = UnityEngine.GameObject.Find("_Cutscenes/Cutscene: OnStart").GetComponent<AC.Cutscene>();
bool ya = false; foreach (var a in cs.actions) if (a is AC.ActionMovie) ya = true;
if (!ya) {
  int maxId = 0; foreach (var a in cs.actions) if (a.id > maxId) maxId = a.id;
  foreach (var a in cs.actions) foreach (var e in a.endings) if (e.resultAction == AC.ResultAction.Skip) e.skipAction += 3;
  var chk = UnityEngine.ScriptableObject.CreateInstance<AC.ActionVarCheck>();
  chk.location = AC.VariableLocation.Global; chk.variableID = gv.id; chk.boolCondition = AC.BoolCondition.EqualTo; chk.boolValue = AC.BoolValue.True;
  chk.comment = "¿Ya vio la llegada? sí → sigue normal; no → cinemática";
  chk.endings = new System.Collections.Generic.List<AC.ActionEnd>{ new AC.ActionEnd(3), new AC.ActionEnd(1) };
  var mov = UnityEngine.ScriptableObject.CreateInstance<AC.ActionMovie>();
  mov.movieClipType = AC.MovieClipType.VideoPlayer; mov.videoPlayer = vp; mov.willWait = true; mov.canSkip = false; mov.holdLastFrame = false; mov.pauseWithGame = true;
  mov.comment = "Cristian baja de la ambulancia (cin_llegada_estacion.mp4); termina igual que el PlayerStart";
  mov.endings = new System.Collections.Generic.List<AC.ActionEnd>{ new AC.ActionEnd(2) };
  var set = UnityEngine.ScriptableObject.CreateInstance<AC.ActionVarSet>();
  set.location = AC.VariableLocation.Global; set.variableID = gv.id; set.setVarMethodIntBool = AC.SetVarMethodIntBool.EnteredHere; set.boolValue = AC.BoolValue.True;
  set.endings = new System.Collections.Generic.List<AC.ActionEnd>{ new AC.ActionEnd(3) };
  var nuevas = new AC.Action[]{ chk, mov, set };
  for (int i = 0; i < 3; i++) { nuevas[i].isEnabled = true; nuevas[i].id = maxId + 1 + i; nuevas[i].isAssetFile = false; }
  cs.actions.InsertRange(0, nuevas);
  foreach (var a in cs.actions) a.AssignConstantIDs(false, false);
  sb.Append("acciones insertadas; total=" + cs.actions.Count + "\n");
} else sb.Append("OnStart ya tenía la película\n");
UnityEditor.EditorUtility.SetDirty(cs);
// guardar
var nombres = new System.Collections.Generic.HashSet<string>(); foreach (var r in s.GetRootGameObjects()) if (!nombres.Add(r.name)) return "RAÍZ DUPLICADA " + r.name + " — no guardo (¿Version Control Differences?)";
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
if (!estabaSucia) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); else sb.Append("ESCENA NO GUARDADA: tenía cambios previos sin guardar\n");
UnityEditor.AssetDatabase.SaveAssets();
for (int i = 0; i < 6; i++) { var a = cs.actions[i]; sb.Append(i + " " + a.GetType().Name + " → "); foreach (var e in a.endings) sb.Append(e.resultAction + "/" + e.skipAction + " "); sb.Append("\n"); }
sb.Append("roots=" + s.rootCount);
return sb.ToString();
