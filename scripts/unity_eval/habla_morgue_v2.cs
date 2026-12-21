// 2026-12-21 (v2, pedido del autor: «que simule decir la frase y luego se quede idle»; «no exageres»):
// 1) Speech Manager: playAnimationForever = false (la boca se mueve solo lo que dura la frase, no hasta el clic) y
//    screenTimeFactor = 0,08 s por letra (≈ 12 letras/s).
// 2) Expresiones más sobrias: línea 1 desconcertado entera; las otras tres neutral.
// 3) Estado Idle_D_quieto (primer cuadro del idle de frente) y, en el OnStart de la morgue, Cristian queda quieto
//    mientras corre el video del despertar y vuelve al idle normal (desde el cuadro 1) cuando termina; antes el idle
//    corría detrás del video y al aparecer estaba a mitad de acomodarse el saco. Idempotente. No guarda la escena.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sb = new System.Text.StringBuilder();
var sp = AC.AdvGame.GetReferences().speechManager;
sp.playAnimationForever = false; sp.screenTimeFactor = 0.08f;
var es = new System.Collections.Generic.Dictionary<int, string> {
  {1187, "[expression:Desconcertado]¿Qué pasó? ¿Qué es esa música exasperante? ¿Dónde estoy?"},
  {1188, "¿Y esto? La servilleta con las instrucciones... O sea que no lo soñé."},
  {1189, "J me dijo que además me daban un mapa y un MP3... ¿Dónde estarán?"},
  {1190, "Los busco y me voy a Felipe Solá. ¿Dónde guardan las cosas de los muertos?"}};
var en = new System.Collections.Generic.Dictionary<int, string> {
  {1187, "[expression:Desconcertado]What happened? What's that maddening music? Where am I?"},
  {1188, "What's this? The napkin with the instructions... So I didn't dream it."},
  {1189, "J told me they'd also give me a map and an MP3... Where could they be?"},
  {1190, "I find them and I'm off to Felipe Solá. Where do they keep dead people's things?"}};
foreach (var l in sp.lines) if (es.ContainsKey(l.lineID) && l.scene == "Morgue" && l.translationText.Count >= 2) { l.translationText[0] = en[l.lineID]; l.translationText[1] = es[l.lineID]; sb.Append(l.lineID + " "); }
UnityEditor.EditorUtility.SetDirty(sp);

// estado quieto
string rclip = "Assets/ARG2026/Cristian2dPlayer/v2/Idle_D_quieto.anim";
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(rclip);
if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, rclip); }
var spr = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>("Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/cris2_idle_D_cab115/cris2_idle_D_cab115_00.png");
clip.ClearCurves(); clip.frameRate = 12;
UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"),
  new[]{ new UnityEditor.ObjectReferenceKeyframe{time=0, value=spr}, new UnityEditor.ObjectReferenceKeyframe{time=1f/12, value=spr} });
var cset = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cset.loopTime = true; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cset);
var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller");
var sm = ctrl.layers[0].stateMachine; UnityEditor.Animations.AnimatorState q = null;
foreach (var c in sm.states) if (c.state.name == "Idle_D_quieto") q = c.state;
if (q == null) q = sm.AddState("Idle_D_quieto");
q.motion = clip; UnityEditor.EditorUtility.SetDirty(ctrl); sb.Append("| estado ok ");
UnityEditor.AssetDatabase.SaveAssets();

// OnStart de la morgue
AC.Cutscene cs = null;
foreach (var c in UnityEngine.Object.FindObjectsByType<AC.Cutscene>()) if (c.name == "Cutscene: OnStart") cs = c;
bool ya = false; foreach (var a in cs.actions) if (a is AC.ActionCharAnim ca && ca.clip2D == "Idle_D_quieto") ya = true;
if (!ya) {
  int iVideo = -1; for (int i = 0; i < cs.actions.Count; i++) if (cs.actions[i] is AC.ActionMovie m && !m.prepareOnly && m.willWait) { iVideo = i; break; }
  int iPrep = -1; for (int i = 0; i < cs.actions.Count; i++) if (cs.actions[i] is AC.ActionMovie m && m.prepareOnly) { iPrep = i; break; }
  // después del video: volver al idle
  var reset = AC.ActionCharAnim.CreateNew_SpritesUnity_ResetToIdle(null); reset.isPlayer = true;
  int insR = iVideo + 1;
  foreach (var a in cs.actions) foreach (var e in a.endings) if (e.resultAction == AC.ResultAction.Skip && e.skipAction >= insR) e.skipAction += 1;
  cs.actions.Insert(insR, reset);
  // antes del prepare (pantalla en negro): quieto
  var quieto = AC.ActionCharAnim.CreateNew_SpritesUnity_PlayCustom(null, "Idle_D_quieto", false, 0, 0f, false, false); quieto.isPlayer = true;
  int insQ = iPrep;
  foreach (var a in cs.actions) foreach (var e in a.endings) if (e.resultAction == AC.ResultAction.Skip && e.skipAction >= insQ) e.skipAction += 1;
  cs.actions.Insert(insQ, quieto);
  UnityEditor.EditorUtility.SetDirty(cs);
  UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(cs.gameObject.scene);
}
for (int i = 0; i < cs.actions.Count; i++) { var a = cs.actions[i]; sb.Append("\n" + i + " " + a.GetType().Name + (a is AC.ActionCharAnim cc ? " " + cc.method + " " + cc.clip2D : "")); foreach (var e in a.endings) if (e.resultAction == AC.ResultAction.Skip) sb.Append(" skip→" + e.skipAction); }
return sb.ToString();
