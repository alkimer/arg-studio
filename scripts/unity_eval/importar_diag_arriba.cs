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
Importar("cris2_walk_UR_cab115", 22, 0.48816f, 0.02013f, "Walk_UR", 24f);
Importar("cris2_walk_UL_cab115", 22, 0.51184f, 0.02013f, "Walk_UL", 24f);
Importar("cris2_idle_UR_cab115", 1, 0.49709f, 0.00514f, "Idle_UR", 24f);
Importar("cris2_idle_UL_cab115", 1, 0.50291f, 0.00514f, "Idle_UL", 24f);
foreach (var s in ctrl.layers[0].stateMachine.states) if (s.state.name=="Walk_UR"||s.state.name=="Walk_UL"||s.state.name=="WalkJim_UR"||s.state.name=="WalkJim_UL") { s.state.speed = 0.62f; sb.Append(s.state.name+" velocidad 0,62 · clip "+s.state.motion.name+"\n"); }
UnityEditor.EditorUtility.SetDirty(ctrl);
UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
