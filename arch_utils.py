"""Precision Architectural Mesh & Botanical Builders for Blender 5.3 (bmesh-based)."""
import math
import random
import bpy
import bmesh
from mathutils import Vector, Matrix


def get_collection(name, parent=None):
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    if parent is None:
        bpy.context.scene.collection.children.link(col)
    else:
        parent.children.link(col)
    return col


class MeshBuilder:
    """Batch-merges architectural primitives by material inside a single Blender object for blazing speed & compact GLB."""

    def __init__(self, name, col_name, mats):
        self.name = name
        self.col_name = col_name
        self.mats = mats
        self.mat_list = []
        self.mat_idx = {}
        self.bm = bmesh.new()
        self.uv_layer = self.bm.loops.layers.uv.new("UVMap")

    def _mid(self, mat_key):
        if mat_key not in self.mat_idx:
            self.mat_idx[mat_key] = len(self.mat_list)
            self.mat_list.append(mat_key)
        return self.mat_idx[mat_key]

    def box(self, cx, cy, cz, sx, sy, sz, mat_key, rot_z=0.0):
        mid = self._mid(mat_key)
        mat_xform = (
            Matrix.Translation((cx, cy, cz))
            @ Matrix.Rotation(rot_z, 4, "Z")
            @ Matrix.Diagonal((sx, sy, sz, 1.0))
        )
        res = bmesh.ops.create_cube(self.bm, size=1.0, matrix=mat_xform)
        verts = set(res["verts"])
        for f in self.bm.faces:
            if all(v in verts for v in f.verts):
                f.material_index = mid

    def box_bounds(self, x0, y0, z0, x1, y1, z1, mat_key):
        self.box(
            (x0 + x1) * 0.5,
            (y0 + y1) * 0.5,
            (z0 + z1) * 0.5,
            abs(x1 - x0),
            abs(y1 - y0),
            abs(z1 - z0),
            mat_key,
        )

    def quad(self, p0, p1, p2, p3, mat_key, uvs=None):
        mid = self._mid(mat_key)
        vs = [self.bm.verts.new(Vector(p)) for p in (p0, p1, p2, p3)]
        try:
            f = self.bm.faces.new(vs)
            f.material_index = mid
            if uvs:
                for loop, uv in zip(f.loops, uvs):
                    loop[self.uv_layer].uv = uv
        except ValueError:
            pass

    def tri(self, p0, p1, p2, mat_key):
        mid = self._mid(mat_key)
        vs = [self.bm.verts.new(Vector(p)) for p in (p0, p1, p2)]
        try:
            f = self.bm.faces.new(vs)
            f.material_index = mid
        except ValueError:
            pass

    def prism_poly(self, pts_2d, z0, z1, mat_key):
        """Extrude an arbitrary simple (convex or concave) 2D polygon from z0 to z1 using exact 2D ear-clipping."""
        mid = self._mid(mat_key)
        pts = list(pts_2d)
        n = len(pts)
        if n < 3:
            return
        # Ensure counter-clockwise winding in XY so top face normal is strictly +Z
        area2 = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
        if area2 < 0:
            pts.reverse()

        def cross2(a, b, c):
            return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

        def pt_in_tri(p, a, b, c):
            c1 = cross2(a, b, p)
            c2 = cross2(b, c, p)
            c3 = cross2(c, a, p)
            return c1 >= -1e-9 and c2 >= -1e-9 and c3 >= -1e-9

        # Pure-Python 2D ear-clipping triangulation (handles deep concave shapes like Figure-8 ponds!)
        idxs = list(range(n))
        tris = []
        guard = n * n + 10
        while len(idxs) > 3 and guard > 0:
            guard -= 1
            clipped = False
            m = len(idxs)
            for i in range(m):
                ia, ib, ic = idxs[(i - 1) % m], idxs[i], idxs[(i + 1) % m]
                a, b, c = pts[ia], pts[ib], pts[ic]
                if cross2(a, b, c) <= 1e-9:
                    continue
                if any(pt_in_tri(pts[k], a, b, c) for k in idxs if k not in (ia, ib, ic)):
                    continue
                tris.append((ia, ib, ic))
                idxs.pop(i)
                clipped = True
                break
            if not clipped:
                break
        if len(idxs) == 3:
            tris.append((idxs[0], idxs[1], idxs[2]))

        bot = [self.bm.verts.new((x, y, z0)) for x, y in pts]
        top = [self.bm.verts.new((x, y, z1)) for x, y in pts]
        for ia, ib, ic in tris:
            try:
                ft = self.bm.faces.new([top[ia], top[ib], top[ic]])
                ft.material_index = mid
            except ValueError:
                pass
            try:
                fb = self.bm.faces.new([bot[ic], bot[ib], bot[ia]])
                fb.material_index = mid
            except ValueError:
                pass
        for i in range(n):
            j = (i + 1) % n
            try:
                fs = self.bm.faces.new([bot[i], bot[j], top[j], top[i]])
                fs.material_index = mid
            except ValueError:
                pass

    def cyl(self, cx, cy, z0, z1, r_bot, r_top=None, mat_key="concrete_raw", segs=12):
        if r_top is None:
            r_top = r_bot
        mid = self._mid(mat_key)
        h = z1 - z0
        mat_xform = Matrix.Translation((cx, cy, (z0 + z1) * 0.5))
        res = bmesh.ops.create_cone(
            self.bm,
            cap_ends=True,
            cap_tris=False,
            segments=segs,
            radius1=r_bot,
            radius2=r_top,
            depth=h,
            matrix=mat_xform,
        )
        verts = set(res["verts"])
        for f in self.bm.faces:
            if all(v in verts for v in f.verts):
                f.material_index = mid

    def bar(self, p0, p1, thick_x, thick_y=None, mat_key="wood_med"):
        if thick_y is None:
            thick_y = thick_x
        p0 = Vector(p0)
        p1 = Vector(p1)
        d = p1 - p0
        length = d.length
        if length < 1e-4:
            return
        mid = self._mid(mat_key)
        quat = d.to_track_quat("Z", "Y")
        mat_xform = (
            Matrix.Translation((p0 + p1) * 0.5)
            @ quat.to_matrix().to_4x4()
            @ Matrix.Diagonal((thick_x, thick_y, length, 1.0))
        )
        res = bmesh.ops.create_cube(self.bm, size=1.0, matrix=mat_xform)
        verts = set(res["verts"])
        for f in self.bm.faces:
            if all(v in verts for v in f.verts):
                f.material_index = mid

    def curved_ridge(self, p0, p1, width=0.22, height=0.24, curve_lift=0.28, segs=12, mat_key="roof_ridge_white"):
        """Authentic Thai-Japanese concave curved roof ridge beam with upturned ends (สันหลังคาโค้งปลายเชิด)."""
        p0 = Vector(p0)
        p1 = Vector(p1)
        pts = []
        for i in range(segs + 1):
            t = i / segs
            u = (t - 0.5) * 2.0  # -1..1
            lift = curve_lift * (u ** 4)
            pt = p0.lerp(p1, t) + Vector((0, 0, lift))
            pts.append(pt)
        for i in range(segs):
            self.bar(pts[i], pts[i + 1], width, height, mat_key)
        # Upturned end finials
        tangent = (p1 - p0).normalized()
        for end_pt, sgn in ((pts[0], -1.0), (pts[-1], 1.0)):
            tip = end_pt + tangent * (0.28 * sgn) + Vector((0, 0, 0.22))
            self.bar(end_pt, tip, width * 0.9, height * 0.9, mat_key)

    def japanese_hip_roof(
        self,
        cx,
        cy,
        z_eave,
        w_x,
        w_y,
        height,
        ridge_ratio=0.52,
        axis="X",
        mat_roof="roof_tile",
        mat_fascia="wood_fascia",
        mat_ridge="roof_ridge_white",
        curved_white_ridge=True,
        curve_lift=0.24,
        eave_thick=0.16,
    ):
        """Build a detailed Thai-Japanese hip roof with pale-wood fascia, hip ribs, and curved white ridge cap."""
        hx, hy = w_x * 0.5, w_y * 0.5
        z_top = z_eave + height
        # Fascia rim band around eave
        self.box(cx, cy - hy + 0.06, z_eave - eave_thick * 0.35, w_x + 0.08, 0.14, eave_thick, mat_fascia)
        self.box(cx, cy + hy - 0.06, z_eave - eave_thick * 0.35, w_x + 0.08, 0.14, eave_thick, mat_fascia)
        self.box(cx - hx + 0.06, cy, z_eave - eave_thick * 0.35, 0.14, w_y + 0.08, eave_thick, mat_fascia)
        self.box(cx + hx - 0.06, cy, z_eave - eave_thick * 0.35, 0.14, w_y + 0.08, eave_thick, mat_fascia)
        # Soffit ceiling plate under eave
        self.box(cx, cy, z_eave - eave_thick * 0.5, w_x - 0.12, w_y - 0.12, 0.08, "wood_dark")

        c_sw = (cx - hx, cy - hy, z_eave)
        c_se = (cx + hx, cy - hy, z_eave)
        c_ne = (cx + hx, cy + hy, z_eave)
        c_nw = (cx - hx, cy + hy, z_eave)

        if ridge_ratio <= 0.02:
            # Pyramidal hip roof (like Bell Tower & 3-Tier Water Pavilion)
            apex = (cx, cy, z_top)
            self.tri(c_sw, c_se, apex, mat_roof)
            self.tri(c_se, c_ne, apex, mat_roof)
            self.tri(c_ne, c_nw, apex, mat_roof)
            self.tri(c_nw, c_sw, apex, mat_roof)
            for corner in (c_sw, c_se, c_ne, c_nw):
                self.bar(corner, apex, 0.14, 0.14, mat_ridge if curved_white_ridge else mat_roof)
            return

        if axis == "X":
            rx = hx * ridge_ratio
            r0 = (cx - rx, cy, z_top)
            r1 = (cx + rx, cy, z_top)
            self.quad(c_sw, c_se, r1, r0, mat_roof)
            self.quad(c_ne, c_nw, r0, r1, mat_roof)
            self.tri(c_se, c_ne, r1, mat_roof)
            self.tri(c_nw, c_sw, r0, mat_roof)
            # Hip ribs
            for p_a, p_b in ((c_sw, r0), (c_nw, r0), (c_se, r1), (c_ne, r1)):
                self.bar(p_a, p_b, 0.14, 0.14, "roof_tile_alt")
            if curved_white_ridge:
                self.curved_ridge(r0, r1, 0.22, 0.24, curve_lift, 12, mat_ridge)
        else:
            ry = hy * ridge_ratio
            r0 = (cx, cy - ry, z_top)
            r1 = (cx, cy + ry, z_top)
            self.quad(c_se, c_ne, r1, r0, mat_roof)
            self.quad(c_nw, c_sw, r0, r1, mat_roof)
            self.tri(c_sw, c_se, r0, mat_roof)
            self.tri(c_ne, c_nw, r1, mat_roof)
            for p_a, p_b in ((c_sw, r0), (c_se, r0), (c_nw, r1), (c_ne, r1)):
                self.bar(p_a, p_b, 0.14, 0.14, "roof_tile_alt")
            if curved_white_ridge:
                self.curved_ridge(r0, r1, 0.22, 0.24, curve_lift, 12, mat_ridge)

    def japanese_gable_roof(
        self,
        cx,
        cy,
        z_eave,
        w_x,
        w_y,
        height,
        axis="X",
        mat_roof="roof_tile",
        mat_gable="wood_dark",
        mat_fascia="wood_fascia",
        mat_ridge="roof_ridge_white",
        curved_white_ridge=True,
        curve_lift=0.28,
        thickness=0.14,
    ):
        """Gable roof with triangular timber gables, pale-wood bargeboards, and curved white ridge cap."""
        hx, hy = w_x * 0.5, w_y * 0.5
        z_top = z_eave + height
        if axis == "X":
            r0 = (cx - hx, cy, z_top)
            r1 = (cx + hx, cy, z_top)
            s0 = (cx - hx, cy - hy, z_eave)
            s1 = (cx + hx, cy - hy, z_eave)
            n0 = (cx - hx, cy + hy, z_eave)
            n1 = (cx + hx, cy + hy, z_eave)
            # Roof slopes (top & slight soffit)
            self.quad(s0, s1, r1, r0, mat_roof)
            self.quad(n1, n0, r0, r1, mat_roof)
            # Undersides so interior/eye-level views look solid
            dz = (0, 0, -thickness)
            self.quad(Vector(r0) + Vector(dz), Vector(r1) + Vector(dz), Vector(s1) + Vector(dz), Vector(s0) + Vector(dz), "wood_dark")
            self.quad(Vector(n0) + Vector(dz), Vector(n1) + Vector(dz), Vector(r1) + Vector(dz), Vector(r0) + Vector(dz), "wood_dark")
            # Gable end triangles
            self.tri(s0, n0, r0, mat_gable)
            self.tri(n1, s1, r1, mat_gable)
            # Fascia & bargeboards
            self.bar(s0, s1, 0.14, 0.18, mat_fascia)
            self.bar(n0, n1, 0.14, 0.18, mat_fascia)
            for a, b in ((s0, r0), (n0, r0), (s1, r1), (n1, r1)):
                self.bar(a, b, 0.16, 0.20, mat_fascia)
            if curved_white_ridge:
                self.curved_ridge(r0, r1, 0.24, 0.26, curve_lift, 12, mat_ridge)
        else:
            r0 = (cx, cy - hy, z_top)
            r1 = (cx, cy + hy, z_top)
            w0 = (cx - hx, cy - hy, z_eave)
            w1 = (cx - hx, cy + hy, z_eave)
            e0 = (cx + hx, cy - hy, z_eave)
            e1 = (cx + hx, cy + hy, z_eave)
            self.quad(w1, w0, r0, r1, mat_roof)
            self.quad(e0, e1, r1, r0, mat_roof)
            dz = (0, 0, -thickness)
            self.quad(Vector(r1) + Vector(dz), Vector(r0) + Vector(dz), Vector(w0) + Vector(dz), Vector(w1) + Vector(dz), "wood_dark")
            self.quad(Vector(e1) + Vector(dz), Vector(e0) + Vector(dz), Vector(r0) + Vector(dz), Vector(r1) + Vector(dz), "wood_dark")
            self.tri(e0, w0, r0, mat_gable)
            self.tri(w1, e1, r1, mat_gable)
            self.bar(w0, w1, 0.14, 0.18, mat_fascia)
            self.bar(e0, e1, 0.14, 0.18, mat_fascia)
            for a, b in ((w0, r0), (e0, r0), (w1, r1), (e1, r1)):
                self.bar(a, b, 0.16, 0.20, mat_fascia)
            if curved_white_ridge:
                self.curved_ridge(r0, r1, 0.24, 0.26, curve_lift, 12, mat_ridge)

    def bamboo_screen(self, x0, y0, x1, y1, z0, z1, spacing=0.24, pole_r=0.040, staggered_double=True):
        """Double-layer staggered vertical natural bamboo culms bolted to both faces of central dark steel box rails
        (exact match to Reference Image 3: Front row + Center steel rail + Half-pitch staggered Back row!)."""
        p0 = Vector((x0, y0, 0.0))
        p1 = Vector((x1, y1, 0.0))
        vec = p1 - p0
        length = vec.length
        if length < 0.05:
            return
        ux, uy = vec.x / length, vec.y / length
        nx, ny = -uy, ux  # Perpendicular wall normal

        n = max(2, int(round(length / spacing)))
        h = z1 - z0
        rail_half = 0.036  # ~7.2cm square steel box rail in the middle
        row_offset = rail_half + pole_r * 0.92  # Culms sit snugly against front & back faces of the rail!

        # 6-sided smooth-shaded vertical bamboo culm helper (round organic silhouette, lightweight for WebGL!)
        segs = 6
        cos_s = [math.cos(2.0 * math.pi * k / segs) for k in range(segs)]
        sin_s = [math.sin(2.0 * math.pi * k / segs) for k in range(segs)]

        def add_culm(px, py, mat_key):
            mid = self._mid(mat_key)
            bot_v = [self.bm.verts.new((px + pole_r * cos_s[k], py + pole_r * sin_s[k], z0)) for k in range(segs)]
            top_v = [self.bm.verts.new((px + pole_r * cos_s[k], py + pole_r * sin_s[k], z1)) for k in range(segs)]
            for k in range(segs):
                kn = (k + 1) % segs
                try:
                    f = self.bm.faces.new([bot_v[k], bot_v[kn], top_v[kn], top_v[k]])
                    f.material_index = mid
                    f.smooth = True
                except ValueError:
                    pass
            try:
                ft = self.bm.faces.new(top_v)
                ft.material_index = mid
            except ValueError:
                pass

        # Layer 1 (Front / Outer row): at i / n
        for i in range(n + 1):
            t = i / n
            px = x0 + (x1 - x0) * t + nx * (row_offset if staggered_double else 0.0)
            py = y0 + (y1 - y0) * t + ny * (row_offset if staggered_double else 0.0)
            add_culm(px, py, "bamboo" if (i % 3 != 0) else "bamboo_dark")

        # Layer 2 (Back / Inner row): STAGGERED by half-spacing ((i + 0.5) / n) on opposite side of the steel rail!
        if staggered_double:
            for i in range(n):
                t = (i + 0.5) / n
                px = x0 + (x1 - x0) * t - nx * row_offset
                py = y0 + (y1 - y0) * t - ny * row_offset
                add_culm(px, py, "bamboo_dark" if (i % 2 == 0) else "bamboo")

        # Central Horizontal Dark Steel Box Rails sandwiched between the 2 staggered bamboo layers!
        n_rails = max(2, int(h / 1.45) + 1)
        for j in range(n_rails):
            rz = z0 + 0.22 + (h - 0.44) * (j / max(1, n_rails - 1))
            self.bar((x0, y0, rz), (x1, y1, rz), rail_half * 2.0, rail_half * 2.0, "steel_dark")

    def window_bay(self, cx, cy, cz, width, height, depth=0.14, axis="X", panes=3, mat_glass="glass"):
        """Framed architectural glass window with dark mullions."""
        if axis == "X":
            self.box(cx, cy, cz, width, depth * 0.4, height, mat_glass)
            self.box(cx, cy, cz + height * 0.5, width + 0.06, depth, 0.07, "window_frame")
            self.box(cx, cy, cz - height * 0.5, width + 0.06, depth, 0.08, "window_frame")
            for i in range(panes + 1):
                mx = cx - width * 0.5 + width * (i / panes)
                self.box(mx, cy, cz, 0.06, depth, height, "window_frame")
        else:
            self.box(cx, cy, cz, depth * 0.4, width, height, mat_glass)
            self.box(cx, cy, cz + height * 0.5, depth, width + 0.06, 0.07, "window_frame")
            self.box(cx, cy, cz - height * 0.5, depth, width + 0.06, 0.08, "window_frame")
            for i in range(panes + 1):
                my = cy - width * 0.5 + width * (i / panes)
                self.box(cx, my, cz, depth, 0.06, height, "window_frame")

    def stairs(self, cx, cy, z0, z1, width, run, direction="+Y", mat="concrete_light"):
        steps = max(2, int(round((z1 - z0) / 0.175)))
        step_h = (z1 - z0) / steps
        step_d = run / steps
        for i in range(steps):
            tz = z0 + (i + 1) * step_h
            if direction == "+Y":
                y0 = cy - run * 0.5 + i * step_d
                self.box_bounds(cx - width * 0.5, y0, z0, cx + width * 0.5, y0 + step_d, tz, mat)
            elif direction == "-Y":
                y1 = cy + run * 0.5 - i * step_d
                self.box_bounds(cx - width * 0.5, y1 - step_d, z0, cx + width * 0.5, y1, tz, mat)
            elif direction == "+X":
                x0 = cx - run * 0.5 + i * step_d
                self.box_bounds(x0, cy - width * 0.5, z0, x0 + step_d, cy + width * 0.5, tz, mat)
            else:
                x1 = cx + run * 0.5 - i * step_d
                self.box_bounds(x1 - step_d, cy - width * 0.5, z0, x1, cy + width * 0.5, tz, mat)

    def finish(self):
        bmesh.ops.recalc_face_normals(self.bm, faces=self.bm.faces)
        me = bpy.data.meshes.new(self.name)
        self.bm.to_mesh(me)
        self.bm.free()
        for mk in self.mat_list:
            me.materials.append(self.mats[mk])
        me.update()
        ob = bpy.data.objects.new(self.name, me)
        get_collection(self.col_name).objects.link(ob)
        return ob


def build_botanical_library(mats):
    """Create instanced 3D tropical tree & shrub meshes (lightweight yet richly layered for Cycles + WebGL)."""
    rng = random.Random(2026)

    def make_tree(name, trunk_h=2.6, canopy_r=2.5, bloom=False, seed=1):
        r = random.Random(seed)
        bm = bmesh.new()
        mat_keys = ["trunk", "leaf_deep", "leaf_mid", "leaf_bright"] + (["leaf_bloom"] if bloom else [])
        # Tapered trunk
        res = bmesh.ops.create_cone(
            bm, cap_ends=True, segments=7, radius1=0.22, radius2=0.11, depth=trunk_h,
            matrix=Matrix.Translation((0, 0, trunk_h * 0.5)),
        )
        t_verts = set(res["verts"])
        for f in bm.faces:
            if all(v in t_verts for v in f.verts):
                f.material_index = 0
        # 5 main branches + layered organic leaf clusters (icospheres with jittered vertices)
        clusters = [(0.0, 0.0, trunk_h + canopy_r * 0.55, canopy_r * 0.72, 2)]
        for i in range(7):
            ang = i * (2 * math.pi / 7) + r.uniform(-0.25, 0.25)
            dist = canopy_r * r.uniform(0.38, 0.68)
            cz = trunk_h + canopy_r * r.uniform(0.20, 0.62)
            rad = canopy_r * r.uniform(0.42, 0.58)
            m_idx = r.choice([1, 2, 2, 3] + ([4] if bloom else []))
            clusters.append((math.cos(ang) * dist, math.sin(ang) * dist, cz, rad, m_idx))
            # Branch limb
            p0 = Vector((0, 0, trunk_h * 0.78))
            p1 = Vector((math.cos(ang) * dist * 0.72, math.sin(ang) * dist * 0.72, cz - rad * 0.15))
            d = p1 - p0
            q = d.to_track_quat("Z", "Y")
            br = bmesh.ops.create_cone(
                bm, cap_ends=True, segments=5, radius1=0.09, radius2=0.04, depth=d.length,
                matrix=Matrix.Translation((p0 + p1) * 0.5) @ q.to_matrix().to_4x4(),
            )
            bv = set(br["verts"])
            for f in bm.faces:
                if all(v in bv for v in f.verts):
                    f.material_index = 0

        for cx, cy, cz, rad, midx in clusters:
            ico = bmesh.ops.create_icosphere(
                bm, subdivisions=2, radius=rad,
                matrix=Matrix.Translation((cx, cy, cz)) @ Matrix.Diagonal((1.08, 1.04, 0.76, 1.0)),
            )
            iv = set(ico["verts"])
            for v in iv:
                v.co += Vector((r.uniform(-0.18, 0.18), r.uniform(-0.18, 0.18), r.uniform(-0.14, 0.14))) * rad
            for f in bm.faces:
                if all(v in iv for v in f.verts):
                    f.material_index = midx
                    f.smooth = True

        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        for k in mat_keys:
            me.materials.append(mats[k])
        me.update()
        return me

    def make_shrub(name, r_xy=0.65, r_z=0.52, seed=9):
        r = random.Random(seed)
        bm = bmesh.new()
        ico = bmesh.ops.create_icosphere(
            bm, subdivisions=2, radius=1.0,
            matrix=Matrix.Translation((0, 0, r_z * 0.85)) @ Matrix.Diagonal((r_xy, r_xy, r_z, 1.0)),
        )
        for v in bm.verts:
            v.co += Vector((r.uniform(-0.12, 0.12), r.uniform(-0.12, 0.12), r.uniform(-0.08, 0.08))) * r_xy
        for f in bm.faces:
            f.material_index = r.choice([0, 1])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        me.materials.append(mats["leaf_deep"])
        me.materials.append(mats["leaf_mid"])
        me.update()
        return me

    return {
        "tree_a": make_tree("Botanical_Tree_A", 2.8, 2.7, bloom=False, seed=11),
        "tree_b": make_tree("Botanical_Tree_B", 2.3, 2.3, bloom=False, seed=23),
        "tree_gold": make_tree("Botanical_Tree_Gold", 2.5, 2.5, bloom=True, seed=37),
        "shrub": make_shrub("Botanical_Shrub", 0.68, 0.50, seed=41),
    }


def place_instance(name, mesh, loc, scale=(1, 1, 1), rot_z=0.0, col_name="08 Landscape"):
    ob = bpy.data.objects.new(name, mesh)
    ob.location = loc
    ob.scale = scale
    ob.rotation_euler = (0.0, 0.0, rot_z)
    get_collection(col_name).objects.link(ob)
    return ob
