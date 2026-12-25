"""Zone 3: Central Academic Core — Drop-off Pavilion, Office (1.1), Standalone Bell Tower + MDB (1.4),
Classrooms A & B (1.2), 2-Story Chamfered Rear Skybridge & Walkways (1.8), T-Roof Central Restrooms (1.5).
Updated to match the exact as-built drone & construction structure!"""
import math
import random
from arch_utils import MeshBuilder, place_instance


def build_academic_core(mats, bio):
    cx = 172.0  # Exact symmetry axis of the central academic courtyard

    # ── 1. DROP-OFF PAVILION (ศาลา Drop-off — 151333_0_0.jpg & Screenshot 2569-06-26) ──
    dp = MeshBuilder("Dropoff_Pavilion", "03 Office and Bell Tower", mats)
    dp.box_bounds(166.0, 17.5, 0.25, 178.0, 24.5, 0.58, "concrete_raw")
    dp.box_bounds(166.3, 17.8, 0.56, 177.7, 24.2, 0.64, "wood_deck")
    dp.stairs(cx, 16.9, 0.30, 0.62, 5.2, 1.1, direction="+Y", mat="concrete_light")
    for px in (166.4, 169.8, 174.2, 177.6):
        for py in (17.9, 21.0, 24.1):
            if py == 21.0 and px in (169.8, 174.2):
                continue
            dp.box(px, py, 2.05, 0.28, 0.28, 3.05, "concrete_raw")
    dp.japanese_hip_roof(cx, 21.0, 3.55, 14.2, 8.2, 1.35, ridge_ratio=0.52, axis="X", curved_white_ridge=False)
    dp.japanese_gable_roof(cx, 21.0, 4.35, 8.4, 5.6, 1.75, axis="X", curved_white_ridge=True, curve_lift=0.30)

    # Covered connector bridge from Drop-off Pavilion to Office Lobby (Y: 24.5..35.0)
    dp.box_bounds(cx - 2.6, 24.5, 0.25, cx + 2.6, 35.0, 0.65, "concrete_raw")
    dp.box_bounds(cx - 2.4, 24.5, 0.63, cx + 2.4, 35.0, 0.70, "wood_deck")
    for py in (26.5, 29.5, 32.5):
        for s in (-1.0, 1.0):
            dp.box(cx + s * 2.35, py, 2.05, 0.24, 0.24, 2.85, "concrete_raw")
    dp.japanese_gable_roof(cx, 29.75, 3.45, 6.2, 11.2, 1.25, axis="Y", curved_white_ridge=False)
    dp.finish()

    # ── 2. OFFICE BUILDING (1.1) — Cleanly separated from the Standalone Bell Tower behind it! ──
    off = MeshBuilder("Office_Building", "03 Office and Bell Tower", mats)

    # Footprint: Central core X: 164.5..179.5, Side Wings X: 158.5..164.5 & 179.5..185.5 (27m total)
    # Depth: Y: 35.0..57.5 (22.5m deep — leaves clean gap before standalone Bell Tower at Y=60.5..64.7!)
    z0 = 0.25
    z1 = 0.85
    z2 = 4.35
    z3 = 7.75

    off.box_bounds(158.0, 34.6, z0, 186.0, 57.9, z1, "concrete_dark")
    # Side exterior timber veranda decks & stilt columns supporting the cantilevered 2F Office wings
    # (Exact match to Screenshot 2569-06-26: 2F floor beam & timber wall rest directly ON TOP of these columns!)
    for side in (-1.0, 1.0):
        vx0 = 156.2 if side < 0 else 185.5
        vx1 = 158.5 if side < 0 else 187.8
        col_x = 156.45 if side < 0 else 187.55
        off.box_bounds(vx0, 37.0, z1 - 0.14, vx1, 55.6, z1, "wood_deck")
        for py in (37.2, 41.8, 46.4, 51.0, 55.4):
            off.box(col_x, py, (z0 + z2) * 0.5, 0.28, 0.28, z2 - z0, "concrete_raw")
        # Horizontal exposed-concrete tie beam along the top of the veranda columns supporting 2F!
        off.box_bounds(col_x - 0.16, 37.0, z2 - 0.28, col_x + 0.16, 55.6, z2 + 0.20, "concrete_raw")

    # Ground Floor (1F): Exposed Raw Grey Concrete (ปูนเปลือยสีเทา)
    for side in (-1.0, 1.0):
        wx0 = 158.5 if side < 0 else 179.5
        wx1 = 164.5 if side < 0 else 185.5
        off.box_bounds(wx0, 37.0, z1, wx1, 55.5, z2, "concrete_raw")
        fx = wx0 - 0.04 if side < 0 else wx1 + 0.04
        for py in (39.8, 43.6, 47.4, 51.2, 54.0):
            off.window_bay(fx, py, z1 + 1.65, 2.5, 1.95, axis="Y", panes=2)
        off.window_bay((wx0 + wx1) * 0.5, 36.96, z1 + 1.65, 3.6, 1.95, axis="X", panes=3)

    # Central Office Block (1F): Front lobby + Zen Courtyard + Rear wall
    off.box_bounds(164.5, 35.0, z1, 168.5, 39.2, z2, "concrete_raw")
    off.box_bounds(175.5, 35.0, z1, 179.5, 39.2, z2, "concrete_raw")
    off.window_bay(cx, 35.15, z1 + 1.70, 6.6, 2.65, axis="X", panes=4, mat_glass="glass_warm")
    off.bamboo_screen(161.2, 34.7, 168.0, 34.7, z1, z2 + 0.15, spacing=0.22)
    off.bamboo_screen(176.0, 34.7, 182.8, 34.7, z1, z2 + 0.15, spacing=0.22)
    off.box_bounds(165.0, 39.5, z1, 179.0, 53.5, z1 + 0.08, "zen_gravel")
    off.stairs(cx, 42.0, z1, z2, 2.8, 4.0, direction="+Y", mat="wood_med")
    # Rear 1F Office wall with WIDE DOUBLE GLASS DOOR leading straight to Bell Tower & 2F Restrooms!
    # Left & right concrete piers flanking 3.0m rear entrance doorway (X: 170.5..173.5)
    off.box_bounds(164.5, 53.5, z1, 170.5, 57.5, z2, "concrete_raw")
    off.box_bounds(173.5, 53.5, z1, 179.5, 57.5, z2, "concrete_raw")
    off.box_bounds(170.5, 53.5, z1 + 2.55, 173.5, 57.5, z2, "concrete_raw")  # Header lintel above rear door
    # Dark-framed double glass rear entrance door + threshold step
    off.box(cx, 57.42, z1 + 1.25, 2.85, 0.12, 2.48, "glass_warm")
    off.box(cx, 57.44, z1 + 2.50, 3.00, 0.16, 0.10, "window_frame")
    for dx_d in (-1.45, 0.0, 1.45):
        off.box(cx + dx_d, 57.44, z1 + 1.25, 0.08, 0.16, 2.50, "window_frame")
    for dx_h in (-0.16, 0.16):
        off.box(cx + dx_h, 57.54, z1 + 1.15, 0.04, 0.08, 0.55, "steel_truss")  # Door handles
    off.stairs(cx, 58.15, 0.45, z1, 3.2, 1.1, direction="-Y", mat="concrete_light")

    # 2nd-floor concrete slab extends cleanly out to rest directly on top of both veranda column rows (X: 156.2..187.8)!
    off.box_bounds(156.2, 34.8, z2 - 0.18, 187.8, 57.7, z2 + 0.22, "concrete_raw")

    # Upper Floor (2F): Dark Brown Horizontal Timber Plank Cladding cantilevered directly onto the veranda columns!
    for side in (-1.0, 1.0):
        wx0 = 156.3 if side < 0 else 179.5
        wx1 = 164.5 if side < 0 else 187.7
        off.box_bounds(wx0, 36.6, z2 + 0.20, wx1, 56.2, z3, "wood_dark")
        fx = wx0 - 0.04 if side < 0 else wx1 + 0.04
        for py in (39.2, 43.0, 46.8, 50.6, 54.0):
            off.window_bay(fx, py, z2 + 1.85, 2.7, 1.75, axis="Y", panes=2)
        for rz in range(7):
            off.box((wx0 + wx1) * 0.5, 36.55, z2 + 0.55 + rz * 0.42, 8.0, 0.06, 0.06, "wood_med")

    off.box_bounds(164.5, 37.5, z2 + 0.20, 179.5, 57.2, z3 + 0.45, "wood_dark")
    off.box_bounds(167.2, 35.6, z2 + 0.20, 176.8, 37.8, z2 + 2.85, "wood_dark")
    off.window_bay(cx, 35.55, z2 + 1.65, 8.8, 1.85, axis="X", panes=6, mat_glass="glass_warm")
    for side in (-1.0, 1.0):
        off.japanese_gable_roof(cx + side * 6.8, 35.0, z2 + 1.9, 4.4, 3.6, 0.95, axis="X", curved_white_ridge=False)

    # Multi-Tiered Japanese Curved-Ridge Roofs on Office (wider wing roofs covering cantilevered 2F!)
    for side in (-1.0, 1.0):
        wx = 160.4 if side < 0 else 183.6
        off.japanese_hip_roof(wx, 46.4, z3, 12.2, 22.4, 2.55, ridge_ratio=0.58, axis="Y", curved_white_ridge=False)
        off.japanese_gable_roof(wx, 46.4, z3 + 1.85, 6.0, 16.0, 2.30, axis="Y", curved_white_ridge=True, curve_lift=0.35)

    off.japanese_hip_roof(cx, 46.8, z3 + 0.35, 18.6, 21.4, 2.30, ridge_ratio=0.60, axis="X", curved_white_ridge=True, curve_lift=0.28)
    off.japanese_hip_roof(cx, 37.6, z2 + 2.85, 12.2, 5.2, 1.35, ridge_ratio=0.45, axis="X", curved_white_ridge=False)
    off.box_bounds(166.8, 42.2, z3 + 2.40, 177.2, 51.2, z3 + 3.60, "concrete_light")
    for i in range(13):
        lx = 167.4 + i * 0.76
        off.box(lx, 42.16, z3 + 3.00, 0.42, 0.12, 0.68, "window_frame")
    off.japanese_gable_roof(cx, 46.8, z3 + 3.50, 13.8, 10.2, 2.10, axis="X", curved_white_ridge=True, curve_lift=0.36)

    off.finish()

    # ── 3. STANDALONE BELL TOWER + MDB ROOM (1.4 — Exact As-Built Construction Structure!) ──
    # Positioned freestanding in front of the 2-story chamfered rear skybridge (X=172.0, Y=62.4, 4.2m × 4.2m),
    # matching the uploaded drone photos & S (2).jpg / S (3).jpg!
    bt = MeshBuilder("BellTower_MDB_Standalone", "03 Office and Bell Tower", mats)
    bx, by = cx, 62.4
    half_b = 2.10  # 4.2m × 4.2m concrete frame
    tz0, tz1, tz2, tz3 = 0.25, 0.75, 4.35, 7.95

    # Ground concrete plinth
    bt.box_bounds(bx - half_b - 0.25, by - half_b - 0.25, tz0, bx + half_b + 0.25, by + half_b + 0.25, tz1, "concrete_dark")

    # 1F (Z = 0.75..4.35): Open 4-column exposed-concrete ground pavilion portal under Bell Tower
    # (Exact match to uploaded site photos media_1798207480973 & media_1798207585887!)
    bt.box_bounds(bx - half_b, by - half_b, tz1 - 0.04, bx + half_b, by + half_b, tz1 + 0.06, "concrete_light")

    # 4 Strong Corner Exposed-Concrete Columns rising full 2 stories (Z = 0.75..7.95)
    for sx in (-half_b + 0.20, half_b - 0.20):
        for sy in (-half_b + 0.20, half_b - 0.20):
            bt.box(bx + sx, by + sy, (tz1 + tz3) * 0.5, 0.40, 0.40, tz3 - tz1, "concrete_raw")

    # 2F Floor Slab (Z = 4.35) & 2F Roof Slab / Perimeter Ring Beams (Z = 7.95, open 2F gallery bay!)
    bt.box_bounds(bx - half_b - 0.08, by - half_b - 0.08, tz2 - 0.22, bx + half_b + 0.08, by + half_b + 0.08, tz2 + 0.16, "concrete_raw")
    bt.box_bounds(bx - half_b - 0.08, by - half_b - 0.08, tz3 - 0.26, bx + half_b + 0.08, by + half_b + 0.08, tz3 + 0.18, "concrete_raw")
    # Protective railing on 3 open sides of 2F tower gallery (rear +Y opens directly onto the 2F connector bridge!)
    bt.box(bx, by - half_b + 0.12, tz2 + 0.95, 3.8, 0.08, 0.08, "steel_dark")
    bt.box(bx - half_b + 0.12, by, tz2 + 0.95, 0.08, 3.8, 0.08, "steel_dark")
    bt.box(bx + half_b - 0.12, by, tz2 + 0.95, 0.08, 3.8, 0.08, "steel_dark")
    # Vertical balusters
    for k in range(-4, 5):
        bt.box(bx + k * 0.42, by - half_b + 0.12, tz2 + 0.55, 0.05, 0.05, 0.80, "steel_dark")
        bt.box(bx - half_b + 0.12, by + k * 0.42, tz2 + 0.55, 0.05, 0.05, 0.80, "steel_dark")
        bt.box(bx + half_b - 0.12, by + k * 0.42, tz2 + 0.55, 0.05, 0.05, 0.80, "steel_dark")

    # 2-Story Concrete Connector Bridge linking Standalone Bell Tower (+Y = 64.5) to Chamfered Rear Skybridge (Y = 67.6)!
    bt.box_bounds(bx - 1.95, 64.4, tz0, bx + 1.95, 67.8, tz1, "concrete_light")
    bt.box_bounds(bx - 1.95, 64.4, tz2 - 0.20, bx + 1.95, 67.8, tz2 + 0.14, "concrete_raw")
    for sx in (-1.75, 1.75):
        bt.box(bx + sx, 66.0, (tz1 + tz3) * 0.5, 0.30, 0.30, tz3 - tz1, "concrete_raw")
        bt.box(bx + sx, 66.0, tz2 + 0.95, 0.08, 3.3, 0.08, "steel_dark")
    # Pitched roof over the 2F connector bridge linking cleanly into the rear skybridge roof
    bt.japanese_gable_roof(bx, 66.0, tz3 + 0.15, 4.6, 3.8, 1.15, axis="Y", curved_white_ridge=False)

    # Covered ground-level walkway connecting Office rear double door (Y=57.5) cleanly to Bell Tower portal (Y=60.3)
    bt.box_bounds(bx - 1.95, 57.5, tz0, bx + 1.95, 60.4, tz1 - 0.10, "concrete_light")
    bt.japanese_gable_roof(bx, 59.0, 3.45, 4.4, 3.2, 0.78, axis="Y", curved_white_ridge=False)

    # 2F -> 3F Accessible Steep Steel/Timber Staircase inside the 2F Tower Gallery (climbing up through 3F floor hatch!)
    for i in range(12):
        t = (i + 0.5) / 12.0
        st_y = by + 1.25 - t * 2.15
        st_z = tz2 + 0.16 + t * (tz3 - tz2)
        bt.box(bx + 1.15, st_y, st_z, 0.95, 0.24, 0.06, "wood_med")
    bt.bar((bx + 0.68, by + 1.25, tz2 + 0.25), (bx + 0.68, by - 0.90, tz3 + 0.25), 0.06, 0.14, "steel_dark")
    bt.bar((bx + 1.62, by + 1.25, tz2 + 0.25), (bx + 1.62, by - 0.90, tz3 + 0.25), 0.06, 0.14, "steel_dark")
    bt.bar((bx + 0.68, by + 1.25, tz2 + 1.15), (bx + 0.68, by - 0.90, tz3 + 1.15), 0.05, 0.05, "steel_dark")

    # 3F & 4F TALL ACCESSIBLE KAWAGOE BELL TOWER ABOVE 2F CONCRETE SLAB (Z = 8.13..22.2m!!):
    # Tall tapered timber shaft (4.8m) + Flared skirt eaves + Tall 4F Open Belfry Ringing Platform (3.8m headroom!)
    # with internal access stair/ladder up to the 4F ringing deck, hanging bronze bell & suspended wooden striking log!
    bz0 = tz3 + 0.18  # Starts right on top of the 2F concrete slab at Z = 8.13m
    shaft_h = 4.80    # Taller, majestic silhouette rising clearly above the entire campus!
    n_tiers = 11
    dh = shaft_h / n_tiers
    for i in range(n_tiers):
        t = i / (n_tiers - 1)
        w = 3.80 - 0.72 * t
        bt.box(bx, by, bz0 + (i + 0.5) * dh, w, w, dh + 0.02, "wood_dark")
        bt.box(bx, by, bz0 + i * dh + 0.05, w + 0.07, w + 0.07, 0.06, "wood_med")
    # Small ventilated timber window slits on 3F stairwell shaft
    for sy_w in (-1.68, 1.68):
        bt.window_bay(bx, by + sy_w, bz0 + 2.4, 0.95, 1.35, axis="X", panes=2)

    # Intermediate flared skirt roof eaves (Z = 12.93m)
    bz_mid = bz0 + shaft_h
    bt.japanese_hip_roof(bx, by, bz_mid, 5.9, 5.9, 1.15, ridge_ratio=0.0, mat_roof="roof_tile", curved_white_ridge=False)

    # 4F OPEN BELFRY & RINGING PLATFORM (Z = 13.05..16.85m — full 3.8m headroom so people can climb up & strike the bell!)
    # Timber ringing floor deck + perimeter safety railing + internal ladder emerging from 3F floor hatch!
    bt.box_bounds(bx - 1.55, by - 1.55, bz_mid - 0.06, bx + 1.55, by + 1.55, bz_mid + 0.14, "wood_deck")
    # Access ladder rising from 3F hatch up to 4F ringing deck with safety handrails
    for sx_l in (bx + 0.75, bx + 1.25):
        bt.bar((sx_l, by + 0.85, bz_mid - 1.2), (sx_l, by + 0.85, bz_mid + 1.10), 0.06, 0.06, "steel_dark")
    for k in range(5):
        bt.bar((bx + 0.75, by + 0.85, bz_mid + 0.18 + k * 0.22), (bx + 1.25, by + 0.85, bz_mid + 0.18 + k * 0.22), 0.04, 0.04, "steel_dark")

    bz_top = bz_mid + 3.85  # Z ≈ 16.78m (generous open belfry headroom!)
    for sx in (-1.34, 1.34):
        for sy in (-1.34, 1.34):
            bt.box(bx + sx, by + sy, bz_mid + 1.92, 0.26, 0.26, 3.85, "wood_dark")
    # 4F Perimeter Timber & Steel Safety Balustrade (height 1.05m for safe bell-ringing platform!)
    for sy in (-1.36, 1.36):
        bt.box(bx, by + sy, bz_mid + 1.05, 2.90, 0.12, 0.10, "wood_med")
        bt.box(bx, by + sy, bz_mid + 0.55, 2.90, 0.10, 0.78, "wood_dark")
    for sx in (-1.36, 1.36):
        bt.box(bx + sx, by, bz_mid + 1.05, 0.12, 2.90, 0.10, "wood_med")
        bt.box(bx + sx, by, bz_mid + 0.55, 0.10, 2.90, 0.78, "wood_dark")

    # Heavy Overhead Timber Bell Beam + Cast Antique Bronze Temple Bell (ระฆังทองเหลือง)
    bt.bar((bx - 1.45, by, bz_top - 0.35), (bx + 1.45, by, bz_top - 0.35), 0.24, 0.28, "wood_dark")
    bt.cyl(bx, by, bz_top - 0.65, bz_top - 0.35, 0.14, 0.14, "bronze_bell", segs=10)
    bt.cyl(bx, by, bz_top - 2.05, bz_top - 0.65, 0.66, 0.42, "bronze_bell", segs=20)
    bt.cyl(bx, by, bz_top - 2.22, bz_top - 2.05, 0.72, 0.66, "bronze_bell", segs=20)

    # Suspended Wooden Bell-Striking Beam (ไม้กระทุ้งตีระฆัง / Shumoku) hanging beside the bell!
    strike_z = bz_top - 1.85
    bt.bar((bx - 1.25, by - 0.55, strike_z), (bx - 0.68, by - 0.12, strike_z), 0.16, 0.16, "wood_fascia")
    bt.bar((bx - 1.12, by - 0.45, strike_z), (bx - 1.12, by - 0.45, bz_top - 0.35), 0.03, 0.03, "steel_truss")
    bt.bar((bx - 0.80, by - 0.22, strike_z), (bx - 0.80, by - 0.22, bz_top - 0.35), 0.03, 0.03, "steel_truss")

    # Grand Sweeping Japanese Pyramidal Roof + Tall Finial Spire (peaking Z ≈ 22.0m!!)
    bt.japanese_hip_roof(bx, by, bz_top - 0.10, 6.8, 6.8, 2.55, ridge_ratio=0.0, mat_roof="roof_tile", mat_ridge="roof_ridge_white", curved_white_ridge=True)
    bt.cyl(bx, by, bz_top + 2.35, bz_top + 3.15, 0.46, 0.13, "roof_ridge_white", segs=12)
    bt.cyl(bx, by, bz_top + 3.15, bz_top + 4.75, 0.07, 0.015, "steel_truss", segs=8)

    bt.finish()

    # ── 4. CLASSROOM BUILDINGS A (Left/South) & B (Right/North) (1.2) ────────
    for label, bx_center, inner_dir in [("Classroom_A_South", 140.0, +1.0), ("Classroom_B_North", 204.0, -1.0)]:
        cb = MeshBuilder(label, "04 Classroom Buildings", mats)
        if inner_dir > 0:
            room_x0, room_x1 = bx_center - 5.0, bx_center + 3.0
            corr_x0, corr_x1 = bx_center + 3.0, bx_center + 5.0
            outer_x, inner_x = room_x0, corr_x1
        else:
            corr_x0, corr_x1 = bx_center - 5.0, bx_center - 3.0
            room_x0, room_x1 = bx_center - 3.0, bx_center + 5.0
            outer_x, inner_x = room_x1, corr_x0

        y_min, y_max = 25.5, 74.5
        y_mid = 50.0
        cz0, cz1, cz2, cz3 = 0.25, 0.75, 4.35, 7.95

        cb.box_bounds(bx_center - 5.2, y_min - 3.5, cz0, bx_center + 5.2, y_max + 3.5, cz1, "concrete_dark")

        # 1F: Exposed Raw Grey Concrete + 7m Central Open Breezeway
        for wy0, wy1 in [(25.5, 46.5), (53.5, 74.5)]:
            cb.box_bounds(room_x0, wy0, cz1, room_x1, wy1, cz2, "concrete_raw")
            for k in range(6):
                py = wy0 + 1.75 + k * 3.5
                cb.window_bay(outer_x - 0.03 * inner_dir, py, cz1 + 1.85, 2.4, 1.75, axis="Y", panes=2)
                cb.window_bay(room_x1 + 0.03 if inner_dir > 0 else room_x0 - 0.03, py, cz1 + 1.85, 2.2, 1.75, axis="Y", panes=2)
        for k in range(15):
            py = 25.5 + k * 3.5
            cb.box(inner_x - 0.16 * inner_dir, py, (cz1 + cz2) * 0.5, 0.28, 0.28, cz2 - cz1, "concrete_raw")
            if 46.0 < py < 54.0:
                cb.box(outer_x + 0.16 * inner_dir, py, (cz1 + cz2) * 0.5, 0.28, 0.28, cz2 - cz1, "concrete_raw")

        cb.box_bounds(bx_center - 5.1, y_min - 0.1, cz2 - 0.18, bx_center + 5.1, y_max + 0.1, cz2 + 0.18, "concrete_raw")

        # 2F: Dark Brown Wood-Plank Walls + Inner Corridor Gallery
        cb.box_bounds(room_x0, y_min, cz2 + 0.18, room_x1, y_max, cz3, "wood_dark")
        for k in range(14):
            py = y_min + 1.75 + k * 3.5
            cb.window_bay(outer_x - 0.03 * inner_dir, py, cz2 + 1.85, 2.4, 1.70, axis="Y", panes=2)
            cb.window_bay(room_x1 + 0.03 if inner_dir > 0 else room_x0 - 0.03, py, cz2 + 1.85, 2.2, 1.70, axis="Y", panes=2)
        cb.box(inner_x - 0.12 * inner_dir, y_mid, cz2 + 1.05, 0.10, y_max - y_min, 0.12, "wood_dark")
        cb.box(inner_x - 0.12 * inner_dir, y_mid, cz2 + 0.62, 0.08, y_max - y_min, 0.65, "wood_med")
        for k in range(15):
            py = y_min + k * 3.5
            cb.box(inner_x - 0.16 * inner_dir, py, (cz2 + cz3) * 0.5, 0.24, 0.24, cz3 - cz2, "wood_dark")

        # End U-Shaped (2-Flight Dog-Leg) Staircases per Blueprint p.17-18!
        # Lower flight climbs outward from inner corridor (1F Z=0.75) to mid-landing (Z=2.55);
        # Upper flight turns 180° and climbs back inward to 2F corridor landing (Z=4.35)!
        for sy_end, s_dir in [(y_min - 1.75, -1.0), (y_max + 1.75, +1.0)]:
            z_mid = (cz1 + cz2) * 0.5  # Z = 2.55m mid-landing
            # Determine inner (corridor side) vs outer X for Classroom A (+1) and Classroom B (-1)
            out_x = bx_center - 3.6 * inner_dir
            in_x = bx_center + 3.6 * inner_dir
            # Mid-landing concrete slab on the outer side (width 2.0m along X, 3.2m along Y)
            cb.box_bounds(min(out_x - 0.6 * inner_dir, out_x + 1.6 * inner_dir), sy_end - 1.55, z_mid - 0.18,
                          max(out_x - 0.6 * inner_dir, out_x + 1.6 * inner_dir), sy_end + 1.55, z_mid, "concrete_raw")
            # 2F top landing slab joining cleanly into the 2F inner corridor!
            cb.box_bounds(min(in_x - 1.6 * inner_dir, in_x + 1.4 * inner_dir), sy_end - 1.55, cz2 - 0.18,
                          max(in_x - 1.6 * inner_dir, in_x + 1.4 * inner_dir), sy_end + 1.55, cz2 + 0.16, "concrete_raw")
            # Flight 1 (1F -> mid-landing, positioned on the side closest to the building)
            f1_y = sy_end - s_dir * 0.72
            f2_y = sy_end + s_dir * 0.72
            f1_dir = "-X" if inner_dir > 0 else "+X"
            f2_dir = "+X" if inner_dir > 0 else "-X"
            # Step-by-step clean concrete flights (sloped soffit thickness, NOT solid giant wedge!)
            n_st = 10
            run_x = 4.0
            sx_start = bx_center + 1.9 * inner_dir  # corridor side
            sx_end = bx_center - 2.1 * inner_dir    # outer mid-landing side
            for i in range(n_st):
                t0 = i / n_st
                t1 = (i + 1) / n_st
                # Flight 1: climbs from sx_start -> sx_end (cz1 -> z_mid)
                xa = sx_start + (sx_end - sx_start) * t0
                xb = sx_start + (sx_end - sx_start) * t1
                za = cz1 + (z_mid - cz1) * t1
                cb.box_bounds(min(xa, xb), f1_y - 0.68, max(cz1, za - 0.34), max(xa, xb), f1_y + 0.68, za, "concrete_light")
                # Flight 2: climbs back from sx_end -> sx_start (z_mid -> cz2)
                xc = sx_end + (sx_start - sx_end) * t0
                xd = sx_end + (sx_start - sx_end) * t1
                zc = z_mid + (cz2 - z_mid) * t1
                cb.box_bounds(min(xc, xd), f2_y - 0.68, max(z_mid - 0.2, zc - 0.34), max(xc, xd), f2_y + 0.68, zc, "concrete_light")
            # Sloped dark steel handrails along both flights + 2F landing guardrail
            cb.bar((sx_start, f1_y, cz1 + 0.92), (sx_end, f1_y, z_mid + 0.92), 0.06, 0.06, "steel_dark")
            cb.bar((sx_end, f2_y, z_mid + 0.92), (sx_start, f2_y, cz2 + 0.92), 0.06, 0.06, "steel_dark")
            # 2F protective balustrade around stair opening
            cb.box(bx_center, sy_end + s_dir * 1.48, cz2 + 0.95, 7.2, 0.08, 0.08, "wood_dark")
            cb.box(bx_center, sy_end + s_dir * 1.48, cz2 + 0.55, 7.2, 0.06, 0.60, "wood_med")
            # 4 Full-height corner concrete columns supporting stair tower & roof cleanly
            for sx_c in (bx_center - 4.2, bx_center + 4.2):
                cb.box(sx_c, sy_end + s_dir * 1.55, (cz1 + cz3) * 0.5, 0.28, 0.28, cz3 - cz1, "concrete_raw")
            # Full-height vertical bamboo screen wrapping outer end of stair tower
            cb.bamboo_screen(bx_center - 4.1, sy_end + s_dir * 1.65, bx_center + 4.1, sy_end + s_dir * 1.65, cz2 - 0.1, cz3 + 0.05, spacing=0.20)
            # Clean hipped roof joining seamlessly into the main building facade
            cb.japanese_hip_roof(bx_center, sy_end, cz3 - 0.35, 10.2, 5.2, 1.55, ridge_ratio=0.38, axis="X", curved_white_ridge=False)

        cb.japanese_hip_roof(bx_center, y_mid, cz3, 12.6, 51.8, 2.15, ridge_ratio=0.78, axis="Y", curved_white_ridge=False)
        cb.japanese_gable_roof(bx_center, y_mid, cz3 + 1.65, 6.8, 45.0, 2.10, axis="Y", curved_white_ridge=True, curve_lift=0.32)
        cb.finish()

    # ── 5. COVERED WALKWAYS & 2-STORY CHAMFERED REAR SKYBRIDGE (ทางเดินเชื่อม 1.8) ──
    wk = MeshBuilder("Covered_Walkways", "04 Classroom Buildings", mats)

    def covered_walk_1f(x0, y0, x1, y1, width=2.4, axis="X"):
        cx_w, cy_w = (x0 + x1) * 0.5, (y0 + y1) * 0.5
        L = abs(x1 - x0) if axis == "X" else abs(y1 - y0)
        wx = L if axis == "X" else width
        wy = width if axis == "X" else L
        wk.box(cx_w, cy_w, 0.42, wx, wy, 0.34, "concrete_light")
        n_bays = max(2, int(L / 4.2))
        for i in range(n_bays + 1):
            t = i / n_bays
            px = x0 + (x1 - x0) * t
            py = y0 + (y1 - y0) * t
            for s in (-1.0, 1.0):
                if axis == "X":
                    wk.box(px, cy_w + s * (width * 0.44), 1.92, 0.18, 0.18, 2.75, "concrete_raw")
                else:
                    wk.box(cx_w + s * (width * 0.44), py, 1.92, 0.18, 0.18, 2.75, "concrete_raw")
        wk.japanese_gable_roof(cx_w, cy_w, 3.28, wx + 0.6, wy + 0.6, 0.85, axis=axis, curved_white_ridge=False)

    def skybridge_2f_segment(p0, p1, width=2.8):
        """2-story covered concrete skybridge segment matching the as-built drone photos & S (2)/S (3).jpg!"""
        x0, y0 = p0
        x1, y1 = p1
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        ang = math.atan2(dy, dx)
        mx, my = (x0 + x1) * 0.5, (y0 + y1) * 0.5
        nx, ny = -dy / L, dx / L  # Unit normal

        # 1F Ground Walk Slab + 2F Bridge Deck Slab + 2F Handrails
        wk.box(mx, my, 0.48, L + 0.4, width, 0.46, "concrete_light", rot_z=ang)
        wk.box(mx, my, 4.30, L + 0.4, width, 0.32, "concrete_raw", rot_z=ang)
        # 2F Side Balustrades (dark timber/steel)
        for side in (-1.0, 1.0):
            ox, oy = nx * (width * 0.46) * side, ny * (width * 0.46) * side
            wk.box(mx + ox, my + oy, 5.28, L, 0.08, 0.10, "wood_dark", rot_z=ang)
            wk.box(mx + ox, my + oy, 4.86, L, 0.06, 0.62, "wood_med", rot_z=ang)

        # Two-story reinforced concrete columns along both sides every ~3.5m
        n_bays = max(1, int(round(L / 3.6)))
        for i in range(n_bays + 1):
            t = i / n_bays
            px = x0 + dx * t
            py = y0 + dy * t
            for side in (-1.0, 1.0):
                ox, oy = nx * (width * 0.44) * side, ny * (width * 0.44) * side
                wk.box(px + ox, py + oy, 4.20, 0.26, 0.26, 7.50, "concrete_raw", rot_z=ang)

        # Continuous Pitched Japanese Gable Roof at 2F Eave Height (Z = 7.95, ridge Z = 9.05!)
        hw = (width + 1.0) * 0.5
        z_eave = 7.95
        z_ridge = 9.05
        # Corner & ridge points along oriented segment (slight overhang to seal chamfered joints)
        ux, uy = dx / L, dy / L
        ax0, ay0 = x0 - ux * 0.45, y0 - uy * 0.45
        ax1, ay1 = x1 + ux * 0.45, y1 + uy * 0.45
        s0 = (ax0 - nx * hw, ay0 - ny * hw, z_eave)
        s1 = (ax1 - nx * hw, ay1 - ny * hw, z_eave)
        n0 = (ax0 + nx * hw, ay0 + ny * hw, z_eave)
        n1 = (ax1 + nx * hw, ay1 + ny * hw, z_eave)
        r0 = (ax0, ay0, z_ridge)
        r1 = (ax1, ay1, z_ridge)
        wk.quad(s0, s1, r1, r0, "roof_tile")
        wk.quad(n1, n0, r0, r1, "roof_tile")
        # Soffit ceiling
        wk.quad((r0[0], r0[1], z_ridge - 0.12), (r1[0], r1[1], z_ridge - 0.12),
                (s1[0], s1[1], z_eave - 0.12), (s0[0], s0[1], z_eave - 0.12), "wood_dark")
        wk.quad((n0[0], n0[1], z_eave - 0.12), (n1[0], n1[1], z_eave - 0.12),
                (r1[0], r1[1], z_ridge - 0.12), (r0[0], r0[1], z_ridge - 0.12), "wood_dark")
        # Pale-wood eaves fascia & ridge cap
        wk.bar(s0, s1, 0.12, 0.16, "wood_fascia")
        wk.bar(n0, n1, 0.12, 0.16, "wood_fascia")
        wk.bar(r0, r1, 0.16, 0.18, "roof_tile_alt")

    # 2-STORY CHAMFERED REAR SKYBRIDGE (Exact geometry from uploaded drone photos!)
    # Classroom A (145, 71.2) -> (158.0, 71.2) -> 45° angle -> (161.6, 67.6) -> (182.4, 67.6) -> 45° -> (186.0, 71.2) -> Classroom B (199, 71.2)
    skybridge_pts = [
        (145.0, 71.2),
        (158.0, 71.2),
        (161.6, 67.6),
        (182.4, 67.6),
        (186.0, 71.2),
        (199.0, 71.2),
    ]
    for i in range(len(skybridge_pts) - 1):
        skybridge_2f_segment(skybridge_pts[i], skybridge_pts[i + 1], width=2.8)

    # Short 2-STORY covered bridge connecting rear skybridge center (Y=68.5) back into 2-Story Central Restrooms (Y=74.5)
    skybridge_2f_segment((cx, 68.4), (cx, 74.6), width=3.4)

    # Front 1F cloister connecting Classroom A ↔ Drop-off bridge ↔ Classroom B (Y = 27.5)
    covered_walk_1f(145.0, 27.5, 169.5, 27.5, width=2.4, axis="X")
    covered_walk_1f(174.5, 27.5, 199.0, 27.5, width=2.4, axis="X")
    # Long South-to-Center covered walkway from Dormitories to Classroom A breezeway (Y = 50.0, X = 48.0..135.0)
    covered_walk_1f(48.0, 50.0, 135.0, 50.0, width=2.4, axis="X")
    # Connector from Classroom B to Canteen (X = 209.0..215.2, Y = 50.0) — cleanly aligned with Canteen West entrance!
    covered_walk_1f(209.0, 50.0, 215.1, 50.0, width=2.8, axis="X")
    # Smooth connecting concrete steps stepping up from walkway (Z=0.58) to Canteen veranda (Z=0.95)!
    wk.stairs(215.1, 50.0, 0.55, 0.95, 2.8, 0.95, direction="+X", mat="concrete_light")

    wk.finish()

    # ── 6. CENTRAL SHARED RESTROOM BUILDING (1.5 — 2-STORY Exposed Concrete + T-Shaped Dark Grey Hipped Roof!) ──
    # Exact match to uploaded site photos media_1798207480973 & media_1798207585887!
    wc = MeshBuilder("Central_Restrooms", "03 Office and Bell Tower", mats)
    wz0, wz1, wz2, wz3 = 0.25, 0.75, 4.35, 7.95
    # Ground plinth
    wc.box_bounds(162.5, 73.6, wz0, 181.5, 81.6, wz1, "concrete_dark")
    wc.box_bounds(166.0, 81.2, wz0, 178.0, 84.0, wz1, "concrete_dark")

    # 1F & 2F Left & Right Restroom Wings (Exposed raw grey concrete, central open breezeway passage X: 170.4..173.6)
    for fl_z0, fl_z1 in [(wz1, wz2), (wz2 + 0.16, wz3)]:
        wc.box_bounds(163.0, 74.0, fl_z0, 170.4, 81.2, fl_z1, "concrete_raw")
        wc.box_bounds(173.6, 74.0, fl_z0, 181.0, 81.2, fl_z1, "concrete_raw")
        # Rear central T-projection block (connects rear wall of both wings)
        wc.box_bounds(166.4, 80.6, fl_z0, 177.6, 83.6, fl_z1, "concrete_raw")
        # High ventilation timber louvres & windows along front/side faces on both 1F and 2F
        for bx0, bx1 in [(163.5, 169.9), (174.1, 180.5)]:
            wc.box_bounds(bx0, 73.94, fl_z1 - 0.95, bx1, 74.05, fl_z1 - 0.28, "wood_dark")
        for sx_w in (162.95, 181.05):
            wc.box(sx_w, 77.6, fl_z1 - 0.65, 0.12, 4.8, 0.65, "wood_dark")

    # 2nd Floor Continuous Slab (bridges across central breezeway so 2F connects cleanly to 2F skybridge!)
    wc.box_bounds(162.8, 73.8, wz2 - 0.18, 181.2, 81.4, wz2 + 0.18, "concrete_raw")
    wc.box_bounds(166.2, 81.0, wz2 - 0.18, 177.8, 83.8, wz2 + 0.18, "concrete_raw")

    # 2F Top Roof Ring Beam & T-Shaped Dark Grey Corrugated Hipped Roof (at 2F eave Z = 7.95, peaking ~10.6m!)
    wc.japanese_hip_roof(cx, 77.6, wz3, 21.8, 10.0, 2.65, ridge_ratio=0.56, axis="X", mat_roof="roof_tile", curved_white_ridge=False)
    wc.japanese_hip_roof(cx, 81.6, wz3, 14.4, 6.4, 2.35, ridge_ratio=0.65, axis="X", mat_roof="roof_tile", curved_white_ridge=False)
    wc.finish()

    # ── 7. COURTYARD ZEN GARDENS & LANDSCAPE TREES ───────────────────────────
    rng = random.Random(101)
    courtyard_trees = [
        (151.5, 35.5), (151.5, 48.0), (151.5, 61.5),
        (192.5, 35.5), (192.5, 48.0), (192.5, 61.5),
        (149.0, 21.5), (195.0, 21.5),
    ]
    for i, (tx, ty) in enumerate(courtyard_trees):
        s = rng.uniform(0.85, 1.12)
        tm = bio["tree_gold"] if i % 3 == 0 else bio["tree_b"]
        place_instance(f"Courtyard_Tree_{i}", tm, (tx, ty, 0.25), (s, s, s), rng.uniform(0, 6.28), "08 Landscape")
