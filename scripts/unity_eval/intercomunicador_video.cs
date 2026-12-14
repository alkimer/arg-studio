// Pantalla partida del intercomunicador del chofer enojado (LlamadaIntercomunicadorEnojadoUI.prefab), en loop (2026-12-14).
// Un RawImage «Video», hijo de «Imagen» (que sigue con la imagen fija debajo), con un VideoPlayer que
// reproduce en loop intercomunicador_charla_loop.mp4. Ese video tiene encadenados «habla Cristian» y «habla
// el chofer», los dos de pose neutra a pose neutra (scripts/intercomunicador_loop.py).
// El VideoPlayer dibuja en un RenderTexture propio, sin audio, en tiempo sin escala.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
string dir = "Assets/ARG2026/Scenes/Visuals/Morgue/";
// Pares video → prefab. Para agregar otro, sumarlo acá.
string[][] pares = {
  // El menú normal (LlamadaIntercomunicadorUI) ya no usa un loop: sigue a quién habla (intercomunicador_turnos.cs).
  new[] { "intercomunicador_enojado_loop", "Assets/ARG2026/UI/LlamadaIntercomunicadorEnojadoUI.prefab" },
};
string salida = "";
foreach (var par in pares) {
string rutaVideo = dir + par[0] + ".mp4";
if (!System.IO.File.Exists(rutaVideo)) { salida += par[0] + ": falta el mp4; "; continue; }
UnityEditor.AssetDatabase.ImportAsset(rutaVideo, UnityEditor.ImportAssetOptions.ForceUpdate);
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Video.VideoClip>(rutaVideo);
if (clip == null) { salida += par[0] + ": no se importó; "; continue; }
string rutaRT = dir + par[0].Replace("_loop", "") + "_RT.renderTexture";
var rt = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.RenderTexture>(rutaRT);
if (rt == null) {
  rt = new UnityEngine.RenderTexture(1344, 756, 0, UnityEngine.RenderTextureFormat.ARGB32);
  rt.name = par[0].Replace("_loop", "") + "_RT";
  UnityEditor.AssetDatabase.CreateAsset(rt, rutaRT);
  UnityEditor.AssetDatabase.SaveAssets();
  rt = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.RenderTexture>(rutaRT);
}
string pref = par[1];
var raiz = UnityEditor.PrefabUtility.LoadPrefabContents(pref);
UnityEngine.Transform imagen = null;
foreach (var t in raiz.GetComponentsInChildren<UnityEngine.Transform>(true)) if (t.name == "Imagen") imagen = t;
if (imagen == null) { UnityEditor.PrefabUtility.UnloadPrefabContents(raiz); salida += par[0] + ": sin Imagen; "; continue; }
var vt = imagen.Find("Video");
UnityEngine.GameObject go;
if (vt == null) { go = new UnityEngine.GameObject("Video", typeof(UnityEngine.RectTransform)); go.transform.SetParent(imagen, false); } else go = vt.gameObject;
go.layer = imagen.gameObject.layer;
var r = (UnityEngine.RectTransform)go.transform;
r.anchorMin = UnityEngine.Vector2.zero; r.anchorMax = UnityEngine.Vector2.one; r.offsetMin = UnityEngine.Vector2.zero; r.offsetMax = UnityEngine.Vector2.zero;
var raw = go.GetComponent<UnityEngine.UI.RawImage>(); if (raw == null) raw = go.AddComponent<UnityEngine.UI.RawImage>();
raw.texture = rt; raw.raycastTarget = false;
// La Image de abajo tiene preserveAspect; el video ocupa el mismo rect que el sprite dibujado
var img = imagen.GetComponent<UnityEngine.UI.Image>();
var vp = go.GetComponent<UnityEngine.Video.VideoPlayer>(); if (vp == null) vp = go.AddComponent<UnityEngine.Video.VideoPlayer>();
vp.source = UnityEngine.Video.VideoSource.VideoClip; vp.clip = clip;
vp.renderMode = UnityEngine.Video.VideoRenderMode.RenderTexture; vp.targetTexture = rt;
vp.isLooping = true; vp.playOnAwake = true; vp.waitForFirstFrame = true; vp.skipOnDrop = true;
vp.audioOutputMode = UnityEngine.Video.VideoAudioOutputMode.None;
vp.timeUpdateMode = UnityEngine.Video.VideoTimeUpdateMode.UnscaledGameTime;
vp.aspectRatio = UnityEngine.Video.VideoAspectRatio.Stretch;
UnityEditor.PrefabUtility.SaveAsPrefabAsset(raiz, pref);
UnityEditor.PrefabUtility.UnloadPrefabContents(raiz);
UnityEditor.AssetDatabase.SaveAssets();
salida += par[0] + " " + clip.width + "x" + clip.height + " " + clip.length.ToString("0.00") + " s; ";
}
return salida;
