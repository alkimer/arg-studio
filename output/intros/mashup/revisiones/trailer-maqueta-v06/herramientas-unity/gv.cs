// tamaño de Game view
var asm=typeof(UnityEditor.Editor).Assembly; var t=asm.GetType("UnityEditor.GameView"); var sb=new System.Text.StringBuilder();
foreach(var o in UnityEngine.Resources.FindObjectsOfTypeAll(t)){var w=(UnityEditor.EditorWindow)o; sb.AppendLine(w.titleContent.text+" pos="+w.position+" sel="+t.GetProperty("selectedSizeIndex",(System.Reflection.BindingFlags)62).GetValue(w)+" target="+t.GetProperty("targetSize",(System.Reflection.BindingFlags)62)?.GetValue(w));}
var T=asm.GetType("UnityEditor.GameViewSizes"); var inst=typeof(UnityEditor.ScriptableSingleton<>).MakeGenericType(T).GetProperty("instance").GetValue(null); var g=T.GetProperty("currentGroup").GetValue(inst);
var texts=(string[])g.GetType().GetMethod("GetDisplayTexts").Invoke(g,null); for(int i=0;i<texts.Length;i++) sb.AppendLine(i+" "+texts[i]);
sb.AppendLine(UnityEngine.Screen.width+"x"+UnityEngine.Screen.height);
return sb.ToString();
