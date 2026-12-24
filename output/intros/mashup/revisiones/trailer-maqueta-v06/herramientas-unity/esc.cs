var p=AC.KickStarter.player; var sb=new System.Text.StringBuilder(); var f=p.GetComponentInChildren<AC.FollowSortingMap>(); 
sb.AppendLine("scale "+p.transform.localScale+" lock="+p.lockScale+" spriteScale="+p.spriteScale+" follow="+(f?f.enabled+" lockSorting="+f.lockSorting+" followMap="+f.followSortingMap+" affect="+f.affectChildren+" custom="+(f.GetSortingMap()?f.GetSortingMap().name:"null"):"null")+" scene="+UnityEngine.SceneManagement.SceneManager.GetActiveScene().name);
foreach(var m in UnityEngine.Object.FindObjectsByType<AC.SortingMap>(UnityEngine.FindObjectsInactive.Include)) sb.AppendLine(m.name+" "+m.gameObject.scene.name+" affectScale="+m.affectScale+" at="+m.GetScale(p.transform.position)+" default="+(AC.KickStarter.sceneSettings.sortingMap==m));
foreach(var c in p.GetComponentsInChildren<UnityEngine.MonoBehaviour>()) sb.Append(c.GetType().Name+" ");
return sb.ToString();
