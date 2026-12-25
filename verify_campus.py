"""Verify AIU-HuaiRat.blend and AIU-HuaiRat.glb geometry, materials, textures, and camera clearances."""
import json
from pathlib import Path
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent


def main():
    bpy.ops.wm.open_mainfile(filepath=str(ROOT / "AIU-HuaiRat.blend"))
    scene = bpy.context.scene
    meshes = [o for o in scene.objects if o.type == "MESH"]
    cams = [o for o in scene.objects if o.type == "CAMERA"]
    total_verts = sum(len(o.data.vertices) for o in meshes)
    total_polys = sum(len(o.data.polygons) for o in meshes)
    unique_meshes = len(bpy.data.meshes)
    packed_imgs = [i.name for i in bpy.data.images if i.packed_file is not None]

    print(f"=== AIU-HuaiRat.blend Verification ===")
    print(f"Collections: {[c.name for c in bpy.data.collections]}")
    print(f"Mesh objects: {len(meshes)} (unique mesh datablocks: {unique_meshes})")
    print(f"Total vertices (instanced): {total_verts:,} | Total polygons: {total_polys:,}")
    print(f"Cameras: {len(cams)} | Materials: {len(bpy.data.materials)}")
    print(f"Packed textures: {packed_imgs}")

    # Check signboard material & UV presence
    gate_ob = bpy.data.objects.get("Main_Entrance_Gate")
    assert gate_ob is not None, "Main_Entrance_Gate missing!"
    assert "sign_main_gate" in [m.name for m in gate_ob.data.materials], "sign_main_gate material missing on gate!"
    assert len(gate_ob.data.uv_layers) > 0, "Main_Entrance_Gate missing UVMap!"

    # Check camera line-of-sight (make sure no camera sits inside a wall)
    deps = bpy.context.evaluated_depsgraph_get()
    views = json.loads((ROOT / "views.json").read_text(encoding="utf-8"))
    blocked = []
    for v in views:
        eye = Vector(v["eye"])
        tgt = Vector(v["target"])
        direction = (tgt - eye).normalized()
        hit, loc, norm, idx, obj, mat = scene.ray_cast(deps, eye, direction, distance=2.2)
        if hit:
            blocked.append((v["id"], obj.name, round((loc - eye).length, 2)))
    print(f"Camera near-obstructions (<2.2m): {blocked}")

    glb = ROOT / "AIU-HuaiRat.glb"
    if glb.exists():
        hdr = glb.read_bytes()[:12]
        assert hdr[:4] == b"glTF", "Invalid GLB header!"
        print(f"GLB OK: {glb.name} ({glb.stat().st_size / 1024 / 1024:.2f} MB)")
    else:
        print("WARNING: AIU-HuaiRat.glb not generated yet.")


if __name__ == "__main__":
    main()
