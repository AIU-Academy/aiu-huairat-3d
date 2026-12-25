"""Zone 1 & 2: South Dormitory Complex (1.3, 1.6, 1.9) + Futsal, Multi-Sport & Agricultural Garden."""
import math
import random
from arch_utils import MeshBuilder, place_instance


def build_dorms_and_sports(mats, bio):
    rng = random.Random(707)

    # ── 1. DORMITORY COMPLEX (กลุ่มหอพัก 4 หลัง — Master Plan 2 South Zone!) ─
    # Left row (X = 12.0, width 12m): 2 × 3-story wings (31m + 2m central bridge + 31m = 64m along Y: 18..82)
    # Right row (X = 42.0, width 12m): 2 × 2-story wings (31m + 2m central bridge + 31m = 64m along Y: 18..82)
    # Exact match to Master Plan 2 & Presentation1 p.21-26 (full-height vertical bamboo screen facade!)
    for name, dx_c, floors in [("Dormitory_3F_West", 12.5, 3), ("Dormitory_2F_East", 41.5, 2)]:
        dm = MeshBuilder(name, "05 Dormitories and Laundry", mats)
        z0 = 0.25
        z1 = 0.85
        fh = 3.10
        z_top = z1 + floors * fh

        # Plinth pad
        dm.box_bounds(dx_c - 6.3, 17.8, z0, dx_c + 6.3, 82.2, z1, "concrete_dark")

        # Two symmetrical 31m residential wings separated by 2.0m central stairwell/bridge core (Y: 49..51)
        for wy0, wy1 in [(18.0, 49.0), (51.0, 82.0)]:
            # Solid exposed grey concrete architectural core (ปูนเปลือยสีเทา)
            dm.box_bounds(dx_c - 5.2, wy0, z1, dx_c + 5.2, wy1, z_top, "concrete_raw")
            # Concrete floor slab ledges projecting to balcony line
            for fl in range(1, floors + 1):
                zf = z1 + fl * fh
                dm.box_bounds(dx_c - 6.0, wy0 - 0.1, zf - 0.16, dx_c + 6.0, wy1 + 0.1, zf + 0.08, "concrete_raw")
            # Window bays on each floor recessed behind the iconic bamboo screen
            for fl in range(floors):
                zw = z1 + fl * fh + 1.65
                for k in range(7):
                    py = wy0 + 2.4 + k * 4.35
                    dm.window_bay(dx_c - 5.24, py, zw, 2.2, 1.55, axis="Y", panes=2)
                    dm.window_bay(dx_c + 5.24, py, zw, 2.2, 1.55, axis="Y", panes=2)
            # End-wall bathroom windows (Presentation1 p.23!)
            for fl in range(floors):
                zw = z1 + fl * fh + 1.65
                end_y = wy0 - 0.04 if wy0 < 40 else wy1 + 0.04
                dm.window_bay(dx_c - 2.8, end_y, zw, 1.6, 1.45, axis="X", panes=2)
                dm.window_bay(dx_c + 2.8, end_y, zw, 1.6, 1.45, axis="X", panes=2)

            # Iconic Full-Height Vertical Natural Bamboo Screen Facade along both long sides (p.23-26!)
            dm.bamboo_screen(dx_c - 5.95, wy0 + 1.8, dx_c - 5.95, wy1 - 1.8, z1 + 0.10, z_top - 0.05, spacing=0.28, pole_r=0.046)
            dm.bamboo_screen(dx_c + 5.95, wy0 + 1.8, dx_c + 5.95, wy1 - 1.8, z1 + 0.10, z_top - 0.05, spacing=0.28, pole_r=0.046)

            # Tiered Japanese Hip-Gable Roof over each 31m wing (p.23!)
            ym = (wy0 + wy1) * 0.5
            dm.japanese_hip_roof(dx_c, ym, z_top, 14.2, 32.8, 2.15, ridge_ratio=0.72, axis="Y", curved_white_ridge=False)
            dm.japanese_gable_roof(dx_c, ym, z_top + 1.65, 8.2, 26.8, 2.05, axis="Y", curved_white_ridge=True, curve_lift=0.30)

        # Central Open Stairwell & Covered Breezeway Core (Y: 48.5..51.5)
        dm.box_bounds(dx_c - 5.4, 48.8, z1, dx_c + 5.4, 51.2, z_top, "concrete_raw")
        for fl in range(floors):
            zw = z1 + fl * fh + 1.65
            dm.window_bay(dx_c - 5.44, 50.0, zw, 1.8, 1.65, axis="Y", panes=2)
            dm.window_bay(dx_c + 5.44, 50.0, zw, 1.8, 1.65, axis="Y", panes=2)
        dm.japanese_gable_roof(dx_c, 50.0, z_top + 0.25, 13.0, 5.2, 1.55, axis="Y", curved_white_ridge=False)

        dm.finish()

    # ── 2. LAUNDRY PAVILIONS A & B (เรือนซักผ้า 1.9 — Master Plan 2 + ความคืบหน้าฯ p.6) ──
    # Placed in the central dormitory courtyard (X: 22.5..31.5, Y: 58..82) with clean interior washers/dryers & tables!
    la = MeshBuilder("Laundry_Pavilions_AB", "05 Dormitories and Laundry", mats)
    # Courtyard paved central spine & covered connector between West & East dorms
    la.box_bounds(18.5, 48.2, 0.25, 35.5, 51.8, 0.42, "concrete_light")
    la.box_bounds(22.5, 19.0, 0.25, 31.5, 84.0, 0.34, "concrete_light")
    # Two clean Laundry Pavilions (A & B) with glass front & visible interior washers/dryers + folding tables (p.6!)
    for ly_c in (64.0, 75.5):
        la.box_bounds(22.8, ly_c - 4.0, 0.34, 31.2, ly_c + 4.0, 0.62, "concrete_dark")
        # Rear & side walls (clean plaster interior / exposed concrete exterior)
        la.box_bounds(23.0, ly_c - 3.8, 0.62, 23.3, ly_c + 3.8, 3.85, "concrete_raw")
        la.box_bounds(30.7, ly_c - 3.8, 0.62, 31.0, ly_c + 3.8, 3.85, "concrete_raw")
        la.box_bounds(23.0, ly_c + 3.5, 0.62, 31.0, ly_c + 3.8, 3.85, "plaster_white")
        # Front glazed storefront (facing South/-Y courtyard)
        la.box(23.2, ly_c - 3.7, 2.25, 0.24, 0.24, 3.25, "concrete_raw")
        la.box(30.8, ly_c - 3.7, 2.25, 0.24, 0.24, 3.25, "concrete_raw")
        la.window_bay(27.0, ly_c - 3.72, 2.10, 7.2, 2.65, axis="X", panes=4, mat_glass="glass_warm")
        # Interior Details directly from ความคืบหน้าโรงเรียนใหม่.pdf p.6: Row of 6 front-load washers/dryers + 2 folding tables!
        for k in range(6):
            mx = 24.0 + k * 1.18
            la.box(mx, ly_c + 2.85, 1.18, 0.86, 0.78, 1.12, "laundry_machine")
            la.cyl(mx, ly_c + 2.44, 0.90, 1.38, 0.24, 0.24, "laundry_drum", segs=12)
        for tx in (25.2, 28.8):
            la.box(tx, ly_c - 0.6, 1.38, 1.75, 0.90, 0.08, "wood_fascia")
            for lx_o in (-0.75, 0.75):
                for ly_o in (-0.35, 0.35):
                    la.box(tx + lx_o, ly_c - 0.6 + ly_o, 0.98, 0.08, 0.08, 0.74, "steel_dark")
        # Overhanging Japanese hipped roof
        la.japanese_hip_roof(27.0, ly_c, 3.85, 10.6, 9.8, 1.75, ridge_ratio=0.42, axis="X", curved_white_ridge=True, curve_lift=0.20)
    la.finish()

    # ── 3. ELEVATED WATER TANK TOWERS (หอถังน้ำ 1.6 — Master Plan 2 rear-left) ─
    wt = MeshBuilder("Water_Tank_Towers", "05 Dormitories and Laundry", mats)
    for wx_c in (12.5, 41.5):
        wy_c = 89.5
        wt.box_bounds(wx_c - 4.5, wy_c - 4.0, 0.25, wx_c + 4.5, wy_c + 4.0, 0.65, "concrete_dark")
        # 4 concrete structural columns + elevated concrete deck at Z=5.5m
        for sx in (-3.2, 3.2):
            for sy in (-2.8, 2.8):
                wt.box(wx_c + sx, wy_c + sy, 3.10, 0.36, 0.36, 4.95, "concrete_raw")
        wt.box_bounds(wx_c - 3.6, wy_c - 3.2, 5.45, wx_c + 3.6, wy_c + 3.2, 5.75, "concrete_raw")
        # 4 cylindrical elevated water storage tanks
        for tx in (-1.6, 1.6):
            for ty in (-1.3, 1.3):
                wt.cyl(wx_c + tx, wy_c + ty, 5.75, 8.65, 1.05, 1.05, "water_tank", segs=16)
        # Protective utility roof over tanks
        wt.japanese_hip_roof(wx_c, wy_c, 9.15, 9.0, 8.2, 1.65, ridge_ratio=0.45, axis="X", curved_white_ridge=False)
    wt.finish()

    # ── 4. FUTSAL COURT, MULTI-SPORT COURT & AGRICULTURAL GARDEN (Zone 2) ────
    sp = MeshBuilder("Sports_and_Agriculture", "06 Sports and Agriculture", mats)

    # 4A. Futsal Court (สนามฟุตซอล — X: 53..83, Y: 55..92, 26m × 36m)
    sp.box_bounds(53.0, 54.5, 0.25, 83.0, 92.5, 0.38, "concrete_light")
    sp.box_bounds(55.0, 56.5, 0.38, 81.0, 90.5, 0.43, "futsal_green")
    # Crisp white Futsal pitch markings (perimeter, halfway line, center circle, penalty boxes)
    sp.box(68.0, 56.8, 0.44, 25.4, 0.14, 0.015, "road_line")
    sp.box(68.0, 90.2, 0.44, 25.4, 0.14, 0.015, "road_line")
    sp.box(55.3, 73.5, 0.44, 0.14, 33.4, 0.015, "road_line")
    sp.box(80.7, 73.5, 0.44, 0.14, 33.4, 0.015, "road_line")
    sp.box(68.0, 73.5, 0.44, 25.4, 0.14, 0.015, "road_line")
    for i in range(24):
        a0, a1 = 2 * math.pi * i / 24, 2 * math.pi * (i + 1) / 24
        sp.bar((68.0 + 3.2 * math.cos(a0), 73.5 + 3.2 * math.sin(a0), 0.445),
               (68.0 + 3.2 * math.cos(a1), 73.5 + 3.2 * math.sin(a1), 0.445), 0.12, 0.02, "road_line")
    # Futsal goals at South & North ends (Y = 56.8 & 90.2)
    for gy, gdir in [(56.8, -1.0), (90.2, +1.0)]:
        sp.bar((66.5, gy, 0.43), (66.5, gy, 2.45), 0.10, 0.10, "road_line")
        sp.bar((69.5, gy, 0.43), (69.5, gy, 2.45), 0.10, 0.10, "road_line")
        sp.bar((66.5, gy, 2.45), (69.5, gy, 2.45), 0.10, 0.10, "road_line")
        sp.bar((66.5, gy, 2.45), (66.5, gy + gdir * 1.1, 0.43), 0.07, 0.07, "steel_truss")
        sp.bar((69.5, gy, 2.45), (69.5, gy + gdir * 1.1, 0.43), 0.07, 0.07, "steel_truss")

    # 4B. Multi-Purpose Sports Court (กีฬา อื่นๆ — X: 89..126, Y: 56..89)
    sp.box_bounds(89.0, 56.0, 0.25, 126.0, 89.0, 0.38, "court_red")
    sp.box_bounds(92.0, 59.0, 0.38, 123.0, 86.0, 0.42, "court_blue")
    # Court markings (basketball/volleyball court lines)
    sp.box(107.5, 59.2, 0.43, 30.6, 0.12, 0.015, "road_line")
    sp.box(107.5, 85.8, 0.43, 30.6, 0.12, 0.015, "road_line")
    sp.box(92.2, 72.5, 0.43, 0.12, 26.6, 0.015, "road_line")
    sp.box(122.8, 72.5, 0.43, 0.12, 26.6, 0.015, "road_line")
    sp.box(107.5, 72.5, 0.43, 0.12, 26.6, 0.015, "road_line")
    # Basketball backboards at East/West ends of court
    for bx, bdir in [(92.4, +1.0), (122.6, -1.0)]:
        sp.bar((bx - bdir * 0.8, 72.5, 0.40), (bx - bdir * 0.8, 72.5, 3.65), 0.14, 0.14, "steel_dark")
        sp.bar((bx - bdir * 0.8, 72.5, 3.55), (bx + bdir * 0.3, 72.5, 3.55), 0.12, 0.12, "steel_dark")
        sp.box(bx + bdir * 0.35, 72.5, 3.50, 0.08, 1.80, 1.15, "road_line")

    # 4C. Agricultural Permaculture Garden (พื้นที่เกษตรกรรม — X: 52..128, Y: 18..48)
    # Exact organic S-pinched Figure-8 pond + diagonal wooden footbridge matching user's diagram!
    sp.box_bounds(52.0, 18.0, 0.24, 128.0, 48.0, 0.30, "grass_dark")

    # Control points tracing the exact Figure-8 contour (counter-clockwise, matching uploaded diagram):
    # Left lobe slightly higher (Y ~ 26..42), deep bottom-left inward cove & top-right inward cove,
    # Right lobe slightly lower (Y ~ 22..39)
    ctrl_pts = [
        (60.5, 34.5),  # Far-left rounded nose
        (63.0, 40.5),  # Upper-left shoulder
        (72.5, 42.2),  # Top of left lobe
        (82.5, 39.8),  # Sweeping down toward diagonal waist
        (89.5, 34.8),  # Upper waist pinch
        (93.8, 32.8),  # Deep upper-right cove notch
        (97.5, 37.8),  # Rising into right lobe top
        (106.5, 39.8), # Top of right lobe
        (114.5, 37.2), # Upper-right shoulder
        (117.5, 30.8), # Far-right rounded nose
        (114.5, 24.5), # Lower-right shoulder
        (105.0, 22.0), # Bottom of right lobe
        (94.5, 24.2),  # Sweeping up toward diagonal waist
        (87.2, 29.5),  # Lower waist pinch
        (82.2, 31.8),  # Deep lower-left cove notch
        (78.5, 26.8),  # Dropping into left lobe bottom
        (69.5, 25.4),  # Bottom of left lobe
        (62.5, 28.5),  # Lower-left shoulder
    ]

    # Smooth closed Catmull-Rom spline interpolation (72 smooth points!)
    def catmull_closed(pts, sub=4):
        out = []
        n = len(pts)
        for i in range(n):
            p0 = pts[(i - 1) % n]
            p1 = pts[i]
            p2 = pts[(i + 1) % n]
            p3 = pts[(i + 2) % n]
            for s in range(sub):
                t = s / sub
                t2, t3 = t * t, t * t * t
                x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
                y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
                out.append((x, y))
        return out

    pond_pts = catmull_closed(ctrl_pts, sub=4)
    # Compute smooth outward-offset earthen rim around the pond contour (always following true local normals!)
    rim_pts = []
    np_len = len(pond_pts)
    for i in range(np_len):
        prev_p = pond_pts[(i - 1) % np_len]
        curr_p = pond_pts[i]
        next_p = pond_pts[(i + 1) % np_len]
        tx, ty = next_p[0] - prev_p[0], next_p[1] - prev_p[1]
        tl = math.hypot(tx, ty) or 1.0
        # Outward normal for CW/CCW polygon (pts are CW in XY so outward normal is (-ty, tx))
        nx, ny = -ty / tl, tx / tl
        rim_pts.append((curr_p[0] + nx * 0.95, curr_p[1] + ny * 0.95))

    # Note: ctrl_pts go clockwise in XY, so reverse for CCW prism_poly top face normal (+Z)
    sp.prism_poly(list(reversed(rim_pts)), 0.25, 0.33, "paddy_earth")
    sp.prism_poly(list(reversed(pond_pts)), 0.28, 0.38, "water")

    # Diagonal Wooden Footbridge spanning across the tilted narrow Figure-8 waist (matching diagram!)
    # Center (88.2, 32.0), rotated ~50 deg (SW -> NE across the pinched neck)
    br_cx, br_cy = 88.2, 32.0
    br_ang = math.radians(50.0)
    br_len, br_w = 9.2, 2.2
    sp.box(br_cx, br_cy, 0.49, br_len, br_w, 0.16, "wood_deck", rot_z=br_ang)
    # Bridge timber handrails & posts aligned along the diagonal bridge
    ca, sa = math.cos(br_ang), math.sin(br_ang)
    nx_b, ny_b = -sa, ca
    for side in (-1.0, 1.0):
        ox, oy = nx_b * (br_w * 0.45) * side, ny_b * (br_w * 0.45) * side
        p_a = (br_cx - ca * (br_len * 0.48) + ox, br_cy - sa * (br_len * 0.48) + oy, 1.30)
        p_b = (br_cx + ca * (br_len * 0.48) + ox, br_cy + sa * (br_len * 0.48) + oy, 1.30)
        sp.bar(p_a, p_b, 0.08, 0.08, "wood_dark")
        for k in range(5):
            u = -0.46 + 0.92 * (k / 4.0)
            px = br_cx + ca * (br_len * u) + ox
            py = br_cy + sa * (br_len * u) + oy
            sp.box(px, py, 0.89, 0.09, 0.09, 0.86, "wood_dark", rot_z=br_ang)

    # Raised organic agriculture / vegetable cultivation beds neatly flanking the Figure-8 pond (zero overlap!)
    for bx in (54.5, 57.5):
        for by in range(21, 45, 5):
            sp.box(bx, by, 0.42, 2.0, 3.6, 0.24, "soil_bed")
            sp.box(bx, by, 0.56, 1.5, 3.0, 0.14, "leaf_bright")
    for bx in (121.0, 124.2):
        for by in range(21, 45, 5):
            sp.box(bx, by, 0.42, 2.0, 3.6, 0.24, "soil_bed")
            sp.box(bx, by, 0.56, 1.5, 3.0, 0.14, "leaf_mid")

    sp.finish()

    # Landscape trees around Dormitories, Sports Courts & Agricultural Garden
    garden_trees = [
        (27.0, 25.0), (27.0, 36.0), (27.0, 44.5),  # Dorm courtyard trees
        (51.0, 22.0), (51.0, 42.0), (129.0, 22.0), (129.0, 42.0),
        (69.0, 20.5), (105.0, 44.8), (74.0, 45.2), (108.0, 19.8),
        (86.0, 62.0), (86.0, 82.0),  # Between Futsal & Multi-sport
    ]
    for idx, (tx, ty) in enumerate(garden_trees):
        s = rng.uniform(0.85, 1.15)
        tm = bio["tree_gold"] if idx % 4 == 0 else bio["tree_a"]
        place_instance(f"Zone2_Tree_{idx}", tm, (tx, ty, 0.25), (s, s, s), rng.uniform(0, 6.28), "08 Landscape")
