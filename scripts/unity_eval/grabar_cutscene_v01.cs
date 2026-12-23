// En Play en CasaPadresCristianInterior: graba una cutscene (SessionState "grabar_cutscene", por defecto «Reencuentro en
// casa: primera vez») cuadro a cuadro a 24 fps exactos, con la cámara del juego a pantalla completa (sin las franjas que le
// pone AC por el aspecto de la ventana del editor), en JPG (SessionState "grabar_ancho", 1920 por defecto). datos.csv anota
// en qué cuadro arranca cada frase (id de línea de AC), para mezclar el audio aparte con
// output/cinematicas/cin_casa_reencuentro/mezclar_v01.py. La columna fade es la opacidad del fundido de AC (se dibuja
// por encima de la cámara y no sale en la captura): el mezclador la aplica. Variante de scripts/unity_eval/grabar_reencuentro.cs (23/12/2026).
if (!UnityEditor.EditorApplication.isPlaying) return "no está en Play";
if (UnityEditor.SessionState.GetString("grabar_estado", "") == "grabando") return "grabando…";
string NOMBRE = UnityEditor.SessionState.GetString("grabar_cutscene", "Reencuentro en casa: primera vez");
AC.Cutscene cs = null; AC.NPC wipi = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Cutscene>(UnityEngine.FindObjectsInactive.Include)) if (x.name == NOMBRE) cs = x;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.NPC>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Wipi") wipi = x;
if (cs == null || wipi == null) return "falta la cutscene o Wipi";
string dir = UnityEditor.SessionState.GetString("grabar_dir", "/tmp/reencuentro");
System.IO.Directory.CreateDirectory(dir);
foreach (var f in System.IO.Directory.GetFiles(dir, "f*.jpg")) System.IO.File.Delete(f);
AC.KickStarter.actionListManager.KillAllLists();
foreach (var t in UnityEngine.Object.FindObjectsByType<AC.AC_Trigger>(UnityEngine.FindObjectsInactive.Exclude)) t.enabled = false;
UnityEngine.AudioListener.volume = 0f;
var p = AC.KickStarter.player;
var cam = AC.KickStarter.mainCamera.Camera;
int W = UnityEditor.SessionState.GetInt("grabar_ancho", 1920), H = W * 9 / 16;
var rectViejo = cam.rect; cam.rect = new UnityEngine.Rect(0, 0, 1, 1);
var rt = new UnityEngine.RenderTexture(W, H, 24);
var tex = new UnityEngine.Texture2D(W, H, UnityEngine.TextureFormat.RGB24, false);
var srC = p.spriteChild.GetComponent<UnityEngine.SpriteRenderer>();
var srW = wipi.transform.Find("sprite").GetComponent<UnityEngine.SpriteRenderer>();
UnityEngine.SpriteRenderer srP = null;   // Papá (si está en la escena): su boca también se controla
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.NPC>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Papá" && x.spriteChild) srP = x.spriteChild.GetComponent<UnityEngine.SpriteRenderer>();
var ci = System.Globalization.CultureInfo.InvariantCulture;
var csv = new System.Text.StringBuilder("i,t,voz,cris_x,cris_y,cris_sprite,wipi_sprite,wipi_visible,papa_sprite,fade\n");
int i = 0, fin = -1, ultimoCuadro = -1; float t0 = 0; string ultimaVoz = ""; bool arranco = false;
UnityEngine.Time.captureFramerate = 24;
UnityEditor.SessionState.SetString("grabar_estado", "grabando");
cs.Interact();
UnityEditor.EditorApplication.isPaused = true;
UnityEditor.EditorApplication.CallbackFunction cb = null;
cb = () => {
  if (!UnityEditor.EditorApplication.isPlaying) { UnityEditor.EditorApplication.update -= cb; UnityEditor.SessionState.SetString("grabar_estado", ""); return; }
  if (!UnityEditor.EditorApplication.isPaused) return;   // esperar a que el Step termine el cuadro
  if (UnityEngine.Time.frameCount == ultimoCuadro) return;   // el Step todavía no corrió
  ultimoCuadro = UnityEngine.Time.frameCount;
  if (i == 0) t0 = UnityEngine.Time.time;
  bool corre = AC.KickStarter.actionListManager.IsListRunning(cs);
  if (corre) arranco = true;
  var prev = cam.targetTexture; cam.targetTexture = rt; cam.Render(); cam.targetTexture = prev;
  UnityEngine.RenderTexture.active = rt; tex.ReadPixels(new UnityEngine.Rect(0, 0, W, H), 0, 0); tex.Apply(); UnityEngine.RenderTexture.active = null;
  System.IO.File.WriteAllBytes(dir + "/f" + i.ToString("0000") + ".jpg", tex.EncodeToJPG(95));
  string voz = "";
  var sp = AC.KickStarter.dialog.GetLatestSpeech();
  string ahora = (sp != null && sp.isAlive) ? sp.log.lineID.ToString() : "";
  if (ahora != "" && ahora != ultimaVoz) voz = ahora;
  ultimaVoz = ahora;
  csv.Append(string.Format(ci, "{0},{1:F4},{2},{3:F3},{4:F3},{5},{6},{7},{8},{9:F3}\n", i, UnityEngine.Time.time - t0, voz, p.transform.position.x, p.transform.position.y,
    srC.sprite ? srC.sprite.name : "", srW.sprite ? srW.sprite.name : "", srW.enabled ? 1 : 0, srP && srP.sprite ? srP.sprite.name : "", AC.KickStarter.mainCamera.GetFadeAlpha()));
  i++;
  if (arranco && !corre && fin < 0) fin = i + 12;
  if ((fin > 0 && i >= fin) || i > 2400) {
    UnityEditor.EditorApplication.update -= cb;
    System.IO.File.WriteAllText(dir + "/datos.csv", csv.ToString());
    UnityEngine.Time.captureFramerate = 0; UnityEngine.AudioListener.volume = 1f; cam.rect = rectViejo;
    UnityEditor.EditorApplication.isPaused = false;
    UnityEditor.SessionState.SetString("grabar_estado", "listo " + i);
    return;
  }
  UnityEditor.EditorApplication.Step();
};
UnityEditor.EditorApplication.update += cb;
return "grabando en " + dir;
