from toma import *
ev(open(S+'diag.cs').read())
ev('''var ll=AC.PlayerMenus.GetMenuWithName("LlamadaWipi"); var s="on="+ll.IsOn()+" rt="+ll.rectTransform+" cv="+ll.RuntimeCanvas+" hudwipi="+AC.PlayerMenus.GetMenuWithName("WipiHUD").IsOn(); foreach(var c in UnityEngine.Object.FindObjectsByType<UnityEngine.Canvas>(UnityEngine.FindObjectsInactive.Include)) {s+="\\n"+c.name+" act="+c.isActiveAndEnabled; if(c.name.Contains("lamada")) foreach(UnityEngine.Transform t in c.GetComponentsInChildren<UnityEngine.Transform>(true)) s+="\\n   "+t.name+" "+t.localPosition+" "+((t as UnityEngine.RectTransform)?.rect);} foreach(var m in UnityEngine.Object.FindObjectsByType<AC.Marker>(UnityEngine.FindObjectsInactive.Include)) s+=" |"+m.name; return s;''')
foto('ext')
