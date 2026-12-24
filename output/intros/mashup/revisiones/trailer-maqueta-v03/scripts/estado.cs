var sb=new System.Text.StringBuilder();
sb.AppendLine("playing="+UnityEditor.EditorApplication.isPlaying+" compiling="+UnityEditor.EditorApplication.isCompiling);
for(int i=0;i<UnityEngine.SceneManagement.SceneManager.sceneCount;i++){var s=UnityEngine.SceneManagement.SceneManager.GetSceneAt(i);sb.AppendLine(s.path+" dirty="+s.isDirty+" loaded="+s.isLoaded);}
return sb.ToString();
