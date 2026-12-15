// Vida en EstacionFelipeSola (2026-12-15, pedido del autor): farol de pared y tubo fluorescente con variaciones de brillo,
// y una presencia sutil que se mueve atrás de la ventana del kiosco. Sin scripts propios: sprites + Animator.
// NO editar estacion_vida.cs a mano: se genera con `python3 scripts/unity_eval/estacion_vida_gen.py` desde este .tpl.
// Correr fuera de Play con la escena abierta:  unity command script eval --code "$(cat scripts/unity_eval/estacion_vida.cs)" --result-only
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (s.name != "EstacionFelipeSola") return "ESCENA " + s.name;
bool sucia = s.isDirty; var sb = new System.Text.StringBuilder();
string D = "Assets/ARG2026/Efectos/EstacionFelipeSola/";
foreach (var n in new[]{"vida_farol_brillo","vida_farol_baja","vida_tubo_brillo","vida_tubo_baja","vida_presencia"}) {
  var p = D + n + ".png"; UnityEditor.AssetDatabase.ImportAsset(p, UnityEditor.ImportAssetOptions.ForceUpdate);
  var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(p);
  ti.textureType = UnityEditor.TextureImporterType.Sprite; ti.spriteImportMode = UnityEditor.SpriteImportMode.Single; ti.spritePixelsPerUnit = 100;
  ti.mipmapEnabled = false; ti.alphaIsTransparency = true; ti.wrapMode = UnityEngine.TextureWrapMode.Clamp;
  ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ; ti.SaveAndReimport(); }
System.Func<string, UnityEngine.Sprite> sp = n => UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(D + n + ".png");
var bg = UnityEngine.GameObject.Find("Fondo estacion Isaura").GetComponent<UnityEngine.SpriteRenderer>();
float bx = bg.bounds.min.x, by = bg.bounds.max.y; var mat = bg.sharedMaterial;
System.Func<float[], UnityEngine.Vector3> centro = b => new UnityEngine.Vector3(bx + (b[0] + b[2]) / 200f, by - (b[1] + b[3]) / 200f, 0f);
System.Func<UnityEngine.Transform, string, string, UnityEngine.Vector3, int, UnityEngine.SpriteRenderer> hijo = (padre, nombre, sprite, pos, orden) => {
  var t = padre != null ? padre.Find(nombre) : null; UnityEngine.GameObject go = null;
  if (padre == null) go = UnityEngine.GameObject.Find(nombre); else if (t != null) go = t.gameObject;
  if (go == null) go = new UnityEngine.GameObject(nombre);
  if (padre != null) go.transform.SetParent(padre, true);
  go.transform.position = pos; go.transform.localScale = UnityEngine.Vector3.one;
  var sr = go.GetComponent<UnityEngine.SpriteRenderer>(); if (sr == null) sr = go.AddComponent<UnityEngine.SpriteRenderer>();
  sr.sprite = sp(sprite); sr.sharedMaterial = mat; sr.sortingLayerName = "Default"; sr.sortingOrder = orden; sr.color = new UnityEngine.Color(1, 1, 1, 0); return sr; };
// modo 1: parte positiva * amp; -1: parte negativa * amp; 0: base*(1+amp*L)
System.Func<float[], int, float, float, UnityEngine.AnimationCurve> curva = (k, modo, amp, baseV) => {
  var c = new UnityEngine.AnimationCurve();
  for (int i = 0; i < k.Length; i += 4) { float L = k[i + 1], tg = k[i + 2], v, tt;
    if (modo == 0) { v = UnityEngine.Mathf.Max(0.03f, baseV * (1 + amp * L)); tt = baseV * amp * tg; }
    else { float x = modo * L; v = x > 0 ? x * amp : 0; tt = x > 0 ? modo * tg * amp : 0; }
    c.AddKey(new UnityEngine.Keyframe(k[i], v, tt, tt)); }
  return c; };
System.Func<float[], UnityEngine.AnimationCurve> directa = k => { var c = new UnityEngine.AnimationCurve(); for (int i = 0; i < k.Length; i += 4) c.AddKey(new UnityEngine.Keyframe(k[i], k[i + 1], k[i + 2], k[i + 3])); for (int i = 0; i < c.length; i++) { UnityEditor.AnimationUtility.SetKeyLeftTangentMode(c, i, UnityEditor.AnimationUtility.TangentMode.Linear); UnityEditor.AnimationUtility.SetKeyRightTangentMode(c, i, UnityEditor.AnimationUtility.TangentMode.Linear); } return c; };
System.Func<string, float, UnityEngine.AnimationClip> clip = (nombre, T) => {
  var p = D + nombre + ".anim"; var c = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(p);
  if (c == null) { c = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(c, p); }
  c.ClearCurves(); c.frameRate = 30;
  var st = UnityEditor.AnimationUtility.GetAnimationClipSettings(c); st.loopTime = true; st.stopTime = T; UnityEditor.AnimationUtility.SetAnimationClipSettings(c, st); return c; };
System.Action<UnityEngine.AnimationClip, string, float> blanco = (c, path, T) => { foreach (var ch in new[]{"r","g","b"}) c.SetCurve(path, typeof(UnityEngine.SpriteRenderer), "m_Color." + ch, UnityEngine.AnimationCurve.Constant(0, T, 1)); };
System.Action<UnityEngine.GameObject, UnityEngine.AnimationClip, string> animar = (go, c, nombre) => {
  var p = D + nombre + ".controller"; var ac = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(p);
  if (ac == null) ac = UnityEditor.Animations.AnimatorController.CreateAnimatorControllerAtPathWithClip(p, c);
  var an = go.GetComponent<UnityEngine.Animator>(); if (an == null) an = go.AddComponent<UnityEngine.Animator>();
  an.runtimeAnimatorController = ac; an.cullingMode = UnityEngine.AnimatorCullingMode.AlwaysAnimate; an.applyRootMotion = false; };
// ---- 1: farol de pared ----
float[] FAROL = /*FAROL*/; float[] boxF = /*BOX_FAROL*/;
var farol = UnityEngine.GameObject.Find("Farol pared");
var fb = hijo(farol.transform, "Farol brillo", "vida_farol_brillo", centro(boxF), 2);
var fo = hijo(farol.transform, "Farol baja", "vida_farol_baja", centro(boxF), 1);
var cF = clip("vida_farol_pared", 23f);
cF.SetCurve("Farol brillo", typeof(UnityEngine.SpriteRenderer), "m_Color.a", curva(FAROL, 1, 0.55f, 0)); blanco(cF, "Farol brillo", 23f);
cF.SetCurve("Farol baja", typeof(UnityEngine.SpriteRenderer), "m_Color.a", curva(FAROL, -1, 0.75f, 0)); blanco(cF, "Farol baja", 23f);
cF.SetCurve("", typeof(UnityEngine.Rendering.Universal.Light2D), "m_Intensity", curva(FAROL, 0, 0.3f, 1f));
animar(farol, cF, "vida_farol_pared");
// ---- 3: tubo fluorescente ----
float[] TUBO = /*TUBO*/; float[] boxT = /*BOX_TUBO*/;
var tubo = UnityEngine.GameObject.Find("Tubo surtidores");
var tb = hijo(tubo.transform, "Tubo brillo", "vida_tubo_brillo", centro(boxT), 2);
var to = hijo(tubo.transform, "Tubo baja", "vida_tubo_baja", centro(boxT), 1);
var cT = clip("vida_tubo_surtidores", 19f);
cT.SetCurve("Tubo brillo", typeof(UnityEngine.SpriteRenderer), "m_Color.a", curva(TUBO, 1, 0.6f, 0)); blanco(cT, "Tubo brillo", 19f);
cT.SetCurve("Tubo baja", typeof(UnityEngine.SpriteRenderer), "m_Color.a", curva(TUBO, -1, 0.92f, 0)); blanco(cT, "Tubo baja", 19f);
cT.SetCurve("", typeof(UnityEngine.Rendering.Universal.Light2D), "m_Intensity", curva(TUBO, 0, 0.9f, 0.5f));
animar(tubo, cT, "vida_tubo_surtidores");
// ---- 2: presencia atrás de la ventana ----
float[] PX = /*PX*/; float[] PY = /*PY*/; float[] PA = /*PA*/;
var pr = hijo(null, "Presencia ventana", "vida_presencia", new UnityEngine.Vector3(2.8f, -0.24f, 0), 1);
pr.maskInteraction = UnityEngine.SpriteMaskInteraction.VisibleInsideMask;
if (pr.GetComponent<AC.ConstantID>() == null) pr.gameObject.AddComponent<AC.ConstantID>().AssignInitialValue(true);
var cP = clip("vida_presencia_ventana", 41f);
cP.SetCurve("", typeof(UnityEngine.Transform), "m_LocalPosition.x", directa(PX));
cP.SetCurve("", typeof(UnityEngine.Transform), "m_LocalPosition.y", directa(PY));
cP.SetCurve("", typeof(UnityEngine.Transform), "m_LocalPosition.z", UnityEngine.AnimationCurve.Constant(0, 41f, 0));
cP.SetCurve("", typeof(UnityEngine.SpriteRenderer), "m_Color.a", directa(PA)); blanco(cP, "", 41f);
animar(pr.gameObject, cP, "vida_presencia_ventana");
// ---- la presencia se esconde mientras la silueta del chofer cruza la ventana (Telefono: suena) ----
var cs = UnityEngine.GameObject.Find("_Cutscenes/Telefono: suena").GetComponent<AC.Cutscene>();
bool ya = false; foreach (var a in cs.actions) if (a is AC.ActionVisible v0 && v0.obToAffect == pr.gameObject) ya = true;
if (!ya) {
  int maxId = 0; foreach (var a in cs.actions) if (a.id > maxId) maxId = a.id;
  System.Action<int, AC.VisState, bool> ins = (idx, est, antes) => {
    foreach (var a in cs.actions) foreach (var e in a.endings) if (e.resultAction == AC.ResultAction.Skip && (antes ? e.skipAction > idx : e.skipAction >= idx)) e.skipAction++;
    var v = UnityEngine.ScriptableObject.CreateInstance<AC.ActionVisible>(); v.obToAffect = pr.gameObject; v.visState = est; v.affectChildren = false;
    v.comment = "Presencia ventana: no superponer con la silueta del chofer"; v.isEnabled = true; v.id = ++maxId;
    var en = new AC.ActionEnd(); en.resultAction = AC.ResultAction.Continue; v.endings = new System.Collections.Generic.List<AC.ActionEnd>{ en };
    cs.actions.Insert(idx, v); };
  int iV = -1, iI = -1;
  for (int i = 0; i < cs.actions.Count; i++) if (cs.actions[i] is AC.ActionVisible vv && vv.obToAffect != null && vv.obToAffect.name == "Silueta chofer telefono") { if (vv.visState == AC.VisState.Visible && iV < 0) iV = i; if (vv.visState == AC.VisState.Invisible) iI = i; }
  if (iV < 0 || iI < 0) return "no encontré la silueta en Telefono: suena";
  ins(iI + 1, AC.VisState.Visible, false); ins(iV, AC.VisState.Invisible, true);
  foreach (var a in cs.actions) a.AssignConstantIDs(false, false);
  UnityEditor.EditorUtility.SetDirty(cs); sb.Append("Telefono: suena +2 acciones (" + iV + " y " + (iI + 2) + ")\n");
} else sb.Append("Telefono: suena ya escondía la presencia\n");
UnityEditor.AssetDatabase.SaveAssets();
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
if (!sucia) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); else sb.Append("ESCENA NO GUARDADA: tenía cambios previos sin guardar\n");
sb.Append("farol " + fb.transform.position + " tubo " + tb.transform.position + " claves " + cF.length + "/" + cT.length + "/" + cP.length);
return sb.ToString();
