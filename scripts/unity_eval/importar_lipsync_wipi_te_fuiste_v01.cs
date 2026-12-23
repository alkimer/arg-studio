// Lipsync de Wipi para el reclamo «You moved to Bahía Blanca… And you left me here.» (cutscene del primer ingreso a la casa,
// 23/12/2026; ver scripts/unity_eval/cin_casa_reencuentro_v01.cs). Igual que importar_lipsync_wipi_v01.cs (que hace el de
// «No hard feelings»), con otro JSON y sin cola del idle: al terminar, la cutscene vuelve a WipiGiradaIzqIdle (el Viterbi
// de output/intros/mashup/scripts/lipsync_wipi_v02.py acerca el último cuadro a la pose del idle).
string JSON = "/Users/marcoustarroz/PycharmProjects/arg-studio/output/intros/mashup/arte/reencuentro-wipi-juego-v02/lipsync/wipi-1-te-fuiste.json";
int IDLE_DESDE = 60;   // sin cola
string W = "Assets/ARG2026/Characters/Wipi/";
var sb = new System.Text.StringBuilder();
var txt = System.IO.File.ReadAllText(JSON);
var m = System.Text.RegularExpressions.Regex.Match(txt, "\"cuadros\":\\s*\\[([^\\]]*)\\]");
var seq = new System.Collections.Generic.List<UnityEngine.Sprite>();
foreach (var s in m.Groups[1].Value.Split(',')) {
  var k = int.Parse(s.Trim());
  seq.Add(UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(W + "Sprites/wipi_girada_izq_habla/wipi_girada_izq_habla_" + k.ToString("000") + ".png")); }
int nHabla = seq.Count;
for (int k = IDLE_DESDE; k < 60; k++)
  seq.Add(UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(W + "Sprites/wipi_girada_izq_idle/wipi_girada_izq_idle_" + k.ToString("000") + ".png"));
int faltan = 0; foreach (var sp in seq) if (sp == null) faltan++;
if (faltan > 0) return "faltan " + faltan + " sprites";
var keys = new UnityEditor.ObjectReferenceKeyframe[seq.Count + 1];
for (int k = 0; k < seq.Count; k++) keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = k / 24f, value = seq[k] };
keys[seq.Count] = new UnityEditor.ObjectReferenceKeyframe { time = seq.Count / 24f, value = seq[seq.Count - 1] };
string ruta = W + "Animaciones/wipi_te_fuiste.anim";
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(ruta);
if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, ruta); }
clip.ClearCurves(); clip.frameRate = 24;
UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = false; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
UnityEditor.EditorUtility.SetDirty(clip);
var cw = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(W + "Animaciones/Wipi.controller");
var sm = cw.layers[0].stateMachine; UnityEditor.Animations.AnimatorState e = null; bool wd = true;
foreach (var c in sm.states) { if (c.state.name == "WipiTeFuiste") e = c.state; if (c.state.name == "WipiGiradaIzqIdle") wd = c.state.writeDefaultValues; }
if (e == null) e = sm.AddState("WipiTeFuiste");
e.motion = clip; e.speed = 1f; e.writeDefaultValues = wd;
UnityEditor.EditorUtility.SetDirty(cw);
UnityEditor.AssetDatabase.SaveAssets();
return "WipiTeFuiste: " + nHabla + " cuadros de habla + " + (60 - IDLE_DESDE) + " de idle = " + (seq.Count / 24f).ToString("F3") + " s";
