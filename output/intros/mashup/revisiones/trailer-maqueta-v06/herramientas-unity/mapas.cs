var sb=new System.Text.StringBuilder();
var p=AC.KickStarter.settingsManager.GetDefaultPlayer();
sb.AppendLine("player prefab="+(p?p.name:"null")+" scale="+(p?p.transform.localScale.ToString("F3"):""));
foreach(var f in p.GetComponentsInChildren<AC.FollowSortingMap>(true)) sb.AppendLine(" FSM on "+f.name+" "+UnityEditor.EditorJsonUtility.ToJson(f));
foreach(var r in p.GetComponentsInChildren<UnityEngine.SpriteRenderer>(true)) sb.AppendLine(" SR "+r.name+" ls="+r.transform.localScale+" sprite="+(r.sprite?r.sprite.name+" "+r.sprite.bounds.size:""));
sb.AppendLine("playModeOptions="+UnityEditor.EditorSettings.enterPlayModeOptionsEnabled+" "+UnityEditor.EditorSettings.enterPlayModeOptions);
sb.AppendLine("persist/ playerSwitching="+AC.KickStarter.settingsManager.playerSwitching);
return sb.ToString();
