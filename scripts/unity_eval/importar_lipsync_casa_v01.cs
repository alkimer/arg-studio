// Lipsync de Cristian («Hey, Dad!») y de Papá («Hey, son! Good to see you... Shh. Kelin's on.») para la cutscene
// «Reencuentro en casa: primera vez» (23/12/2026). Marco sobre la v01: «ni Cristian ni el padre mueven la boca»: las
// animaciones de hablar genéricas se quedaban clavadas en su primer cuadro durante la cutscene.
// Las secuencias salen de output/intros/mashup/scripts/lipsync_personaje_v01.py (la boca sigue el volumen de la voz).
// Arma dos clips sin bucle a 12 fps con sprites que ya están importados (no agrega sprites):
//   Cristian2dPlayer/v2/HablaHeyDad_DL.anim  -> estado HablaHeyDad_DL en CristianPlayer2D.controller
//   Characters/Papa/papa_hey_son.anim        -> estado PapaHeySon en Papa.controller
string LS = "/Users/marcoustarroz/PycharmProjects/arg-studio/output/cinematicas/cin_casa_reencuentro/lipsync/";
var sb = new System.Text.StringBuilder();
System.Func<string, string[]> Sprites = json => {
  var txt = System.IO.File.ReadAllText(LS + json);
  var m = System.Text.RegularExpressions.Regex.Match(txt, "\"sprites\":\\s*\\[([^\\]]*)\\]");
  var l = new System.Collections.Generic.List<string>();
  foreach (var s in m.Groups[1].Value.Split(',')) l.Add(s.Trim().Trim('"'));
  return l.ToArray(); };
System.Func<string, UnityEngine.Sprite[], string, string, string, string> Armar = (ruta, seq, ctrlRuta, estado, refEstado) => {
  foreach (var sp in seq) if (sp == null) return estado + ": falta un sprite";
  var keys = new UnityEditor.ObjectReferenceKeyframe[seq.Length + 1];
  for (int k = 0; k < seq.Length; k++) keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = k / 12f, value = seq[k] };
  keys[seq.Length] = new UnityEditor.ObjectReferenceKeyframe { time = seq.Length / 12f, value = seq[seq.Length - 1] };
  var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(ruta);
  if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, ruta); }
  clip.ClearCurves(); clip.frameRate = 12;
  UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
  var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = false; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
  UnityEditor.EditorUtility.SetDirty(clip);
  var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(ctrlRuta);
  var sm = ctrl.layers[0].stateMachine; UnityEditor.Animations.AnimatorState e = null; bool wd = true;
  foreach (var c in sm.states) { if (c.state.name == estado) e = c.state; if (c.state.name == refEstado) wd = c.state.writeDefaultValues; }
  if (e == null) e = sm.AddState(estado);
  e.motion = clip; e.speed = 1f; e.writeDefaultValues = wd;
  UnityEditor.EditorUtility.SetDirty(ctrl);
  return estado + ": " + seq.Length + " cuadros = " + (seq.Length / 12f).ToString("F3") + " s\n"; };

// Cristian: un PNG por cuadro
string CD = "Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/cris2_talk_DL_a_cab115/";
var nc = Sprites("cristian-hey-dad.json");
var sc = new UnityEngine.Sprite[nc.Length];
for (int i = 0; i < nc.Length; i++) sc[i] = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(CD + nc[i] + ".png");
sb.Append(Armar("Assets/ARG2026/Cristian2dPlayer/v2/HablaHeyDad_DL.anim", sc, "Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller", "HablaHeyDad_DL", "Talk_DL"));

// Papá: sprites recortados de dos hojas
var dic = new System.Collections.Generic.Dictionary<string, UnityEngine.Sprite>();
foreach (var hoja in new[] { "papa_hablar_full_a", "papa_hablar_full_b" })
  foreach (var o in UnityEditor.AssetDatabase.LoadAllAssetsAtPath("Assets/ARG2026/Characters/Papa/Sprites/" + hoja + ".png"))
    if (o is UnityEngine.Sprite) dic[o.name] = (UnityEngine.Sprite)o;
var np = Sprites("papa-hey-son.json");
var spp = new UnityEngine.Sprite[np.Length];
for (int i = 0; i < np.Length; i++) spp[i] = dic.ContainsKey(np[i]) ? dic[np[i]] : null;
sb.Append(Armar("Assets/ARG2026/Characters/Papa/papa_hey_son.anim", spp, "Assets/ARG2026/Characters/Papa/Papa.controller", "PapaHeySon", "papa_hablando"));
UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
