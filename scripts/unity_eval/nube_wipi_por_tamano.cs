// Nube de los diálogos de Wipi (HUD): una posición por tamaño (autor, 2026-12-15).
// «Lugar del globo» (speechMenuPlacement de WipiVoz) es hijo de Wipi, así que su distancia se multiplica por la escala del HUD.
// Chico (0,3; frases sueltas, como la pista de Jim en la estación) y Grande (1; la charla) necesitan valores distintos.
// Van en los mismos clips que cambian el tamaño. La frase «Despacho, buenas…» no pasa por acá: usa «Wipi (tubo)».
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var CHICO = new UnityEngine.Vector2(-1030, -115); var GRANDE = new UnityEngine.Vector2(-475, -100);
foreach (var (n, p) in new[]{("wipi_hud_chico", CHICO), ("wipi_hud_grande", GRANDE)}) {
  var c = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>("Assets/ARG2026/UI/WipiHUD/" + n + ".anim");
  foreach (var (prop, v) in new[]{("m_AnchoredPosition.x", p.x), ("m_AnchoredPosition.y", p.y)})
    UnityEditor.AnimationUtility.SetEditorCurve(c, UnityEditor.EditorCurveBinding.FloatCurve("WipiVoz/Lugar del globo", typeof(UnityEngine.RectTransform), prop), UnityEngine.AnimationCurve.Constant(0, 1f / 60f, v));
  UnityEditor.EditorUtility.SetDirty(c); }
UnityEditor.AssetDatabase.SaveAssets();
return "ok";
