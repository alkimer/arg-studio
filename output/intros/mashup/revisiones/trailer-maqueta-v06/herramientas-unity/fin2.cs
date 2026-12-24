UnityEditor.SceneManagement.EditorSceneManager.playModeStartScene=null;
var t=typeof(UnityEditor.Editor).Assembly.GetType("UnityEditor.GameView");
foreach(var o in UnityEngine.Resources.FindObjectsOfTypeAll(t)) t.GetProperty("selectedSizeIndex",(System.Reflection.BindingFlags)62).SetValue(o,0); return "ok";
