// 2026-12-21, Marco: «apenas inicia se ve a Cristian parado, luego desaparece y empieza la animación».
// El VideoPlayer tarda ~0,5 s en prepararse y mientras tanto se ve la escena. Antes de la película del despertar
// (rama de primera vez del Cutscene: OnStart) se agregan: Engine: Fade out instantáneo → Play movie clip (solo preparar,
// espera) → Engine: Fade in instantáneo. Idempotente. Correr fuera de Play con Morgue abierta.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (s.name != "Morgue") return "ESCENA " + s.name;
bool estabaSucia = s.isDirty;
AC.Cutscene cs = null; foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Cutscene>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Cutscene: OnStart") cs = x;
var vp = UnityEngine.GameObject.Find("Cinematica_DespertarMorgue").GetComponent<UnityEngine.Video.VideoPlayer>();
int iMov = -1; for (int i = 0; i < cs.actions.Count; i++) if (cs.actions[i] is AC.ActionMovie m && m.videoPlayer == vp && !m.prepareOnly) iMov = i;
if (iMov < 0) return "SIN PELÍCULA";
foreach (var a in cs.actions) if (a is AC.ActionMovie m2 && m2.prepareOnly && m2.videoPlayer == vp) return "YA ESTABA (película en " + iMov + ")";
int maxId = 0; foreach (var a in cs.actions) if (a.id > maxId) maxId = a.id;
foreach (var a in cs.actions) foreach (var e in a.endings) if (e.resultAction == AC.ResultAction.Skip && e.skipAction >= iMov) e.skipAction += 3;
System.Func<AC.ActionEnd> cont = () => { var e = new AC.ActionEnd(); e.resultAction = AC.ResultAction.Continue; return e; };
var fo = UnityEngine.ScriptableObject.CreateInstance<AC.ActionFade>(); fo.fadeType = AC.FadeType.fadeOut; fo.isInstant = true; fo.comment = "negro mientras se prepara el video del despertar";
var pr = UnityEngine.ScriptableObject.CreateInstance<AC.ActionMovie>(); pr.movieClipType = AC.MovieClipType.VideoPlayer; pr.videoPlayer = vp; pr.prepareOnly = true; pr.willWait = true; pr.comment = "preparar cin_morgue_despertar";
var fi = UnityEngine.ScriptableObject.CreateInstance<AC.ActionFade>(); fi.fadeType = AC.FadeType.fadeIn; fi.isInstant = true;
var nuevas = new AC.Action[]{ fo, pr, fi };
for (int i = 0; i < 3; i++) { nuevas[i].endings = new System.Collections.Generic.List<AC.ActionEnd>{ cont() }; nuevas[i].isEnabled = true; nuevas[i].id = maxId + 1 + i; nuevas[i].isAssetFile = false; }
cs.actions.InsertRange(iMov, nuevas);
foreach (var a in cs.actions) a.AssignConstantIDs(false, false);
UnityEditor.EditorUtility.SetDirty(cs);
var nombres = new System.Collections.Generic.HashSet<string>(); foreach (var r in s.GetRootGameObjects()) if (!nombres.Add(r.name)) return "RAÍZ DUPLICADA " + r.name;
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
var sb = new System.Text.StringBuilder();
if (!estabaSucia) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); else sb.Append("ESCENA NO GUARDADA\n");
for (int i = 0; i < cs.actions.Count; i++) { var a = cs.actions[i]; sb.Append(i + " " + a.GetType().Name + " →"); foreach (var e in a.endings) sb.Append(" " + e.resultAction + "/" + e.skipAction); sb.Append("\n"); }
return sb.ToString();
