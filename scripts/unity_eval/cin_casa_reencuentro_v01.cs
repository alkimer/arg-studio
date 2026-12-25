// Primer ingreso a la casa de los padres (Marco, 23/12/2026): cutscene EN TIEMPO REAL, animada con los sprites del juego
// (como el abrazo del reencuentro corto), que reemplaza al video viejo cin_casa_padres_reencuentro.mp4 de la puerta.
// Marco: «entra, saluda a su papá que está sentado… luego se acerca a Wipi, Wipi le hace su reclamo y finalmente el
// "No hard feelings" y el abrazo (el mismo que en el mashup)». Decisiones (23/12): saludo simple a Papá (sin abrazo),
// todas las líneas («This time, I'm coming with you» incluida), fundido a negro al final, cutscene en tiempo real.
//
// · Cristian «Hey, Dad!» mirando a Papá (Talk_DL) → Papá «Hey, son! Good to see you... Shh. Kelin's on.» (papa_hablando, sin
//   sacar la vista de la tele) → Cristian camina hasta Wipi, se agacha y la mira → Wipi: el reclamo de Bahía Blanca
//   (WipiTeFuiste, lipsync de importar_lipsync_wipi_te_fuiste_v01.cs) → «No hard feelings! All green, bro!» (WipiNoHardFeelings)
//   y el abrazo (Abrazo_DR + WipiMacetaAbrazo), igual que reencuentro-juego-corto-v06 → «This time, I'm coming with you»
//   mientras funde a negro → vuelve el juego con Cristian parado al lado de Wipi.
// · Voces con subtítulos de AC (EN y ES): habla en segundo plano con audio (Resources/Speech/<dueño><id>.wav, la misma en EN y ES), así la
//   línea dura lo que el audio y la cutscene no espera clics. Wipi habla con «noAnimation»: la boca la mueve su clip.
// · El abrazo cae en el cuadro 0 del bucle en cuclillas (5,333 s), del que salió el de Kling: 2 vueltas (10,667 s) desde
//   Cuclillas_DR. El reclamo arranca con CuclillasMira_DR (41 cuadros antes de Cuclillas_DR).
// · 23/12 (2), correcciones de Marco a reencuentro-casa-v01: Cristian y Papá mueven la boca (clips HablaHeyDad_DL y
//   PapaHeySon, importar_lipsync_casa_v01.cs); sin el rato agachados en silencio; Wipi ya no pela los dientes en su idle
//   girado ni al empezar el abrazo (sprites con la boca cerrada pintada).
// · 23/12 (3), v03: Papá mira a Cristian y señala la tele en «Shh. Kelin's on» (PapaMiraSenala en vez de PapaHeySon).
// · Se dispara desde el Cutscene: OnStart si CasaPadresReencuentroVisto (global 12, ya en DebugVariables y en los hitos) está
//   en false, ANTES de arrancar «Wipi: fumar cada 10 s» (que la interrumpiría). La puerta de calle de CasaPadresCristianFrente
//   dejaba de pasar el video viejo con scripts/unity_eval/cin_casa_reencuentro_puerta_v01.cs.
// · NO prende WipiSaludado: la primera charla con Wipi («Wipi: se da cuenta») da ServilletaPaso1 y La Tapera.
// Idempotente. Correr fuera de Play con CasaPadresCristianInterior abierta. NO guarda la escena.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sc = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (sc.name != "CasaPadresCristianInterior") return "la escena abierta es " + sc.name;
const string NOMBRE = "Reencuentro en casa: primera vez";
const int VAR_VISTO = 12;   // CasaPadresReencuentroVisto
string REPO = "/Users/marcoustarroz/PycharmProjects/arg-studio/output/cinematicas/cin_casa_reencuentro/voces/";
var sb = new System.Text.StringBuilder();
var spm = AC.KickStarter.speechManager;
AC.NPC wipi = null, papa = null; AC.Marker mWipi = null, mPapa = null, mCris = null, mExacto = null; UnityEngine.Transform cuts = null; AC.Cutscene onStart = null, vieja = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.NPC>(UnityEngine.FindObjectsInactive.Include)) { if (x.name == "Wipi") wipi = x; if (x.name == "Papá") papa = x; }
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Marker>(UnityEngine.FindObjectsInactive.Include)) {
  if (x.name == "Marker Wipi") mWipi = x; if (x.name == "Marker charla Papá") mPapa = x;
  if (x.name == "Marker Cristian reencuentro") mCris = x; if (x.name == "Marker Cristian reencuentro exacto") mExacto = x; }
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Cutscene>(UnityEngine.FindObjectsInactive.Include)) {
  if (x.name == NOMBRE) vieja = x; if (x.name == "Cutscene: OnStart") { onStart = x; cuts = x.transform.parent; } }
if (wipi == null || papa == null || mPapa == null || mCris == null || mExacto == null || onStart == null)
  return "falta algo: wipi " + (wipi != null) + " papá " + (papa != null) + " marker Papá " + (mPapa != null) + " marker reencuentro " + (mCris != null) + "/" + (mExacto != null);
if (vieja != null) UnityEngine.Object.DestroyImmediate(vieja.gameObject);   // se rearma entera
// 1) líneas bilingües (texto original = español) y su audio por convención de nombres de AC, en los dos idiomas
// La voz es en inglés en los dos idiomas (cambian solo los subtítulos): un audio por línea, sin carpeta por idioma. Además
// Unity no encontraba Resources/Speech/Español/ (la ñ del nombre de la carpeta). Eran las únicas voces grabadas del juego.
spm.translateAudio = false;
int maxId = 0; foreach (var l in spm.lines) maxId = System.Math.Max(maxId, l.lineID);
System.Func<string, bool, string, string, string, int> Linea = (owner, jugador, es, en, wav) => {
  AC.SpeechLine sl = null;
  foreach (var l in spm.lines) if (l.owner == owner && l.text == es && l.textType == AC.AC_TextType.Speech) sl = l;
  if (sl == null) {
    sl = new AC.SpeechLine(++maxId, sc.name, owner, es, 3, AC.AC_TextType.Speech, jugador);
    sl.translationText = new System.Collections.Generic.List<string> { en, es };
    spm.lines.Add(sl); sb.Append("línea nueva " + sl.lineID + " " + owner + ": " + en + "\n");
  } else { sl.translationText = new System.Collections.Generic.List<string> { en, es }; sb.Append("línea " + sl.lineID + " ya estaba\n"); }
  string rel = sl.GetAutoAssetPathAndName("");   // Speech/Player1270: un solo audio para los dos idiomas
  string destino = UnityEngine.Application.dataPath + "/ARG2026/Resources/" + rel + ".wav";
  System.IO.Directory.CreateDirectory(System.IO.Path.GetDirectoryName(destino));
  System.IO.File.Copy(REPO + wav + ".wav", destino, true);
  return sl.lineID; };
int lHeyDad = Linea("CristianPlayer2D", true, "¡Hola, pa!", "Hey, Dad!", "cristian-hey-dad-v01");
int lHeySon = Linea("Papá", false, "¡Hijo! Qué bueno verte... Shh. Está Kelin.", "Hey, son! Good to see you... Shh. Kelin's on.", "papa-hey-son-v01");
int lTeFuiste = Linea("Wipi", false, "Te fuiste a Bahía Blanca. Te llevaste las guitarras. Hasta el alargador te llevaste. Y a mí me dejaste acá.",
  "You moved to Bahía Blanca. You took your guitars. You even took the extension cord. And you left me here.", "wipi-1-te-fuiste-v01");
int lAllGreen = Linea("Wipi", false, "¡Sin rencores! ¡All green, hermano!", "No hard feelings! All green, bro!", "wipi-2-no-hard-feelings-v01");
int lConVos = Linea("Wipi", false, "Esta vez voy con vos.", "This time, I'm coming with you.", "wipi-3-me-voy-con-vos-v01");
UnityEditor.EditorUtility.SetDirty(spm);
UnityEditor.AssetDatabase.Refresh();
// duraciones reales de los audios
System.Func<int, float> Dur = id => {
  var c = UnityEngine.Resources.Load<UnityEngine.AudioClip>(spm.GetLine(id).GetAutoAssetPathAndName(""));
  return c != null ? c.length : -1f; };
float dHeyDad = Dur(lHeyDad), dHeySon = Dur(lHeySon), dConVos = Dur(lConVos);
if (dHeyDad < 0 || dHeySon < 0 || dConVos < 0 || Dur(lTeFuiste) < 0 || Dur(lAllGreen) < 0) return sb + "FALTA UN AUDIO en Resources";
// 2) marker donde queda parado al final (al lado de Wipi, mirándola)
var mFinYa = mWipi.transform.parent.Find("Marker Cristian después del reencuentro");
var gFin = mFinYa != null ? mFinYa.gameObject : UnityEngine.Object.Instantiate(mWipi.gameObject, mWipi.transform.parent);
if (mFinYa == null) { gFin.name = "Marker Cristian después del reencuentro"; foreach (var cid in gFin.GetComponents<AC.ConstantID>()) { cid.constantID = 0; cid.AssignInitialValue(true); } }
gFin.transform.position = mExacto.transform.position; gFin.transform.eulerAngles = new UnityEngine.Vector3(0, 0, 0);
var mFin = gFin.GetComponent<AC.Marker>();
// 3) acciones
var acc = new System.Collections.Generic.List<AC.Action>();
System.Action<AC.Action, bool> A = (a, esperar) => { a.willWait = esperar; acc.Add(a); };
System.Func<float, AC.ActionPause> Esperar = t => { var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionPause>(); a.timeToPause = t; return a; };
System.Func<AC.Char, string, AC.ActionCharAnim> Anim = (quien, clip) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharAnim>();
  a.isPlayer = quien == null; if (quien != null) a.animChar = quien;
  a.method = AC.ActionCharAnim.AnimMethodChar.PlayCustom; a.clip2D = clip; a.includeDirection = false; a.layerInt = 0; a.fadeTime = 0f; a.idleAfter = false; return a; };
System.Func<AC.Char, AC.ActionCharAnim> Idle = quien => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharAnim>();
  a.isPlayer = quien == null; if (quien != null) a.animChar = quien; a.method = AC.ActionCharAnim.AnimMethodChar.ResetToIdle; return a; };
System.Func<AC.Char, int, string, bool, AC.ActionSpeech> Habla = (quien, id, es, animar) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionSpeech>();
  a.isPlayer = quien == null; if (quien != null) a.speaker = quien;
  a.messageText = es; a.lineID = id; a.isBackground = true; a.noAnimation = !animar; return a; };
System.Func<AC.FadeType, bool, float, AC.ActionFade> Fundido = (tipo, instant, t) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionFade>(); a.fadeType = tipo; a.isInstant = instant; a.fadeSpeed = t; return a; };
System.Func<AC.ActionCharFaceDirection.Direction, AC.ActionCharFaceDirection> Mirar = d => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharFaceDirection>(); a.isPlayer = true; a.direction = d; a.isInstant = true; return a; };
System.Func<AC.Marker, bool, AC.ActionTeleport> Llevar = (m, camara) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionTeleport>(); a.isPlayer = true; a.teleporter = m; a.snapCamera = camara; a.copyRotation = false; return a; };
System.Func<AC.RenderLock, AC.ActionCharRender> Escala = lk => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharRender>(); a.isPlayer = true; a.renderLock_scale = lk; a.scale = 145; return a; };
// cámara fija de cerca para el final: 2,2× sobre los dos; la cara de Kelin en la tele queda fuera
AC.GameCamera2D general = null, cerca = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.GameCamera2D>(UnityEngine.FindObjectsInactive.Include)) { if (x.name == "NavCam") general = x; if (x.name == "Cam reencuentro cerca") cerca = x; }
if (general == null) return sb + "falta NavCam";
if (cerca == null) {
  var gc = UnityEngine.Object.Instantiate(general.gameObject, general.transform.parent); gc.name = "Cam reencuentro cerca"; cerca = gc.GetComponent<AC.GameCamera2D>();
  foreach (var cid in gc.GetComponents<AC.ConstantID>()) { cid.constantID = 0; cid.AssignInitialValue(true); } }
cerca.lockHorizontal = cerca.lockVertical = true; cerca.targetIsPlayer = false; cerca.target = null;
cerca.transform.position = new UnityEngine.Vector3(1.3f, -0.45f, general.transform.position.z);
cerca.GetComponent<UnityEngine.Camera>().orthographicSize = general.GetComponent<UnityEngine.Camera>().orthographicSize / 2.2f;
System.Func<AC._Camera, float, AC.ActionCamera> Camara = (cam, t) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCamera>(); a.linkedCamera = cam; a.transitionTime = t; a.moveMethod = AC.MoveMethod.Smooth; return a; };
// 1. a oscuras: Cristian recién entrado, mirando a Papá; Wipi ya girada hacia él
A(Fundido(AC.FadeType.fadeOut, true, 0f), true);
A(Anim(wipi, "WipiGiradaIzqIdle"), false);
A(Llevar(mPapa, true), true);
A(Mirar(AC.ActionCharFaceDirection.Direction.DownLeft), true);
A(Escala(AC.RenderLock.Set), true);   // la escala con la que se armaron las cuclillas y el abrazo (el sorting map da 146,5 acá)
A(Esperar(0.5f), true);
A(Fundido(AC.FadeType.fadeIn, false, 1.0f), true);
A(Esperar(0.4f), true);
// 2. saludo a Papá
// 23/12 (2), Marco: «ni Cristian ni el padre mueven la boca» → cada uno con su clip de lipsync
// (scripts/unity_eval/importar_lipsync_casa_v01.cs) y la línea sin animación de AC
A(Habla(null, lHeyDad, "¡Hola, pa!", false), false);
A(Anim(null, "HablaHeyDad_DL"), false);
A(Esperar(System.Math.Max(dHeyDad, 17f / 12f) + 0.35f), true);
A(Idle(null), true);
A(Habla(papa, lHeySon, "¡Hijo! Qué bueno verte... Shh. Está Kelin.", false), false);
// 23/12 (3), Marco: «el papá lo mira a Cristian, y luego señala la tele cuando dice lo de Kelin» → PapaMiraSenala
// (Kling 3 Pro desde papa_idle_00, boca sincronizada; scripts/unity_eval/importar_papa_mira_senala_v01.cs). Termina en
// la pose del idle: el clip ya trae 0,8 s de cola después de la voz.
A(Anim(papa, "PapaMiraSenala"), false);
A(Esperar(System.Math.Max(dHeySon, 61f / 12f) + 0.15f), true);
A(Idle(papa), true);
// 3. camina hasta Wipi, se agacha y la mira
var ir = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharPathFind>();
ir.isPlayer = true; ir.marker = mCris; ir.speed = AC.PathSpeed.Walk; ir.pathFind = true; ir.faceAfter = false;
A(ir, true);
A(Mirar(AC.ActionCharFaceDirection.Direction.DownRight), true);
A(Llevar(mExacto, false), true);   // AC frena 0,18-0,23 antes: el cambio de sprite tapa el ajuste
A(Esperar(0.3f), true);
A(Llevar(mExacto, false), true);   // en tiempo real AC lo sigue frenando después del primer teleport (quedaba en 1,78-1,80)
A(Anim(null, "Agacharse_DR"), false);
A(Esperar(121f / 24f), true);
// 4. el reclamo arranca cuando él levanta la cabeza hacia ella (23/12 (2), Marco: sacar el rato agachados en silencio),
//    medio segundo y «No hard feelings»; el abrazo, en el cuadro 0 del bucle en cuclillas: 2 vueltas = 10,667 s desde
//    que arranca Cuclillas_DR = 174/24 de reclamo que quedan + 13/24 de silencio + 69/24 de «No hard feelings»
A(Habla(wipi, lTeFuiste, "Te fuiste a Bahía Blanca. Te llevaste las guitarras. Hasta el alargador te llevaste. Y a mí me dejaste acá.", false), false);
A(Anim(wipi, "WipiTeFuiste"), false);
A(Anim(null, "CuclillasMira_DR"), false);
A(Esperar(41f / 24f), true);
A(Anim(null, "Cuclillas_DR"), false);
A(Esperar(174f / 24f), true);
A(Anim(wipi, "WipiGiradaIzqIdle"), false);   // con la boca cerrada (output/intros/mashup/scripts/boca_idle_girada_v01.py)
A(Esperar(256f / 24f - 174f / 24f - 69f / 24f), true);
A(Habla(wipi, lAllGreen, "¡Sin rencores! ¡All green, hermano!", false), false);
A(Anim(wipi, "WipiNoHardFeelings"), false);
A(Esperar(69f / 24f), true);
A(Anim(null, "Abrazo_DR"), false);
A(Anim(wipi, "WipiMacetaAbrazo"), false);   // Wipi queda solo como maceta detrás del abrazo: su sombra sigue
// 5. 25/12 (Marco): «¿no es mejor que se acerque a ellos la cámara y le diga eso mirándolo?». La cámara se acerca durante el
//    abrazo, se separan (cuadros 73→0 del abrazo; el 0 es el del bucle en cuclillas), Wipi se lo dice mirándolo, Cristian
//    le sostiene la mirada y recién ahí funde a negro. Clips: scripts/unity_eval/importar_final_reencuentro_v01.cs
A(Esperar(1.5f), true);
A(Camara(cerca, 6f), false);
A(Esperar(121f / 24f - 1.5f), true);
A(Anim(null, "Abrazo_DR_Soltar"), false);
A(Anim(wipi, "WipiMacetaSoltar"), false);
A(Esperar(74f / 24f), true);
A(Anim(null, "Cuclillas_DR"), false);
A(Habla(wipi, lConVos, "Esta vez voy con vos.", false), false);   // el audio trae 0,69 s de silencio antes de la voz
A(Anim(wipi, "WipiMeVoyConVos"), false);
A(Esperar(70f / 24f), true);
A(Anim(wipi, "WipiGiradaIzqIdle"), false);
A(Esperar(0.9f), true);
A(Fundido(AC.FadeType.fadeOut, false, 1.2f), true);
A(Esperar(0.3f), true);
A(Camara(general, 0f), true);
A(Idle(null), true);
A(Idle(wipi), true);
A(Escala(AC.RenderLock.Release), true);
A(Llevar(mFin, true), true);
A(Mirar(AC.ActionCharFaceDirection.Direction.Right), true);
var set = UnityEngine.ScriptableObject.CreateInstance<AC.ActionVarSet>();
set.location = AC.VariableLocation.Global; set.variableID = VAR_VISTO; set.setVarMethodIntBool = AC.SetVarMethodIntBool.EnteredHere; set.boolValue = AC.BoolValue.True;
A(set, true);
A(Esperar(0.3f), true);
A(Fundido(AC.FadeType.fadeIn, false, 1.0f), true);
var g = new UnityEngine.GameObject(NOMBRE); g.transform.SetParent(cuts, false);
g.AddComponent<AC.ConstantID>().AssignInitialValue(true);
var c = g.AddComponent<AC.Cutscene>(); c.actionListType = AC.ActionListType.PauseGameplay;
for (int i = 0; i < acc.Count; i++) { acc[i].isEnabled = true; acc[i].id = i; acc[i].endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd() }; }
c.actions = acc;
foreach (var a in c.actions) a.AssignConstantIDs(false, false);
// 4) OnStart: después de reponer el inventario y antes de «Wipi: fumar cada 10 s» → si no la vio, la cutscene
bool yaEnganchada = false;
foreach (var a in onStart.actions) if (a is AC.ActionRunActionList rl && rl.actionList != null && rl.actionList.name == NOMBRE) yaEnganchada = true;
// la cutscene vieja se destruyó: la acción que la corría quedó apuntando a null → se reengancha
AC.ActionRunActionList correr = null;
foreach (var a in onStart.actions) if (a is AC.ActionRunActionList rl && rl.comment == "Primer ingreso: reencuentro") correr = rl;
if (correr != null) { correr.actionList = c; sb.Append("OnStart: reenganchada\n"); }
else {
  int iFumar = -1, iReponer = -1;
  for (int i = 0; i < onStart.actions.Count; i++) if (onStart.actions[i] is AC.ActionRunActionList rl) {
    string n = rl.actionList != null ? rl.actionList.name : (rl.invActionList != null ? rl.invActionList.name : "");
    if (n == "Wipi: fumar cada 10 s") iFumar = i; if (n == "Inventario_reponer") iReponer = i; }
  if (iFumar < 0 || iReponer < 0) return sb + "OnStart distinto del esperado: no lo toco";
  int nId = 0; foreach (var a in onStart.actions) nId = System.Math.Max(nId, a.id);
  int iChk = onStart.actions.Count, iRun = iChk + 1;
  var chk = UnityEngine.ScriptableObject.CreateInstance<AC.ActionVarCheck>();
  chk.location = AC.VariableLocation.Global; chk.variableID = VAR_VISTO; chk.boolCondition = AC.BoolCondition.EqualTo; chk.boolValue = AC.BoolValue.True;
  chk.comment = "¿Ya vio el reencuentro? sí → Wipi fuma; no → cutscene";
  chk.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(iFumar), new AC.ActionEnd(iRun) };
  correr = UnityEngine.ScriptableObject.CreateInstance<AC.ActionRunActionList>();
  correr.listSource = AC.ActionRunActionList.ListSource.InScene; correr.actionList = c; correr.runFromStart = true; correr.willWait = true;
  correr.comment = "Primer ingreso: reencuentro";
  correr.endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd(iFumar) };
  chk.isEnabled = correr.isEnabled = true; chk.id = nId + 1; correr.id = nId + 2;
  onStart.actions.Add(chk); onStart.actions.Add(correr);
  // la que repone el inventario pasaba directo a «fumar»: ahora pasa por el chequeo
  foreach (var e in onStart.actions[iReponer].endings) if (e.resultAction == AC.ResultAction.Skip && e.skipAction == iFumar) e.skipAction = iChk;
  foreach (var e in onStart.actions[iReponer].endings) if (e.resultAction == AC.ResultAction.Continue) { e.resultAction = AC.ResultAction.Skip; e.skipAction = iChk; }
  foreach (var a in onStart.actions) a.AssignConstantIDs(false, false);
  sb.Append("OnStart: chequeo y cutscene agregados (" + iChk + ", " + iRun + ")\n");
}
UnityEditor.EditorUtility.SetDirty(onStart);
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
UnityEditor.AssetDatabase.SaveAssets();
sb.Append("cutscene «" + NOMBRE + "»: " + acc.Count + " acciones; voces Hey Dad " + dHeyDad.ToString("F2") + " s, Papá " + dHeySon.ToString("F2") + " s, con vos " + dConVos.ToString("F2") + " s\n");
for (int i = 0; i < onStart.actions.Count; i++) { var a = onStart.actions[i]; sb.Append(i + " " + a.GetType().Name + " → "); foreach (var e in a.endings) sb.Append(e.resultAction + "/" + e.skipAction + " "); sb.Append("\n"); }
sb.Append("ESCENA SIN GUARDAR (tenía cambios previos de Marco)");
return sb.ToString();
