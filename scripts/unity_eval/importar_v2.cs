// Importa los sprites v2 de Cristian y arma un clip por animación; conecta el clip al estado del Animator.
// Lo genera scripts/unity_v2_import.py (las llamadas van en la marca de abajo).
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sb = new System.Text.StringBuilder();
string raiz = "Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/";
string clips = "Assets/ARG2026/Cristian2dPlayer/v2/";
if (!UnityEditor.AssetDatabase.IsValidFolder("Assets/ARG2026/Cristian2dPlayer/v2")) UnityEditor.AssetDatabase.CreateFolder("Assets/ARG2026/Cristian2dPlayer", "v2");
UnityEditor.AssetDatabase.Refresh();
var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller");
System.Action<string, int, float, float, string, float> Importar = (nombre, n, px, py, estado, fps) => {
  var sprites = new UnityEngine.Sprite[n];
  UnityEditor.AssetDatabase.StartAssetEditing();
  try {
    for (int k = 0; k < n; k++) {
      string ruta = raiz + nombre + "/" + nombre + "_" + k.ToString("00") + ".png";
      var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(ruta);
      if (ti == null) { sb.Append("falta " + ruta + "\n"); continue; }
      ti.textureType = UnityEditor.TextureImporterType.Sprite;
      ti.spriteImportMode = UnityEditor.SpriteImportMode.Single;
      ti.spritePixelsPerUnit = 100;
      ti.mipmapEnabled = false;
      ti.alphaIsTransparency = true;
      ti.filterMode = UnityEngine.FilterMode.Bilinear;
      ti.maxTextureSize = 2048;
      ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
      var st = new UnityEditor.TextureImporterSettings(); ti.ReadTextureSettings(st);
      st.spriteAlignment = (int)UnityEngine.SpriteAlignment.Custom; st.spritePivot = new UnityEngine.Vector2(px, py);
      st.spriteMeshType = UnityEngine.SpriteMeshType.FullRect;
      ti.SetTextureSettings(st);
      ti.SaveAndReimport();
    }
  } finally { UnityEditor.AssetDatabase.StopAssetEditing(); }
  for (int k = 0; k < n; k++) sprites[k] = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(raiz + nombre + "/" + nombre + "_" + k.ToString("00") + ".png");
  string rclip = clips + estado + ".anim";
  var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(rclip);
  if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, rclip); }
  clip.ClearCurves(); clip.frameRate = 24;
  var b = UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite");
  // idle animado: el primer cuadro (la pose quieta) se sostiene 3 s antes de empezar los gestos
  float espera = (estado.StartsWith("Idle") && n > 1) ? 3f : 0f;
  var keys = new UnityEditor.ObjectReferenceKeyframe[n];
  for (int k = 0; k < n; k++) keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = (k == 0 ? 0f : espera + k / fps), value = sprites[k] };
  UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, b, keys);
  var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = true; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
  UnityEditor.EditorUtility.SetDirty(clip);
  int conectados = 0;
  foreach (var capa in ctrl.layers) foreach (var cs2 in capa.stateMachine.states) if (cs2.state.name == estado) { cs2.state.motion = clip; cs2.state.speed = 1f; conectados++; }
  sb.Append(nombre + ": " + n + " sprites, clip " + rclip + " (" + clip.length.ToString("F2") + " s), estados conectados " + conectados + "\n");
};
Importar("cris2_idle_D", 181, 0.49047f, 0.00526f, "Idle_D", 12.0f);
Importar("cris2_walk_D", 40, 0.48901f, 0.02155f, "Walk_D", 24f);
Importar("cris2_idle_DR", 1, 0.5f, 0.00528f, "Idle_DR", 24f);
Importar("cris2_walk_DR", 32, 0.45238f, 0.02483f, "Walk_DR", 24f);
Importar("cris2_idle_R", 1, 0.44444f, 0.00526f, "Idle_R", 24f);
Importar("cris2_idle_UR", 1, 0.49709f, 0.00528f, "Idle_UR", 24f);
Importar("cris2_walk_UR", 22, 0.4798f, 0.01573f, "Walk_UR", 24f);
Importar("cris2_idle_U", 1, 0.49438f, 0.00526f, "Idle_U", 24f);
Importar("cris2_walk_U", 26, 0.50275f, 0.00874f, "Walk_U", 24f);
Importar("cris2_idle_UL", 1, 0.49709f, 0.00526f, "Idle_UL", 24f);
Importar("cris2_walk_UL", 21, 0.52344f, 0.01307f, "Walk_UL", 24f);
Importar("cris2_idle_L", 1, 0.54924f, 0.00526f, "Idle_L", 24f);
Importar("cris2_idle_DL", 1, 0.49554f, 0.00439f, "Idle_DL", 24f);
Importar("cris2_walk_DL", 40, 0.55341f, 0.03559f, "Walk_DL", 24f);
Importar("cris2_walk_R", 34, 0.49324f, 0.00351f, "Walk_R", 24f);
Importar("cris2_walk_L", 39, 0.54936f, 0.00526f, "Walk_L", 24f);
UnityEditor.EditorUtility.SetDirty(ctrl);
UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
