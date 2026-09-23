#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

import bpy


ROOT = Path("/Users/marcoustarroz/PycharmProjects/arg-studio")
POSITIONS = ROOT / "output/personajes/npc_tocho/animaciones/tocho_walk_positions_from_image"
BLEND_OUT = POSITIONS / "tocho_walk_positions.blend"


def clear_scene() -> None:
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()


def transparent_material(image_path: Path) -> tuple[bpy.types.Material, tuple[int, int]]:
    image = bpy.data.images.load(str(image_path))
    material = bpy.data.materials.new(image_path.stem)
    material.use_nodes = True
    material.blend_method = "BLEND"
    material.use_screen_refraction = True
    material.show_transparent_back = True

    nodes = material.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    tex = nodes.new("ShaderNodeTexImage")
    tex.image = image
    material.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    material.node_tree.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    bsdf.inputs["Alpha"].default_value = 1.0
    return material, (image.size[0], image.size[1])


def make_plane(name: str, image_path: Path, location: tuple[float, float, float]) -> bpy.types.Object:
    material, (width, height) = transparent_material(image_path)
    aspect = width / height
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=location, rotation=(1.57079632679, 0, 0))
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = (aspect * 2.0, 2.0, 1.0)
    obj.data.materials.append(material)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def make_animated_plane(files: list[Path]) -> bpy.types.Object:
    collection = bpy.data.collections.new("tocho_walk_cycle_preview")
    bpy.context.scene.collection.children.link(collection)
    first = None
    for i, path in enumerate(files, start=1):
        obj = make_plane(f"cycle_frame_{i:02d}", path, (0, 0, -2.75))
        for old_collection in obj.users_collection:
            old_collection.objects.unlink(obj)
        collection.objects.link(obj)
        for frame in range(1, len(files) + 1):
            visible = frame == i
            obj.hide_viewport = not visible
            obj.hide_render = not visible
            obj.keyframe_insert(data_path="hide_viewport", frame=frame)
            obj.keyframe_insert(data_path="hide_render", frame=frame)
        first = first or obj
    collection["frame_files"] = [str(path) for path in files]
    return first


def add_camera_and_light() -> None:
    bpy.ops.object.light_add(type="AREA", location=(0, -4, 5))
    light = bpy.context.object
    light.name = "soft_preview_light"
    light.data.energy = 300
    light.data.size = 5

    bpy.ops.object.camera_add(location=(0, -10, 2.3), rotation=(1.35, 0, 0))
    camera = bpy.context.object
    bpy.context.scene.camera = camera
    camera.data.lens = 28


def main() -> None:
    clear_scene()
    files = sorted(POSITIONS.glob("position_*.png"))
    if not files:
        raise SystemExit(f"No PNG positions found in {POSITIONS}")

    spacing = 1.15
    start = -(len(files) - 1) * spacing / 2
    for i, path in enumerate(files, start=1):
        make_plane(f"tocho_position_{i:02d}", path, (start + (i - 1) * spacing, 0, 0))

    make_animated_plane(files)
    add_camera_and_light()

    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = len(files)
    scene.render.fps = 12
    scene.render.film_transparent = True
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080

    manifest_path = POSITIONS / "positions.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    scene["source_spritesheet"] = manifest["source"]
    scene["positions_manifest"] = str(manifest_path)

    bpy.ops.wm.save_as_mainfile(filepath=str(BLEND_OUT))
    print(BLEND_OUT)


if __name__ == "__main__":
    main()
