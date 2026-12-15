// Importa los cuadros de scripts/sprites_sacar_mp3.py (L) o espejar_sacar_mp3.py (R) y arma en CristianPlayer2D.controller
// los estados SacarMP3_<D> y GuardarMP3_<D>. L: n 31, pivote 0.72054f, 0.00515f. R: n 31, pivote 0.29688f, 0.00512f. UL: n 26 (sprites_sacar_mp3_UL.py).
// (Guardar = los mismos cuadros al revés, más rápido). AC los pide por nombre con Character: Animate (Play custom).
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
const string DIR = "UL"; const string N = "cris2_sacar_mp3_" + DIR + "_cab115"; const int n = 26; const float FPS = 12f;
var pivote = new UnityEngine.Vector2(0.62696f, 0.00514f);   // info.json
string raiz = "Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/" + N + "/" + N + "_";
string clips = "Assets/ARG2026/Cristian2dPlayer/v2/";
UnityEditor.AssetDatabase.Refresh();
UnityEditor.AssetDatabase.StartAssetEditing();
try {
  for (int k = 0; k < n; k++) {
    var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(raiz + k.ToString("00") + ".png");
    ti.textureType = UnityEditor.TextureImporterType.Sprite; ti.spriteImportMode = UnityEditor.SpriteImportMode.Single;
    ti.spritePixelsPerUnit = 100; ti.mipmapEnabled = false; ti.alphaIsTransparency = true;
    ti.filterMode = UnityEngine.FilterMode.Bilinear; ti.maxTextureSize = 2048;
    ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
    var st = new UnityEditor.TextureImporterSettings(); ti.ReadTextureSettings(st);
    st.spriteAlignment = (int)UnityEngine.SpriteAlignment.Custom; st.spritePivot = pivote; st.spriteMeshType = UnityEngine.SpriteMeshType.FullRect;
    ti.SetTextureSettings(st); ti.SaveAndReimport();
  }
} finally { UnityEditor.AssetDatabase.StopAssetEditing(); }
var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller");
var sb = new System.Text.StringBuilder();
System.Action<string, bool, float> Estado = (nombre, alReves, vel) => {
  var keys = new UnityEditor.ObjectReferenceKeyframe[n + 1];
  for (int k = 0; k < n; k++) {
    var sp = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(raiz + (alReves ? n - 1 - k : k).ToString("00") + ".png");
    if (sp == null) sb.Append("falta sprite " + k + "\n");
    keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = k / FPS, value = sp };
  }
  keys[n] = new UnityEditor.ObjectReferenceKeyframe { time = n / FPS, value = keys[n - 1].value };
  var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(clips + nombre + ".anim");
  if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, clips + nombre + ".anim"); }
  clip.ClearCurves(); clip.frameRate = FPS;
  UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
  var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = false; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
  UnityEditor.EditorUtility.SetDirty(clip);
  var sm = ctrl.layers[0].stateMachine; UnityEditor.Animations.AnimatorState e = null;
  foreach (var c in sm.states) if (c.state.name == nombre) e = c.state;
  if (e == null) e = sm.AddState(nombre);
  e.motion = clip; e.speed = vel;
  bool otroWD = false; foreach (var c in sm.states) if (c.state.name == "Idle_" + DIR) otroWD = c.state.writeDefaultValues;
  e.writeDefaultValues = otroWD;
  sb.Append(nombre + " " + clip.length.ToString("F2") + " s x" + vel + "\n");
};
Estado("SacarMP3_" + DIR, false, 1.1f);
Estado("GuardarMP3_" + DIR, true, 1.5f);
UnityEditor.EditorUtility.SetDirty(ctrl);
UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
