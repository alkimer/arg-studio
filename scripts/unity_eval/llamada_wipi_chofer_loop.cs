// Recuadro de la llamada Wipi ↔ chofer (LlamadaWipiUI.prefab) animado (2026-12-14).
// Dos loops con el mismo cuadro inicial y final, intercalados: A (habla Wipi) → B (habla el chofer) → A …
// Importa las hojas de scripts/llamada_wipi_chofer_loop.py, crea un clip por hoja (curva m_Sprite del UI.Image)
// y el controller LlamadaWipiChofer. El Animator va en la Image «Imagen» del prefab, en UnscaledTime.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
string dir = "Assets/ARG2026/UI/LlamadaSplit/";
string[] nombres = { "llamada_wipi_chofer_loop", "llamada_wipi_chofer_loop_chofer" };
var clips = new System.Collections.Generic.List<UnityEngine.AnimationClip>();
string r = "";
foreach (var nom in nombres) {
  string hoja = dir + nom + "_sheet.png";
  UnityEditor.AssetDatabase.ImportAsset(hoja, UnityEditor.ImportAssetOptions.ForceUpdate);
  var json = System.IO.File.ReadAllText("/Users/marcoustarroz/PycharmProjects/arg-studio/output/ui/llamada_telefono/" + nom + "/frames.json");
  var ms = System.Text.RegularExpressions.Regex.Matches(json, "\"name\": \"([^\"]+)\",\\s*\"x\": (\\d+),\\s*\"y\": (\\d+),\\s*\"w\": (\\d+),\\s*\"h\": (\\d+)");
  var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(hoja);
  ti.textureType = UnityEditor.TextureImporterType.Sprite;
  ti.spriteImportMode = UnityEditor.SpriteImportMode.Multiple;
  ti.mipmapEnabled = false;
  ti.maxTextureSize = 4096;
  ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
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
  if (sprites.Count != metas.Count) return nom + ": sprites " + sprites.Count + " de " + metas.Count;
  float fps = 12f;
  var clip = new UnityEngine.AnimationClip();
  clip.frameRate = fps;
  var bind = UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.UI.Image), "m_Sprite");
  var keys = new UnityEditor.ObjectReferenceKeyframe[sprites.Count + 1];
  for (int i = 0; i < sprites.Count; i++) { keys[i].time = i / fps; keys[i].value = sprites[i]; }
  keys[sprites.Count].time = sprites.Count / fps; keys[sprites.Count].value = sprites[sprites.Count - 1];
  UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, bind, keys);
  var st = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); st.loopTime = false; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, st);
  string rutaClip = dir + nom + ".anim";
  UnityEditor.AssetDatabase.DeleteAsset(rutaClip);
  UnityEditor.AssetDatabase.CreateAsset(clip, rutaClip);
  clips.Add(clip);
  r += nom + " " + sprites.Count + " cuadros " + clip.length.ToString("0.00") + " s; ";
}
string rutaCtrl = dir + "LlamadaWipiChofer.controller";
UnityEditor.AssetDatabase.DeleteAsset(rutaCtrl);
var ctrl = UnityEditor.Animations.AnimatorController.CreateAnimatorControllerAtPath(rutaCtrl);
var sm = ctrl.layers[0].stateMachine;
var sA = sm.AddState("Habla Wipi"); sA.motion = clips[0];
var sB = sm.AddState("Habla el chofer"); sB.motion = clips[1];
sm.defaultState = sA;
foreach (var par in new[] { new[] { sA, sB }, new[] { sB, sA } }) {
  var t = par[0].AddTransition(par[1]);
  t.hasExitTime = true; t.exitTime = 1f; t.duration = 0f; t.hasFixedDuration = true;
}
// Guardar y recargar desde disco: con el controller recién recreado, el prefab quedaba con la referencia en null.
UnityEditor.AssetDatabase.SaveAssets();
UnityEditor.AssetDatabase.ImportAsset(rutaCtrl, UnityEditor.ImportAssetOptions.ForceUpdate);
var ctrlDisco = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.RuntimeAnimatorController>(rutaCtrl);
string pref = "Assets/ARG2026/UI/LlamadaWipiUI.prefab";
var raiz = UnityEditor.PrefabUtility.LoadPrefabContents(pref);
foreach (var img in raiz.GetComponentsInChildren<UnityEngine.UI.Image>(true)) {
  if (img.name != "Imagen") continue;
  var an = img.GetComponent<UnityEngine.Animator>();
  if (an == null) an = img.gameObject.AddComponent<UnityEngine.Animator>();
  an.runtimeAnimatorController = ctrlDisco;
  an.updateMode = UnityEngine.AnimatorUpdateMode.UnscaledTime;
  an.cullingMode = UnityEngine.AnimatorCullingMode.AlwaysAnimate;
  r += "animator en " + img.name;
}
UnityEditor.PrefabUtility.SaveAsPrefabAsset(raiz, pref);
UnityEditor.PrefabUtility.UnloadPrefabContents(raiz);
UnityEditor.AssetDatabase.SaveAssets();
return r;
