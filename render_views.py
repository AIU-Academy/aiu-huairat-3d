"""Render all 20 Cycles GPU PBR architectural views + Orthographic Master Plan directly to PNG & WEBP."""
import json
import math
import sys
from pathlib import Path
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent


def setup_sun_for_view(view_id, scene):
    sun = bpy.data.objects.get("HuaiRat_Sun")
    world = scene.world
    sky = next((n for n in world.node_tree.nodes if n.type == "TEX_SKY"), None)

    # Adjust sun azimuth & exposure per angle (calibrated for Blender 5.3 Multiple-Scattering physical sky!)
    if view_id == "DroneRear":
        elev, rot, exp = 38.0, -40.0, -1.65
    elif view_id == "CanteenInside":
        elev, rot, exp = 32.0, 145.0, -0.55
    elif view_id == "DormCourt":
        elev, rot, exp = 46.0, 155.0, -1.35
    elif view_id in ("MainGate", "SmallGate", "Dropoff", "Office", "CafePavilion"):
        elev, rot, exp = 32.0, 132.0, -1.60
    elif view_id == "Plan":
        elev, rot, exp = 54.0, 140.0, -1.85
    else:
        elev, rot, exp = 35.0, 136.0, -1.65

    scene.view_settings.exposure = exp
    if sky:
        sky.sun_elevation = math.radians(elev)
        sky.sun_rotation = math.radians(rot)


def main():
    args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    samples = int(args[0]) if len(args) >= 1 else 40
    res_pct = int(args[1]) if len(args) >= 2 else 100
    only_ids = set(args[2:]) if len(args) >= 3 else None

    bpy.ops.wm.open_mainfile(filepath=str(ROOT / "AIU-HuaiRat.blend"))
    scene = bpy.context.scene
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_percentage = res_pct

    renders_dir = ROOT / "renders"
    renders_dir.mkdir(exist_ok=True)
    views = json.loads((ROOT / "views.json").read_text(encoding="utf-8"))

    # Add interior fill light for CanteenInside & DormCourt Laundry visibility when needed
    for idx, v in enumerate(views):
        vid = v["id"]
        if only_ids and vid not in only_ids:
            continue
        cam = bpy.data.objects.get(f"{idx:02d}_{vid}")
        if not cam:
            continue
        scene.camera = cam
        scene.render.resolution_x = 1280
        scene.render.resolution_y = 720
        setup_sun_for_view(vid, scene)

        # Render crisp PNG (deliverable) AND compact WebP (for fast embedded HTML!)
        scene.render.image_settings.file_format = "PNG"
        png_path = renders_dir / f"AIU-HuaiRat-{vid}.png"
        scene.render.filepath = str(png_path)
        bpy.ops.render.render(write_still=True)

        # Convert/save WebP directly via Blender image datablock (zero external dependency!)
        img = bpy.data.images.load(str(png_path))
        scene.render.image_settings.file_format = "WEBP"
        scene.render.image_settings.quality = 88
        webp_path = renders_dir / f"AIU-HuaiRat-{vid}.webp"
        img.save_render(str(webp_path), scene=scene)
        bpy.data.images.remove(img)
        print(f"Rendered {vid} -> {png_path.name} + {webp_path.name}")

    # Render Orthographic Top-Down Master Plan (2000 x 800 matching 368m x 147m campus ratio!)
    if not only_ids or "Plan" in only_ids:
        cam_plan = bpy.data.objects.get("99_Plan")
        scene.camera = cam_plan
        scene.render.resolution_x = 1920
        scene.render.resolution_y = 768
        scene.cycles.samples = max(24, samples // 2)
        setup_sun_for_view("Plan", scene)
        scene.render.image_settings.file_format = "PNG"
        png_plan = renders_dir / "AIU-HuaiRat-Plan.png"
        scene.render.filepath = str(png_plan)
        bpy.ops.render.render(write_still=True)
        img = bpy.data.images.load(str(png_plan))
        scene.render.image_settings.file_format = "WEBP"
        scene.render.image_settings.quality = 90
        img.save_render(str(renders_dir / "AIU-HuaiRat-Plan.webp"), scene=scene)
        bpy.data.images.remove(img)
        print("Rendered Orthographic Master Plan -> AIU-HuaiRat-Plan.png + .webp")


if __name__ == "__main__":
    main()
