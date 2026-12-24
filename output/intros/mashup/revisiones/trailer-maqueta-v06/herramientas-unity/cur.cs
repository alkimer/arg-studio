var sb=new System.Text.StringBuilder(); var pi=AC.KickStarter.playerInput;
sb.AppendLine("mousePos="+pi.GetMousePosition()+" tipo="+pi.GetType().Name+" metodo="+AC.KickStarter.settingsManager.inputMethod+" locked="+pi.IsCursorLocked());
foreach(var n in new[]{"Amplificador","InventarioIcono","InGame"}){var m=AC.PlayerMenus.GetMenuWithName(n); sb.AppendLine(n+" on="+m.IsOn()+" tipo="+m.appearType+" src="+m.menuSource);}
foreach(var c in UnityEngine.Object.FindObjectsByType<UnityEngine.MonoBehaviour>(UnityEngine.FindObjectsInactive.Exclude)) if(c.GetType().Name.ToLower().Contains("cursor")||c.GetType().Name.Contains("ControlsReader")) sb.AppendLine(c.GetType().FullName+" en "+c.name);
return sb.ToString();
