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
Importar("cris2_walk_D_cab115", 40, 0.48901f, 0.02097f, "Walk_D", 24f);
Importar("cris2_walk_DR_cab115", 32, 0.45238f, 0.02425f, "Walk_DR", 24f);
Importar("cris2_walk_UR_cab115", 22, 0.4798f, 0.0153f, "Walk_UR", 24f);
Importar("cris2_walk_U_cab115", 26, 0.50275f, 0.00853f, "Walk_U", 24f);
Importar("cris2_walk_UL_cab115", 21, 0.52344f, 0.01276f, "Walk_UL", 24f);
Importar("cris2_walk_L_cab115", 39, 0.54936f, 0.00512f, "Walk_L", 24f);
Importar("cris2_walk_DL_cab115", 40, 0.55341f, 0.03477f, "Walk_DL", 24f);
Importar("cris2_walk_D28_cab115", 45, 0.49639f, 0.07862f, "WalkJim_D", 24f);
Importar("cris2_walk_U28_cab115", 25, 0.49381f, 0.04248f, "WalkJim_U", 24f);
Importar("cris2_idle_D_cab115", 181, 0.49047f, 0.00512f, "Idle_D", 12.0f);
Importar("cris2_idle_DR_cab115", 1, 0.5f, 0.00515f, "Idle_DR", 24f);
Importar("cris2_idle_UR_cab115", 1, 0.49709f, 0.00514f, "Idle_UR", 24f);
Importar("cris2_idle_U_cab115", 1, 0.49438f, 0.00512f, "Idle_U", 24f);
Importar("cris2_idle_UL_cab115", 1, 0.49709f, 0.00513f, "Idle_UL", 24f);
Importar("cris2_idle_L_cab115", 1, 0.54924f, 0.00512f, "Idle_L", 24f);
Importar("cris2_idle_DL_cab115", 1, 0.49554f, 0.00427f, "Idle_DL", 24f);
Importar("cris2_idle_D28_cab115", 1, 0.49609f, 0.00426f, "IdleJim_D", 24f);
Importar("cris2_idle_U28_cab115", 1, 0.49613f, 0.0051f, "IdleJim_U", 24f);
{ var tk = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(clips + "Talk_D.anim"); var sp = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(raiz + "cris2_idle_D_cab115/cris2_idle_D_cab115_00.png");
  var bt = UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"); UnityEditor.AnimationUtility.SetObjectReferenceCurve(tk, bt, new[]{ new UnityEditor.ObjectReferenceKeyframe{ time = 0f, value = sp } }); UnityEditor.EditorUtility.SetDirty(tk); sb.Append("Talk_D → " + (sp ? sp.name : "NULL") + "\n"); }
UnityEditor.EditorUtility.SetDirty(ctrl);
UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
