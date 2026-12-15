// Cielo vivo de CasaPadresCristianFrente (2026-12-15). NO editar casa_padres_cielo.cs: se genera con casa_padres_cielo_gen.py.
// Capas (Default): Cielo base (-9) < Cielo pintado (-8) < Horizonte (-7) < Nubecitas (-6) < Nubes altas (-5) < Nubes bajas (-4) < Pájaros (-3) < Copas (-1) < fondo sin cielo ni copas (0) < Bichitos (5).
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (s.name != "CasaPadresCristianFrente") return "ESCENA " + s.name;
bool sucia = s.isDirty; var sb = new System.Text.StringBuilder();
string D = "Assets/ARG2026/Efectos/CasaPadresCristianFrente/";
var bg = UnityEngine.GameObject.Find("_SetGeometry/frente-casa-sin-camioneta-con-sombra").GetComponent<UnityEngine.SpriteRenderer>();
var orig = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>("Assets/ARG2026/Scenes/Visuals/CasaPadresCristianFrente/frente-casa-sin-camioneta-con-sombra.png");
System.Action<string, UnityEngine.Vector2, bool> imp = (n, pivot, chico) => {
  var p = D + n + ".png"; UnityEditor.AssetDatabase.ImportAsset(p, UnityEditor.ImportAssetOptions.ForceUpdate);
  var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(p);
  ti.textureType = UnityEditor.TextureImporterType.Sprite; ti.spriteImportMode = UnityEditor.SpriteImportMode.Single; ti.spritePixelsPerUnit = 100;
  var set = new UnityEditor.TextureImporterSettings(); ti.ReadTextureSettings(set); set.spriteAlignment = (int)UnityEngine.SpriteAlignment.Custom; set.spritePivot = pivot; set.spriteMeshType = UnityEngine.SpriteMeshType.FullRect; ti.SetTextureSettings(set);
  ti.mipmapEnabled = false; ti.alphaIsTransparency = true; ti.wrapMode = UnityEngine.TextureWrapMode.Clamp; ti.maxTextureSize = 4096;
  ti.textureCompression = chico ? UnityEditor.TextureImporterCompression.Uncompressed : UnityEditor.TextureImporterCompression.CompressedHQ; ti.SaveAndReimport(); };
imp("frente_sin_cielo", new UnityEngine.Vector2(orig.pivot.x / orig.rect.width, orig.pivot.y / orig.rect.height), false);
imp("cielo_pintado", new UnityEngine.Vector2(0, 1), false); imp("horizonte", new UnityEngine.Vector2(0, 1), false); for (int i = 1; i <= 7; i++) imp("copa_" + i, new UnityEngine.Vector2(0.5f, 0.5f), false); imp("bichito", new UnityEngine.Vector2(0.5f, 0.5f), true); for (int i = 1; i <= 4; i++) imp("nubecita_" + i, new UnityEngine.Vector2(0.5f, 0.5f), false); imp("nubes_altas", new UnityEngine.Vector2(0, 1), false); imp("nubes_bajas", new UnityEngine.Vector2(0, 1), false);
foreach (var a in new[]{"arriba","medio","abajo"}) imp("pajaro_" + a, new UnityEngine.Vector2(0.5f, 0.5f), true);
System.Func<string, UnityEngine.Sprite> sp = n => UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(D + n + ".png");
var mat = bg.sharedMaterial;
// avisar si algo más usa esos órdenes de Default
foreach (var r in UnityEngine.Object.FindObjectsByType<UnityEngine.Renderer>(UnityEngine.FindObjectsInactive.Include, UnityEngine.FindObjectsSortMode.None))
  if (r.sortingLayerName == "Default" && r.sortingOrder >= -9 && r.sortingOrder <= -1 && !r.transform.IsChildOf(bg.transform.root) && r.name != "Cielo base" && r.transform.root.name != "Cielo vivo") sb.Append("AVISO orden " + r.sortingOrder + ": " + r.name + "\n");
// cielo base = fondo original, atrás de todo
var baseGo = UnityEngine.GameObject.Find("Cielo vivo/Cielo base");
var raiz = UnityEngine.GameObject.Find("Cielo vivo"); if (raiz == null) raiz = new UnityEngine.GameObject("Cielo vivo");
raiz.transform.position = UnityEngine.Vector3.zero; raiz.transform.localScale = UnityEngine.Vector3.one;
System.Func<string, UnityEngine.Transform, UnityEngine.GameObject> obj = (n, padre) => { var t = padre.Find(n); var g = t != null ? t.gameObject : new UnityEngine.GameObject(n); g.transform.SetParent(padre, false); return g; };
System.Func<UnityEngine.GameObject, UnityEngine.SpriteRenderer> rend = g => { var r = g.GetComponent<UnityEngine.SpriteRenderer>(); if (r == null) r = g.AddComponent<UnityEngine.SpriteRenderer>(); r.sharedMaterial = mat; r.sortingLayerName = "Default"; return r; };
baseGo = obj("Cielo base", raiz.transform);
baseGo.transform.position = bg.transform.position; baseGo.transform.rotation = bg.transform.rotation; baseGo.transform.localScale = bg.transform.lossyScale;
var rb = rend(baseGo); rb.sprite = orig; rb.sortingOrder = -9; rb.color = bg.color;
bg.sprite = sp("frente_sin_cielo"); UnityEditor.EditorUtility.SetDirty(bg);
float izq = bg.bounds.min.x, arriba = bg.bounds.max.y, ancho = bg.bounds.size.x;
System.Func<string, float, UnityEngine.AnimationClip> clip = (nombre, T) => {
  var p = D + nombre + ".anim"; var c = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(p);
  if (c == null) { c = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(c, p); }
  c.ClearCurves(); c.frameRate = 30; var st = UnityEditor.AnimationUtility.GetAnimationClipSettings(c); st.loopTime = true; st.stopTime = T; UnityEditor.AnimationUtility.SetAnimationClipSettings(c, st); return c; };
System.Func<float[], UnityEngine.AnimationCurve> lineal = k => { var c = new UnityEngine.AnimationCurve(); for (int i = 0; i < k.Length; i += 2) c.AddKey(k[i], k[i + 1]); for (int i = 0; i < c.length; i++) { UnityEditor.AnimationUtility.SetKeyLeftTangentMode(c, i, UnityEditor.AnimationUtility.TangentMode.Linear); UnityEditor.AnimationUtility.SetKeyRightTangentMode(c, i, UnityEditor.AnimationUtility.TangentMode.Linear); } return c; };
System.Action<UnityEngine.GameObject, UnityEngine.AnimationClip, string> animar = (go, c, nombre) => {
  var p = D + nombre + ".controller"; var ac = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(p);
  if (ac == null) ac = UnityEditor.Animations.AnimatorController.CreateAnimatorControllerAtPathWithClip(p, c);
  var an = go.GetComponent<UnityEngine.Animator>(); if (an == null) an = go.AddComponent<UnityEngine.Animator>();
  an.runtimeAnimatorController = ac; an.cullingMode = UnityEngine.AnimatorCullingMode.AlwaysAnimate; };
// nubes: corren un ancho de fondo hacia la izquierda y vuelven (textura periódica)
foreach (var (n, orden, T, desfase, topPx, per) in new[]{("cielo_pintado", -8, 150f, 0f, 0f, /*ANCHO_PLACA*/ / 100f), ("horizonte", -7, 200f, 0f, 196f, /*ANCHO_HORIZ*/ / 100f), ("nubes_altas", -5, 160f, 0.35f, 0f, ancho), ("nubes_bajas", -4, 95f, 0.6f, 0f, ancho)}) {
  string nom = n == "cielo_pintado" ? "Cielo pintado" : n == "horizonte" ? "Horizonte" : n == "nubes_altas" ? "Nubes altas" : "Nubes bajas";
  var g = obj(nom, raiz.transform); var r = rend(g); r.sprite = sp(n); r.sortingOrder = orden; r.color = UnityEngine.Color.white;
  float x0 = izq - desfase * ancho, y0 = arriba - topPx / 100f; g.transform.localPosition = new UnityEngine.Vector3(x0, y0, 0);
  var c = clip("cielo_" + n, T);
  c.SetCurve("", typeof(UnityEngine.Transform), "m_LocalPosition.x", lineal(new[]{0f, x0, T, x0 - per}));
  c.SetCurve("", typeof(UnityEngine.Transform), "m_LocalPosition.y", UnityEngine.AnimationCurve.Constant(0, T, y0));
  c.SetCurve("", typeof(UnityEngine.Transform), "m_LocalPosition.z", UnityEngine.AnimationCurve.Constant(0, T, 0));
  animar(g, c, "cielo_" + n); }
// nubecitas del horizonte: cruzan muy lento por detrás de los árboles
var nubecitas = new System.Collections.Generic.List<(string n, string spr, float[] x, float y)>();
/*NUBECITAS*/
var nc = obj("Nubecitas horizonte", raiz.transform); nc.transform.localPosition = UnityEngine.Vector3.zero;
var cN = clip("nubecitas_horizonte", 300f);
foreach (var a in nubecitas) {
  var g = obj(a.n, nc.transform); var r = rend(g); r.sprite = sp(a.spr); r.sortingOrder = -6; r.color = UnityEngine.Color.white;
  g.transform.localPosition = new UnityEngine.Vector3(a.x[1], a.y, 0);
  cN.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.x", lineal(a.x));
  cN.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.y", UnityEngine.AnimationCurve.Constant(0, 300f, a.y));
  cN.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.z", UnityEngine.AnimationCurve.Constant(0, 300f, 0)); }
animar(nc, cN, "nubecitas_horizonte");
// copas de los árboles del fondo: se mecen 1-2 px
var copas = new System.Collections.Generic.List<(string n, string spr, float[] x, float[] y)>();
/*COPAS*/
var cp = obj("Copas", raiz.transform); cp.transform.localPosition = UnityEngine.Vector3.zero;
var cC = clip("copas_vaiven", 60f);
foreach (var a in copas) {
  var g = obj(a.n, cp.transform); var r = rend(g); r.sprite = sp(a.spr); r.sortingOrder = -1; r.color = UnityEngine.Color.white;
  g.transform.localPosition = new UnityEngine.Vector3(a.x[1], a.y[1], 0);
  cC.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.x", lineal(a.x)); cC.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.y", lineal(a.y));
  cC.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.z", UnityEngine.AnimationCurve.Constant(0, 60f, 0)); }
animar(cp, cC, "copas_vaiven");
// bichitos alrededor del farol de la entrada
var bichos = new System.Collections.Generic.List<(string n, float[] x, float[] y, float[] a)>();
/*BICHOS*/
var bc = obj("Bichitos farol", raiz.transform); bc.transform.localPosition = UnityEngine.Vector3.zero;
var cBi = clip("bichitos_farol", 30f);
foreach (var a in bichos) {
  var g = obj(a.n, bc.transform); var r = rend(g); r.sprite = sp("bichito"); r.sortingOrder = 5; r.color = new UnityEngine.Color(1, 1, 1, 0.8f);
  g.transform.localPosition = new UnityEngine.Vector3(a.x[1], a.y[1], 0);
  cBi.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.x", lineal(a.x)); cBi.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.y", lineal(a.y));
  cBi.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.z", UnityEngine.AnimationCurve.Constant(0, 30f, 0));
  cBi.SetCurve(a.n, typeof(UnityEngine.SpriteRenderer), "m_Color.a", lineal(a.a));
  foreach (var ch in new[]{"r","g","b"}) cBi.SetCurve(a.n, typeof(UnityEngine.SpriteRenderer), "m_Color." + ch, UnityEngine.AnimationCurve.Constant(0, 30f, 1)); }
animar(bc, cBi, "bichitos_farol");
// pájaros
var aves = new System.Collections.Generic.List<(string n, float esc, float[] x, float[] y, float[] ts, int[] fr)>();
/*AVES*/
var pj = obj("Pajaros", raiz.transform); pj.transform.localPosition = UnityEngine.Vector3.zero;
var frames = new[]{ sp("pajaro_arriba"), sp("pajaro_medio"), sp("pajaro_abajo") };
var cB = clip("cielo_pajaros", 97f);
foreach (var a in aves) {
  var g = obj(a.n, pj.transform); var r = rend(g); r.sprite = frames[1]; r.sortingOrder = -3; r.color = new UnityEngine.Color(1, 1, 1, 0.9f);
  g.transform.localScale = new UnityEngine.Vector3(a.esc, UnityEngine.Mathf.Abs(a.esc), 1); g.transform.localPosition = new UnityEngine.Vector3(-8.6f, 6.56f, 0);
  cB.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.x", lineal(a.x));
  cB.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.y", lineal(a.y));
  cB.SetCurve(a.n, typeof(UnityEngine.Transform), "m_LocalPosition.z", UnityEngine.AnimationCurve.Constant(0, 97f, 0));
  var kf = new UnityEditor.ObjectReferenceKeyframe[a.ts.Length];
  for (int i = 0; i < kf.Length; i++) { kf[i].time = a.ts[i]; kf[i].value = frames[a.fr[i]]; }
  UnityEditor.AnimationUtility.SetObjectReferenceCurve(cB, UnityEditor.EditorCurveBinding.PPtrCurve(a.n, typeof(UnityEngine.SpriteRenderer), "m_Sprite"), kf); }
animar(pj, cB, "cielo_pajaros");
UnityEditor.AssetDatabase.SaveAssets();
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
if (!sucia) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); else sb.Append("ESCENA NO GUARDADA: tenía cambios previos sin guardar\n");
sb.Append("ok aves=" + aves.Count + " fondo izq=" + izq + " arriba=" + arriba + " ancho=" + ancho);
return sb.ToString();
