// Cielo y árbol vivos de CasaJimExterior (2026-12-15). NO editar casa_jim_cielo.cs: se genera con casa_jim_cielo_gen.py.
// Capas (Default): Cielo base (-9) < Cielo pintado (-8) < Nubes altas (-5) < Nubes bajas (-4) < Hojas de relleno (-2) < Ramilletes (-1) < fondo sin cielo ni hojas (0).
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (s.name != "CasaJimExterior") return "ESCENA " + s.name;
bool sucia = s.isDirty; var sb = new System.Text.StringBuilder();
string D = "Assets/ARG2026/Efectos/CasaJimExterior/";
var bg = UnityEngine.GameObject.Find("_SetGeometry/frente-casa-jim-sin-telefono-con-sombra-y-cable").GetComponent<UnityEngine.SpriteRenderer>();
var orig = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>("Assets/ARG2026/Scenes/Visuals/CasaJimExterior/frente-casa-jim-lluvia-pasillo-ventana.png");
UnityEditor.AssetDatabase.Refresh();
System.Action<string, UnityEngine.Vector2> imp = (n, pivot) => {
  var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(D + n + ".png");
  ti.textureType = UnityEditor.TextureImporterType.Sprite; ti.spriteImportMode = UnityEditor.SpriteImportMode.Single; ti.spritePixelsPerUnit = 100;
  var set = new UnityEditor.TextureImporterSettings(); ti.ReadTextureSettings(set); set.spriteAlignment = (int)UnityEngine.SpriteAlignment.Custom; set.spritePivot = pivot; set.spriteMeshType = UnityEngine.SpriteMeshType.FullRect; ti.SetTextureSettings(set);
  ti.mipmapEnabled = false; ti.alphaIsTransparency = true; ti.wrapMode = UnityEngine.TextureWrapMode.Clamp; ti.maxTextureSize = 4096;
  ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ; ti.SaveAndReimport(); };
var AI = new UnityEngine.Vector2(0, 1);
imp("frente_sin_cielo", new UnityEngine.Vector2(orig.pivot.x / orig.rect.width, orig.pivot.y / orig.rect.height));
foreach (var n in new[]{"cielo_base","cielo_pintado","nubes_altas","nubes_bajas","hojas_relleno"}) imp(n, AI);
for (int i = 1; i <= /*N*/; i++) imp("ramillete_" + i, new UnityEngine.Vector2(0.5f, 0.5f));
System.Func<string, UnityEngine.Sprite> sp = n => UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(D + n + ".png");
foreach (var r in UnityEngine.Object.FindObjectsByType<UnityEngine.Renderer>(UnityEngine.FindObjectsInactive.Include))
  if (r.sortingLayerName == "Default" && r.sortingOrder >= -9 && r.sortingOrder <= -1 && r.transform.root.name != "Cielo vivo") sb.Append("AVISO orden " + r.sortingOrder + ": " + r.name + "\n");
var mat = bg.sharedMaterial;
var raiz = UnityEngine.GameObject.Find("Cielo vivo"); if (raiz == null) raiz = new UnityEngine.GameObject("Cielo vivo");
// la raíz queda en la esquina de arriba a la izquierda del fondo y con su misma escala: adentro, 1 unidad = 100 px del fondo
raiz.transform.rotation = bg.transform.rotation; raiz.transform.localScale = bg.transform.lossyScale;
raiz.transform.position = bg.transform.TransformPoint(new UnityEngine.Vector3(-orig.pivot.x / 100f, (orig.rect.height - orig.pivot.y) / 100f, 0));
System.Func<string, UnityEngine.Transform, UnityEngine.GameObject> obj = (n, padre) => { var t = padre.Find(n); var g = t != null ? t.gameObject : new UnityEngine.GameObject(n); g.transform.SetParent(padre, false); return g; };
System.Func<string, UnityEngine.Transform, string, int, UnityEngine.GameObject> capa = (n, padre, spr, orden) => { var g = obj(n, padre); var r = g.GetComponent<UnityEngine.SpriteRenderer>(); if (r == null) r = g.AddComponent<UnityEngine.SpriteRenderer>(); r.sharedMaterial = mat; r.sortingLayerName = "Default"; r.sortingOrder = orden; r.sprite = sp(spr); r.color = bg.color; return g; };
System.Func<string, float, UnityEngine.AnimationClip> clip = (nombre, T) => {
  var p = D + nombre + ".anim"; var c = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(p);
  if (c == null) { c = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(c, p); }
  c.ClearCurves(); c.frameRate = 30; var st = UnityEditor.AnimationUtility.GetAnimationClipSettings(c); st.loopTime = true; st.stopTime = T; UnityEditor.AnimationUtility.SetAnimationClipSettings(c, st); return c; };
System.Func<float[], UnityEngine.AnimationCurve> lineal = k => { var kf = new UnityEngine.Keyframe[k.Length / 2]; for (int i = 0; i < kf.Length; i++) {
    float a = i > 0 ? (k[2*i+1] - k[2*i-1]) / (k[2*i] - k[2*i-2]) : 0, b = i < kf.Length - 1 ? (k[2*i+3] - k[2*i+1]) / (k[2*i+2] - k[2*i]) : 0; kf[i] = new UnityEngine.Keyframe(k[2*i], k[2*i+1], a, b); } return new UnityEngine.AnimationCurve(kf); };
System.Action<UnityEngine.GameObject, UnityEngine.AnimationClip, string> animar = (go, c, nombre) => {
  var p = D + nombre + ".controller"; var ac = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(p);
  if (ac == null) ac = UnityEditor.Animations.AnimatorController.CreateAnimatorControllerAtPathWithClip(p, c);
  var an = go.GetComponent<UnityEngine.Animator>(); if (an == null) an = go.AddComponent<UnityEngine.Animator>();
  an.runtimeAnimatorController = ac; an.cullingMode = UnityEngine.AnimatorCullingMode.AlwaysAnimate; };
var TT = typeof(UnityEngine.Transform);
capa("Cielo base", raiz.transform, "cielo_base", -9).transform.localPosition = new UnityEngine.Vector3(/*X0*/, 0, 0);
capa("Hojas de relleno", raiz.transform, "hojas_relleno", -2).transform.localPosition = new UnityEngine.Vector3(/*RELLX*/, 0, 0);
bg.sprite = sp("frente_sin_cielo"); UnityEditor.EditorUtility.SetDirty(bg);
// nubes: corren un período hacia la izquierda y vuelven (textura periódica). El desfase va en el arranque del clip: la textura mide pantalla + un período
foreach (var (nom, n, orden, T, des) in new[]{("Cielo pintado", "cielo_pintado", -8, 150f, 0f), ("Nubes altas", "nubes_altas", -5, 170f, 0.35f), ("Nubes bajas", "nubes_bajas", -4, 110f, 0.6f)}) {
  var g = capa(nom, raiz.transform, n, orden); float a = /*X0*/, per = /*PER*/, m = T * (1 - des); g.transform.localPosition = new UnityEngine.Vector3(a - per * des, 0, 0);
  var c = clip("cielo_" + n, T);
  c.SetCurve("", TT, "m_LocalPosition.x", lineal(des == 0 ? new[]{0f, a, T, a - per} : new[]{0f, a - per * des, m - 0.001f, a - per, m, a, T, a - per * des}));
  c.SetCurve("", TT, "m_LocalPosition.y", UnityEngine.AnimationCurve.Constant(0, T, 0)); c.SetCurve("", TT, "m_LocalPosition.z", UnityEngine.AnimationCurve.Constant(0, T, 0));
  animar(g, c, "cielo_" + n); }
var ram = new System.Collections.Generic.List<(string n, string spr, float[] x, float[] y, float[] g)>();
/*RAMILLETES*/
var cp = obj("Hojas del arbol", raiz.transform); cp.transform.localPosition = UnityEngine.Vector3.zero;
var cC = clip("hojas_vaiven", 60f);
foreach (var a in ram) {
  var g = capa(a.n, cp.transform, a.spr, -1); g.transform.localPosition = new UnityEngine.Vector3(a.x[1], a.y[1], 0);
  cC.SetCurve(a.n, TT, "m_LocalPosition.x", lineal(a.x)); cC.SetCurve(a.n, TT, "m_LocalPosition.y", lineal(a.y)); cC.SetCurve(a.n, TT, "m_LocalPosition.z", UnityEngine.AnimationCurve.Constant(0, 60f, 0));
  cC.SetCurve(a.n, TT, "localEulerAnglesRaw.x", UnityEngine.AnimationCurve.Constant(0, 60f, 0)); cC.SetCurve(a.n, TT, "localEulerAnglesRaw.y", UnityEngine.AnimationCurve.Constant(0, 60f, 0)); cC.SetCurve(a.n, TT, "localEulerAnglesRaw.z", lineal(a.g)); }
animar(cp, cC, "hojas_vaiven");
UnityEditor.AssetDatabase.SaveAssets();
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
if (!sucia) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); else sb.Append("ESCENA NO GUARDADA: tenía cambios previos sin guardar\n");
sb.Append("ok ramilletes=" + ram.Count + " raiz=" + raiz.transform.position + " esc=" + raiz.transform.localScale + " fondo=" + bg.bounds.min + bg.bounds.max);
return sb.ToString();
