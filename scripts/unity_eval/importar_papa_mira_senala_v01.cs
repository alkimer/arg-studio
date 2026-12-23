// Papá «mira a Cristian y señala la tele» para la cutscene «Reencuentro en casa: primera vez» (23/12/2026).
// Marco: «el papá lo mira a Cristian, y luego señala la tele cuando dice lo de Kelin». Sprites de
// output/cinematicas/cin_casa_reencuentro/sprites_papa_mira_senala_v01.py (Kling 3 Pro + boca sincronizada).
// Importa las dos hojas con los mismos ajustes que papa_hablar_full_a, las corta en 528×584 (pivote abajo al centro,
// PPU 44,042 = tamaño del idle) y arma Characters/Papa/papa_mira_senala.anim (12 fps, sin bucle) -> estado
// PapaMiraSenala en Papa.controller. No toca la escena.
string SRC = "/Users/marcoustarroz/PycharmProjects/arg-studio/output/cinematicas/cin_casa_reencuentro/sprites/papa_mira_senala/";
string DST = "Assets/ARG2026/Characters/Papa/Sprites/";
var sb = new System.Text.StringBuilder();
var meta = System.IO.File.ReadAllText(SRC + "cuadros.json");
float ppu = float.Parse(System.Text.RegularExpressions.Regex.Match(meta, "\"ppu\":\\s*([0-9.]+)").Groups[1].Value, System.Globalization.CultureInfo.InvariantCulture);
var refTi = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(DST + "papa_hablar_full_a.png");
var todos = new System.Collections.Generic.List<UnityEngine.Sprite>();
int W = 528, H = 584, idx = 0;
foreach (var h in new[] { "a", "b" }) {
  string nom = "papa_mira_senala_" + h + ".png";
  System.IO.File.Copy(SRC + nom, DST + nom, true);
  UnityEditor.AssetDatabase.ImportAsset(DST + nom, UnityEditor.ImportAssetOptions.ForceUpdate);
  var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(DST + nom);
  var ts = new UnityEditor.TextureImporterSettings(); refTi.ReadTextureSettings(ts); ti.SetTextureSettings(ts);
  ti.textureType = UnityEditor.TextureImporterType.Sprite;
  ti.spriteImportMode = UnityEditor.SpriteImportMode.Multiple;
  ti.spritePixelsPerUnit = ppu;
  ti.textureCompression = refTi.textureCompression; ti.maxTextureSize = refTi.maxTextureSize;
  foreach (var plat in new[] { "Standalone", "iPhone", "Android", "WebGL" }) {
    var p = refTi.GetPlatformTextureSettings(plat);
    if (p.overridden) { p.name = plat; ti.SetPlatformTextureSettings(p); }
  }
  var tex = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Texture2D>(DST + nom);
  int n = h == "a" ? 49 : 12, alto = ((n + 6) / 7) * H;   // alto real del PNG (tex.height viene reducido por maxTextureSize)
  var ms = new UnityEditor.SpriteMetaData[n];
  for (int k = 0; k < n; k++) {
    ms[k] = new UnityEditor.SpriteMetaData { name = "papa_mira_senala_" + (idx + k).ToString("00"),
      rect = new UnityEngine.Rect((k % 7) * W, alto - (k / 7 + 1) * H, W, H),
      alignment = (int)UnityEngine.SpriteAlignment.Custom, pivot = new UnityEngine.Vector2(0.5f, 0f) };
  }
  #pragma warning disable 618
  ti.spritesheet = ms;
  #pragma warning restore 618
  ti.SaveAndReimport();
  var d = new System.Collections.Generic.Dictionary<string, UnityEngine.Sprite>();
  foreach (var o in UnityEditor.AssetDatabase.LoadAllAssetsAtPath(DST + nom)) if (o is UnityEngine.Sprite) d[o.name] = (UnityEngine.Sprite)o;
  for (int k = 0; k < n; k++) { string s = "papa_mira_senala_" + (idx + k).ToString("00"); todos.Add(d.ContainsKey(s) ? d[s] : null); }
  idx += n;
  sb.Append(nom + " " + (7 * W) + "x" + alto + " (textura " + tex.width + "x" + tex.height + ")" + " -> " + d.Count + " sprites\n");
}
foreach (var sp in todos) if (sp == null) return sb + "falta un sprite";
var keys = new UnityEditor.ObjectReferenceKeyframe[todos.Count + 1];
for (int k = 0; k < todos.Count; k++) keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = k / 12f, value = todos[k] };
keys[todos.Count] = new UnityEditor.ObjectReferenceKeyframe { time = todos.Count / 12f, value = todos[todos.Count - 1] };
string ruta = "Assets/ARG2026/Characters/Papa/papa_mira_senala.anim";
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(ruta);
if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, ruta); }
clip.ClearCurves(); clip.frameRate = 12;
UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = false; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
UnityEditor.EditorUtility.SetDirty(clip);
var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Characters/Papa/Papa.controller");
var sm = ctrl.layers[0].stateMachine; UnityEditor.Animations.AnimatorState e = null; bool wd = true;
foreach (var c in sm.states) { if (c.state.name == "PapaMiraSenala") e = c.state; if (c.state.name == "PapaHeySon") wd = c.state.writeDefaultValues; }
if (e == null) e = sm.AddState("PapaMiraSenala");
e.motion = clip; e.speed = 1f; e.writeDefaultValues = wd;
UnityEditor.EditorUtility.SetDirty(ctrl);
UnityEditor.AssetDatabase.SaveAssets();
var s0 = todos[0];
sb.Append("PapaMiraSenala: " + todos.Count + " cuadros = " + (todos.Count / 12f).ToString("F3") + " s; sprite0 " + s0.bounds.size + " (idle 3.93x4.36 a escala 0.33 => " + (s0.bounds.size * 0.33f) + ")");
return sb.ToString();
