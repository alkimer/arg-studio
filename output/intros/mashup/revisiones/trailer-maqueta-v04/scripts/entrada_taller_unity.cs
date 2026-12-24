if(UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var path="Assets/ARG2026/Scenes/CasaJimInterior.unity"; var s=UnityEngine.SceneManagement.SceneManager.GetSceneByPath(path); if(s.isLoaded) return "YA ABIERTA dirty="+s.isDirty;
s=UnityEditor.SceneManagement.EditorSceneManager.OpenScene(path,UnityEditor.SceneManagement.OpenSceneMode.Additive);
UnityEngine.Transform mira=null,ps=null; AC.Marker charla=null; AC.NPC jim=null; AC.ActionList ini=null;
foreach(var r in s.GetRootGameObjects()){
 foreach(var t in r.GetComponentsInChildren<UnityEngine.Transform>(true)){ if(t.name=="Mirar a Jim y Frames") mira=t; if(t.name=="Default PlayerStart") ps=t; if(t.name=="Marker charla Jim") charla=t.GetComponent<AC.Marker>(); if(t.name=="Jim"&&t.GetComponent<AC.NPC>()) jim=t.GetComponent<AC.NPC>(); }
 foreach(var c in r.GetComponentsInChildren<AC.ActionList>(true)) if(c.name=="Cutscene: OnStart") ini=c; }
if(!mira||!ps||!charla||!jim||!ini||ini.actions.Count!=14){ UnityEditor.SceneManagement.EditorSceneManager.CloseScene(s,true); return "FALTA ALGO"; }
mira.position=new UnityEngine.Vector3(1.5f,-2.6f,0); charla.transform.eulerAngles=new UnityEngine.Vector3(0,0,270);
ps.position=new UnityEngine.Vector3(-6.05f,-2.68f,0); ps.eulerAngles=new UnityEngine.Vector3(0,0,270);
var gira=AC.ActionCharAnim.CreateNew_SpritesUnity_PlayCustom(jim,"jim_gira_cristian",false,0,0f,false,true); gira.comment="Jim gira la cabeza hacia Cristian cuando entra";
var anda=AC.ActionCharPathFind.CreateNew(null,charla,AC.PathSpeed.Walk,true,true,true); anda.isPlayer=true; anda.comment="Cristian entra caminando de perfil hasta la mesa";
ini.actions.Insert(12,gira); ini.actions.Insert(13,anda);
UnityEditor.EditorUtility.SetDirty(ini); UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
bool ok=UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); UnityEditor.SceneManagement.EditorSceneManager.CloseScene(s,true); return "guardada="+ok;
