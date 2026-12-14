// «Despacho, buenas. Cuénteme desde el principio.» (Llamada final: Le paso con Despacho., acción 13):
// la nube de Wipi sale del teléfono, con la punta curva sobre el aparato, en vez de taparlo (autor, 2026-12-14).
// Solo esa frase: la dice «Wipi (tubo)», copia invisible del NPC «Wipi (teléfono)» (mismo nombre «Wipi», así
// la toma el menú SubtitlesWipi) con «Speech menu placement» corrido. Las otras líneas de Wipi no cambian.
// Abre CasaJimExterior ADITIVA (no pisa la escena del autor). Correr fuera de Play.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var NUBE = new UnityEngine.Vector3(1.27f, 1.75f, 0f);   // centro de la nube en el mundo. Más abajo tapa la cabeza de Cristian parado junto al teléfono
var sb = new System.Text.StringBuilder();
string escena = "Assets/ARG2026/Scenes/CasaJimExterior.unity";
var sc = UnityEngine.SceneManagement.SceneManager.GetSceneByPath(escena);
bool yaAbierta = sc.isLoaded;
if (yaAbierta && sc.isDirty) return "CasaJimExterior está abierta con cambios sin guardar: no la toco";
if (!yaAbierta) sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(escena, UnityEditor.SceneManagement.OpenSceneMode.Additive);
AC.NPC wipi = null, tubo = null;
foreach (var r in sc.GetRootGameObjects()) foreach (var c in r.GetComponentsInChildren<AC.NPC>(true)) {
  if (c.name == "Wipi (teléfono)") wipi = c;
  if (c.name == "Wipi (tubo)") tubo = c;
}
if (wipi == null) return "no está Wipi (teléfono)";
if (tubo == null) {
  var go = new UnityEngine.GameObject("Wipi (tubo)");
  go.transform.SetParent(wipi.transform.parent, false);
  go.transform.position = wipi.transform.position;
  UnityEditorInternal.ComponentUtility.CopyComponent(wipi);
  UnityEditorInternal.ComponentUtility.PasteComponentAsNew(go);
  tubo = go.GetComponent<AC.NPC>();
  sb.Append("creado Wipi (tubo)\n");
}
tubo.spriteChild = null;                                    // no anima nada: es solo un punto de donde sale la nube
tubo.animationEngine = AC.AnimationEngine.Custom;
tubo.speechLabel = wipi.speechLabel; tubo.speechColor = wipi.speechColor;
var nube = tubo.transform.Find("Nube");
if (nube == null) { nube = new UnityEngine.GameObject("Nube").transform; nube.SetParent(tubo.transform, false); }
nube.position = NUBE;
tubo.speechMenuPlacement = nube;
UnityEditor.EditorUtility.SetDirty(tubo);

int cambiadas = 0;
foreach (var r in sc.GetRootGameObjects()) foreach (var al in r.GetComponentsInChildren<AC.ActionList>(true)) {
  if (al.name != "Llamada final: Le paso con Despacho.") continue;
  foreach (var a in al.actions) {
    var s = a as AC.ActionSpeech;
    if (s != null && s.messageText.StartsWith("Despacho, buenas.")) { s.speaker = tubo; s.isPlayer = false; cambiadas++; }
  }
  UnityEditor.EditorUtility.SetDirty(al);
}
sb.Append("frases cambiadas: " + cambiadas + ", nube en " + nube.position + "\n");
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
if (!yaAbierta) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
return sb.ToString();
