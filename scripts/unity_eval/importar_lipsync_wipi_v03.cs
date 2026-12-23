// Lipsync de Wipi v03 (23/12/2026): el cuerpo sigue el bucle de habla en ida y vuelta y solo la boca se sincroniza.
// Marco: «Wipi al hablar hace como unos movimientos epilépticos con las manos ramas… sincronizá la boca nomás, que el
// cuerpo se mueva natural». Cuadros de output/intros/mashup/scripts/lipsync_wipi_v03.py. Importa cada carpeta con los
// ajustes de wipi_girada_izq_habla_000 (mismo lienzo y pivote) y reemplaza el clip de los estados que ya usa la cutscene:
//   WipiTeFuiste       = wipi_te_fuiste_v03 (215)                     → Animaciones/wipi_te_fuiste.anim
//   WipiNoHardFeelings = wipi_no_hard_feelings_v03 (66) + idle 57-59  → Animaciones/wipi_no_hard_feelings.anim
// Misma cantidad de cuadros que la v02: los tiempos de la cutscene no cambian. No toca la escena.
string SRC = "/Users/marcoustarroz/PycharmProjects/arg-studio/output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites/";
string W = "Assets/ARG2026/Characters/Wipi/";
var sb = new System.Text.StringBuilder();
var refTi = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(W + "Sprites/wipi_girada_izq_habla/wipi_girada_izq_habla_000.png");
var ts = new UnityEditor.TextureImporterSettings(); refTi.ReadTextureSettings(ts);
System.Func<string, System.Collections.Generic.List<UnityEngine.Sprite>> Importar = carpeta => {
  string dst = W + "Sprites/" + carpeta;
  if (!UnityEditor.AssetDatabase.IsValidFolder(dst)) UnityEditor.AssetDatabase.CreateFolder(W + "Sprites", carpeta);
  var fs = System.IO.Directory.GetFiles(SRC + carpeta, "*.png"); System.Array.Sort(fs);
  foreach (var f in fs) System.IO.File.Copy(f, dst + "/" + System.IO.Path.GetFileName(f), true);
  UnityEditor.AssetDatabase.Refresh();
  var l = new System.Collections.Generic.List<UnityEngine.Sprite>();
  foreach (var f in fs) {
    string r = dst + "/" + System.IO.Path.GetFileName(f);
    var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(r);
    ti.SetTextureSettings(ts);
    ti.textureType = UnityEditor.TextureImporterType.Sprite; ti.spriteImportMode = UnityEditor.SpriteImportMode.Single;
    ti.spritePixelsPerUnit = refTi.spritePixelsPerUnit; ti.spritePivot = refTi.spritePivot;
    ti.textureCompression = refTi.textureCompression; ti.maxTextureSize = refTi.maxTextureSize;
    foreach (var plat in new[] { "Standalone", "iPhone", "Android", "WebGL" }) {
      var p = refTi.GetPlatformTextureSettings(plat); if (p.overridden) { p.name = plat; ti.SetPlatformTextureSettings(p); } }
    ti.SaveAndReimport();
    l.Add(UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(r));
  }
  return l; };
System.Func<System.Collections.Generic.List<UnityEngine.Sprite>, string, string, string> Clip = (seq, ruta, estado) => {
  foreach (var sp in seq) if (sp == null) return estado + ": falta un sprite\n";
  var keys = new UnityEditor.ObjectReferenceKeyframe[seq.Count + 1];
  for (int k = 0; k < seq.Count; k++) keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = k / 24f, value = seq[k] };
  keys[seq.Count] = new UnityEditor.ObjectReferenceKeyframe { time = seq.Count / 24f, value = seq[seq.Count - 1] };
  var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(ruta);
  if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, ruta); }
  clip.ClearCurves(); clip.frameRate = 24;
  UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
  var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = false; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
  UnityEditor.EditorUtility.SetDirty(clip);
  var cw = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(W + "Animaciones/Wipi.controller");
  UnityEditor.Animations.AnimatorState e = null;
  foreach (var c in cw.layers[0].stateMachine.states) if (c.state.name == estado) e = c.state;
  if (e == null) return estado + ": no existe el estado\n";
  e.motion = clip; UnityEditor.EditorUtility.SetDirty(cw);
  return estado + ": " + seq.Count + " cuadros = " + (seq.Count / 24f).ToString("F3") + " s\n"; };
var tf = Importar("wipi_te_fuiste_v03");
sb.Append(Clip(tf, W + "Animaciones/wipi_te_fuiste.anim", "WipiTeFuiste"));
var nh = Importar("wipi_no_hard_feelings_v03");
for (int k = 57; k < 60; k++) nh.Add(UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(W + "Sprites/wipi_girada_izq_idle/wipi_girada_izq_idle_" + k.ToString("000") + ".png"));
sb.Append(Clip(nh, W + "Animaciones/wipi_no_hard_feelings.anim", "WipiNoHardFeelings"));
UnityEditor.AssetDatabase.SaveAssets();
var s0 = tf[0]; sb.Append("sprite0 " + s0.rect + " pivote " + s0.pivot + " ppu " + s0.pixelsPerUnit);
return sb.ToString();
