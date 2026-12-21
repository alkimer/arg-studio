// 2026-12-21: expresiones de Cristian en las 4 líneas de arranque de la morgue (OnStart). Van en las traducciones
// EN y ES del Speech Manager (el original está deshabilitado), así no se toca la escena. Idempotente: si la línea ya
// tiene un token [expression: no la cambia. Los tokens se pueden cambiar a mano en el Speech Manager.
var sp = AC.AdvGame.GetReferences().speechManager;
var es = new System.Collections.Generic.Dictionary<int, string> {
  {1187, "[expression:Desconcertado]¿Qué pasó? [expression:Fastidiado]¿Qué es esa música exasperante? [expression:Desconcertado]¿Dónde estoy?"},
  {1188, "[expression:Desconcertado]¿Y esto? La servilleta con las instrucciones... [expression:Pensativo]O sea que no lo soñé."},
  {1189, "[expression:Pensativo]J me dijo que además me daban un mapa y un MP3... ¿Dónde estarán?"},
  {1190, "[expression:Neutral]Los busco y me voy a Felipe Solá. [expression:Pensativo]¿Dónde guardan las cosas de los muertos?"}};
var en = new System.Collections.Generic.Dictionary<int, string> {
  {1187, "[expression:Desconcertado]What happened? [expression:Fastidiado]What's that maddening music? [expression:Desconcertado]Where am I?"},
  {1188, "[expression:Desconcertado]What's this? The napkin with the instructions... [expression:Pensativo]So I didn't dream it."},
  {1189, "[expression:Pensativo]J told me they'd also give me a map and an MP3... Where could they be?"},
  {1190, "[expression:Neutral]I find them and I'm off to Felipe Solá. [expression:Pensativo]Where do they keep dead people's things?"}};
var sb = new System.Text.StringBuilder();
foreach (var l in sp.lines) {
  if (!es.ContainsKey(l.lineID) || l.scene != "Morgue") continue;
  if (l.translationText.Count < 2) { sb.Append(l.lineID + ": sin traducciones\n"); continue; }
  if (l.translationText[1].Contains("[expression:")) { sb.Append(l.lineID + ": ya tenía\n"); continue; }
  l.translationText[0] = en[l.lineID]; l.translationText[1] = es[l.lineID];
  sb.Append(l.lineID + ": ok\n");
}
UnityEditor.EditorUtility.SetDirty(sp); UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
