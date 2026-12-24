if(UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var path="Assets/ARG2026/Scenes/CasaJimInterior.unity"; var s=UnityEngine.SceneManagement.SceneManager.GetSceneByPath(path); bool abri=!s.isLoaded; if(!abri&&s.isDirty) return "DIRTY";
if(abri) s=UnityEditor.SceneManagement.EditorSceneManager.OpenScene(path,UnityEditor.SceneManagement.OpenSceneMode.Additive);
int k=0; foreach(var r in s.GetRootGameObjects()) foreach(var t in r.GetComponentsInChildren<UnityEngine.Transform>(true)){ if(t.name=="Marker charla Jim"){t.position=new UnityEngine.Vector3(-4.72f,-1.825f,0);k++;UnityEditor.EditorUtility.SetDirty(t);} if(t.name=="Mirar a Jim y Frames"){t.position=new UnityEngine.Vector3(1.5f,-1.825f,0);k++;UnityEditor.EditorUtility.SetDirty(t);} }
if(k!=2){ if(abri) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(s,true); return "encontrados "+k; }
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s); bool ok=UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); if(abri) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(s,true); return "guardada="+ok;
