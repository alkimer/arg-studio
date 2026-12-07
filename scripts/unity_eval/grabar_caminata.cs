// En Play: hace caminar al Player en línea recta (sin pathfinding) en un ángulo de pantalla y graba la cámara del
// juego cuadro a cuadro (PNG) + un CSV con tiempo, posición y sprite. Ángulos en SessionState "grabar_angulos";
// carpeta en "grabar_dir". Cada llamada: si no hay grabación en curso, arranca la siguiente.
if (!UnityEditor.EditorApplication.isPlaying) return "no está en Play";
var p = AC.KickStarter.player;
if (UnityEditor.SessionState.GetString("grabar_estado", "") == "grabando") return "grabando…";
var angs = UnityEditor.SessionState.GetString("grabar_angulos", "");
if (angs == "") return "FIN";
var lista = new System.Collections.Generic.List<string>(angs.Split(','));
string spec = lista[0]; lista.RemoveAt(0);
UnityEditor.SessionState.SetString("grabar_angulos", string.Join(",", lista));
var partes = spec.Split(':');   // angulo:x0:y0:dist
var ci = System.Globalization.CultureInfo.InvariantCulture;
float ang = float.Parse(partes[0], ci), x0 = float.Parse(partes[1], ci), y0 = float.Parse(partes[2], ci), dist = float.Parse(partes[3], ci);
string dir = UnityEditor.SessionState.GetString("grabar_dir", "/tmp") + "/a" + partes[0].Replace("-", "m");
System.IO.Directory.CreateDirectory(dir);
AC.KickStarter.actionListManager.KillAllLists();
p.Teleport(new UnityEngine.Vector3(x0, y0, 0));
var destino = new UnityEngine.Vector3(x0 + dist * UnityEngine.Mathf.Cos(ang * UnityEngine.Mathf.Deg2Rad), y0 + dist * UnityEngine.Mathf.Sin(ang * UnityEngine.Mathf.Deg2Rad), 0);
var cam = AC.KickStarter.mainCamera.Camera;
int W = 2400, H = UnityEngine.Mathf.RoundToInt(2400f * cam.pixelHeight / cam.pixelWidth);
var rt = new UnityEngine.RenderTexture(W, H, 24);
var tex = new UnityEngine.Texture2D(W, H, UnityEngine.TextureFormat.RGB24, false);
var sr = p.spriteChild.GetComponent<UnityEngine.SpriteRenderer>();
var csv = new System.Text.StringBuilder("i,t,x,y,sprite,sx,sy\n");
int i = 0; float t0 = -1; int espera = 0; var camPos = UnityEngine.Vector3.zero;
UnityEditor.SessionState.SetString("grabar_estado", "grabando");
UnityEditor.EditorApplication.CallbackFunction cb = null;
cb = () => {
  if (!UnityEditor.EditorApplication.isPlaying) { UnityEditor.EditorApplication.update -= cb; UnityEditor.SessionState.SetString("grabar_estado", ""); return; }
  if (espera < 10) { espera++; return; }   // que la cámara se acomode después del teleport
  if (espera == 10) {   // placa del fondo sin Cristian ni sus sombras; la cámara queda fija en este lugar
    camPos = cam.transform.position;
    var rs = p.GetComponentsInChildren<UnityEngine.Renderer>();
    foreach (var r0 in rs) r0.enabled = false;
    var prev0 = cam.targetTexture; cam.targetTexture = rt; cam.Render(); cam.targetTexture = prev0;
    UnityEngine.RenderTexture.active = rt; tex.ReadPixels(new UnityEngine.Rect(0, 0, W, H), 0, 0); tex.Apply(); UnityEngine.RenderTexture.active = null;
    System.IO.File.WriteAllBytes(dir + "/placa.png", tex.EncodeToPNG());
    foreach (var r0 in rs) r0.enabled = true;
    espera++; return;
  }
  if (t0 < 0) { t0 = UnityEngine.Time.time; p.MoveToPoint(destino, false); }
  var guardada = cam.transform.position; cam.transform.position = camPos;   // la cámara de AC sigue al Player: se graba con la cámara fija
  var prev = cam.targetTexture; cam.targetTexture = rt; cam.Render(); cam.targetTexture = prev;
  cam.transform.position = guardada;
  UnityEngine.RenderTexture.active = rt; tex.ReadPixels(new UnityEngine.Rect(0, 0, W, H), 0, 0); tex.Apply(); UnityEngine.RenderTexture.active = null;
  System.IO.File.WriteAllBytes(dir + "/f" + i.ToString("000") + ".png", tex.EncodeToPNG());
  var sp = cam.WorldToScreenPoint(p.transform.position);
  csv.Append(string.Format(ci, "{0},{1:F4},{2:F4},{3:F4},{4},{5:F1},{6:F1}\n", i, UnityEngine.Time.time - t0, p.transform.position.x, p.transform.position.y, sr.sprite ? sr.sprite.name : "", sp.x * W / cam.pixelWidth, sp.y * H / cam.pixelHeight));
  i++;
  if (i > 110 || (UnityEngine.Time.time - t0 > 0.5f && !p.IsMovingAlongPath() && i > 40)) {
    UnityEditor.EditorApplication.update -= cb;
    System.IO.File.WriteAllText(dir + "/datos.csv", csv.ToString());
    UnityEditor.SessionState.SetString("grabar_estado", "");
  }
};
UnityEditor.EditorApplication.update += cb;
return "graba " + spec + " (quedan " + lista.Count + ")";
