// Crepitar del fuego del living (CasaPadresCristianInterior, 2026-12-15). Igual que el ambiente de la iglesia:
// AudioSource en loop + AC.Sound tipo SFX (respeta el volumen de efectos de las opciones). Paneado a la derecha, donde está la chimenea.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (s.name != "CasaPadresCristianInterior") return "ESCENA " + s.name;
bool sucia = s.isDirty;
string cp = "Assets/ARG2026/Audio/Ambiente/Living/fuego_living_crepitar_loop.wav";
UnityEditor.AssetDatabase.ImportAsset(cp, UnityEditor.ImportAssetOptions.ForceUpdate);
var ai = (UnityEditor.AudioImporter)UnityEditor.AssetImporter.GetAtPath(cp);
var st = ai.defaultSampleSettings; st.loadType = UnityEngine.AudioClipLoadType.Streaming; st.compressionFormat = UnityEngine.AudioCompressionFormat.Vorbis; st.quality = 0.6f; ai.defaultSampleSettings = st; ai.SaveAndReimport();
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AudioClip>(cp); if (clip == null) return "sin clip";
var fog = UnityEngine.GameObject.Find("Fogon"); if (fog == null) return "sin Fogon";
var t = fog.transform.Find("Sonido fuego"); var go = t != null ? t.gameObject : new UnityEngine.GameObject("Sonido fuego");
go.transform.SetParent(fog.transform, false); go.transform.position = new UnityEngine.Vector3(7.7f, -0.6f, 0f);
var a = go.GetComponent<UnityEngine.AudioSource>(); if (a == null) a = go.AddComponent<UnityEngine.AudioSource>();
var snd = go.GetComponent<AC.Sound>(); if (snd == null) snd = go.AddComponent<AC.Sound>();
snd.soundType = AC.SoundType.SFX; snd.relativeVolume = 0.45f; snd.playWhilePaused = false; snd.surviveSceneChange = false;
a.clip = clip; a.loop = true; a.playOnAwake = true; a.volume = 0.45f; a.spatialBlend = 0f; a.panStereo = 0.55f; a.priority = 160;
if (go.GetComponent<AC.ConstantID>() == null) go.AddComponent<AC.ConstantID>();
UnityEditor.EditorUtility.SetDirty(go); UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
if (!sucia) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s);
return "ok sonido " + clip.length.ToString("0.0") + " s" + (sucia ? " (ESCENA NO GUARDADA: tenía cambios previos)" : " guardada");
