// Chispitas del fuego del living (CasaPadresCristianInterior, 2026-12-15): sistema de partículas de Unity, sin scripts.
// Sale de la boca del fuego, sube con turbulencia y se apaga antes del arco de ladrillo (y ≈ 0,6). Chispas sueltas + chisporroteos al azar.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var s = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (s.name != "CasaPadresCristianInterior") return "ESCENA " + s.name;
bool sucia = s.isDirty;
string D = "Assets/ARG2026/Efectos/CasaPadresCristianInterior/";
// Mismo shader que las motas de PolvoAmbiente (ARG/PolvoAditivo: disco suave aditivo, ya entra en el build).
var mp = D + "chispa.mat"; var mat = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Material>(mp);
var shP = UnityEngine.Shader.Find("ARG/PolvoAditivo"); if (shP == null) return "falta ARG/PolvoAditivo";
if (mat == null) { mat = new UnityEngine.Material(shP); UnityEditor.AssetDatabase.CreateAsset(mat, mp); }
mat.shader = shP; mat.SetFloat("_Suavidad", 0.55f); mat.renderQueue = 3000; UnityEditor.EditorUtility.SetDirty(mat);
var fuego = UnityEngine.GameObject.Find("Fogon/Fuego"); if (fuego == null) return "no encontré Fogon/Fuego";
var t = fuego.transform.parent.Find("Chispas"); var go = t != null ? t.gameObject : new UnityEngine.GameObject("Chispas");
go.transform.SetParent(fuego.transform.parent, false); go.transform.position = new UnityEngine.Vector3(7.72f, -0.55f, 0f); go.transform.rotation = UnityEngine.Quaternion.identity; go.transform.localScale = UnityEngine.Vector3.one;
var ps = go.GetComponent<UnityEngine.ParticleSystem>(); if (ps == null) ps = go.AddComponent<UnityEngine.ParticleSystem>();
ps.Stop(true, UnityEngine.ParticleSystemStopBehavior.StopEmittingAndClear);
var m = ps.main; m.duration = 7.3f; m.loop = true; m.prewarm = true; m.playOnAwake = true;
m.startLifetime = new UnityEngine.ParticleSystem.MinMaxCurve(0.6f, 1.5f);
m.startSpeed = new UnityEngine.ParticleSystem.MinMaxCurve(0.55f, 1.1f);
m.startSize = new UnityEngine.ParticleSystem.MinMaxCurve(0.045f, 0.085f);
m.startColor = new UnityEngine.ParticleSystem.MinMaxGradient(new UnityEngine.Color(1f, 0.92f, 0.6f, 1f), new UnityEngine.Color(1f, 0.7f, 0.3f, 1f));
m.gravityModifier = -0.04f; m.simulationSpace = UnityEngine.ParticleSystemSimulationSpace.World; m.maxParticles = 80; m.scalingMode = UnityEngine.ParticleSystemScalingMode.Hierarchy;
var e = ps.emission; e.enabled = true; e.rateOverTime = 5f;
e.SetBursts(new[]{ new UnityEngine.ParticleSystem.Burst(1.2f, 4, 9, 1, 0.01f) { probability = 0.8f }, new UnityEngine.ParticleSystem.Burst(3.9f, 2, 6, 1, 0.01f) { probability = 0.5f }, new UnityEngine.ParticleSystem.Burst(5.6f, 6, 12, 1, 0.01f) { probability = 0.6f } });
var sh = ps.shape; sh.enabled = true; sh.shapeType = UnityEngine.ParticleSystemShapeType.Cone; sh.angle = 14f; sh.radius = 0.2f; sh.rotation = new UnityEngine.Vector3(-90f, 0f, 0f);
var col = ps.colorOverLifetime; col.enabled = true; var g = new UnityEngine.Gradient();
g.SetKeys(new[]{ new UnityEngine.GradientColorKey(new UnityEngine.Color(1f, 0.9f, 0.6f), 0f), new UnityEngine.GradientColorKey(new UnityEngine.Color(1f, 0.55f, 0.18f), 0.45f), new UnityEngine.GradientColorKey(new UnityEngine.Color(0.8f, 0.2f, 0.05f), 1f) },
          new[]{ new UnityEngine.GradientAlphaKey(0f, 0f), new UnityEngine.GradientAlphaKey(1f, 0.08f), new UnityEngine.GradientAlphaKey(0.85f, 0.6f), new UnityEngine.GradientAlphaKey(0f, 1f) });
col.color = new UnityEngine.ParticleSystem.MinMaxGradient(g);
var sz = ps.sizeOverLifetime; sz.enabled = true; sz.size = new UnityEngine.ParticleSystem.MinMaxCurve(1f, new UnityEngine.AnimationCurve(new UnityEngine.Keyframe(0, 1f), new UnityEngine.Keyframe(1, 0.45f)));
var no = ps.noise; no.enabled = true; no.strength = 0.35f; no.frequency = 2.2f; no.scrollSpeed = 0.8f; no.octaveCount = 2; no.damping = true; no.separateAxes = true; no.strengthX = 0.35f; no.strengthY = 0.2f; no.strengthZ = 0f;
var lv = ps.limitVelocityOverLifetime; lv.enabled = true; lv.limit = 1.4f; lv.dampen = 0.15f;
var r = go.GetComponent<UnityEngine.ParticleSystemRenderer>(); r.sharedMaterial = mat; r.renderMode = UnityEngine.ParticleSystemRenderMode.Billboard;
r.sortingLayerName = "Default"; r.sortingOrder = 3; r.minParticleSize = 0f; r.maxParticleSize = 0.5f;
ps.Play();
UnityEditor.AssetDatabase.SaveAssets(); UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(s);
if (!sucia) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s);
return "ok chispas en " + go.transform.position + (sucia ? " (ESCENA NO GUARDADA: tenía cambios previos)" : " guardada");
