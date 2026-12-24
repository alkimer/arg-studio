// 24/12/2026. En OnStart de CasaJimInterior, «Jim gira la cabeza» (sin esperar) lo dejaba en CharState.Custom y nunca
// movía la boca. Se agrega un Reset To Idle cuando Cristian llega, antes del saludo. Se corre UNA vez.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetSceneByPath("Assets/ARG2026/Scenes/CasaJimInterior.unity"); if (!s.isLoaded || s.isDirty) return "abrir la escena, sin cambios pendientes";
AC.ActionList ini = null; foreach (var r in s.GetRootGameObjects()) foreach (var c in r.GetComponentsInChildren<AC.ActionList>(true)) if (c.name == "Cutscene: OnStart") ini = c;
if (ini == null || ini.actions.Count != 16) return "ya aplicado o lista distinta";
var gira = (AC.ActionCharAnim)ini.actions[12]; if (gira.clip2D != "jim_gira_cristian") return "la 12 no es el giro";
var a = AC.ActionCharAnim.CreateNew_SpritesUnity_ResetToIdle(gira.animChar, false); a.comment = "Jim suelta el gesto: si no, habla con la boca cerrada";
ini.actions.Insert(14, a); UnityEditor.EditorUtility.SetDirty(ini);
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s); return "guardada=" + UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s) + " acciones=" + ini.actions.Count;
