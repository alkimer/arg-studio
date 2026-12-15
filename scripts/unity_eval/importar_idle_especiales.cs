// Importa los idles especiales de Cristian (scripts/sprites_idle_axl.py y sprites_idle_kurt.py, sprites_idle_charly.py) y los suma a Idle_D de
// CristianPlayer2D.controller: Blend Tree (0 = quieta de siempre, 1 = axl, 2 = kurt, 3 = charly…) + IdleEspecial.cs, que decide cuándo
// y cuál pasa. Copia a cada cuadro el apoyo de pies del idle 00 (el humo engañaría a ARG → Calcular apoyos: si se corre
// ese menú, volver a correr esto). Para sumar otro: una línea más en cada lista. IMPORTAR = cuáles reimportar ("" = ninguno).
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
const string PARAM = "IdleVariante", IMPORTAR = "charly"; const float FPS = 12f;
string[] ids = { "axl", "kurt", "charly" }; int[] ns = { 82, 88, 125 }; float[] ppu = { 100f, 75f, 75f };
float[] golpe = { 19.5f, 41.7f, 26f };   // cuadro en que suena
string[] sonidos = { "cristian_axl_yeah", "cristian_kurt_guitarra", "cristian_charly_aerosol" };
string raiz = "Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/", clips = "Assets/ARG2026/Cristian2dPlayer/v2/";
string repo = System.Environment.GetFolderPath(System.Environment.SpecialFolder.UserProfile) + "/PycharmProjects/arg-studio/output/personajes/npc_tocho/animaciones_v2/";
var sb = new System.Text.StringBuilder(); var inv = System.Globalization.CultureInfo.InvariantCulture;

var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller");
bool hay = false; foreach (var p in ctrl.parameters) hay |= p.name == PARAM;
if (!hay) ctrl.AddParameter(PARAM, UnityEngine.AnimatorControllerParameterType.Float);
UnityEditor.Animations.AnimatorState e = null;
foreach (var c in ctrl.layers[0].stateMachine.states) if (c.state.name == "Idle_D") e = c.state;
var arbol = e.motion as UnityEditor.Animations.BlendTree;
if (arbol == null) {
  var quieta = e.motion;
  arbol = new UnityEditor.Animations.BlendTree { name = "Idle_D + especial", blendType = UnityEditor.Animations.BlendTreeType.Simple1D, blendParameter = PARAM, useAutomaticThresholds = false };
  UnityEditor.AssetDatabase.CreateAsset(arbol, clips + "Idle_D_especial.asset");
  arbol.AddChild(quieta, 0f); e.motion = arbol;
}
while (arbol.children.Length > 1) arbol.RemoveChild(arbol.children.Length - 1);
IdleEspecial b = null; foreach (var x in e.behaviours) if (x is IdleEspecial y) b = y;
if (b == null) { b = e.AddStateMachineBehaviour<IdleEspecial>(); b.vueltasAntes = 4; b.descanso = 180f; }   // 4 × 18 s = 72 s
b.parametro = PARAM; b.especiales = new IdleEspecial.Especial[ids.Length];
var todos = new System.Collections.Generic.List<UnityEngine.Sprite>();

for (int i = 0; i < ids.Length; i++) {
  string N = "cris2_idle_" + ids[i] + "_D"; int n = ns[i];
  if (System.Array.IndexOf(IMPORTAR.Split(','), ids[i]) >= 0) {
    var pivs = new UnityEngine.Vector2[n];
    string f = repo + N + "/pivotes.txt";
    var lin = System.IO.File.Exists(f) ? System.IO.File.ReadAllLines(f) : null;
    for (int k = 0; k < n; k++) pivs[k] = lin == null ? new UnityEngine.Vector2(0.5f, 0.04545f) : new UnityEngine.Vector2(float.Parse(lin[k].Split(' ')[0], inv), float.Parse(lin[k].Split(' ')[1], inv));
    UnityEditor.AssetDatabase.StartAssetEditing();
    try {
      for (int k = 0; k < n; k++) {
        var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(raiz + N + "/" + N + "_" + k.ToString("00") + ".png");
        ti.textureType = UnityEditor.TextureImporterType.Sprite; ti.spriteImportMode = UnityEditor.SpriteImportMode.Single;
        ti.spritePixelsPerUnit = ppu[i]; ti.mipmapEnabled = false; ti.alphaIsTransparency = true;
        ti.filterMode = UnityEngine.FilterMode.Bilinear; ti.maxTextureSize = 2048;
        ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
        var st = new UnityEditor.TextureImporterSettings(); ti.ReadTextureSettings(st);
        st.spriteAlignment = (int)UnityEngine.SpriteAlignment.Custom; st.spritePivot = pivs[k]; st.spriteMeshType = UnityEngine.SpriteMeshType.FullRect;
        ti.SetTextureSettings(st); ti.SaveAndReimport();
      }
    } finally { UnityEditor.AssetDatabase.StopAssetEditing(); }
  }
  var keys = new UnityEditor.ObjectReferenceKeyframe[n + 1]; UnityEngine.Sprite sp = null;
  for (int k = 0; k < n; k++) {
    sp = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(raiz + N + "/" + N + "_" + k.ToString("00") + ".png");
    if (!sp) return "sin sprite " + N + " " + k;
    todos.Add(sp); keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = k / FPS, value = sp };
  }
  keys[n] = new UnityEditor.ObjectReferenceKeyframe { time = n / FPS, value = sp };
  string rc = clips + "idle_" + ids[i] + ".anim";
  var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(rc);
  if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, rc); }
  clip.ClearCurves(); clip.frameRate = FPS;
  UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
  var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = true; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
  UnityEditor.EditorUtility.SetDirty(clip);
  arbol.AddChild(clip, i + 1);
  var au = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AudioClip>("Assets/ARG2026/Audio/SFX/" + sonidos[i] + ".wav");
  b.especiales[i] = new IdleEspecial.Especial { nombre = "idle_" + ids[i], sonido = au, sonidoEn = golpe[i] / n };
  sb.Append(N + ": " + n + " cuadros, " + clip.length.ToString("F2") + " s, sonido " + (au ? au.name : "NULL") + ", " + sp.texture.format + "\n");
}
UnityEditor.EditorUtility.SetDirty(b); UnityEditor.EditorUtility.SetDirty(arbol); UnityEditor.EditorUtility.SetDirty(ctrl);

var refSp = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(raiz + "cris2_idle_D_cab115/cris2_idle_D_cab115_00.png");
foreach (var g in UnityEditor.AssetDatabase.FindAssets("t:ApoyosSprites")) {
  var a = UnityEditor.AssetDatabase.LoadAssetAtPath<ApoyosSprites>(UnityEditor.AssetDatabase.GUIDToAssetPath(g));
  if (!a.Buscar(refSp, out var ap)) continue;
  a.apoyos.RemoveAll(q => todos.Contains(q.sprite));
  foreach (var s in todos) { var q = ap; q.sprite = s; a.apoyos.Add(q); }
  UnityEditor.EditorUtility.SetDirty(a); sb.Append("apoyos en " + a.name + "\n");
}
UnityEditor.AssetDatabase.SaveAssets();
sb.Append("vueltas " + b.vueltasAntes + ", descanso " + b.descanso + ", hijos " + arbol.children.Length + " umbrales " + string.Join("/", System.Linq.Enumerable.Select(arbol.children, h => h.threshold)));
return sb.ToString();
