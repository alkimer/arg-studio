using System;
using System.Collections.Generic;
using System.Linq;
using AC;
using UnityEditor;
using UnityEditor.Animations;
using UnityEditor.SceneManagement;
using UnityEditor.U2D.Sprites;
using UnityEngine;
using UnityEngine.UI;
using SceneManager = UnityEngine.SceneManagement.SceneManager;
using Object = UnityEngine.Object;

public static class InstalarWipiBrasa
{
    private const string Hud = "Assets/ARG2026/UI/WipiHUD";
    private const string Output = Hud + "/DialogoBrasa";
    private const string Manager = "Assets/ARG2026/Managers/ARG2026_MenuManager.asset";
    private const int FrameWidth = 512;
    private const int FrameHeight = 208;
    private const int BoundsId = 704220;
    private const int LineId = 704221;
    private const int SpeakerId = 704222;
    private const string Bounds = "Nube";
    private static readonly Color Ink = new Color32(255, 243, 217, 255);

    [MenuItem("Tools/ARG/Instalar diálogo Brasa de Wipi")]
    public static void Install()
    {
        if (EditorApplication.isPlayingOrWillChangePlaymode)
            throw new InvalidOperationException("Salí de Play Mode antes de instalar Brasa.");

        var manager = AssetDatabase.LoadAssetAtPath<MenuManager>(Manager);
        var menu = manager.menus.Single(item => item.title == "SubtitlesWipi");
        if (menu.appearType != AppearType.WhenSpeechPlays ||
            menu.limitToCharacters != "Wipi")
            throw new InvalidOperationException("El filtro de SubtitlesWipi cambió. Revisá el menú antes de enlazarlo.");

        var line = menu.elements.OfType<MenuLabel>().Single(e => e.title == "Line");
        var speaker = menu.elements.OfType<MenuLabel>().Single(e => e.title == "Speaker");
        var hud = AssetDatabase.LoadAssetAtPath<GameObject>(Hud + "/WipiHUD.prefab").GetComponent<Canvas>();
        var cycle = ImportFrames("BrasaCiclo", 36, 6);
        var closing = ImportFrames("BrasaDisolucion", 19, 5);

        var loopClip = CreateSpriteLoop(cycle);
        var loopController = SaveController("BrasaCiclo", new[] { loopClip }, loopClip.name);
        var clips = new[]
        {
            CreateTransition("OffInstant", 0, 0),
            CreateTransition("On", 1, 1),
            CreateTransition("OnInstant", 1, 1),
            CreateTransition("Off", 0, 0, closing)
        };
        var transitions = SaveController("BrasaMenu", clips, "OffInstant");
        var prefab = SavePrefab(hud, line, speaker, cycle[0], closing[0], loopController, transitions);

        // Preserve the Menu and element IDs used by AC and by scene ActionLists.
        Undo.RecordObjects(new Object[] { menu, line, speaker }, "Link Brasa to SubtitlesWipi");
        var serialized = new SerializedObject(menu);
        serialized.FindProperty("canvas").objectReferenceValue = prefab.GetComponent<Canvas>();
        var tmp = serialized.FindProperty("useTextMeshProComponents");
        if (tmp != null)
            tmp.boolValue = false;
        serialized.ApplyModifiedProperties();
        menu.rectTransform = prefab.transform.Find(Bounds).GetComponent<RectTransform>();
        menu.rectTransformID = BoundsId;
        menu.menuSource = MenuSource.UnityUiPrefab;
        menu.uiPositionType = UIPositionType.AboveSpeakingCharacter;
        menu.uiTransitionType = UITransition.CustomAnimationStates;
        menu.backgroundTexture = null;
        menu.updateWhenFadeOut = false;
        menu.fadeSpeed = clips[1].length;
        line.linkedUiID = LineId;
        speaker.linkedUiID = SpeakerId;
        line.fontColor = Ink;
        line.autoAdjustHeight = false;
        EditorUtility.SetDirty(line);
        EditorUtility.SetDirty(speaker);
        EditorUtility.SetDirty(menu);
        EditorUtility.SetDirty(manager);
        AssetDatabase.SaveAssets();
        Debug.Log("Brasa enlazada a SubtitlesWipi. Probá una pista larga, el salto y dos líneas seguidas.");
    }

    private static Sprite[] ImportFrames(string atlas, int count, int columns)
    {
        var path = Output + "/" + atlas + ".png";
        var importer = AssetImporter.GetAtPath(path) as TextureImporter;
        if (importer == null)
            throw new InvalidOperationException("Falta el atlas " + path);

        importer.GetSourceTextureWidthAndHeight(out int width, out int height);
        int rows = (count + columns - 1) / columns;
        if (width != columns * FrameWidth || height != rows * FrameHeight)
            throw new InvalidOperationException("Dimensiones incorrectas en " + path);

        importer.textureType = TextureImporterType.Sprite;
        importer.spriteImportMode = SpriteImportMode.Multiple;
        importer.textureCompression = TextureImporterCompression.CompressedHQ;
        importer.maxTextureSize = 4096;
        importer.mipmapEnabled = false;
        importer.alphaIsTransparency = true;
        importer.filterMode = FilterMode.Bilinear;
        importer.wrapMode = TextureWrapMode.Clamp;
        importer.SaveAndReimport();
        importer = (TextureImporter) AssetImporter.GetAtPath(path);

        var factories = new SpriteDataProviderFactories();
        factories.Init();
        var provider = factories.GetSpriteEditorDataProviderFromObject(importer);
        provider.InitSpriteEditorDataProvider();
        var oldIds = provider.GetSpriteRects().ToDictionary(rect => rect.name, rect => rect.spriteID);
        var frames = new SpriteRect[count];
        for (int frame = 0; frame < count; frame++)
        {
            string name = atlas + "_" + frame.ToString("D2");
            var id = oldIds.TryGetValue(name, out var existing) ? existing : GUID.Generate();
            frames[frame] = new SpriteRect
            {
                name = name,
                spriteID = id,
                alignment = SpriteAlignment.Center,
                pivot = new Vector2(.5f, .5f),
                rect = new Rect((frame % columns) * FrameWidth,
                    (rows - 1 - frame / columns) * FrameHeight, FrameWidth, FrameHeight)
            };
        }

        provider.SetSpriteRects(frames);
        provider.GetDataProvider<ISpriteNameFileIdDataProvider>()
            .SetNameFileIdPairs(frames.Select(frame => new SpriteNameFileIdPair(frame.name, frame.spriteID)));
        provider.Apply();
        importer.SaveAndReimport();
        var imported = AssetDatabase.LoadAllAssetsAtPath(path).OfType<Sprite>().ToDictionary(sprite => sprite.name);
        return frames.Select(frame => imported[frame.name]).ToArray();
    }

    private static AnimationClip CreateSpriteLoop(Sprite[] sprites)
    {
        var clip = new AnimationClip { name = "BrasaLoop", frameRate = 12 };
        SpriteKeys(clip, "", sprites.Concat(new[] { sprites[0] }).ToArray());
        var settings = AnimationUtility.GetAnimationClipSettings(clip);
        settings.loopTime = true;
        AnimationUtility.SetAnimationClipSettings(clip, settings);
        return SaveClip(clip);
    }

    private static AnimationClip CreateTransition(string state, float loopAlpha, float textAlpha, Sprite[] closing = null)
    {
        var clip = new AnimationClip { name = state, frameRate = 24 };
        float hold = 1f / clip.frameRate;
        string loop = Bounds + "/Ciclo";
        string smoke = Bounds + "/Disolucion";
        string label = Bounds + "/Line";
        if (closing == null)
        {
            Alpha(clip, loop, new Keyframe(0, loopAlpha), new Keyframe(hold, loopAlpha));
            Alpha(clip, smoke, new Keyframe(0, 0));
            Alpha(clip, label, new Keyframe(0, textAlpha));
        }
        else
        {
            // Crossfade from the current loop frame instead of snapping back to the reference frame.
            Alpha(clip, loop, new Keyframe(0, 1), new Keyframe(3 * hold, 0));
            Alpha(clip, smoke, new Keyframe(0, 0), new Keyframe(3 * hold, 1));
            Alpha(clip, label, new Keyframe(0, 0));
            SpriteKeys(clip, smoke, closing);
        }
        return SaveClip(clip);
    }

    private static void Alpha(AnimationClip clip, string path, params Keyframe[] keys)
    {
        AnimationUtility.SetEditorCurve(clip,
            EditorCurveBinding.FloatCurve(path, typeof(CanvasGroup), "m_Alpha"), new AnimationCurve(keys));
    }

    private static void SpriteKeys(AnimationClip clip, string path, Sprite[] sprites)
    {
        var keys = sprites.Select((sprite, frame) => new ObjectReferenceKeyframe
        {
            time = frame / clip.frameRate,
            value = sprite
        }).ToArray();
        AnimationUtility.SetObjectReferenceCurve(clip,
            EditorCurveBinding.PPtrCurve(path, typeof(Image), "m_Sprite"), keys);
    }

    private static AnimationClip SaveClip(AnimationClip clip)
    {
        string path = Output + "/" + clip.name + ".anim";
        var asset = AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
        if (asset == null)
        {
            AssetDatabase.CreateAsset(clip, path);
            return clip;
        }
        EditorUtility.CopySerialized(clip, asset);
        Object.DestroyImmediate(clip);
        EditorUtility.SetDirty(asset);
        return asset;
    }

    private static AnimatorController SaveController(string name, IEnumerable<AnimationClip> clips, string defaultState)
    {
        string path = Output + "/" + name + ".controller";
        var controller = AssetDatabase.LoadAssetAtPath<AnimatorController>(path);
        if (controller == null)
            controller = AnimatorController.CreateAnimatorControllerAtPath(path);
        var machine = controller.layers[0].stateMachine;
        var states = machine.states.ToDictionary(entry => entry.state.name, entry => entry.state);
        foreach (var clip in clips)
        {
            if (!states.TryGetValue(clip.name, out var state))
                state = machine.AddState(clip.name);
            state.motion = clip;
            if (clip.name == defaultState)
                machine.defaultState = state;
            EditorUtility.SetDirty(state);
        }
        EditorUtility.SetDirty(machine);
        return controller;
    }

    private static GameObject SavePrefab(Canvas hud, MenuLabel line, MenuLabel speaker, Sprite loop, Sprite ending,
        AnimatorController loopController, AnimatorController transitions)
    {
        var preview = EditorSceneManager.NewPreviewScene();
        try
        {
            var root = new GameObject("SubtitlesWipiBrasa", typeof(RectTransform), typeof(Canvas), typeof(CanvasScaler), typeof(Animator));
            SceneManager.MoveGameObjectToScene(root, preview);
            var canvas = root.GetComponent<Canvas>();
            canvas.renderMode = hud.renderMode;
            canvas.planeDistance = hud.planeDistance;
            canvas.sortingLayerID = hud.sortingLayerID;
            canvas.sortingOrder = hud.sortingOrder + 1;
            var scaler = root.GetComponent<CanvasScaler>();
            scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            scaler.referenceResolution = new Vector2(1920, 1080);
            scaler.screenMatchMode = CanvasScaler.ScreenMatchMode.Expand;
            SetAnimator(root.GetComponent<Animator>(), transitions);

            var bounds = Child(root.transform, Bounds);
            bounds.sizeDelta = new Vector2(680, 276.25f);
            SetId(bounds, BoundsId);
            var cycle = Child(bounds, "Ciclo");
            Stretch(cycle);
            cycle.gameObject.AddComponent<CanvasGroup>().alpha = 0;
            var ink = AddImage(cycle, "Tinta", loop);
            SetAnimator(ink.gameObject.AddComponent<Animator>(), loopController);
            var smoke = AddImage(bounds, "Disolucion", ending);
            smoke.gameObject.AddComponent<CanvasGroup>().alpha = 0;

            var text = AddText(bounds, line, LineId);
            text.rectTransform.sizeDelta = new Vector2(432, 110);
            text.rectTransform.anchoredPosition = new Vector2(-12, -11);
            text.gameObject.AddComponent<CanvasGroup>().alpha = 0;
            // AC links both existing elements, even though Speaker is hidden in this menu.
            AddText(bounds, speaker, SpeakerId).gameObject.AddComponent<CanvasGroup>().alpha = 0;

            var prefab = PrefabUtility.SaveAsPrefabAsset(root, Output + "/SubtitlesWipiBrasa.prefab");
            if (prefab == null)
                throw new InvalidOperationException("Unity no pudo guardar el prefab Brasa.");
            return prefab;
        }
        finally
        {
            EditorSceneManager.ClosePreviewScene(preview);
        }
    }

    private static void SetAnimator(Animator animator, AnimatorController controller)
    {
        animator.runtimeAnimatorController = controller;
        animator.updateMode = AnimatorUpdateMode.UnscaledTime;
    }

    private static RectTransform Child(Transform parent, string name)
    {
        var child = new GameObject(name, typeof(RectTransform));
        var rect = child.GetComponent<RectTransform>();
        rect.SetParent(parent, false);
        rect.anchoredPosition = Vector2.zero;
        return rect;
    }

    private static Image AddImage(RectTransform parent, string name, Sprite sprite)
    {
        var rect = Child(parent, name);
        Stretch(rect);
        var image = rect.gameObject.AddComponent<Image>();
        image.sprite = sprite;
        image.preserveAspect = true;
        image.raycastTarget = false;
        return image;
    }

    private static void Stretch(RectTransform rect)
    {
        rect.anchorMin = Vector2.zero;
        rect.anchorMax = Vector2.one;
        rect.offsetMin = Vector2.zero;
        rect.offsetMax = Vector2.zero;
    }

    private static void SetId(RectTransform rect, int value)
    {
        var id = rect.gameObject.AddComponent<ConstantID>();
        id.retainInPrefab = true;
        id.SetManualID(value);
    }

    private static Text AddText(RectTransform parent, MenuLabel element, int id)
    {
        var rect = Child(parent, element.title);
        SetId(rect, id);
        var text = rect.gameObject.AddComponent<Text>();
        text.font = element.font;
        text.color = Ink;
        text.alignment = TextAnchor.MiddleCenter;
        text.fontSize = 31;
        text.resizeTextForBestFit = true;
        text.resizeTextMinSize = 20;
        text.resizeTextMaxSize = 31;
        text.horizontalOverflow = HorizontalWrapMode.Wrap;
        text.verticalOverflow = VerticalWrapMode.Truncate;
        text.raycastTarget = false;
        var outline = rect.gameObject.AddComponent<Outline>();
        outline.effectColor = new Color32(21, 12, 8, 224);
        outline.effectDistance = new Vector2(1, -1);
        return text;
    }
}
