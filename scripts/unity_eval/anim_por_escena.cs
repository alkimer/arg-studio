// ⚫ SUPERADO 2026-12-08: el autor descartó las caminatas del taller de Jim; lo deshace quitar_anim_jim.cs. No correr.
// Animaciones de Cristian según la escena (2026-12-07): en el taller de Jim (CasaJimInterior, cámara a ~28°)
// camina con WalkJim_*/IdleJim_* (de frente y de espaldas vistas desde arriba, zancada más larga en pantalla);
// en el resto, Walk_*/Idle_*. La lista Cristian_AnimPorEscena corre en el evento Scene/Change/After del
// Settings Manager y al empezar el juego (ActionList on start), así también vale si se da Play en el taller.
// Escena nueva con animaciones propias: otro Scene: Check en la cadena.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
string p = "Assets/ARG2026/ActionLists/Cristian_AnimPorEscena.asset";
if (UnityEditor.AssetDatabase.LoadAssetAtPath<AC.ActionListAsset>(p) != null) UnityEditor.AssetDatabase.DeleteAsset(p);
var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionListAsset>(); a.actionListType = AC.ActionListType.RunInBackground;
UnityEditor.AssetDatabase.CreateAsset(a, p);
System.Func<AC.AnimStandard, string, AC.ActionCharAnim> std = (s, n) => { var x = AC.ActionCharAnim.CreateNew_SpritesUnity_SetStandard(null, s, n); x.isPlayer = true; x.animChar = null; return x; };
var chk = AC.ActionSceneCheck.CreateNew("CasaJimInterior");
var w1 = std(AC.AnimStandard.Walk, "WalkJim"); var i1 = std(AC.AnimStandard.Idle, "IdleJim");
var w0 = std(AC.AnimStandard.Walk, "Walk"); var i0 = std(AC.AnimStandard.Idle, "Idle");
chk.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(1), new AC.ActionEnd(3) };
w1.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(2) };
i1.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(true) };
w0.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(4) };
i0.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(true) };
foreach (var ac in new AC.Action[] { chk, w1, i1, w0, i0 }) { ac.hideFlags = UnityEngine.HideFlags.HideInHierarchy; UnityEditor.AssetDatabase.AddObjectToAsset(ac, a); a.actions.Add(ac); }
UnityEditor.EditorUtility.SetDirty(a);
var sm = AC.KickStarter.settingsManager;
sm.events.RemoveAll(e => e != null && e.Label == "Animaciones de Cristian por escena");
int id = 0; foreach (var e in sm.events) if (e != null) id = UnityEngine.Mathf.Max(id, e.ID + 1);
sm.events.Add(new AC.EventSceneSwitch(id, "Animaciones de Cristian por escena", a, new int[] { -1 }, AC.EventSceneSwitch.BeforeAfter.After, AC.EventSceneSwitch.DueToLoadingSave.Either));
string onStart = sm.actionListOnStart ? sm.actionListOnStart.name : "null";
if (sm.actionListOnStart == null) sm.actionListOnStart = a;
UnityEditor.EditorUtility.SetDirty(sm);
UnityEditor.AssetDatabase.SaveAssets();
return "lista " + a.actions.Count + " acciones; eventos " + sm.events.Count + "; onStart antes=" + onStart + " ahora=" + sm.actionListOnStart.name;
