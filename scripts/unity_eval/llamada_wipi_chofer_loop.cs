// Recuadro de la llamada Wipi ↔ chofer (LlamadaWipiUI.prefab), animado en loop (2026-12-14).
// Importa la hoja de scripts/llamada_wipi_chofer_loop.py, crea el clip (curva m_Sprite del UI.Image)
// y le pone un Animator a la Image del prefab. La Image sigue empezando con llamada_wipi_mini.
// El Animator corre en UnscaledTime, para que siga si AC pausa el juego.
// También reimporta llamada_cristian_chofer.png, la de la izquierda, ahora al atardecer después de la lluvia.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
string dir = "Assets/ARG2026/UI/LlamadaSplit/";
UnityEditor.AssetDatabase.ImportAsset(dir + "llamada_cristian_chofer.png", UnityEditor.ImportAssetOptions.ForceUpdate);
string hoja = dir + "llamada_wipi_chofer_loop_sheet.png";
UnityEditor.AssetDatabase.ImportAsset(hoja, UnityEditor.ImportAssetOptions.ForceUpdate);
var json = System.IO.File.ReadAllText("/Users/marcoustarroz/PycharmProjects/arg-studio/output/ui/llamada_telefono/llamada_wipi_chofer_loop/frames.json");
var ms = System.Text.RegularExpressions.Regex.Matches(json, "\"name\": \"([^\"]+)\",\\s*\"x\": (\\d+),\\s*\"y\": (\\d+),\\s*\"w\": (\\d+),\\s*\"h\": (\\d+)");
var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(hoja);
ti.textureType = UnityEditor.TextureImporterType.Sprite;
ti.spriteImportMode = UnityEditor.SpriteImportMode.Multiple;
ti.mipmapEnabled = false;
ti.maxTextureSize = 4096;
ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
ti.alphaIsTransparency = false;
var metas = new System.Collections.Generic.List<UnityEditor.SpriteMetaData>();
foreach (System.Text.RegularExpressions.Match m in ms) {
  var md = new UnityEditor.SpriteMetaData();
  md.name = m.Groups[1].Value;
  md.rect = new UnityEngine.Rect(int.Parse(m.Groups[2].Value), int.Parse(m.Groups[3].Value), int.Parse(m.Groups[4].Value), int.Parse(m.Groups[5].Value));
  md.alignment = (int)UnityEngine.SpriteAlignment.Center;
  md.pivot = new UnityEngine.Vector2(0.5f, 0.5f);
  metas.Add(md);
}
#pragma warning disable 618
ti.spritesheet = metas.ToArray();
#pragma warning restore 618
ti.SaveAndReimport();
var sprites = new System.Collections.Generic.List<UnityEngine.Sprite>();
foreach (var o in UnityEditor.AssetDatabase.LoadAllAssetsAtPath(hoja)) { var sp = o as UnityEngine.Sprite; if (sp != null) sprites.Add(sp); }
sprites.Sort((a, b) => string.CompareOrdinal(a.name, b.name));
if (sprites.Count != metas.Count) return "sprites " + sprites.Count + " de " + metas.Count;
float fps = 12f;
var clip = new UnityEngine.AnimationClip();
clip.frameRate = fps;
var bind = UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.UI.Image), "m_Sprite");
var keys = new UnityEditor.ObjectReferenceKeyframe[sprites.Count + 1];
for (int i = 0; i < sprites.Count; i++) { keys[i].time = i / fps; keys[i].value = sprites[i]; }
keys[sprites.Count].time = sprites.Count / fps; keys[sprites.Count].value = sprites[0];
UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, bind, keys);
var st = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); st.loopTime = true; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, st);
string rutaClip = dir + "llamada_wipi_chofer_loop.anim";
UnityEditor.AssetDatabase.DeleteAsset(rutaClip);
UnityEditor.AssetDatabase.CreateAsset(clip, rutaClip);
string rutaCtrl = dir + "LlamadaWipiChofer.controller";
UnityEditor.AssetDatabase.DeleteAsset(rutaCtrl);
var ctrl = UnityEditor.Animations.AnimatorController.CreateAnimatorControllerAtPathWithClip(rutaCtrl, clip);
string pref = "Assets/ARG2026/UI/LlamadaWipiUI.prefab";
var raiz = UnityEditor.PrefabUtility.LoadPrefabContents(pref);
string donde = "";
foreach (var img in raiz.GetComponentsInChildren<UnityEngine.UI.Image>(true)) {
  if (img.sprite == null || img.sprite.name != "llamada_wipi_mini") continue;
  var an = img.GetComponent<UnityEngine.Animator>();
  if (an == null) an = img.gameObject.AddComponent<UnityEngine.Animator>();
  an.runtimeAnimatorController = ctrl;
  an.updateMode = UnityEngine.AnimatorUpdateMode.UnscaledTime;
  an.cullingMode = UnityEngine.AnimatorCullingMode.AlwaysAnimate;
  donde += img.name + " ";
}
UnityEditor.PrefabUtility.SaveAsPrefabAsset(raiz, pref);
UnityEditor.PrefabUtility.UnloadPrefabContents(raiz);
UnityEditor.AssetDatabase.SaveAssets();
return "sprites " + sprites.Count + ", clip " + clip.length.ToString("0.00") + " s, animator en: " + donde;
