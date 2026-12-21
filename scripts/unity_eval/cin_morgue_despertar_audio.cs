// 2026-12-21: el video del despertar trae audio (Kelin lejana con eco + sonido del haz). VideoPlayer → AudioSource propio
// con AC.Sound tipo SFX (respeta el volumen de efectos de Options). Kelin del parlante ya baja al 10 % sola mientras
// hay una cinemática (MusicaHackeada.Baja) y vuelve al terminar. Idempotente. Fuera de Play, con Morgue abierta.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetActiveScene(); if (s.name != "Morgue") return "ESCENA " + s.name;
bool estabaSucia = s.isDirty;
UnityEditor.AssetDatabase.ImportAsset("Assets/ARG2026/Cinematicas/cin_morgue_despertar.mp4", UnityEditor.ImportAssetOptions.ForceUpdate);
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Video.VideoClip>("Assets/ARG2026/Cinematicas/cin_morgue_despertar.mp4");
var go = UnityEngine.GameObject.Find("Cinematica_DespertarMorgue"); var vp = go.GetComponent<UnityEngine.Video.VideoPlayer>();
var src = go.GetComponent<UnityEngine.AudioSource>(); if (src == null) src = go.AddComponent<UnityEngine.AudioSource>();
src.playOnAwake = false; src.loop = false; src.spatialBlend = 0f; src.volume = 1f;
var snd = go.GetComponent<AC.Sound>(); if (snd == null) snd = go.AddComponent<AC.Sound>();
snd.soundType = AC.SoundType.SFX;
vp.clip = clip; vp.audioOutputMode = UnityEngine.Video.VideoAudioOutputMode.AudioSource;
vp.controlledAudioTrackCount = 1; vp.EnableAudioTrack(0, true); vp.SetTargetAudioSource(0, src);
UnityEditor.EditorUtility.SetDirty(vp); UnityEditor.EditorUtility.SetDirty(go);
var nombres = new System.Collections.Generic.HashSet<string>(); foreach (var r in s.GetRootGameObjects()) if (!nombres.Add(r.name)) return "RAÍZ DUPLICADA " + r.name;
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
string g = ""; if (!estabaSucia) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); else g = " ESCENA NO GUARDADA";
return "clip " + clip.width + "x" + clip.height + " " + clip.length.ToString("0.00") + "s pistas audio=" + clip.audioTrackCount + g;
