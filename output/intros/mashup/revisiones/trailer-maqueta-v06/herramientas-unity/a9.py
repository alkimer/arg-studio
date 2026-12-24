from toma import *
ev('''var sb=new System.Text.StringBuilder(); foreach(var v in AC.GlobalVariables.GetAllVars()) if(v.label.Contains("Jim")||v.label.Contains("Frames")||v.label.Contains("Taller")) sb.AppendLine(v.id+" "+v.label+"="+v.GetValue()); return sb.ToString();''')
grabar('jimjuego',330,'','''pos=new UnityEngine.Vector2(1500,150); if(n==0) UnityEditor.SceneManagement.EditorSceneManager.LoadSceneInPlayMode("Assets/ARG2026/Scenes/CasaJimInterior.unity",new UnityEngine.SceneManagement.LoadSceneParameters(UnityEngine.SceneManagement.LoadSceneMode.Single));''')
