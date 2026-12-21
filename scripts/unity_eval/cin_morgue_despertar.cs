// Cinemática del despertar en la morgue (2026-12-21): Cristian se destapa en la camilla derecha, mira desconcertado y se para
// donde arranca el gameplay (cin_morgue_despertar.mp4). Va DENTRO de la rama de primera vez del Cutscene: OnStart
// (acción 0 = Variable: Check CajonTexto; si es false sigue a la 1 = Set CajonTexto true): se inserta en el índice 2,
// antes de la pausa y de «¿Qué pasó? ¿Qué es esa música exasperante?». No crea variable nueva: CajonTexto ya marca la primera vez.
// Idempotente. Correr fuera de Play con Morgue abierta.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (s.name != "Morgue") return "ESCENA " + s.name;
bool estabaSucia = s.isDirty;
var sb = new System.Text.StringBuilder();
UnityEditor.AssetDatabase.ImportAsset("Assets/ARG2026/Cinematicas/cin_morgue_despertar.mp4");
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Video.VideoClip>("Assets/ARG2026/Cinematicas/cin_morgue_despertar.mp4");
if (clip == null) return "SIN CLIP";
var go = UnityEngine.GameObject.Find("Cinematica_DespertarMorgue");
if (go == null) {
  go = new UnityEngine.GameObject("Cinematica_DespertarMorgue");
  var cid = go.AddComponent<AC.ConstantID>(); cid.AssignInitialValue(true);
  go.AddComponent<UnityEngine.Video.VideoPlayer>(); sb.Append("GameObject nuevo\n");
}
var vp = go.GetComponent<UnityEngine.Video.VideoPlayer>();
vp.clip = clip; vp.playOnAwake = false; vp.isLooping = false; vp.waitForFirstFrame = true; vp.skipOnDrop = true;
vp.renderMode = UnityEngine.Video.VideoRenderMode.CameraNearPlane; vp.targetCamera = UnityEngine.Camera.main; vp.targetCameraAlpha = 1f;
vp.aspectRatio = UnityEngine.Video.VideoAspectRatio.FitInside; vp.audioOutputMode = UnityEngine.Video.VideoAudioOutputMode.None;
vp.timeUpdateMode = UnityEngine.Video.VideoTimeUpdateMode.GameTime;
AC.Cutscene cs = null; foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Cutscene>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Cutscene: OnStart") cs = x;
bool ya = false; foreach (var a in cs.actions) if (a is AC.ActionMovie m && m.videoPlayer == vp) ya = true;
if (!ya) {
  if (!(cs.actions[0] is AC.ActionVarCheck) || !(cs.actions[1] is AC.ActionVarSet)) return "ONSTART DISTINTO AL ESPERADO";
  int maxId = 0; foreach (var a in cs.actions) if (a.id > maxId) maxId = a.id;
  foreach (var a in cs.actions) foreach (var e in a.endings) if (e.resultAction == AC.ResultAction.Skip && e.skipAction >= 2) e.skipAction += 1;
  var mov = UnityEngine.ScriptableObject.CreateInstance<AC.ActionMovie>();
  mov.movieClipType = AC.MovieClipType.VideoPlayer; mov.videoPlayer = vp; mov.willWait = true; mov.canSkip = false; mov.holdLastFrame = false; mov.pauseWithGame = true;
  mov.comment = "Cristian se despierta en la camilla y se para (cin_morgue_despertar.mp4); termina igual que el PlayerStart";
  var fin = new AC.ActionEnd(); fin.resultAction = AC.ResultAction.Continue; mov.endings = new System.Collections.Generic.List<AC.ActionEnd>{ fin };
  mov.isEnabled = true; mov.id = maxId + 1; mov.isAssetFile = false;
  cs.actions.Insert(2, mov);
  foreach (var a in cs.actions) a.AssignConstantIDs(false, false);
  sb.Append("película insertada en 2; total=" + cs.actions.Count + "\n");
} else sb.Append("OnStart ya tenía la película\n");
UnityEditor.EditorUtility.SetDirty(cs);
var nombres = new System.Collections.Generic.HashSet<string>(); foreach (var r in s.GetRootGameObjects()) if (!nombres.Add(r.name)) return "RAÍZ DUPLICADA " + r.name + " — no guardo";
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
if (!estabaSucia) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); else sb.Append("ESCENA NO GUARDADA: tenía cambios previos\n");
UnityEditor.AssetDatabase.SaveAssets();
for (int i = 0; i < cs.actions.Count; i++) { var a = cs.actions[i]; sb.Append(i + " " + a.GetType().Name + " →"); foreach (var e in a.endings) sb.Append(" " + e.resultAction + "/" + e.skipAction); sb.Append("\n"); }
return sb.ToString();
