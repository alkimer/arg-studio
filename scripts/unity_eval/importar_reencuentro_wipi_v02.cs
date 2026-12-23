// Reencuentro con Wipi en el juego, v02 (23/12/2026): Cristian mira a la derecha (DR) y se agacha a la izquierda de Wipi,
// que queda en su lugar junto al TV. Sprites de output/intros/mashup/scripts/sprites_reencuentro_v02.py (Kling 3 Pro,
// arrancando del sprite real cris2_idle_DR_cab115_00). Importa y arma:
//  · CristianPlayer2D.controller: Agacharse_DR y CuclillasMira_DR (una vez), Cuclillas_DR y CuclillasHabla_DR (bucle),
//    Abrazo_DR (una vez; lo dibuja Cristian con Wipi incluida, y mientras dura se oculta el sprite de Wipi).
//  · Wipi.controller: WipiGiradaIzqIdle y WipiGiradaIzqHabla (bucle), la Wipi girada de la v01 espejada.
// Quita lo de la v01 (DL), que Marco rechazó: estados, clips y carpetas de sprites.
// Pivotes de cada info.json, que se leen del disco del repo.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sb = new System.Text.StringBuilder();
string REPO = "/Users/marcoustarroz/PycharmProjects/arg-studio/output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites/";
UnityEditor.AssetDatabase.Refresh();
System.Func<string, UnityEngine.Vector2> Pivote = n => {
  var t = System.IO.File.ReadAllText(REPO + n + "/info.json");
  var m = System.Text.RegularExpressions.Regex.Match(t, "\"pivote\":\\s*\\[\\s*([0-9.]+),\\s*([0-9.]+)");
  var ci = System.Globalization.CultureInfo.InvariantCulture;
  return new UnityEngine.Vector2(float.Parse(m.Groups[1].Value, ci), float.Parse(m.Groups[2].Value, ci)); };
System.Func<string, int> Cuadros = n => System.IO.Directory.GetFiles(REPO + n, n + "_*.png").Length;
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
System.Action<UnityEditor.Animations.AnimatorController, string> Quitar = (ctrl, nombre) => {
  var sm = ctrl.layers[0].stateMachine;
  foreach (var c in sm.states) if (c.state.name == nombre) { sm.RemoveState(c.state); sb.Append("quitado " + ctrl.name + "/" + nombre + "\n"); break; } };
string T = "Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/", W = "Assets/ARG2026/Characters/Wipi/";
string CL = "Assets/ARG2026/Cristian2dPlayer/v2/";
var cc = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller");
var cw = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(W + "Animaciones/Wipi.controller");
// Cristian
foreach (var par in new[] { new[]{"cris2_agacharse_DR","Agacharse_DR","0"}, new[]{"cris2_cuclillas_mira_DR","CuclillasMira_DR","0"},
                            new[]{"cris2_cuclillas_DR","Cuclillas_DR","1"}, new[]{"cris2_cuclillas_habla_DR","CuclillasHabla_DR","1"},
                            new[]{"cris2_abrazo_DR","Abrazo_DR","0"} }) {
  if (!System.IO.Directory.Exists(REPO + par[0])) { sb.Append("todavía no está " + par[0] + "\n"); continue; }
  int n = Cuadros(par[0]); string raiz = T + par[0] + "/" + par[0] + "_";
  Importar(raiz, n, Pivote(par[0]), 100);
  Estado(cc, par[1], Clip(raiz, n, 24, par[2] == "1", CL + par[1] + ".anim"), "Idle_DR");
}
// Wipi
foreach (var par in new[] { new[]{"wipi_girada_izq_idle","WipiGiradaIzqIdle"}, new[]{"wipi_girada_izq_habla","WipiGiradaIzqHabla"} }) {
  int n = Cuadros(par[0]); string raiz = W + "Sprites/" + par[0] + "/" + par[0] + "_";
  Importar(raiz, n, Pivote(par[0]), 191);
  Estado(cw, par[1], Clip(raiz, n, 24, true, W + "Animaciones/" + par[0] + ".anim"), "wipi_idle");
}
// fuera la v01 (DL)
foreach (var e in new[]{"Agacharse_DL","Cuclillas_DL","CuclillasHabla_DL","Abrazo_DL"}) Quitar(cc, e);
foreach (var e in new[]{"WipiGiradaIdle","WipiGiradaHabla"}) Quitar(cw, e);
foreach (var viejo in new[]{ CL + "Agacharse_DL.anim", CL + "Cuclillas_DL.anim", CL + "CuclillasHabla_DL.anim", CL + "Abrazo_DL.anim",
                             W + "Animaciones/wipi_girada_idle.anim", W + "Animaciones/wipi_girada_habla.anim",
                             T + "cris2_agacharse_DL", T + "cris2_cuclillas_DL", T + "cris2_cuclillas_habla_DL",
                             W + "Sprites/wipi_girada_idle", W + "Sprites/wipi_girada_habla", W + "Sprites/abrazo_wipi_cristian" })
  if (UnityEditor.AssetDatabase.LoadMainAssetAtPath(viejo) != null || UnityEditor.AssetDatabase.IsValidFolder(viejo)) { UnityEditor.AssetDatabase.DeleteAsset(viejo); sb.Append("borrado " + viejo + "\n"); }
UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
