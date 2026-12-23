// Maceta de Wipi durante el abrazo (reencuentro corto, 23/12/2026). Importa
// output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites/wipi_maceta_abrazo (copiados antes a
// Assets/ARG2026/Characters/Wipi/Sprites/wipi_maceta_abrazo/; los arma output/intros/mashup/scripts/maceta_abrazo_v02.py) y
// crea WipiMacetaAbrazo (sin bucle, 24 fps) en Wipi.controller. Es solo la maceta, quieta detrás de la del abrazo: con el
// sprite de Wipi oculto SombrasPersonaje apagaba su sombra y la maceta del abrazo quedaba sin sombra.
string REPO = "/Users/marcoustarroz/PycharmProjects/arg-studio/output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites/wipi_maceta_abrazo/";
string W = "Assets/ARG2026/Characters/Wipi/", N = "wipi_maceta_abrazo";
string raiz = W + "Sprites/" + N + "/" + N + "_";
UnityEditor.AssetDatabase.Refresh();
var t = System.IO.File.ReadAllText(REPO + "info.json");
var mp = System.Text.RegularExpressions.Regex.Match(t, "\"pivote\":\\s*\\[\\s*([0-9.]+),\\s*([0-9.]+)");
var ci = System.Globalization.CultureInfo.InvariantCulture;
var piv = new UnityEngine.Vector2(float.Parse(mp.Groups[1].Value, ci), float.Parse(mp.Groups[2].Value, ci));
int n = System.IO.Directory.GetFiles(REPO, N + "_*.png").Length;
UnityEditor.AssetDatabase.StartAssetEditing();
try {
  for (int k = 0; k < n; k++) {
    var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(raiz + k.ToString("000") + ".png");
    if (ti == null) return "falta " + raiz + k;
    ti.textureType = UnityEditor.TextureImporterType.Sprite; ti.spriteImportMode = UnityEditor.SpriteImportMode.Single;
    ti.spritePixelsPerUnit = 191; ti.mipmapEnabled = false; ti.alphaIsTransparency = true;
    ti.filterMode = UnityEngine.FilterMode.Bilinear; ti.maxTextureSize = 2048;
    ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
    var st = new UnityEditor.TextureImporterSettings(); ti.ReadTextureSettings(st);
    st.spriteAlignment = (int)UnityEngine.SpriteAlignment.Custom; st.spritePivot = piv; st.spriteMeshType = UnityEngine.SpriteMeshType.FullRect;
    ti.SetTextureSettings(st); ti.SaveAndReimport();
  }
} finally { UnityEditor.AssetDatabase.StopAssetEditing(); }
var keys = new UnityEditor.ObjectReferenceKeyframe[n + 1];
for (int k = 0; k < n; k++) keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = k / 24f, value = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(raiz + k.ToString("000") + ".png") };
keys[n] = new UnityEditor.ObjectReferenceKeyframe { time = n / 24f, value = keys[n - 1].value };
foreach (var kf in keys) if (kf.value == null) return "falta un sprite importado";
string ruta = W + "Animaciones/" + N + ".anim";
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(ruta);
if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, ruta); }
clip.ClearCurves(); clip.frameRate = 24;
UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = false; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
UnityEditor.EditorUtility.SetDirty(clip);
var cw = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(W + "Animaciones/Wipi.controller");
var sm = cw.layers[0].stateMachine; UnityEditor.Animations.AnimatorState e = null; bool wd = true;
foreach (var c in sm.states) { if (c.state.name == "WipiMacetaAbrazo") e = c.state; if (c.state.name == "WipiGiradaIzqIdle") wd = c.state.writeDefaultValues; }
if (e == null) e = sm.AddState("WipiMacetaAbrazo");
e.motion = clip; e.speed = 1f; e.writeDefaultValues = wd;
UnityEditor.EditorUtility.SetDirty(cw);
UnityEditor.AssetDatabase.SaveAssets();
return "WipiMacetaAbrazo: " + n + " cuadros, " + (n / 24f).ToString("F2") + " s, pivote " + piv;
