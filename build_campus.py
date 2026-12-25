"""Master Blender 5.3 Build Script for AIU Huai Rat New Campus (AIU สถาบันพัฒนาเส้นทางอาชีพ)."""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import bpy
from mathutils import Vector

from materials import MaterialLibrary
from arch_utils import get_collection, build_botanical_library
from zone_site import build_site_and_gates
from zone_academic import build_academic_core
from zone_dorms_sports import build_dorms_and_sports
from zone_canteen_cafe import build_canteen_and_cafe


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def configure_render_and_world():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    # Enable NVIDIA OPTIX GPU acceleration when available, fallback to CPU
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.refresh_devices()
    has_gpu = False
    for dev in prefs.devices:
        if dev.type == "OPTIX":
            dev.use = True
            has_gpu = True
        else:
            dev.use = False
    scene.cycles.device = "GPU" if has_gpu else "CPU"
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 4
    scene.cycles.glossy_bounces = 4
    scene.cycles.transmission_bounces = 4

    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"

    # Realistic AgX architectural color management
    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass
    scene.view_settings.exposure = -1.65

    # Physical Nishita Sky World (authentic Buriram Thailand clear tropical daylight!)
    world = bpy.data.worlds.new("Buriram_Daylight_Sky")
    scene.world = world
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = 0.42
    sky = nt.nodes.new("ShaderNodeTexSky")
    sky.sky_type = "MULTIPLE_SCATTERING"
    sky.sun_disc = True
    sky.sun_size = math.radians(0.75)
    sky.sun_intensity = 0.85
    sky.sun_elevation = math.radians(34.0)   # Warm Buriram afternoon architectural shadows
    sky.sun_rotation = math.radians(136.0)   # Illuminating front East facade (+Y look) with 3D depth!
    for attr, val in (("altitude", 160.0), ("air_density", 1.15), ("aerosol_density", 1.25), ("dust_density", 1.25), ("ozone_density", 1.2)):
        if hasattr(sky, attr):
            setattr(sky, attr, val)
    nt.links.new(sky.outputs["Color"], bg.inputs["Color"])
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Subtle helper sun lamp (disabled in Cycles render since Nishita sky provides physical sun disc!)
    sun_data = bpy.data.lights.new("HuaiRat_Sun", "SUN")
    sun_data.energy = 1.2
    sun_data.angle = math.radians(1.5)
    sun_data.color = (1.0, 0.96, 0.90)
    sun_obj = bpy.data.objects.new("HuaiRat_Sun", sun_data)
    sun_obj.hide_render = True
    get_collection("10 Lighting and Cameras").objects.link(sun_obj)
    # Shine from East-South-East so the front (-Y) facades and bamboo screens get crisp raking shadows
    sun_obj.rotation_euler = Vector((-0.48, 0.72, -0.82)).to_track_quat("-Z", "Y").to_euler()


def build_cameras():
    cam_col = get_collection("10 Lighting and Cameras")
    views = json.loads((ROOT / "views.json").read_text(encoding="utf-8"))

    for idx, v in enumerate(views):
        cd = bpy.data.cameras.new(f"{idx:02d}_{v['id']}")
        cd.lens = float(v["lens"])
        cd.sensor_width = 36.0
        cd.clip_start = 0.2
        cd.clip_end = 1500.0
        co = bpy.data.objects.new(f"{idx:02d}_{v['id']}", cd)
        cam_col.objects.link(co)
        eye = Vector(v["eye"])
        target = Vector(v["target"])
        co.location = eye
        co.rotation_euler = (target - eye).to_track_quat("-Z", "Y").to_euler()
        if idx == 0:
            bpy.context.scene.camera = co

    # Orthographic Top-Down Master Plan Camera (covers X: -12..344, Y: -22..118 accurately!)
    pd = bpy.data.cameras.new("99_Plan")
    pd.type = "ORTHO"
    pd.ortho_scale = 368.0
    pd.clip_start = 1.0
    pd.clip_end = 500.0
    po = bpy.data.objects.new("99_Plan", pd)
    cam_col.objects.link(po)
    po.location = (166.0, 48.0, 220.0)
    po.rotation_euler = (0.0, 0.0, 0.0)


def main():
    reset_scene()
    configure_render_and_world()
    mats = MaterialLibrary(ROOT / "textures")
    bio = build_botanical_library(mats)

    build_site_and_gates(mats, bio)
    build_academic_core(mats, bio)
    build_dorms_and_sports(mats, bio)
    build_canteen_and_cafe(mats, bio)
    build_cameras()

    # Pack external signboard texture inside the .blend so it is 100% portable!
    try:
        bpy.ops.file.pack_all()
    except Exception:
        pass

    out_blend = ROOT / "AIU-HuaiRat.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(out_blend))
    print(f"Successfully built and saved: {out_blend}")


if __name__ == "__main__":
    main()
