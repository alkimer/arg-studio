// Cutscene SOLO PARA GRABAR el reencuentro con Wipi de la intro Mashup, v02 (23/12/2026) en CasaPadresCristianInterior.
// Rehecha tras el reclamo de Marco a la v01 («camina a través de la puerta, va como en el aire, Wipi no está al lado del
// TV, la cara de Cristian super deformada»). No la llama nada del juego y no toca la charla de Wipi. La dispara
// scripts/unity_eval/grabar_reencuentro.cs en Play.
// · Wipi NO se mueve: queda en su lugar junto al TV, girada hacia Cristian (WipiGiradaIzqIdle / WipiGiradaIzqHabla).
// · Cristian arranca un paso delante de la puerta de calle (Marker entrada reencuentro), camina POR EL PISO con
//   pathfinding hasta Marker Cristian reencuentro, a la izquierda de Wipi, y se agacha mirando a la derecha (DR).
//   AC frena antes del marker: el marker está corrido para que la parada caiga en (1,747; -1,513). Ahí la maceta del
//   abrazo (que trae a Wipi dibujada) cae justo sobre la Wipi real: en el abrazo la maceta está 38,15 px (del sprite) por
//   encima y 366,1 px a la derecha de los pies de Cristian. Su escala queda fija en 145 % (Character: Change rendering)
//   desde antes del fundido, la escala con la que se armó el abrazo (el sorting map daría 146,5 en la puerta y 142,7
//   junto a Wipi: diferencias que no se ven caminando).
// · El abrazo lo dibuja Cristian (Abrazo_DR) y mientras dura se oculta solo el sprite de Wipi. Antes del abrazo Wipi
//   vuelve al cuadro 0 de su idle, que es el que está en el primer cuadro del abrazo.
// · No guarda la escena: si el autor tiene cambios sin guardar quedan como estaban.
// Las esperas van por tiempo de juego: la grabación corre con Time.captureFramerate y el audio se mezcla aparte.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sc = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (sc.name != "CasaPadresCristianInterior") return "la escena abierta es " + sc.name;
// x del marker = parada buscada + lo que AC frena antes (0,23 medido en la v01); SessionState "reencuentro_marker_x" lo pisa tras medir
float FX = UnityEditor.SessionState.GetFloat("reencuentro_marker_x", 1.7468f + 0.222f);
float FY = UnityEditor.SessionState.GetFloat("reencuentro_marker_y", -1.508f);
const string NOMBRE = "Reencuentro con Wipi: grabación intro";
AC.NPC wipi = null; AC.Marker mWipi = null, mPuerta = null; UnityEngine.Transform cuts = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.NPC>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Wipi") wipi = x;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Marker>(UnityEngine.FindObjectsInactive.Include)) { if (x.name == "Marker Wipi") mWipi = x; if (x.name == "Marker puerta de calle") mPuerta = x; }
AC.Cutscene vieja = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Cutscene>(UnityEngine.FindObjectsInactive.Include)) { if (x.name == NOMBRE) vieja = x; if (x.name == "Cutscene: OnStart") cuts = x.transform.parent; }
if (vieja != null) UnityEngine.Object.DestroyImmediate(vieja.gameObject);   // se rearma entera
var wipiSprite = wipi.transform.Find("sprite").gameObject;
System.Func<string, UnityEngine.Vector3, float, AC.Marker> NuevoMarker = (n, pos, rotZ) => {
  var ya = mWipi.transform.parent.Find(n);
  var g = ya != null ? ya.gameObject : UnityEngine.Object.Instantiate(mWipi.gameObject, mWipi.transform.parent); g.name = n;
  if (ya != null) { g.transform.position = pos; return g.GetComponent<AC.Marker>(); }
  g.transform.position = pos; g.transform.eulerAngles = new UnityEngine.Vector3(0, 0, rotZ);
  foreach (var cid in g.GetComponents<AC.ConstantID>()) { cid.constantID = 0; cid.AssignInitialValue(true); }
  return g.GetComponent<AC.Marker>(); };
var viejoW = mWipi.transform.parent.Find("Marker Wipi reencuentro"); if (viejoW != null) UnityEngine.Object.DestroyImmediate(viejoW.gameObject);
var mCris = NuevoMarker("Marker Cristian reencuentro", new UnityEngine.Vector3(FX, FY, 0f), 0f);
// AC no frena siempre en el mismo lugar (0,18 a 0,23 antes del marker): al girar a DR se lo deja en la posición exacta
// (el cambio de sprite tapa un ajuste de unos centímetros)
var mExacto = NuevoMarker("Marker Cristian reencuentro exacto", new UnityEngine.Vector3(1.7468f, -1.5128f, 0f), 0f);
var mEntrada = NuevoMarker("Marker entrada reencuentro", new UnityEngine.Vector3(-3.50f, -1.64f, 0f), 0f);
// sonido
var gsYa = cuts.Find("Sonido reencuentro (grabación)");
var gs = gsYa != null ? gsYa.gameObject : new UnityEngine.GameObject("Sonido reencuentro (grabación)"); gs.transform.SetParent(cuts, false);
var asrc = gs.GetComponent<UnityEngine.AudioSource>() ?? gs.AddComponent<UnityEngine.AudioSource>(); asrc.playOnAwake = false; asrc.spatialBlend = 0f;
var snd = gs.GetComponent<AC.Sound>() ?? gs.AddComponent<AC.Sound>(); snd.soundType = AC.SoundType.SFX;
if (gs.GetComponent<AC.ConstantID>() == null) gs.AddComponent<AC.ConstantID>().AssignInitialValue(true);
string V = "Assets/ARG2026/Audio/Voces/Reencuentro/";
UnityEditor.AssetDatabase.Refresh();
System.Func<string, UnityEngine.AudioClip> Clip = n => UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AudioClip>(V + n + ".wav");
var acc = new System.Collections.Generic.List<AC.Action>();
System.Action<AC.Action, bool> A = (a, esperar) => { a.willWait = esperar; acc.Add(a); };
System.Func<float, AC.ActionPause> Esperar = t => { var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionPause>(); a.timeToPause = t; return a; };
System.Func<bool, string, AC.ActionCharAnim> Anim = (jugador, clip) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharAnim>();
  a.isPlayer = jugador; if (!jugador) a.animChar = wipi;
  a.method = AC.ActionCharAnim.AnimMethodChar.PlayCustom; a.clip2D = clip; a.includeDirection = false; a.layerInt = 0; a.fadeTime = 0f; a.idleAfter = false; return a; };
System.Func<string, AC.ActionSound> Sonar = n => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionSound>(); a.soundObject = snd; a.audioClip = Clip(n);
  a.soundAction = AC.ActionSound.SoundAction.Play; a.loop = false; return a; };
System.Func<AC.FadeType, bool, float, AC.ActionFade> Fundido = (tipo, instant, t) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionFade>(); a.fadeType = tipo; a.isInstant = instant; a.fadeSpeed = t; return a; };
System.Func<AC.ActionCharFaceDirection.Direction, AC.ActionCharFaceDirection> Mirar = d => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharFaceDirection>(); a.isPlayer = true; a.direction = d; a.isInstant = true; return a; };
System.Func<UnityEngine.GameObject, AC.Marker, bool, AC.ActionTeleport> Llevar = (ob, m, jugador) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionTeleport>(); a.isPlayer = jugador; a.obToMove = ob; a.teleporter = m; a.snapCamera = true; return a; };
// Línea: arranca la voz y mueve la boca solo en los tramos con habla (silencedetect a -40 dB, pausas de 0,15 s o más)
System.Action<string, string, float, float[]> Linea = (quien, voz, dur, tramos) => {
  bool cris = quien == "Cristian"; float t = 0f;
  A(Sonar(voz), false);
  for (int k = 0; k < tramos.Length; k += 2) {
    if (tramos[k] > t) A(Esperar(tramos[k] - t), true);
    A(Anim(cris, cris ? "CuclillasHabla_DR" : "WipiGiradaIzqHabla"), false);
    A(Esperar(tramos[k + 1] - tramos[k]), true);
    A(Anim(cris, cris ? "Cuclillas_DR" : "WipiGiradaIzqIdle"), false);
    t = tramos[k + 1]; }
  if (dur > t) A(Esperar(dur - t), true); };
// 1. escena armada a oscuras: Wipi en su lugar, Cristian un paso adentro de la puerta
A(Fundido(AC.FadeType.fadeOut, true, 0f), true);
A(Anim(false, "WipiGiradaIzqIdle"), false);
A(Llevar(null, mEntrada, true), true);
A(Mirar(AC.ActionCharFaceDirection.Direction.Right), true);
var escala = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharRender>(); escala.isPlayer = true;
escala.renderLock_scale = AC.RenderLock.Set; escala.scale = 145;
A(escala, true);
A(Esperar(0.4f), true);
A(Fundido(AC.FadeType.fadeIn, false, 0.8f), true);
// 2. camina por el piso hasta la izquierda de Wipi y se agacha mirando a la derecha
var ir = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharPathFind>();
ir.isPlayer = true; ir.marker = mCris; ir.speed = AC.PathSpeed.Walk; ir.pathFind = true; ir.faceAfter = false;
A(ir, true);
A(Mirar(AC.ActionCharFaceDirection.Direction.DownRight), true);
var exacto = Llevar(null, mExacto, true); exacto.snapCamera = false;
A(exacto, true);
A(Esperar(0.3f), true);
A(Anim(true, "Agacharse_DR"), false);
A(Esperar(121f / 24f), true);    // 5,04 s: termina mirando al piso
A(Anim(true, "CuclillasMira_DR"), false);
A(Esperar(41f / 24f), true);     // levanta la cabeza hacia Wipi
A(Anim(true, "Cuclillas_DR"), false);
A(Esperar(0.4f), true);
// 3. la charla
Linea("Wipi", "wipi-1-te-fuiste-v01", 8.95f, new[]{0.585f, 1.961f, 2.746f, 4.070f, 4.776f, 6.596f, 7.628f, 8.669f});
A(Esperar(0.5f), true);
Linea("Cristian", "cristian-sorry-v01", 2.55f, new[]{0f, 2.55f});
A(Esperar(0.6f), true);
Linea("Wipi", "wipi-2-no-hard-feelings-v01", 2.72f, new[]{0f, 1.152f, 1.382f, 2.569f});
A(Esperar(0.5f), true);
Linea("Wipi", "wipi-3-me-voy-con-vos-v01", 2.9f, new[]{0.690f, 1.309f, 1.568f, 2.535f});
// 4. el abrazo. Su primer cuadro tiene a Wipi en el cuadro 0 de su idle, y AC no reinicia un clip que ya suena: se espera a
// que el idle (2,5 s) vuelva solo al cuadro 0. Wipi lo arrancó al cerrar la boca (2,535 s de la línea 3), así que
// 2,5 - (2,9 - 2,535) = 2,135 s después de la línea. Es el silencio antes del abrazo.
A(Esperar(2.135f), true);
A(Anim(true, "Abrazo_DR"), false);
var ocultar = UnityEngine.ScriptableObject.CreateInstance<AC.ActionVisible>(); ocultar.obToAffect = wipiSprite; ocultar.visState = AC.VisState.Invisible; ocultar.affectChildren = true;
A(ocultar, true);
A(Esperar(121f / 24f), true);
A(Esperar(1.2f), true);
var g = new UnityEngine.GameObject(NOMBRE); g.transform.SetParent(cuts, false);
var c = g.AddComponent<AC.Cutscene>(); c.actionListType = AC.ActionListType.PauseGameplay;
for (int i = 0; i < acc.Count; i++) { acc[i].isEnabled = true; acc[i].id = i; acc[i].endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd() }; }
c.actions = acc;
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
var sb = new System.Text.StringBuilder("sin guardar; acciones=" + acc.Count + "\n");
foreach (var n in new[]{"wipi-1-te-fuiste-v01","cristian-sorry-v01","wipi-2-no-hard-feelings-v01","wipi-3-me-voy-con-vos-v01"}) sb.Append(n + (Clip(n) ? " ok " + Clip(n).length.ToString("F2") : " FALTA") + "\n");
return sb.ToString();
