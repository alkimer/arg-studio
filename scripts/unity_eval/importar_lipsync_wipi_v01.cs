// Lipsync de Wipi para «No hard feelings! All green bro!» (reencuentro corto, 23/12/2026).
// Arma Assets/ARG2026/Characters/Wipi/Animaciones/wipi_no_hard_feelings.anim (sin bucle, 24 fps) y el estado
// WipiNoHardFeelings en Wipi.controller. El clip son los cuadros del bucle de habla que eligió
// output/intros/mashup/scripts/lipsync_wipi_v02.py (la boca sigue el volumen de la voz) y después la cola del idle girado
// (cuadros IDLE_DESDE..59), que termina justo antes del cuadro 0 del idle: el que trae dibujado el primer cuadro del abrazo.
// No usa sprites nuevos: los de wipi_girada_izq_habla y wipi_girada_izq_idle que ya están importados.
string JSON = "/Users/marcoustarroz/PycharmProjects/arg-studio/output/intros/mashup/arte/reencuentro-wipi-juego-v02/lipsync/wipi-2-no-hard-feelings.json";
int IDLE_DESDE = 57;   // 23/12 (2): 3 cuadros de cola; Marco: «que se abracen enseguida luego de all green bro». Antes 51 y 28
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
string ruta = W + "Animaciones/wipi_no_hard_feelings.anim";
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(ruta);
if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, ruta); }
clip.ClearCurves(); clip.frameRate = 24;
UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = false; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
UnityEditor.EditorUtility.SetDirty(clip);
var cw = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(W + "Animaciones/Wipi.controller");
var sm = cw.layers[0].stateMachine; UnityEditor.Animations.AnimatorState e = null; bool wd = true;
foreach (var c in sm.states) { if (c.state.name == "WipiNoHardFeelings") e = c.state; if (c.state.name == "WipiGiradaIzqIdle") wd = c.state.writeDefaultValues; }
if (e == null) e = sm.AddState("WipiNoHardFeelings");
e.motion = clip; e.speed = 1f; e.writeDefaultValues = wd;
UnityEditor.EditorUtility.SetDirty(cw);
UnityEditor.AssetDatabase.SaveAssets();
return "WipiNoHardFeelings: " + nHabla + " cuadros de habla + " + (60 - IDLE_DESDE) + " de idle = " + (seq.Count / 24f).ToString("F3") + " s";
