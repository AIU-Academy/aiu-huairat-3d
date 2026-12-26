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

            # Iconic Full-Height Double-Layer Staggered Natural Bamboo Screen Facade along both long sides (p.23-26!)
            dm.bamboo_screen(dx_c - 5.95, wy0 + 1.8, dx_c - 5.95, wy1 - 1.8, z1 + 0.10, z_top - 0.05, spacing=0.26, pole_r=0.042)
            dm.bamboo_screen(dx_c + 5.95, wy0 + 1.8, dx_c + 5.95, wy1 - 1.8, z1 + 0.10, z_top - 0.05, spacing=0.26, pole_r=0.042)

            # Tiered Japanese Hip-Gable Roof over each 31m wing (p.23!)
            ym = (wy0 + wy1) * 0.5
            dm.japanese_hip_roof(dx_c, ym, z_top, 14.2, 32.8, 2.15, ridge_ratio=0.72, axis="Y", curved_white_ridge=False)
            dm.japanese_gable_roof(dx_c, ym, z_top + 1.65, 8.2, 26.8, 2.05, axis="Y", curved_white_ridge=True, curve_lift=0.30)

        # Central OPEN WALK-THROUGH BREEZEWAY & STAIR LOBBY (Yellow Box on Master Plan 2!)
        # 1F (Y: 48.2..51.8) is completely OPEN to walk straight through between West 3F Dorm <-> Courtyard <-> East 2F Dorm <-> Walkway!
        for sx_p in (dx_c - 5.2, dx_c + 5.2):
            for sy_p in (48.5, 51.5):
                dm.box(sx_p, sy_p, (z1 + z_top) * 0.5, 0.34, 0.34, z_top - z1, "concrete_raw")
        # Open breezeway floor + upper floor slabs (2F..top) bridging across the portal
        dm.box_bounds(dx_c - 5.8, 48.2, z1 - 0.08, dx_c + 5.8, 51.8, z1 + 0.04, "concrete_light")
        for fl in range(1, floors):
            zf = z1 + fl * fh
            dm.box_bounds(dx_c - 5.5, 48.4, zf - 0.16, dx_c + 5.5, 51.6, zf + 0.10, "concrete_raw")
            # Glazed upper-floor connecting corridor windows on 2F/3F
            dm.window_bay(dx_c - 5.42, 50.0, zf + 1.60, 2.4, 1.75, axis="Y", panes=2, mat_glass="glass_warm")
            dm.window_bay(dx_c + 5.42, 50.0, zf + 1.60, 2.4, 1.75, axis="Y", panes=2, mat_glass="glass_warm")
        # Recessed double doorway frames on the 1F breezeway entry/exit portals
        for sx_d in (dx_c - 5.35, dx_c + 5.35):
            dm.box(sx_d, 50.0, z1 + 2.65, 0.14, 2.95, 0.12, "window_frame")
            dm.box(sx_d, 48.55, z1 + 1.35, 0.14, 0.10, 2.65, "window_frame")
            dm.box(sx_d, 51.45, z1 + 1.35, 0.14, 0.10, 2.65, "window_frame")
        dm.japanese_gable_roof(dx_c, 50.0, z_top + 0.25, 13.4, 5.4, 1.55, axis="Y", curved_white_ridge=False)

        dm.finish()

    # ── 2. SINGLE LONG LAUNDRY BUILDING (เรือนซักผ้า 1.9 — Red Box on Master Plan 2 + Photo!) ──
    # ONE continuous 8.0m × 22.0m building (X: 23.0..31.0, Y: 62.0..84.0) with bright modern open storefront,
    # interior rows of Washers & Dryers on both sides + folding tables down the middle!
    la = MeshBuilder("Laundry_Building", "05 Dormitories and Laundry", mats)
    # Central courtyard walkway & COVERED BREEZEWAY CONNECTOR linking 3F Dorm <-> 2F Dorm (Yellow Box!)
    la.box_bounds(17.8, 48.4, 0.25, 36.2, 51.6, 0.52, "concrete_light")
    for px_c in (20.5, 24.8, 29.2, 33.5):
        for py_c in (48.7, 51.3):
            la.box(px_c, py_c, 2.00, 0.20, 0.20, 2.95, "concrete_raw")
    la.japanese_gable_roof(27.0, 50.0, 3.45, 18.8, 3.6, 0.88, axis="X", curved_white_ridge=False)

    # Courtyard paved spine leading into Laundry Building
    la.box_bounds(22.5, 19.0, 0.25, 31.5, 86.0, 0.34, "concrete_light")

    # Single Long Laundry Building (X: 23.0..31.0, Y: 62.0..84.0 — length 22.0m, width 8.0m!)
    ly0, ly1 = 62.0, 84.0
    ly_mid = (ly0 + ly1) * 0.5
    la.box_bounds(22.6, ly0 - 0.4, 0.34, 31.4, ly1 + 0.4, 0.62, "concrete_dark")
    la.box_bounds(22.8, ly0, 0.60, 31.2, ly1, 0.68, "plaster_white")  # Bright tiled floor inside!
    # Perimeter structural columns + clean white plaster side walls with front & side open glazed bays
    for py_l in (62.2, 66.5, 70.8, 75.2, 79.5, 83.8):
        la.box(23.0, py_l, 2.35, 0.26, 0.26, 3.40, "plaster_white")
        la.box(31.0, py_l, 2.35, 0.26, 0.26, 3.40, "plaster_white")
    # Solid crisp plaster side backing walls (housing Washer & Dryer banks) + Rear wall
    la.box_bounds(22.9, 65.5, 0.66, 23.15, ly1, 4.05, "plaster_white")
    la.box_bounds(30.85, 65.5, 0.66, 31.1, ly1, 4.05, "plaster_white")
    la.box_bounds(22.9, ly1 - 0.22, 0.66, 31.1, ly1, 4.05, "plaster_white")
    # Front open modern storefront (Y = 62.0..65.5) with slim dark curved-style portal frame & glass
    la.box(27.0, ly0, 3.72, 8.2, 0.22, 0.65, "plaster_white")
    la.window_bay(27.0, ly0 + 0.04, 2.02, 7.6, 2.65, axis="X", panes=4, mat_glass="glass_warm")
    # Interior Details directly from user's uploaded Laundry photo:
    # Left wall = Bank of 10 Front-Load Washers; Right wall = Bank of 10 Stacked Dryers!
    for k in range(10):
        my = 67.2 + k * 1.55
        # Left bank (Washers)
        la.box(23.65, my, 1.24, 0.82, 0.86, 1.12, "laundry_machine")
        la.cyl(24.08, my, 1.00, 1.48, 0.24, 0.24, "laundry_drum", segs=10)
        # Right bank (Dryers)
        la.box(30.35, my, 1.55, 0.82, 0.86, 1.75, "laundry_machine")
        la.cyl(29.92, my, 1.10, 1.58, 0.24, 0.24, "laundry_drum", segs=10)
    # Central aisle folding tables (light wood tops + white steel legs per photo!)
    for ty in (67.5, 72.0, 76.5, 80.5):
        la.box(27.0, ty, 1.44, 1.65, 2.20, 0.08, "wood_fascia")
        for lx_o in (-0.70, 0.70):
            for ly_o in (-0.95, 0.95):
                la.box(27.0 + lx_o, ty + ly_o, 1.04, 0.07, 0.07, 0.76, "plaster_white")
    # Single continuous long Japanese gable/hip roof spanning the full 22m Laundry Building!
    la.japanese_hip_roof(27.0, ly_mid, 4.05, 10.6, 24.6, 1.85, ridge_ratio=0.72, axis="Y", mat_roof="roof_tile", mat_fascia="plaster_white", curved_white_ridge=True, curve_lift=0.22)
    la.finish()

    # ── 3. WATER STORAGE & CENTRAL WATER TOWER COMPLEX (1.6 — Green Box on Master Plan 2!) ──
    # Exact match to Master Plan 2 Green Box:
    # - Left 10m × 5m Water Tank House (X: 7.5..17.5, Y: 88.5..93.5)
    # - Center 4m × 4m Tall Elevated Water Tower (X: 25.0..29.0, Y: 88.5..92.5, height ~11.5m!)
    # - Right 10m × 5m Water Tank House (X: 36.5..46.5, Y: 88.5..93.5)
    wt = MeshBuilder("Water_Tank_Towers", "05 Dormitories and Laundry", mats)

    # Left & Right 10m × 5m Water Tank / Pump Houses (ถังน้ำ 10.00 × 5.00 ม.)
    for wx_c in (12.5, 41.5):
        wy_c = 91.0
        wt.box_bounds(wx_c - 5.1, wy_c - 2.6, 0.25, wx_c + 5.1, wy_c + 2.6, 0.62, "concrete_dark")
        # Perimeter concrete columns + low concrete wall + ventilated bamboo/slat upper screen
        for px_t in (wx_c - 4.8, wx_c - 1.6, wx_c + 1.6, wx_c + 4.8):
            for py_t in (wy_c - 2.3, wy_c + 2.3):
                wt.box(px_t, py_t, 2.35, 0.28, 0.28, 3.45, "concrete_raw")
        wt.box_bounds(wx_c - 4.9, wy_c - 2.4, 0.62, wx_c + 4.9, wy_c - 2.2, 1.65, "concrete_raw")
        wt.box_bounds(wx_c - 4.9, wy_c + 2.2, 0.62, wx_c + 4.9, wy_c + 2.4, 1.65, "concrete_raw")
        wt.box_bounds(wx_c - 4.9, wy_c - 2.4, 0.62, wx_c - 4.7, wy_c + 2.4, 3.85, "concrete_raw")
        wt.box_bounds(wx_c + 4.7, wy_c - 2.4, 0.62, wx_c + 4.9, wy_c + 2.4, 3.85, "concrete_raw")
        # 4 Large ground-level cylindrical water tanks inside each 10m × 5m house
        for tx in (wx_c - 3.3, wx_c - 1.1, wx_c + 1.1, wx_c + 3.3):
            wt.cyl(tx, wy_c, 0.62, 3.35, 0.92, 0.92, "water_tank", segs=14)
        # Clean hipped roof over each 10m × 5m tank house
        wt.japanese_hip_roof(wx_c, wy_c, 4.05, 11.4, 6.4, 1.45, ridge_ratio=0.58, axis="X", curved_white_ridge=False)

    # Center Tall 4.0m × 4.0m Elevated Water Tower (หอถังน้ำ 1.6 — X: 25.0..29.0, Y: 88.5..92.5!)
    tx_c, ty_c = 27.0, 90.5
    wt.box_bounds(tx_c - 2.3, ty_c - 2.3, 0.25, tx_c + 2.3, ty_c + 2.3, 0.72, "concrete_dark")
    # 4 Strong Reinforced-Concrete Columns rising to Z = 8.4m + intermediate horizontal tie beams at Z = 4.4m
    for sx in (-1.85, 1.85):
        for sy in (-1.85, 1.85):
            wt.box(tx_c + sx, ty_c + sy, 4.55, 0.36, 0.36, 7.70, "concrete_raw")
    for z_tie in (4.40, 8.25):
        wt.box_bounds(tx_c - 2.05, ty_c - 2.05, z_tie - 0.16, tx_c + 2.05, ty_c + 2.05, z_tie + 0.16, "concrete_raw")
    # Elevated Steel/Concrete Water Tank Drum sitting on top platform (Z = 8.4..11.4m)
    wt.cyl(tx_c, ty_c, 8.40, 11.35, 1.65, 1.65, "water_tank", segs=20)
    # Protective Japanese Pyramidal Roof Cap on top of central tower (Z = 11.4..13.2m)
    wt.japanese_hip_roof(tx_c, ty_c, 11.35, 5.4, 5.4, 1.65, ridge_ratio=0.0, mat_roof="roof_tile", curved_white_ridge=False)

    # Service connecting walkways linking Center 4×4 Water Tower to Left & Right 10×5 Tank Houses (per Green Box!)
    wt.box_bounds(17.5, 89.3, 0.25, 25.0, 91.7, 0.52, "concrete_light")
    wt.box_bounds(29.0, 89.3, 0.25, 36.5, 91.7, 0.52, "concrete_light")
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
