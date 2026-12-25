// Final nuevo del reencuentro en casa (Marco, 25/12/2026): se separan del abrazo y Wipi le dice «This time, I'm coming with
// you» mirándolo. Crea, sin tocar la escena:
//   Abrazo_DR_Soltar (Cristian) y WipiMacetaSoltar (Wipi) = cuadros 73→0 de sus clips del abrazo
//   WipiMeVoyConVos = wipi_me_voy_con_vos_v03 (70 cuadros, lipsync_wipi_v03.py)
// Correr después de importar_lipsync_wipi_v03.cs. Idempotente.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
string SRC = "/Users/marcoustarroz/PycharmProjects/arg-studio/output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites/wipi_me_voy_con_vos_v03";
string W = "Assets/ARG2026/Characters/Wipi/", C = "Assets/ARG2026/Cristian2dPlayer/";
string dst = W + "Sprites/wipi_me_voy_con_vos_v03";
const int DESDE = 73;
var refTi = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(W + "Sprites/wipi_girada_izq_habla/wipi_girada_izq_habla_000.png");
var ts = new UnityEditor.TextureImporterSettings(); refTi.ReadTextureSettings(ts);
if (!UnityEditor.AssetDatabase.IsValidFolder(dst)) UnityEditor.AssetDatabase.CreateFolder(W + "Sprites", "wipi_me_voy_con_vos_v03");
var fs = System.IO.Directory.GetFiles(SRC, "*.png"); System.Array.Sort(fs);
foreach (var f in fs) System.IO.File.Copy(f, dst + "/" + System.IO.Path.GetFileName(f), true);
UnityEditor.AssetDatabase.Refresh();
var seq = new System.Collections.Generic.List<UnityEngine.Object>();
foreach (var f in fs) {
  string r = dst + "/" + System.IO.Path.GetFileName(f);
  var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(r);
  ti.SetTextureSettings(ts); ti.textureType = UnityEditor.TextureImporterType.Sprite; ti.spriteImportMode = UnityEditor.SpriteImportMode.Single;
  ti.spritePixelsPerUnit = refTi.spritePixelsPerUnit; ti.spritePivot = refTi.spritePivot; ti.textureCompression = refTi.textureCompression; ti.maxTextureSize = refTi.maxTextureSize;
  foreach (var plat in new[] { "Standalone", "iPhone", "Android", "WebGL" }) { var p = refTi.GetPlatformTextureSettings(plat); if (p.overridden) { p.name = plat; ti.SetPlatformTextureSettings(p); } }
  ti.SaveAndReimport(); seq.Add(UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(r)); }
var bind = UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite");
System.Func<string, string, string, string, System.Collections.Generic.List<UnityEngine.Object>, UnityEditor.EditorCurveBinding, string> Clip = (ctrl, estado, ruta, como, l, b) => {
  foreach (var s in l) if (s == null) return estado + ": FALTA UN SPRITE\n";
  var keys = new UnityEditor.ObjectReferenceKeyframe[l.Count + 1];
  for (int k = 0; k <= l.Count; k++) keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = k / 24f, value = l[System.Math.Min(k, l.Count - 1)] };
  var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(ruta);
  if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, ruta); }
  clip.ClearCurves(); clip.frameRate = 24; UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, b, keys);
  var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = false; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
  UnityEditor.EditorUtility.SetDirty(clip);
  var cw = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(ctrl); var sm = cw.layers[0].stateMachine;
  UnityEditor.Animations.AnimatorState e = null, m = null;
  foreach (var c in sm.states) { if (c.state.name == estado) e = c.state; if (c.state.name == como) m = c.state; }
  if (m == null) return "no está " + como + "\n";
  if (e == null) e = sm.AddState(estado);
  e.motion = clip; e.speed = m.speed; e.writeDefaultValues = m.writeDefaultValues; UnityEditor.EditorUtility.SetDirty(cw);
  return estado + ": " + l.Count + " cuadros\n"; };
System.Func<string, string, string, string, string> AlReves = (ctrl, origen, estado, ruta) => {
  var o = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(origen);
  var b = UnityEditor.AnimationUtility.GetObjectReferenceCurveBindings(o)[0]; var ks = UnityEditor.AnimationUtility.GetObjectReferenceCurve(o, b);
  var l = new System.Collections.Generic.List<UnityEngine.Object>(); for (int k = DESDE; k >= 0; k--) l.Add(ks[k].value);
  return Clip(ctrl, estado, ruta, estado == "Abrazo_DR_Soltar" ? "Abrazo_DR" : "WipiMacetaAbrazo", l, b) + "  " + l[0].name + " → " + l[l.Count - 1].name + "\n"; };
var r1 = Clip(W + "Animaciones/Wipi.controller", "WipiMeVoyConVos", W + "Animaciones/wipi_me_voy_con_vos.anim", "WipiNoHardFeelings", seq, bind);
r1 += AlReves(C + "CristianPlayer2D.controller", C + "v2/Abrazo_DR.anim", "Abrazo_DR_Soltar", C + "v2/Abrazo_DR_Soltar.anim");
r1 += AlReves(W + "Animaciones/Wipi.controller", W + "Animaciones/wipi_maceta_abrazo.anim", "WipiMacetaSoltar", W + "Animaciones/wipi_maceta_soltar.anim");
UnityEditor.AssetDatabase.SaveAssets();
return r1;
