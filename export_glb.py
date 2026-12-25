"""Export AIU-HuaiRat.blend to clean PBR GLB (preserving UV signboard texture & instanced botanical trees)."""
from pathlib import Path
import bpy

ROOT = Path(__file__).resolve().parent


def main():
    bpy.ops.wm.open_mainfile(filepath=str(ROOT / "AIU-HuaiRat.blend"))

    # Bake procedural Base Color links down to crisp PBR baseColorFactor (EXCEPT image-textured sign_main_gate!)
    for m in bpy.data.materials:
        nt = m.node_tree
        if not nt:
            continue
        bs = nt.nodes.get("Principled BSDF")
        if not bs:
            continue
        has_image = any(n.type == "TEX_IMAGE" for n in nt.nodes)
        if has_image:
            # Keep the UV image texture intact so "AIU สถาบันพัฒนาเส้นทางอาชีพ" renders crisply in GLB & WebGL!
            for sock in ("Normal",):
                for lk in list(bs.inputs[sock].links):
                    nt.links.remove(lk)
            continue
        for sock in ("Normal", "Base Color"):
            for lk in list(bs.inputs[sock].links):
                nt.links.remove(lk)
        bs.inputs["Base Color"].default_value = m.diffuse_color[:]

    bpy.context.view_layer.update()
    out_glb = ROOT / "AIU-HuaiRat.glb"
    bpy.ops.export_scene.gltf(
        filepath=str(out_glb),
        export_format="GLB",
        export_cameras=False,
        export_lights=False,
        export_texcoords=True,
        export_normals=True,
        export_materials="EXPORT",
        export_image_format="AUTO",
    )
    print(f"Successfully exported GLB: {out_glb} ({out_glb.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
