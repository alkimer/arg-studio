// Cambios de continuidad y diálogos del 2026-12-13 (gdd/debates/2026-12-13_decisiones_continuidad_dialogos.md).
// Correr una sola vez, fuera de Play, con las escenas tocadas cerradas o sin cambios sin guardar:
//   cd ~/UnityProjects/ARG2026 && unity command script eval --code "$(cat <repo>/scripts/unity_eval/continuidad_2026_12_13.cs)" --result-only
// Abre cada escena aditiva, la edita, la guarda y la cierra. No toca la escena activa del autor.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sb = new System.Text.StringBuilder();
var spm = AC.KickStarter.speechManager;
var vm = AC.KickStarter.variablesManager;
const int VAR = 63;   // SabeTituloTango
const string VARNOM = "SabeTituloTango";

// ---------- textos: cambia la acción y su línea del Speech Manager (texto, EN, ES) ----------
System.Func<int, AC.SpeechLine> Linea = id => { foreach (var l in spm.lines) if (l.lineID == id) return l; return null; };
System.Action<AC.ActionSpeech, string, string> Texto = (sp, es, en) => {
  sp.messageText = es;
  var l = Linea(sp.lineID);
  if (l == null) { sb.Append("  ! sin línea " + sp.lineID + "\n"); return; }
  l.text = es; l.translationText = new System.Collections.Generic.List<string> { en, es };
  sb.Append("  línea " + sp.lineID + ": " + es + "\n");
};
int proximaLinea = 0; foreach (var l in spm.lines) proximaLinea = System.Math.Max(proximaLinea, l.lineID); proximaLinea++;
System.Func<AC.ActionSpeech, string, string, string, AC.ActionSpeech> Clonar = (orig, es, en, escena) => {
  var n = (AC.ActionSpeech)UnityEngine.ScriptableObject.CreateInstance(typeof(AC.ActionSpeech));
  UnityEngine.JsonUtility.FromJsonOverwrite(UnityEngine.JsonUtility.ToJson(orig), n);
  n.messageText = es; n.lineID = proximaLinea++;
  var src = Linea(orig.lineID);
  var nl = new AC.SpeechLine(n.lineID, escena, src != null ? src.owner : "", es, 3, AC.AC_TextType.Speech, n.isPlayer);
  nl.translationText = new System.Collections.Generic.List<string> { en, es };
  spm.lines.Add(nl);
  sb.Append("  línea nueva " + n.lineID + ": " + es + "\n");
  return n;
};
System.Action<AC.Action, int, AC.Action, int> Saltar = (a, ending, destino, idx) => {
  var e = a.endings[ending]; e.resultAction = AC.ResultAction.Skip; e.skipAction = idx; e.skipActionActual = destino;
};
System.Action<AC.ActionList, AC.Action> Agregar = (al, a) => {
  int mx = 0; foreach (var x in al.actions) if (x != null) mx = System.Math.Max(mx, x.id);
  a.id = mx + 1; a.isEnabled = true; al.actions.Add(a);
};

// ---------- escenas ----------
System.Func<string, UnityEngine.SceneManagement.Scene> Abrir = nom => {
  var ruta = "Assets/ARG2026/Scenes/" + nom + ".unity";
  var sc = UnityEngine.SceneManagement.SceneManager.GetSceneByPath(ruta);
  if (sc.isLoaded && sc.isDirty) throw new System.Exception(nom + " tiene cambios sin guardar del autor");
  if (!sc.isLoaded) sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(ruta, UnityEditor.SceneManagement.OpenSceneMode.Additive);
  sb.Append("== " + nom + "\n");
  return sc;
};
System.Action<UnityEngine.SceneManagement.Scene> Cerrar = sc => {
  UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
  bool ok = UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
  sb.Append("  guardada=" + ok + "\n");
  if (sc != UnityEngine.SceneManagement.SceneManager.GetActiveScene()) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
};
System.Func<UnityEngine.SceneManagement.Scene, string, AC.ActionList> Lista = (sc, nom) => {
  foreach (var r in sc.GetRootGameObjects()) foreach (var al in r.GetComponentsInChildren<AC.ActionList>(true)) if (al.name == nom) { UnityEditor.Undo.RecordObject(al, "continuidad"); return al; }
  throw new System.Exception("no está la lista " + nom);
};
System.Func<UnityEngine.SceneManagement.Scene, string, AC.ActionSpeech> Frase = (sc, contiene) => {
  foreach (var r in sc.GetRootGameObjects()) foreach (var al in r.GetComponentsInChildren<AC.ActionList>(true))
    foreach (var a in al.actions) if (a is AC.ActionSpeech sp && sp.messageText != null && sp.messageText.Contains(contiene)) { UnityEditor.EditorUtility.SetDirty(al); return sp; }
  throw new System.Exception("no está la frase «" + contiene + "»");
};

// 0. Global nueva SabeTituloTango + toggle en el menú DebugVariables
if (vm.GetVariable(VAR) == null) {
  AC.GVar modelo = vm.GetVariable(40);
  var gv = new AC.GVar(); UnityEngine.JsonUtility.FromJsonOverwrite(UnityEngine.JsonUtility.ToJson(modelo), gv);
  gv.id = VAR; gv.label = VARNOM; gv.BooleanValue = false;
  gv.description = "Cristian oyó el título del tango («Por una cabeza»): se lo dijo Papá o lo leyó en la partitura de la iglesia";
  vm.vars.Add(gv); UnityEditor.EditorUtility.SetDirty(vm);
  sb.Append("global " + VAR + " " + VARNOM + "\n");
}
AC.Menu dbg = null; foreach (var mm in AC.KickStarter.menuManager.menus) if (mm.title == "DebugVariables") dbg = mm;
bool tiene = false; foreach (var e in dbg.elements) if (e is AC.MenuToggle t0 && t0.varID == VAR) tiene = true;
if (!tiene) {
  AC.MenuToggle base58 = null; foreach (var e in dbg.elements) if (e is AC.MenuToggle t1 && t1.varID == 58) base58 = t1;
  var nt = (AC.MenuToggle)base58.DuplicateSelf(true, false);
  nt.varID = VAR; nt.title = "Var" + VAR; nt.label = VARNOM; nt.ID = 54;
  UnityEditor.AssetDatabase.AddObjectToAsset(nt, AC.KickStarter.menuManager);
  dbg.elements.Add(nt);
  var so = new UnityEditor.SerializedObject(nt); so.FindProperty("relativePosition").vector2Value = new UnityEngine.Vector2(67f, 88.5f); so.ApplyModifiedPropertiesWithoutUndo();
  UnityEditor.EditorUtility.SetDirty(AC.KickStarter.menuManager);
  sb.Append("toggle Debug " + VARNOM + "\n");
}

// 1. Morgue: opción 5 del chofer
{
  var sc = Abrir("Morgue");
  AC.Conversation cv = null; foreach (var r in sc.GetRootGameObjects()) foreach (var c in r.GetComponentsInChildren<AC.Conversation>(true)) if (c.name == "Conversación: Chofer") cv = c;
  UnityEditor.Undo.RecordObject(cv, "continuidad");
  string es = "¿Y cómo hacen para sacar a los muertos de acá?", en = "So how do you get the dead out of here?";
  AC.ActionSpeech modeloCris = null;
  foreach (var o in cv.options) if (o.ID == 7) modeloCris = (AC.ActionSpeech)o.dialogueOption.actions[0];
  foreach (var o in cv.options) if (o.ID == 5) {
    o.label = es;
    var l = Linea(o.lineID); l.text = es; l.translationText = new System.Collections.Generic.List<string> { en, es };
    o.dialogueOption.gameObject.name = "Opción 5: " + es;
    var dl = o.dialogueOption;
    if (!(dl.actions[0] is AC.ActionSpeech s0 && s0.isPlayer)) {
      var cris = Clonar(modeloCris, es, en, "Morgue");
      cris.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(true) }; cris.endings[0].resultAction = AC.ResultAction.Continue;
      int mx = 0; foreach (var x in dl.actions) if (x != null) mx = System.Math.Max(mx, x.id);
      cris.id = mx + 1; cris.isEnabled = true; dl.actions.Insert(0, cris);
    }
    UnityEditor.EditorUtility.SetDirty(dl);
    sb.Append("  opción 5 → " + es + "\n");
  }
  UnityEditor.EditorUtility.SetDirty(cv);
  Cerrar(sc);
}

// 2. CasaJimInterior: La Babosa y Frames ante el traje
{
  var sc = Abrir("CasaJimInterior");
  Texto(Frase(sc, "La banda. Nosotros tres"), "¿Se acuerdan de La Babosa? Ensayábamos acá.", "Do you guys remember La Babosa? We used to rehearse here.");
  Texto(Frase(sc, "¿ese traje roto tiene manchas de sangre?"), "Buenas tardes, desaparecido. Disculpame la consulta… ¿venís de trabajar o te echaron de un auto?", "Good afternoon, stranger. Pardon the question… are you coming from work, or did someone throw you out of a car?");
  Cerrar(sc);
}

// 3. EstacionFelipeSola: el chofer ante el traje
{
  var sc = Abrir("EstacionFelipeSola");
  Texto(Frase(sc, "¿traje roto y manchas de sangre?"), "¿Con el traje así buscás ambulancia? Llegaste tarde. Ahora estoy en el surtidor.", "Looking for an ambulance in a suit like that? You're too late. I'm on the pumps now.");
  Cerrar(sc);
}

// 4. CasaPadresCristianInterior: Wipi (Evento y traje) + Papá dice el título → SabeTituloTango
{
  var sc = Abrir("CasaPadresCristianInterior");
  Texto(Frase(sc, "Soy el único al que no tocó el Evento"), "En esta casa fui el único que se acordaba de la música. Casi pierdo la cordura escuchando a Kelin las 24 horas del día. Pensé que me quedaba solo para siempre con tu papá y la tele.", "In this house I was the only one who still remembered music. I almost lost my mind listening to Kelin 24 hours a day. I thought I'd be stuck forever with your dad and the TV.");
  Texto(Frase(sc, "¿Y ese traje roto y con manchas de sangre?"), "¿Y ese traje todo roto, hermano? ¿De dónde venís?", "What's with the suit all torn up, brother? Where are you coming from?");
  var al = Lista(sc, "Opción: tango de la carrera de caballos");
  bool ya = false; foreach (var a in al.actions) if (a is AC.ActionVarSet v && v.variableID == VAR) ya = true;
  if (!ya) {
    var set = AC.ActionVarSet.CreateNew_Global(VAR, true);
    int idx = al.actions.Count; Agregar(al, set);
    var papa = al.actions[1];   // Papá: «Por una cabeza. Gardel.»
    set.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(true) };
    Saltar(set, 0, al.actions[2], 2);
    Saltar(papa, 0, set, idx);
    sb.Append("  Papá dice el título → " + VARNOM + " = sí\n");
  }
  UnityEditor.EditorUtility.SetDirty(al);
  Cerrar(sc);
}

// 5. CasaPadresCristianFrente: al arrancar la camioneta, el intercambio depende de si oyó el título
{
  var sc = Abrir("CasaPadresCristianFrente");
  var al = Lista(sc, "Camioneta: Usar");
  bool ya = false; foreach (var a in al.actions) if (a is AC.ActionVarCheck v && v.variableID == VAR) ya = true;
  if (!ya) {
    var arranca = al.actions[4];            // Cristian: «¡Arranca!»
    var wipiPregunta = (AC.ActionSpeech)al.actions[5];
    var crisCabeza = (AC.ActionSpeech)al.actions[6];
    var vamos = al.actions[8];              // Cristian: «López Lecube, allá vamos.»
    var chk = AC.ActionVarCheck.CreateNew_Global(VAR, true);
    int iChk = al.actions.Count; Agregar(al, chk);
    var cris = Clonar(crisCabeza, "¿Te acordás qué dijo Palito?", "Do you remember what Palito said?", "CasaPadresCristianFrente");
    int iCris = al.actions.Count; Agregar(al, cris);
    var wipi = Clonar(wipiPregunta, "Un tango sobre una carrera de caballos. Ojalá esté escrito en algún lado.", "A tango about a horse race. Hopefully it's written down somewhere.", "CasaPadresCristianFrente");
    int iWipi = al.actions.Count; Agregar(al, wipi);
    chk.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(true), new AC.ActionEnd(true) };
    Saltar(chk, 0, wipiPregunta, 5);     // lo sabe: intercambio de siempre
    Saltar(chk, 1, cris, iCris);         // no lo sabe: pregunta por Palito
    Saltar(cris, 0, wipi, iWipi);
    Saltar(wipi, 0, vamos, 8);
    Saltar(arranca, 0, chk, iChk);
    sb.Append("  camioneta: rama sin el título\n");
  }
  UnityEditor.EditorUtility.SetDirty(al);
  Cerrar(sc);
}

// 6. IglesiaLopezLecubeInterior: la partitura también le dice el título
{
  var sc = Abrir("IglesiaLopezLecubeInterior");
  var al = Lista(sc, "Partitura: Examinar");
  bool ya = false; foreach (var a in al.actions) if (a is AC.ActionVarSet v && v.variableID == VAR) ya = true;
  if (!ya) {
    AC.Action lee = null; int iLee = -1;
    for (int i = 0; i < al.actions.Count; i++) if (al.actions[i] is AC.ActionSpeech sp && sp.messageText.Contains("Por una cabeza")) { lee = al.actions[i]; iLee = i; }
    var set = AC.ActionVarSet.CreateNew_Global(VAR, true);
    int idx = al.actions.Count; Agregar(al, set);
    var e0 = lee.endings[0];
    set.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(true) };
    set.endings[0].resultAction = e0.resultAction == AC.ResultAction.Continue ? AC.ResultAction.Skip : e0.resultAction;
    set.endings[0].skipAction = e0.resultAction == AC.ResultAction.Continue ? iLee + 1 : e0.skipAction;
    set.endings[0].skipActionActual = e0.resultAction == AC.ResultAction.Continue ? (iLee + 1 < idx ? al.actions[iLee + 1] : null) : e0.skipActionActual;
    if (e0.resultAction == AC.ResultAction.Continue && iLee + 1 >= idx) set.endings[0].resultAction = AC.ResultAction.Stop;
    Saltar(lee, 0, set, idx);
    sb.Append("  partitura → " + VARNOM + " = sí (fin: " + set.endings[0].resultAction + ")\n");
  }
  UnityEditor.EditorUtility.SetDirty(al);
  Cerrar(sc);
}

UnityEditor.EditorUtility.SetDirty(spm);
UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
