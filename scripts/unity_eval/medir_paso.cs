// Mide en Play cuánto mueve AC al Player por cada cambio de sprite (anti-glide), en px del sprite.
// Uso: ARG_MEDIR="angulo1,angulo2,..." en SessionState "medir_paso_angulos" (grados en pantalla, 0 = derecha,
// 90 = arriba). Cada llamada: si no hay medición en curso, arranca la siguiente; devuelve lo medido hasta ahora.
if (!UnityEditor.EditorApplication.isPlaying) return "no está en Play";
var p = AC.KickStarter.player;
if (p == null) return "sin player";
string estado = UnityEditor.SessionState.GetString("medir_paso_estado", "");
if (estado == "midiendo") return "midiendo… " + UnityEditor.SessionState.GetString("medir_paso_res", "");
var angs = UnityEditor.SessionState.GetString("medir_paso_angulos", "");
if (angs == "") return "FIN\n" + UnityEditor.SessionState.GetString("medir_paso_res", "");
var lista = new System.Collections.Generic.List<string>(angs.Split(','));
float ang = float.Parse(lista[0], System.Globalization.CultureInfo.InvariantCulture);
lista.RemoveAt(0);
UnityEditor.SessionState.SetString("medir_paso_angulos", string.Join(",", lista));
float x0 = UnityEditor.SessionState.GetFloat("medir_paso_x0", p.transform.position.x);
float y0 = UnityEditor.SessionState.GetFloat("medir_paso_y0", p.transform.position.y);
UnityEditor.SessionState.SetFloat("medir_paso_x0", x0); UnityEditor.SessionState.SetFloat("medir_paso_y0", y0);
p.Teleport(new UnityEngine.Vector3(x0, y0, p.transform.position.z));
float dist = UnityEngine.Mathf.Abs(UnityEngine.Mathf.Sin(ang * UnityEngine.Mathf.Deg2Rad)) > 0.7f ? 2.5f : 6f;
var dir = new UnityEngine.Vector3(UnityEngine.Mathf.Cos(ang * UnityEngine.Mathf.Deg2Rad), UnityEngine.Mathf.Sin(ang * UnityEngine.Mathf.Deg2Rad), 0);
var destino = new UnityEngine.Vector3(x0, y0, p.transform.position.z) + dir * dist;
var sr = p.spriteChild.GetComponent<UnityEngine.SpriteRenderer>();
var muestras = new System.Collections.Generic.List<UnityEngine.Vector4>();
var nombres = new System.Collections.Generic.List<string>();
float t0 = -1f;
UnityEditor.SessionState.SetString("medir_paso_estado", "midiendo");
UnityEditor.EditorApplication.CallbackFunction cb = null;
cb = () => {
  if (!UnityEditor.EditorApplication.isPlaying) { UnityEditor.EditorApplication.update -= cb; UnityEditor.SessionState.SetString("medir_paso_estado", ""); return; }
  if (t0 < 0) { t0 = UnityEngine.Time.time; p.MoveToPoint(destino, false); return; }
  float t = UnityEngine.Time.time - t0;
  muestras.Add(new UnityEngine.Vector4(t, p.transform.position.x, p.transform.position.y, sr.transform.lossyScale.y));
  nombres.Add(sr.sprite != null ? sr.sprite.name : "");
  if (t > 3.5f || (t > 0.5f && !p.IsMovingAlongPath())) {
    UnityEditor.EditorApplication.update -= cb;
    // tramo estable: de 0,6 s al final menos 0,3 s
    int a = muestras.FindIndex(m => m.x > 0.6f), b = muestras.FindLastIndex(m => m.x < t - 0.3f);
    string r;
    if (a < 0 || b <= a) r = "sin tramo";
    else {
      int cambios = 0; for (int k = a + 1; k <= b; k++) if (nombres[k] != nombres[k - 1]) cambios++;
      var A = muestras[a]; var B = muestras[b];
      float dx = B.y - A.y, dy = B.z - A.z;
      float esc = (A.w + B.w) / 2f;
      float px = 100f / esc;  // px de sprite por unidad de mundo (PPU 100)
      r = string.Format(System.Globalization.CultureInfo.InvariantCulture,
        "ang {0}: dir {1} anguloReal {2:F1} cambios {3} en {4:F2}s ({5:F1}/s) paso px dx {6:F2} dy {7:F2} |{8:F2}| escala {9:F3} sprite {10}",
        ang, p.GetSpriteDirectionInt(), UnityEngine.Mathf.Atan2(dy, dx) * UnityEngine.Mathf.Rad2Deg, cambios, B.x - A.x, cambios / (B.x - A.x),
        dx * px / cambios, dy * px / cambios, UnityEngine.Mathf.Sqrt(dx * dx + dy * dy) * px / cambios, esc, nombres[b]);
    }
    UnityEditor.SessionState.SetString("medir_paso_res", UnityEditor.SessionState.GetString("medir_paso_res", "") + r + "\n");
    UnityEditor.SessionState.SetString("medir_paso_estado", "");
  }
};
UnityEditor.EditorApplication.update += cb;
return "arranca ángulo " + ang + " (quedan " + lista.Count + ")";
