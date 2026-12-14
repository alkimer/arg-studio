// Intercomunicador de la morgue: el video sigue a quién habla (autor, 2026-12-14).
// LlamadaIntercomunicadorUI: bajo «Imagen» (pose neutra fija) van dos RawImage con VideoPlayer, «Cristian» y «Chofer»,
// manejados por ARG.IntercomunicadorTurnos, que escucha los eventos de habla de AC (OnStartSpeech/OnStopSpeech).
// Videos: scripts/intercomunicador_loop.py turnos. Además limpia la versión anterior del mismo día:
// 4 videos sueltos como elementos del menú, ActionLists Intercomunicador_Turno* y el Event Runner de la Morgue.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var tipo = System.Type.GetType("ARG.IntercomunicadorTurnos, Assembly-CSharp");
if (tipo == null) return "el componente todavía no compiló";
string dirV = "Assets/ARG2026/Scenes/Visuals/Morgue/";
string[] nombres = { "Cristian", "Chofer" };
string[] videos = { "intercomunicador_cristian", "intercomunicador_chofer" };
var clips = new UnityEngine.Video.VideoClip[2]; var rts = new UnityEngine.RenderTexture[2];
for (int i = 0; i < 2; i++) {
  UnityEditor.AssetDatabase.ImportAsset(dirV + videos[i] + ".mp4", UnityEditor.ImportAssetOptions.ForceUpdate);
  clips[i] = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Video.VideoClip>(dirV + videos[i] + ".mp4");
  if (clips[i] == null) return "falta " + videos[i];
  string rp = dirV + videos[i] + "_RT.renderTexture";
  if (UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.RenderTexture>(rp) == null) UnityEditor.AssetDatabase.CreateAsset(new UnityEngine.RenderTexture(1344, 756, 0, UnityEngine.RenderTextureFormat.ARGB32), rp);
  rts[i] = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.RenderTexture>(rp);
}
string pref = "Assets/ARG2026/UI/LlamadaIntercomunicadorUI.prefab";
var raiz = UnityEditor.PrefabUtility.LoadPrefabContents(pref);
UnityEngine.Transform imagen = null;
foreach (var t in raiz.GetComponentsInChildren<UnityEngine.Transform>(true)) if (t.name == "Imagen") imagen = t;
foreach (var viejo in new[] { "Video", "CristianHabla", "CristianSuelta", "ChoferHabla", "ChoferSuelta" }) { var v = imagen.Find(viejo); if (v != null) UnityEngine.Object.DestroyImmediate(v.gameObject); }
var comp = raiz.GetComponent(tipo); if (comp == null) comp = raiz.AddComponent(tipo);
for (int i = 0; i < 2; i++) {
  var vt = imagen.Find(nombres[i]);
  UnityEngine.GameObject go = vt != null ? vt.gameObject : new UnityEngine.GameObject(nombres[i], typeof(UnityEngine.RectTransform));
  if (vt == null) go.transform.SetParent(imagen, false);
  go.layer = imagen.gameObject.layer; go.SetActive(true);
  var rect = (UnityEngine.RectTransform)go.transform;
  rect.anchorMin = UnityEngine.Vector2.zero; rect.anchorMax = UnityEngine.Vector2.one; rect.offsetMin = UnityEngine.Vector2.zero; rect.offsetMax = UnityEngine.Vector2.zero;
  var raw = go.GetComponent<UnityEngine.UI.RawImage>(); if (raw == null) raw = go.AddComponent<UnityEngine.UI.RawImage>();
  raw.texture = rts[i]; raw.raycastTarget = false; raw.enabled = false;
  var vp = go.GetComponent<UnityEngine.Video.VideoPlayer>(); if (vp == null) vp = go.AddComponent<UnityEngine.Video.VideoPlayer>();
  vp.source = UnityEngine.Video.VideoSource.VideoClip; vp.clip = clips[i];
  vp.renderMode = UnityEngine.Video.VideoRenderMode.RenderTexture; vp.targetTexture = rts[i];
  vp.isLooping = false; vp.playOnAwake = false; vp.waitForFirstFrame = true; vp.skipOnDrop = true;
  vp.audioOutputMode = UnityEngine.Video.VideoAudioOutputMode.None;
  vp.timeUpdateMode = UnityEngine.Video.VideoTimeUpdateMode.UnscaledGameTime;
  vp.aspectRatio = UnityEngine.Video.VideoAspectRatio.Stretch;
  var cid = go.GetComponent<AC.ConstantID>(); if (cid != null) UnityEngine.Object.DestroyImmediate(cid);
  var so = new UnityEditor.SerializedObject(comp);
  var p = so.FindProperty(i == 0 ? "cristian" : "chofer");
  p.FindPropertyRelative("video").objectReferenceValue = vp;
  p.FindPropertyRelative("imagen").objectReferenceValue = raw;
  so.ApplyModifiedPropertiesWithoutUndo();
}
{ // números de cuadro de los tramos (los imprime intercomunicador_loop.py turnos)
  var so = new UnityEditor.SerializedObject(comp);
  so.FindProperty("cuadroHabla").intValue = 36; so.FindProperty("cuadroSalida").intValue = 100;
  so.FindProperty("cuadroFinHabla").intValue = 163; so.FindProperty("cuadroSuelta").intValue = 164;
  so.FindProperty("cuadroReposo").intValue = 191; so.FindProperty("cuadroFin").intValue = 282;
  so.ApplyModifiedPropertiesWithoutUndo();
}
UnityEditor.PrefabUtility.SaveAsPrefabAsset(raiz, pref);
UnityEditor.PrefabUtility.UnloadPrefabContents(raiz);
// limpieza de la versión anterior
var mm = AC.KickStarter.menuManager; int quitados = 0;
foreach (var m in mm.menus) if (m.title == "LlamadaIntercomunicador")
  for (int k = m.elements.Count - 1; k >= 0; k--) {
    var e = m.elements[k];
    if (e != null && (e.title == "CristianHabla" || e.title == "CristianSuelta" || e.title == "ChoferHabla" || e.title == "ChoferSuelta")) {
      m.elements.RemoveAt(k); UnityEngine.Object.DestroyImmediate(e, true); quitados++;
    }
  }
UnityEditor.EditorUtility.SetDirty(mm);
foreach (var n in new[] { "Intercomunicador_TurnoEmpieza", "Intercomunicador_TurnoTermina", "Intercomunicador_TurnoReinicio" }) UnityEditor.AssetDatabase.DeleteAsset("Assets/ARG2026/ActionLists/Morgue/" + n + ".asset");
foreach (var n in new[] { "intercomunicador_cristian_habla", "intercomunicador_cristian_suelta", "intercomunicador_chofer_habla", "intercomunicador_chofer_suelta" }) { UnityEditor.AssetDatabase.DeleteAsset(dirV + n + ".mp4"); UnityEditor.AssetDatabase.DeleteAsset(dirV + n + "_RT.renderTexture"); }
string escena = "Assets/ARG2026/Scenes/Morgue.unity";
var sc = UnityEngine.SceneManagement.SceneManager.GetSceneByPath(escena);
bool yaAbierta = sc.isLoaded; string er = "";
if (yaAbierta && sc.isDirty) er = " (Morgue con cambios sin guardar: quedó el Event Runner viejo)";
else {
  if (!yaAbierta) sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(escena, UnityEditor.SceneManagement.OpenSceneMode.Additive);
  foreach (var g in sc.GetRootGameObjects()) if (g.name == "Turnos intercomunicador") { UnityEngine.Object.DestroyImmediate(g); er = " Event Runner quitado"; }
  UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
  if (!yaAbierta) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
}
UnityEditor.AssetDatabase.SaveAssets();
return "ok; elementos quitados " + quitados + er;
