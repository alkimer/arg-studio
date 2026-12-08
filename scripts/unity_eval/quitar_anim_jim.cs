// 2026-12-08, autor: las caminatas a 28° del taller de Jim «quedaron horribles»: se quitan y el taller queda como el
// resto (mismas animaciones, reducción vertical global). Deshace estados_jim.cs y anim_por_escena.cs.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var sb = new System.Text.StringBuilder();
// 1) evento global y ActionList on start
var sm = AC.KickStarter.settingsManager;
int ev = sm.events.RemoveAll(e => e != null && e.Label == "Animaciones de Cristian por escena");
string lista = "Assets/ARG2026/ActionLists/Cristian_AnimPorEscena.asset";
var la = UnityEditor.AssetDatabase.LoadAssetAtPath<AC.ActionListAsset>(lista);
if (la != null && sm.actionListOnStart == la) sm.actionListOnStart = null;
UnityEditor.EditorUtility.SetDirty(sm);
sb.Append("eventos quitados " + ev + ", onStart " + (sm.actionListOnStart ? sm.actionListOnStart.name : "null") + "; ");
if (la != null) sb.Append("lista borrada " + UnityEditor.AssetDatabase.DeleteAsset(lista) + "; ");
// 2) estados del Animator
var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller");
var smach = ctrl.layers[0].stateMachine; int est = 0;
foreach (var s in smach.states) if (s.state.name.StartsWith("WalkJim_") || s.state.name.StartsWith("IdleJim_")) { smach.RemoveState(s.state); est++; }
UnityEditor.EditorUtility.SetDirty(ctrl);
sb.Append("estados quitados " + est + "; ");
// 3) clips y sprites
foreach (var c in new[] { "WalkJim_D", "WalkJim_U", "IdleJim_D", "IdleJim_U" }) UnityEditor.AssetDatabase.DeleteAsset("Assets/ARG2026/Cristian2dPlayer/v2/" + c + ".anim");
string raiz = "Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/"; int carp = 0;
foreach (var t in new[] { "walk", "idle" }) foreach (var d in new[] { "D28", "U28" }) foreach (var suf in new[] { "", "_cab115" })
  if (UnityEditor.AssetDatabase.DeleteAsset(raiz + "cris2_" + t + "_" + d + suf)) carp++;
sb.Append("carpetas de sprites borradas " + carp + "; ");
// 4) apoyos
var a = UnityEditor.AssetDatabase.LoadAssetAtPath<ApoyosSprites>("Assets/ARG2026/Characters/Tocho/ApoyosTocho.asset");
a.frontales = System.Array.FindAll(a.frontales, f => !f.Contains("28")); UnityEditor.EditorUtility.SetDirty(a);
UnityEditor.AssetDatabase.SaveAssets();
CalcularApoyos.Calcular(a);
sb.Append("apoyos " + a.apoyos.Count + ", frontales " + a.frontales.Length + "; ");
// 5) la escena del taller vuelve a la reducción vertical global
string path = "Assets/ARG2026/Scenes/CasaJimInterior.unity";
var sc = UnityEngine.SceneManagement.SceneManager.GetSceneByPath(path);
bool abierta = sc.IsValid() && sc.isLoaded;
if (!abierta) sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(path, UnityEditor.SceneManagement.OpenSceneMode.Additive);
var raices = sc.GetRootGameObjects();
var nombres = new System.Collections.Generic.HashSet<string>(); bool dup = false;
foreach (var r in raices) if (!nombres.Add(r.name)) dup = true;
AC.SceneSettings ss = null; foreach (var r in raices) { ss = r.GetComponentInChildren<AC.SceneSettings>(true); if (ss) break; }
if (dup || ss == null) sb.Append("ESCENA NO TOCADA (raíces " + raices.Length + ", duplicadas " + dup + ")");
else {
  ss.overrideVerticalReductionFactor = false; UnityEditor.EditorUtility.SetDirty(ss);
  UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
  sb.Append("taller: raíces " + raices.Length + ", override vertical apagado, guardada " + UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc));
}
if (!abierta) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
return sb.ToString();
