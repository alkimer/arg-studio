var sb=new System.Text.StringBuilder();
foreach(var par in new[]{"Jim/jim_gira_cristian_e","Jim/jim_idle_e","Jim/jim_habla_e","Frames/frames_idle","Frames/frames_habla"}){
 var clip=UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>("Assets/ARG2026/Characters/"+par+".anim"); 
 foreach(var b in UnityEditor.AnimationUtility.GetObjectReferenceCurveBindings(clip)){ var k=UnityEditor.AnimationUtility.GetObjectReferenceCurve(clip,b); sb.Append("\n"+par+" "+k.Length+" keys: "); string prev=""; int start=0; for(int i=0;i<=k.Length;i++){ var nm=i<k.Length&&k[i].value?System.Text.RegularExpressions.Regex.Replace(k[i].value.name,"_?[0-9]+$",""):""; if(nm!=prev){ if(prev!="") sb.Append(prev+" "+k[start].time.ToString("F1")+"-"+k[i-1].time.ToString("F1")+"; "); prev=nm; start=i; } } } }
return sb.ToString();
