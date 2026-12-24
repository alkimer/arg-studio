if(UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var sb=new System.Text.StringBuilder(); var path="Assets/ARG2026/Scenes/CasaJimInterior.unity"; var s=UnityEngine.SceneManagement.SceneManager.GetSceneByPath(path); bool abri=!s.isLoaded;
if(abri) s=UnityEditor.SceneManagement.EditorSceneManager.OpenScene(path,UnityEditor.SceneManagement.OpenSceneMode.Additive);
foreach(var r in s.GetRootGameObjects()){
 foreach(var m in r.GetComponentsInChildren<AC.Marker>(true)) sb.AppendLine("M "+m.name+" pos="+m.transform.position.ToString("F2")+" rotZ="+m.transform.eulerAngles.z);
 foreach(var c in r.GetComponentsInChildren<AC.ActionList>(true)) if(c.name.Contains("OnStart")||c.name.Contains("saludo")||c.name=="Jim y Frames: Hablar"||c.name.Contains("Entra")){ sb.AppendLine("## "+c.name); int i=0; foreach(var a in c.actions){ sb.Append(" "+(i++)+" "+UnityEditor.EditorJsonUtility.ToJson(a).Replace("\"","")); sb.AppendLine(); } }
 foreach(var a in r.GetComponentsInChildren<UnityEngine.Animator>(true)){ sb.Append("A "+a.name+" "+a.transform.position.ToString("F2")+" ctrl="+(a.runtimeAnimatorController?a.runtimeAnimatorController.name:"-")+": "); if(a.runtimeAnimatorController) foreach(var cl in a.runtimeAnimatorController.animationClips) sb.Append(cl.name+" "+cl.length.ToString("F1")+"; "); sb.AppendLine(); }
 foreach(var n in r.GetComponentsInChildren<AC.NPC>(true)) sb.AppendLine("NPC "+n.name+" "+n.transform.position+" engine="+n.animationEngine);
}
if(abri) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(s,true);
return sb.ToString();
