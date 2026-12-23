// Reencuentro con Wipi dentro del juego (intro Mashup, 22/12/2026). Importa los cuadros de
// output/intros/mashup/scripts/sprites_reencuentro_v01.py y arma:
//  · CristianPlayer2D.controller: Agacharse_DL (una vez), Cuclillas_DL y CuclillasHabla_DL (en bucle).
//    AC los pide por nombre con Character: Animate (Play custom), como SacarMP3_<D>.
//  · Wipi.controller: WipiGiradaIdle y WipiGiradaHabla (en bucle).
//  · CristianPlayer2D.controller: Abrazo_DL (una vez, queda en el último cuadro). El abrazo lo dibuja Cristian: mientras
//    dura se oculta solo el sprite de Wipi (sus sombras quedan). Pivote en los pies de Cristian (ubicados en el cuadro 0
//    del abrazo con matchTemplate contra cris2_cuclillas_DL_000) y 66,69 px por unidad = 100 / 1,4994 (px del abrazo por
//    px de Cristian), así Cristian no cambia de tamaño; Wipi queda a 1,2265 unidades a su izquierda, 0,018 más arriba.
// Pivotes de cada info.json. Cristian: 100 px por unidad; Wipi: 191, como wipi_idle_sheet (misma escala de píxel).
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sb = new System.Text.StringBuilder();
UnityEditor.AssetDatabase.Refresh();
System.Action<string, int, UnityEngine.Vector2, float> Importar = (raiz, n, piv, ppu) => {
  UnityEditor.AssetDatabase.StartAssetEditing();
  try {
    for (int k = 0; k < n; k++) {
      var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(raiz + k.ToString("000") + ".png");
      if (ti == null) { sb.Append("falta " + raiz + k + "\n"); continue; }
      ti.textureType = UnityEditor.TextureImporterType.Sprite; ti.spriteImportMode = UnityEditor.SpriteImportMode.Single;
      ti.spritePixelsPerUnit = ppu; ti.mipmapEnabled = false; ti.alphaIsTransparency = true;
      ti.filterMode = UnityEngine.FilterMode.Bilinear; ti.maxTextureSize = 2048;
      ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
      var st = new UnityEditor.TextureImporterSettings(); ti.ReadTextureSettings(st);
      st.spriteAlignment = (int)UnityEngine.SpriteAlignment.Custom; st.spritePivot = piv; st.spriteMeshType = UnityEngine.SpriteMeshType.FullRect;
      ti.SetTextureSettings(st); ti.SaveAndReimport();
    }
  } finally { UnityEditor.AssetDatabase.StopAssetEditing(); }
};
System.Func<string, int, float, bool, string, UnityEngine.AnimationClip> Clip = (raiz, n, fps, bucle, ruta) => {
  var keys = new UnityEditor.ObjectReferenceKeyframe[n + 1];
  for (int k = 0; k < n; k++) {
    var sp = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(raiz + k.ToString("000") + ".png");
    if (sp == null) sb.Append("falta sprite " + raiz + k + "\n");
    keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = k / fps, value = sp };
  }
  keys[n] = new UnityEditor.ObjectReferenceKeyframe { time = n / fps, value = keys[bucle ? 0 : n - 1].value };
  var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(ruta);
  if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, ruta); }
  clip.ClearCurves(); clip.frameRate = fps;
  UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
  var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = bucle; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
  UnityEditor.EditorUtility.SetDirty(clip);
  return clip;
};
System.Action<UnityEditor.Animations.AnimatorController, string, UnityEngine.AnimationClip, string> Estado = (ctrl, nombre, clip, comoEste) => {
  var sm = ctrl.layers[0].stateMachine; UnityEditor.Animations.AnimatorState e = null; bool wd = true;
  foreach (var c in sm.states) { if (c.state.name == nombre) e = c.state; if (c.state.name == comoEste) wd = c.state.writeDefaultValues; }
  if (e == null) e = sm.AddState(nombre);
  e.motion = clip; e.speed = 1f; e.writeDefaultValues = wd;
  UnityEditor.EditorUtility.SetDirty(ctrl);
  sb.Append(ctrl.name + "/" + nombre + " " + clip.length.ToString("F2") + " s\n");
};
string T = "Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/", W = "Assets/ARG2026/Characters/Wipi/";
string CL = "Assets/ARG2026/Cristian2dPlayer/v2/";
// Cristian
Importar(T + "cris2_agacharse_DL/cris2_agacharse_DL_", 124, new UnityEngine.Vector2(0.48053f, 0.00601f), 100);
Importar(T + "cris2_cuclillas_DL/cris2_cuclillas_DL_", 72, new UnityEngine.Vector2(0.48286f, 0.00535f), 100);
Importar(T + "cris2_cuclillas_habla_DL/cris2_cuclillas_habla_DL_", 70, new UnityEngine.Vector2(0.48286f, 0.00535f), 100);
var cc = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller");
Estado(cc, "Agacharse_DL", Clip(T + "cris2_agacharse_DL/cris2_agacharse_DL_", 124, 24, false, CL + "Agacharse_DL.anim"), "Idle_DL");
Estado(cc, "Cuclillas_DL", Clip(T + "cris2_cuclillas_DL/cris2_cuclillas_DL_", 72, 24, true, CL + "Cuclillas_DL.anim"), "Idle_DL");
Estado(cc, "CuclillasHabla_DL", Clip(T + "cris2_cuclillas_habla_DL/cris2_cuclillas_habla_DL_", 70, 24, true, CL + "CuclillasHabla_DL.anim"), "Idle_DL");
// Wipi
Importar(W + "Sprites/wipi_girada_idle/wipi_girada_idle_", 60, new UnityEngine.Vector2(0.49768f, 0.01458f), 191);
Importar(W + "Sprites/wipi_girada_habla/wipi_girada_habla_", 76, new UnityEngine.Vector2(0.45381f, 0.01427f), 191);
var cw = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(W + "Animaciones/Wipi.controller");
Estado(cw, "WipiGiradaIdle", Clip(W + "Sprites/wipi_girada_idle/wipi_girada_idle_", 60, 24, true, W + "Animaciones/wipi_girada_idle.anim"), "wipi_idle");
Estado(cw, "WipiGiradaHabla", Clip(W + "Sprites/wipi_girada_habla/wipi_girada_habla_", 76, 24, true, W + "Animaciones/wipi_girada_habla.anim"), "wipi_idle");
// Abrazo: lo dibuja Cristian
Importar(W + "Sprites/abrazo_wipi_cristian/abrazo_wipi_cristian_", 124, new UnityEngine.Vector2(0.64884f, 0.00517f), 66.69f);
Estado(cc, "Abrazo_DL", Clip(W + "Sprites/abrazo_wipi_cristian/abrazo_wipi_cristian_", 124, 24, false, CL + "Abrazo_DL.anim"), "Idle_DL");
foreach (var viejo in new[]{ W + "Animaciones/AbrazoWipiCristian.controller", W + "Animaciones/abrazo_wipi_cristian.anim" })
  if (UnityEditor.AssetDatabase.LoadMainAssetAtPath(viejo) != null) { UnityEditor.AssetDatabase.DeleteAsset(viejo); sb.Append("borrado " + viejo + "\n"); }
UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
