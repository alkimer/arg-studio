// 2026-12-21, segunda vuelta del arranque: tras «preparar», Play() con waitForFirstFrame todavía deja ver la escena un instante.
// Orden final en la rama de primera vez: Fade out instantáneo → preparar (espera) → Play sin esperar → Pausa 0,25 s →
// Fade in instantáneo → Play movie clip (espera el final; el VideoPlayer ya está sonando y sigue). Idempotente.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetActiveScene(); if (s.name != "Morgue") return "ESCENA " + s.name;
bool estabaSucia = s.isDirty;
AC.Cutscene cs = null; foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Cutscene>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Cutscene: OnStart") cs = x;
var vp = UnityEngine.GameObject.Find("Cinematica_DespertarMorgue").GetComponent<UnityEngine.Video.VideoPlayer>();
int iPrep = -1; for (int i = 0; i < cs.actions.Count; i++) if (cs.actions[i] is AC.ActionMovie m && m.videoPlayer == vp && m.prepareOnly) iPrep = i;
if (iPrep < 0) return "SIN PREPARAR";
if (cs.actions[iPrep + 1] is AC.ActionMovie) return "YA ESTABA";
int ins = iPrep + 1, maxId = 0; foreach (var a in cs.actions) if (a.id > maxId) maxId = a.id;
foreach (var a in cs.actions) foreach (var e in a.endings) if (e.resultAction == AC.ResultAction.Skip && e.skipAction >= ins) e.skipAction += 2;
System.Func<AC.ActionEnd> cont = () => { var e = new AC.ActionEnd(); e.resultAction = AC.ResultAction.Continue; return e; };
var pl = UnityEngine.ScriptableObject.CreateInstance<AC.ActionMovie>(); pl.movieClipType = AC.MovieClipType.VideoPlayer; pl.videoPlayer = vp; pl.prepareOnly = false; pl.willWait = false; pl.pauseWithGame = true; pl.comment = "arranca el despertar (sin esperar) detrás del negro";
var pa = UnityEngine.ScriptableObject.CreateInstance<AC.ActionPause>(); pa.timeToPause = 0.25f;
var nuevas = new AC.Action[]{ pl, pa };
for (int i = 0; i < 2; i++) { nuevas[i].endings = new System.Collections.Generic.List<AC.ActionEnd>{ cont() }; nuevas[i].isEnabled = true; nuevas[i].id = maxId + 1 + i; nuevas[i].isAssetFile = false; }
cs.actions.InsertRange(ins, nuevas);
foreach (var a in cs.actions) a.AssignConstantIDs(false, false);
UnityEditor.EditorUtility.SetDirty(cs);
var nombres = new System.Collections.Generic.HashSet<string>(); foreach (var r in s.GetRootGameObjects()) if (!nombres.Add(r.name)) return "RAÍZ DUPLICADA " + r.name;
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
var sb = new System.Text.StringBuilder();
if (!estabaSucia) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); else sb.Append("ESCENA NO GUARDADA\n");
for (int i = 0; i < 10; i++) { var a = cs.actions[i]; sb.Append(i + " " + a.GetType().Name + (a is AC.ActionMovie mm ? (mm.prepareOnly?" prep":" play")+(mm.willWait?" wait":" nowait") : "") + " →"); foreach (var e in a.endings) sb.Append(" " + e.resultAction + "/" + e.skipAction); sb.Append("\n"); }
return sb.ToString();
