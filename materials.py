"""PBR Material Library for AIU Huai Rat Campus (Blender 5.3)."""
from pathlib import Path
import bpy


def _hex_to_rgba(h, alpha=1.0):
    h = h.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))
    # Convert sRGB hex to linear for Blender Principled BSDF
    lin = lambda c: ((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92
    return (lin(r), lin(g), lin(b), alpha)


class MaterialLibrary:
    def __init__(self, tex_dir: Path):
        self.tex_dir = Path(tex_dir)
        self.mats = {}
        self._build_all()

    def __getitem__(self, key):
        return self.mats[key]

    def _make_pbr(
        self,
        name,
        hex_col,
        rough=0.72,
        metallic=0.0,
        alpha=1.0,
        noise_scale=0.0,
        var_low=0.82,
        var_high=1.14,
        bump_scale=0.0,
        bump_strength=0.25,
        bump_dist=0.015,
        wave_axis=None,
        wave_scale=8.0,
        wave_bump=0.35,
        ior=1.45,
    ):
        m = bpy.data.materials.new(name=name)
        rgba = _hex_to_rgba(hex_col, alpha)
        m.diffuse_color = rgba
        nt = m.node_tree
        nodes = nt.nodes
        links = nt.links
        bs = nodes.get("Principled BSDF")
        bs.inputs["Base Color"].default_value = rgba
        bs.inputs["Roughness"].default_value = rough
        bs.inputs["Metallic"].default_value = metallic
        bs.inputs["IOR"].default_value = ior
        if alpha < 0.999:
            bs.inputs["Alpha"].default_value = alpha
            m.blend_method = "BLEND" if hasattr(m, "blend_method") else "HASHED"

        geom = None
        if noise_scale > 0 or bump_scale > 0 or wave_axis is not None:
            geom = nodes.new("ShaderNodeNewGeometry")
            geom.location = (-950, 120)

        if noise_scale > 0:
            tn = nodes.new("ShaderNodeTexNoise")
            tn.location = (-700, 260)
            tn.inputs["Scale"].default_value = noise_scale
            tn.inputs["Detail"].default_value = 5.0
            tn.inputs["Roughness"].default_value = 0.62
            links.new(geom.outputs["Position"], tn.inputs["Vector"])

            ramp = nodes.new("ShaderNodeValToRGB")
            ramp.location = (-430, 260)
            e0, e1 = ramp.color_ramp.elements
            e0.position = 0.24
            e1.position = 0.78
            e0.color = (min(rgba[0] * var_low, 1.0), min(rgba[1] * var_low, 1.0), min(rgba[2] * var_low, 1.0), 1.0)
            e1.color = (min(rgba[0] * var_high, 1.0), min(rgba[1] * var_high, 1.0), min(rgba[2] * var_high, 1.0), 1.0)
            links.new(tn.outputs["Fac"], ramp.inputs["Fac"])
            links.new(ramp.outputs["Color"], bs.inputs["Base Color"])

        if wave_axis is not None:
            tw = nodes.new("ShaderNodeTexWave")
            tw.location = (-700, -140)
            tw.wave_type = "BANDS"
            tw.bands_direction = wave_axis
            tw.inputs["Scale"].default_value = wave_scale
            tw.inputs["Distortion"].default_value = 0.25
            links.new(geom.outputs["Position"], tw.inputs["Vector"])
            bn = nodes.new("ShaderNodeBump")
            bn.location = (-360, -140)
            bn.inputs["Strength"].default_value = wave_bump
            bn.inputs["Distance"].default_value = bump_dist
            links.new(tw.outputs["Fac"], bn.inputs["Height"])
            links.new(bn.outputs["Normal"], bs.inputs["Normal"])
        elif bump_scale > 0:
            tb = nodes.new("ShaderNodeTexNoise")
            tb.location = (-700, -140)
            tb.inputs["Scale"].default_value = bump_scale
            tb.inputs["Detail"].default_value = 6.0
            tb.inputs["Roughness"].default_value = 0.68
            links.new(geom.outputs["Position"], tb.inputs["Vector"])
            bn = nodes.new("ShaderNodeBump")
            bn.location = (-360, -140)
            bn.inputs["Strength"].default_value = bump_strength
            bn.inputs["Distance"].default_value = bump_dist
            links.new(tb.outputs["Fac"], bn.inputs["Height"])
            links.new(bn.outputs["Normal"], bs.inputs["Normal"])

        self.mats[name] = m
        return m

    def _make_sign_material(self, name, png_name):
        m = bpy.data.materials.new(name=name)
        m.diffuse_color = _hex_to_rgba("#9A9892")
        nt = m.node_tree
        nodes = nt.nodes
        links = nt.links
        bs = nodes.get("Principled BSDF")
        bs.inputs["Roughness"].default_value = 0.55
        bs.inputs["Metallic"].default_value = 0.08
        img_path = self.tex_dir / png_name
        if img_path.exists():
            tex = nodes.new("ShaderNodeTexImage")
            tex.location = (-420, 200)
            img = bpy.data.images.load(str(img_path), check_existing=True)
            img.pack()
            tex.image = img
            links.new(tex.outputs["Color"], bs.inputs["Base Color"])
        self.mats[name] = m
        return m

    def _build_all(self):
        # Architectural Concrete (User Req #5: Exposed Raw Grey Concrete / ปูนเปลือยสีเทา)
        self._make_pbr("concrete_raw", "#979590", rough=0.84, noise_scale=0.55, var_low=0.78, var_high=1.14, bump_scale=18.0, bump_strength=0.32, bump_dist=0.012)
        self._make_pbr("concrete_dark", "#6E6C68", rough=0.86, noise_scale=0.7, var_low=0.76, var_high=1.15, bump_scale=22.0, bump_strength=0.35, bump_dist=0.014)
        self._make_pbr("concrete_light", "#BEB9AF", rough=0.85, noise_scale=0.35, var_low=0.84, var_high=1.12, bump_scale=26.0, bump_strength=0.22, bump_dist=0.01)
        self._make_pbr("concrete_block", "#7F817E", rough=0.90, noise_scale=1.2, var_low=0.78, var_high=1.14, wave_axis="Z", wave_scale=4.5, wave_bump=0.40, bump_dist=0.015)
        self._make_pbr("plaster_white", "#E5E2DA", rough=0.78, noise_scale=0.8, var_low=0.90, var_high=1.06, bump_scale=30.0, bump_strength=0.14, bump_dist=0.006)
        self._make_pbr("future_mass", "#CFCBC1", rough=0.80, noise_scale=0.4, var_low=0.92, var_high=1.06)

        # Thai-Japanese Timber & Bamboo
        self._make_pbr("wood_dark", "#543825", rough=0.64, noise_scale=1.4, var_low=0.75, var_high=1.18, wave_axis="Z", wave_scale=6.5, wave_bump=0.36, bump_dist=0.012)
        self._make_pbr("wood_med", "#875C3B", rough=0.58, noise_scale=1.2, var_low=0.80, var_high=1.16, bump_scale=20.0, bump_strength=0.24, bump_dist=0.008)
        self._make_pbr("wood_fascia", "#CFA97A", rough=0.56, noise_scale=1.8, var_low=0.86, var_high=1.12, bump_scale=25.0, bump_strength=0.18, bump_dist=0.006)
        self._make_pbr("wood_deck", "#9A6D48", rough=0.65, noise_scale=1.5, var_low=0.80, var_high=1.15, wave_axis="X", wave_scale=9.0, wave_bump=0.28, bump_dist=0.008)
        self._make_pbr("bamboo", "#AE8748", rough=0.44, noise_scale=2.2, var_low=0.76, var_high=1.20, wave_axis="Z", wave_scale=4.2, wave_bump=0.32, bump_dist=0.008)
        self._make_pbr("bamboo_dark", "#8B6632", rough=0.46, noise_scale=2.0, var_low=0.76, var_high=1.18, wave_axis="Z", wave_scale=4.0, wave_bump=0.32, bump_dist=0.008)

        # Japanese Wave Tile Roofs & White Curved Ridges
        self._make_pbr("roof_tile", "#494B4E", rough=0.48, metallic=0.05, noise_scale=0.9, var_low=0.78, var_high=1.18, wave_axis="X", wave_scale=7.5, wave_bump=0.48, bump_dist=0.020)
        self._make_pbr("roof_tile_alt", "#57595B", rough=0.50, metallic=0.05, noise_scale=0.9, var_low=0.80, var_high=1.18, wave_axis="Y", wave_scale=7.5, wave_bump=0.48, bump_dist=0.020)
        self._make_pbr("roof_ridge_white", "#ECEAE3", rough=0.38, noise_scale=1.2, var_low=0.92, var_high=1.05, bump_scale=20.0, bump_strength=0.10, bump_dist=0.005)
        self._make_pbr("skylight", "#C2D3D8", rough=0.24, metallic=0.08, ior=1.49)

        # Glass, Metals, Bell
        self._make_pbr("glass", "#27414C", rough=0.07, metallic=0.38, ior=1.52)
        self._make_pbr("glass_warm", "#495B5C", rough=0.10, metallic=0.30, ior=1.52)
        self._make_pbr("window_frame", "#262523", rough=0.34, metallic=0.58)
        self._make_pbr("steel_truss", "#B0B6BA", rough=0.36, metallic=0.68)
        self._make_pbr("steel_dark", "#252729", rough=0.35, metallic=0.72)
        self._make_pbr("bronze_bell", "#B98B38", rough=0.26, metallic=0.90)
        self._make_pbr("laundry_machine", "#DCDFE3", rough=0.28, metallic=0.35)
        self._make_pbr("laundry_drum", "#24303B", rough=0.16, metallic=0.65)
        self._make_pbr("water_tank", "#386B92", rough=0.32, metallic=0.18)

        # Water, Roads, Sports Courts
        self._make_pbr("water", "#1F5768", rough=0.04, metallic=0.22, bump_scale=6.5, bump_strength=0.07, bump_dist=0.015, ior=1.333)
        self._make_pbr("canal_water", "#3A6B62", rough=0.08, metallic=0.15, bump_scale=5.0, bump_strength=0.09, bump_dist=0.015, ior=1.333)
        self._make_pbr("asphalt", "#434548", rough=0.88, noise_scale=0.32, var_low=0.76, var_high=1.18, bump_scale=32.0, bump_strength=0.35, bump_dist=0.012)
        self._make_pbr("road_line", "#EAE8E0", rough=0.75)
        self._make_pbr("futsal_green", "#2D7B47", rough=0.82, noise_scale=0.45, var_low=0.84, var_high=1.14, bump_scale=35.0, bump_strength=0.25, bump_dist=0.010)
        self._make_pbr("court_blue", "#2B608C", rough=0.74, noise_scale=0.5, var_low=0.88, var_high=1.10)
        self._make_pbr("court_red", "#9B523C", rough=0.76, noise_scale=0.5, var_low=0.88, var_high=1.10)

        # Landscape, Agriculture, Huai Rat Rice Paddies & Botanical
        self._make_pbr("grass", "#5B8135", rough=0.92, noise_scale=0.16, var_low=0.66, var_high=1.28, bump_scale=18.0, bump_strength=0.45, bump_dist=0.05)
        self._make_pbr("grass_dark", "#446726", rough=0.92, noise_scale=0.22, var_low=0.70, var_high=1.25, bump_scale=20.0, bump_strength=0.40, bump_dist=0.04)
        self._make_pbr("soil_bed", "#533E2D", rough=0.95, noise_scale=1.2, var_low=0.72, var_high=1.22, bump_scale=24.0, bump_strength=0.55, bump_dist=0.03)
        self._make_pbr("paddy_green", "#688C39", rough=0.90, noise_scale=0.055, var_low=0.68, var_high=1.28, bump_scale=12.0, bump_strength=0.38, bump_dist=0.06)
        self._make_pbr("paddy_gold", "#9A9B4B", rough=0.90, noise_scale=0.05, var_low=0.72, var_high=1.24, bump_scale=12.0, bump_strength=0.38, bump_dist=0.06)
        self._make_pbr("paddy_earth", "#837258", rough=0.94, noise_scale=0.2, var_low=0.75, var_high=1.18, bump_scale=16.0, bump_strength=0.40, bump_dist=0.03)
        self._make_pbr("village_wall", "#D5CFC4", rough=0.84)
        self._make_pbr("village_roof_red", "#8C4234", rough=0.72)
        self._make_pbr("village_roof_blue", "#3F6078", rough=0.72)
        self._make_pbr("village_roof_grey", "#7A7E82", rough=0.72)

        self._make_pbr("trunk", "#574330", rough=0.92, noise_scale=2.5, var_low=0.72, var_high=1.20, bump_scale=20.0, bump_strength=0.40, bump_dist=0.02)
        self._make_pbr("leaf_deep", "#22421B", rough=0.72, noise_scale=2.0, var_low=0.78, var_high=1.18)
        self._make_pbr("leaf_mid", "#355D23", rough=0.72, noise_scale=2.0, var_low=0.78, var_high=1.18)
        self._make_pbr("leaf_bright", "#527C2C", rough=0.70, noise_scale=2.0, var_low=0.78, var_high=1.18)
        self._make_pbr("leaf_bloom", "#D9A42B", rough=0.65, noise_scale=2.5, var_low=0.82, var_high=1.14)
        self._make_pbr("zen_gravel", "#D0CCC2", rough=0.94, noise_scale=2.5, var_low=0.84, var_high=1.14, wave_axis="X", wave_scale=14.0, wave_bump=0.35, bump_dist=0.015)

        # Image-textured Main Gate Signboard
        self._make_sign_material("sign_main_gate", "sign_main_gate.png")
