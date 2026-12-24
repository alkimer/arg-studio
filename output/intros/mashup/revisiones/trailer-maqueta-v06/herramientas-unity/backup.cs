if(UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s=UnityEngine.SceneManagement.SceneManager.GetActiveScene();
System.IO.Directory.CreateDirectory("Backups/antes_grabacion_2026-12-24");
var dst="Assets/ARG2026/Scenes/__copia_sin_guardar.unity";
bool ok=UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s,dst,true);
var f="Backups/antes_grabacion_2026-12-24/"+s.name+"_sin_guardar.unity";
System.IO.File.Copy(dst,f,true);
UnityEditor.AssetDatabase.DeleteAsset(dst);
return ok+" "+f+" "+new System.IO.FileInfo(f).Length+" dirty sigue="+s.isDirty+" activa="+s.path;
