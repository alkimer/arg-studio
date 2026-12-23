// Voces del juego (23/12/2026, primera cutscene con audio: «Reencuentro en casa: primera vez»). AC reproduce la voz de un
// personaje en el AudioSource de su objeto raíz (Char.speechAudioSource o GetComponent<AudioSource>). Cristian lo tenía 3D
// (a 10 unidades del AudioListener de la cámara se oye ~20 dB más bajo) y Papá y Wipi no tenían ninguno (AC avisaba «has no
// audio source component»). Las voces van en 2D, a volumen pleno: AC les pone el grupo de mezcla de Speech y el volumen de
// voces de las opciones. Correr fuera de Play con CasaPadresCristianInterior abierta (NO guarda la escena; el prefab sí).
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sb = new System.Text.StringBuilder();
string ruta = "Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.prefab";
var raiz = UnityEditor.PrefabUtility.LoadPrefabContents(ruta);
try {
  var s = raiz.GetComponent<UnityEngine.AudioSource>();
  if (s == null) return "el prefab no tiene AudioSource en la raíz";
  s.spatialBlend = 0f; s.playOnAwake = false;
  UnityEditor.PrefabUtility.SaveAsPrefabAsset(raiz, ruta);
  sb.Append("Cristian: voz 2D\n");
} finally { UnityEditor.PrefabUtility.UnloadPrefabContents(raiz); }
foreach (var n in UnityEngine.Object.FindObjectsByType<AC.NPC>(UnityEngine.FindObjectsInactive.Include)) {
  if (n.name != "Papá" && n.name != "Wipi") continue;
  var a = n.GetComponent<UnityEngine.AudioSource>(); if (a == null) a = n.gameObject.AddComponent<UnityEngine.AudioSource>();   // ?? no sirve con objetos de Unity
  a.playOnAwake = false; a.loop = false; a.spatialBlend = 0f; a.volume = 1f;
  n.speechAudioSource = a;
  UnityEditor.EditorUtility.SetDirty(n);
  sb.Append(n.name + ": voz 2D\n"); }
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(UnityEngine.SceneManagement.SceneManager.GetActiveScene());
return sb.ToString();
