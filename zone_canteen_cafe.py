"""Zone 4 & 5: Canteen (1.10) + Kitchen (1.7) + Coffee Shop & 3-Tier Water Pavilion + Future Shops & Senior Care."""
import math
import random
from arch_utils import MeshBuilder, place_instance


def build_canteen_and_cafe(mats, bio):
    rng = random.Random(505)

    # ── 1. CANTEEN & MULTI-PURPOSE HALL (โรงอาหาร 1.10 — Master Plan 2 + Presentation1 p.29-30 + ความคืบหน้าฯ p.4) ──
    ct = MeshBuilder("Canteen_Hall", "07 Canteen and Cafe", mats)
    cx = 228.5   # X: 215.25 .. 241.75 (26.5m overall width including 3.0m perimeter walkways)
    cy = 41.0    # Y: 26.0 .. 56.0 (30.0m length: 24m main hall + 3m front/rear walkways)
    z0 = 0.25
    z_walk = 0.95  # Perimeter walkway +0.70
    z_hall = 1.25  # Main hall floor +1.00 (exact Presentation1 p.30!)
    z_eave = 5.45  # Lower roof eave +4.50 above floor

    # Stepped concrete plinth & wide 8m front grand steps (Blueprint p.29-30)
    ct.box_bounds(cx - 13.4, cy - 15.2, z0, cx + 13.4, cy + 15.2, z_walk, "concrete_dark")
    ct.box_bounds(cx - 10.2, cy - 12.2, z_walk, cx + 10.2, cy + 12.2, z_hall, "concrete_light")
    ct.stairs(cx, cy - 15.9, z0, z_hall, 8.0, 1.6, direction="+Y", mat="concrete_light")

    # Perimeter exposed-concrete structural columns (exact 6m grid from Blueprint p.29!)
    col_xs = [cx - 13.0, cx - 10.0, cx - 4.0, cx + 4.0, cx + 10.0, cx + 13.0]
    col_ys = [cy - 15.0, cy - 12.0, cy - 6.0, cy, cy + 6.0, cy + 12.0, cy + 15.0]
    for px in col_xs:
        for py in col_ys:
            is_outer = (px in (cx - 13.0, cx + 13.0)) or (py in (cy - 15.0, cy + 15.0))
            is_main = (px in (cx - 10.0, cx + 10.0)) and (cy - 12.1 <= py <= cy + 12.1)
            if is_outer:
                ct.box(px, py, (z_walk + 4.15) * 0.5, 0.34, 0.34, 4.15 - z_walk, "concrete_raw")
            elif is_main:
                ct.box(px, py, (z_hall + z_eave) * 0.5, 0.42, 0.42, z_eave - z_hall, "concrete_raw")

    # Low masonry perimeter half-wall & open tropical breeze perimeter (matching ความคืบหน้าฯ p.4!)
    # Leave a clean 3.4m wide WALKWAY ENTRANCE OPENING on West/South side (X=cx-12.9, Y=48.3..51.7) for Classroom B connector!
    ct.box_bounds(cx - 13.0, cy - 14.8, z_walk, cx - 12.8, 48.2, z_walk + 1.05, "concrete_raw")
    ct.box_bounds(cx - 13.0, 51.8, z_walk, cx - 12.8, cy + 14.8, z_walk + 1.05, "concrete_raw")
    # Full half-wall on opposite (+X) side
    ct.box_bounds(cx + 12.8, cy - 14.8, z_walk, cx + 13.0, cy + 14.8, z_walk + 1.05, "concrete_raw")

    # Rear Food Preparation / Serving Block & Raised Stage (Blueprint p.29!)
    # Rear kitchen-prep room partition (Y: 50.0..54.5) + Raised stage platform (เวที +1.50 at Y: 44.5..50.0)
    ct.box_bounds(cx - 10.0, cy + 9.0, z_hall, cx + 10.0, cy + 12.2, z_eave - 0.2, "concrete_raw")
    ct.box_bounds(cx - 6.2, cy + 4.5, z_hall, cx + 6.2, cy + 9.0, z_hall + 0.55, "wood_deck")
    # Serving counter window openings along back partition
    ct.window_bay(cx, cy + 8.95, z_hall + 1.55, 8.2, 1.45, axis="X", panes=4, mat_glass="glass_warm")

    # ── Exposed Interior Painted Steel Roof Trusses (Exact match to ความคืบหน้าโรงเรียนใหม่ p.4 right!) ──
    z_ridge = 11.45  # Main gable ridge height (~10.5m above hall floor per Blueprint p.30!)
    for py in (cy - 12.0, cy - 6.0, cy, cy + 6.0, cy + 12.0):
        # Main sloped top chords & bottom chords forming open Pratt/Howe steel roof trusses
        for side in (-1.0, 1.0):
            p_eave_top = (cx + side * 10.0, py, z_eave + 0.35)
            p_eave_bot = (cx + side * 10.0, py, z_eave - 0.45)
            p_top_apex = (cx, py, z_ridge - 0.25)
            p_bot_apex = (cx, py, z_ridge - 1.15)
            ct.bar(p_eave_top, p_top_apex, 0.16, 0.18, "steel_truss")
            ct.bar(p_eave_bot, p_bot_apex, 0.14, 0.16, "steel_truss")
            # Web verticals & diagonals
            for j in range(1, 5):
                t = j / 5.0
                xt = cx + side * 10.0 * (1.0 - t)
                zt = (z_eave + 0.35) * (1.0 - t) + (z_ridge - 0.25) * t
                zb = (z_eave - 0.45) * (1.0 - t) + (z_ridge - 1.15) * t
                ct.bar((xt, py, zb), (xt, py, zt), 0.08, 0.08, "steel_truss")
                t_prev = (j - 1) / 5.0
                xp = cx + side * 10.0 * (1.0 - t_prev)
                zp = (z_eave + 0.35) * (1.0 - t_prev) + (z_ridge - 0.25) * t_prev
                ct.bar((xt, py, zb), (xp, py, zp), 0.07, 0.07, "steel_truss")
    # Longitudinal steel purlins running along Y
    for side in (-1.0, 1.0):
        for j in range(1, 6):
            t = j / 6.0
            xp = cx + side * 10.0 * (1.0 - t)
            zp = (z_eave + 0.35) * (1.0 - t) + (z_ridge - 0.25) * t
            ct.bar((xp, cy - 13.0, zp), (xp, cy + 13.0, zp), 0.10, 0.10, "steel_truss")

    # ── Double-Tiered Canteen Roof + Elevated Ridge Skylight Monitor (Blueprint p.29-30 & ความคืบหน้าฯ p.4!) ──
    # Lower wrap-around 30° lean-to veranda skirt roof around all 4 sides
    e_in_x, e_in_y = 10.1, 12.1
    e_out_x, e_out_y = 14.5, 16.5
    z_skirt_lo, z_skirt_hi = 3.95, 5.55
    # Four skirt roof planes
    ct.quad((cx - e_out_x, cy - e_out_y, z_skirt_lo), (cx + e_out_x, cy - e_out_y, z_skirt_lo),
            (cx + e_in_x, cy - e_in_y, z_skirt_hi), (cx - e_in_x, cy - e_in_y, z_skirt_hi), "roof_tile")
    ct.quad((cx + e_out_x, cy + e_out_y, z_skirt_lo), (cx - e_out_x, cy + e_out_y, z_skirt_lo),
            (cx - e_in_x, cy + e_in_y, z_skirt_hi), (cx + e_in_x, cy + e_in_y, z_skirt_hi), "roof_tile")
    ct.quad((cx - e_out_x, cy + e_out_y, z_skirt_lo), (cx - e_out_x, cy - e_out_y, z_skirt_lo),
            (cx - e_in_x, cy - e_in_y, z_skirt_hi), (cx - e_in_x, cy + e_in_y, z_skirt_hi), "roof_tile")
    ct.quad((cx + e_out_x, cy - e_out_y, z_skirt_lo), (cx + e_out_x, cy + e_out_y, z_skirt_lo),
            (cx + e_in_x, cy + e_in_y, z_skirt_hi), (cx + e_in_x, cy - e_in_y, z_skirt_hi), "roof_tile")
    # Skirt hip ribs & pale wood fascia
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            ct.bar((cx + sx * e_out_x, cy + sy * e_out_y, z_skirt_lo), (cx + sx * e_in_x, cy + sy * e_in_y, z_skirt_hi), 0.14, 0.14, "roof_tile_alt")
    ct.bar((cx - e_out_x, cy - e_out_y, z_skirt_lo), (cx + e_out_x, cy - e_out_y, z_skirt_lo), 0.14, 0.18, "wood_fascia")
    ct.bar((cx - e_out_x, cy + e_out_y, z_skirt_lo), (cx + e_out_x, cy + e_out_y, z_skirt_lo), 0.14, 0.18, "wood_fascia")
    ct.bar((cx - e_out_x, cy - e_out_y, z_skirt_lo), (cx - e_out_x, cy + e_out_y, z_skirt_lo), 0.14, 0.18, "wood_fascia")
    ct.bar((cx + e_out_x, cy - e_out_y, z_skirt_lo), (cx + e_out_x, cy + e_out_y, z_skirt_lo), 0.14, 0.18, "wood_fascia")

    # Main high central gable roof (leaving open underside so interior steel trusses are visible!)
    ct.japanese_gable_roof(
        cx, cy, z_eave + 0.35, 22.4, 27.6, z_ridge - (z_eave + 0.35),
        axis="Y", mat_roof="roof_tile", mat_gable="concrete_light",
        mat_fascia="wood_fascia", mat_ridge="roof_ridge_white",
        curved_white_ridge=False,
    )
    # Front Gable Vertical Timber Emblem Accent Panel + Circular Motif (exact Blueprint p.30!)
    ct.box(cx, cy - 13.86, 8.65, 3.8, 0.12, 3.6, "wood_dark")
    ct.cyl(cx, cy - 13.94, 8.65 - 0.04, 8.65 + 0.04, 0.01, 0.01, "wood_dark")  # placeholder
    # Circular wooden emblem ring facing -Y
    for i in range(20):
        a0, a1 = 2 * math.pi * i / 20, 2 * math.pi * (i + 1) / 20
        ct.bar((cx + 0.95 * math.cos(a0), cy - 13.94, 8.65 + 0.95 * math.sin(a0)),
               (cx + 0.95 * math.cos(a1), cy - 13.94, 8.65 + 0.95 * math.sin(a1)), 0.10, 0.12, "wood_fascia")

    # Elevated Skylight & Ventilation Ridge Monitor along center spine (Blueprint p.29-30 & ความคืบหน้าฯ p.4!)
    ct.japanese_gable_roof(
        cx, cy, z_ridge - 0.15, 5.4, 20.5, 1.55,
        axis="Y", mat_roof="skylight", mat_gable="window_frame",
        mat_fascia="steel_truss", mat_ridge="roof_ridge_white",
        curved_white_ridge=True, curve_lift=0.20,
    )
    ct.finish()

    # ── 2. KITCHEN BUILDING (โรงครัว 1.7 — directly behind Canteen!) ─────────
    kt = MeshBuilder("Kitchen_Building", "07 Canteen and Cafe", mats)
    kx, ky = 228.5, 70.5
    kt.box_bounds(kx - 7.5, ky - 6.8, 0.25, kx + 7.5, ky + 6.8, 0.72, "concrete_dark")
    kt.box_bounds(kx - 7.0, ky - 6.2, 0.72, kx + 7.0, ky + 6.2, 4.35, "concrete_raw")
    for px in (kx - 4.2, kx, kx + 4.2):
        kt.window_bay(px, ky - 6.24, 2.75, 2.6, 1.45, axis="X", panes=2)
    kt.japanese_hip_roof(kx, ky, 4.35, 16.8, 15.2, 2.35, ridge_ratio=0.45, axis="X", curved_white_ridge=True, curve_lift=0.22)
    # Covered food-transfer walkway connecting Kitchen to Canteen rear (Y: 56.0..64.0)
    kt.box_bounds(kx - 1.6, 56.0, 0.25, kx + 1.6, 64.5, 0.72, "concrete_light")
    for py in (57.5, 60.5, 63.2):
        for s in (-1.4, 1.4):
            kt.box(kx + s, py, 2.10, 0.22, 0.22, 2.85, "concrete_raw")
    kt.japanese_gable_roof(kx, 60.2, 3.55, 4.0, 8.8, 0.85, axis="Y", curved_white_ridge=False)
    kt.finish()

    # ── 3. COFFEE SHOP & ICONIC 3-TIER WATER PAVILION (ร้านกาแฟ + ศาลากลางน้ำ — Presentation1 p.32-33!) ──
    cf = MeshBuilder("Coffee_Shop_Water_Pavilion", "07 Canteen and Cafe", mats)
    # Exact Master Plan 2 NE front corner:
    # Reflecting Pond (20m × 12m): X: 299..319, Y: 5.5..17.5 — hollow 4-sided concrete coping rim around clear reflective water!
    cf.box_bounds(298.5, 5.0, 0.25, 319.5, 5.6, 0.44, "concrete_raw")   # South rim
    cf.box_bounds(298.5, 17.4, 0.25, 319.5, 18.0, 0.44, "concrete_raw") # North rim
    cf.box_bounds(298.5, 5.6, 0.25, 299.1, 17.4, 0.44, "concrete_raw")  # West rim
    cf.box_bounds(318.9, 5.6, 0.25, 319.5, 17.4, 0.44, "concrete_raw")  # East rim
    cf.box_bounds(299.1, 5.6, 0.25, 318.9, 17.4, 0.37, "water")         # Mirror water surface!

    # Iconic 3-Tier Pagoda Water Pavilion (ศาลากลางน้ำ — 8.0m × 8.0m centered at X=311, Y=11.5, Blueprint p.32-33!)
    px, py = 311.0, 11.5
    cf.box_bounds(px - 4.0, py - 4.0, 0.10, px + 4.0, py + 4.0, 0.58, "concrete_dark")
    cf.box_bounds(px - 3.9, py - 3.9, 0.56, px + 3.9, py + 3.9, 0.65, "wood_deck")
    # 4 corner dark timber columns + open timber perimeter railing
    for sx in (-3.5, 3.5):
        for sy in (-3.5, 3.5):
            cf.box(px + sx, py + sy, 2.25, 0.26, 0.26, 3.25, "wood_dark")
    # 3 stacked sweeping Japanese pyramidal roofs (exact silhouette of Presentation1 p.33!)
    cf.japanese_hip_roof(px, py, 3.85, 10.6, 10.6, 1.55, ridge_ratio=0.0, mat_roof="roof_tile", curved_white_ridge=False)
    cf.box(px, py, 5.35, 5.8, 5.8, 1.05, "wood_dark")
    cf.japanese_hip_roof(px, py, 5.75, 7.8, 7.8, 1.35, ridge_ratio=0.0, mat_roof="roof_tile", curved_white_ridge=False)
    cf.box(px, py, 7.05, 3.4, 3.4, 0.85, "wood_dark")
    cf.japanese_hip_roof(px, py, 7.35, 5.2, 5.2, 1.45, ridge_ratio=0.0, mat_roof="roof_tile", mat_ridge="roof_ridge_white", curved_white_ridge=True)
    cf.cyl(px, py, 8.70, 9.55, 0.14, 0.03, "roof_ridge_white", segs=10)

    # Covered Timber Bridge over pond connecting Water Pavilion to Coffee Shop terrace (X: 309.5..312.5, Y: 15.5..24.5)
    cf.box_bounds(309.5, 15.5, 0.45, 312.5, 24.5, 0.64, "wood_deck")
    for by in (17.5, 20.0, 22.5):
        for sx in (309.65, 312.35):
            cf.box(sx, by, 1.90, 0.18, 0.18, 2.65, "wood_dark")
    cf.japanese_gable_roof(311.0, 20.0, 3.22, 3.8, 9.4, 0.78, axis="Y", curved_white_ridge=False)

    # Coffee Shop Main Building (ร้านกาแฟ — X: 296..320, Y: 24.5..37.5, Blueprint p.32-33!)
    cfx, cfy = 308.0, 31.0
    cf.box_bounds(295.5, 23.5, 0.25, 320.5, 38.0, 0.65, "concrete_dark")
    cf.box_bounds(295.8, 23.8, 0.63, 320.2, 26.2, 0.70, "wood_deck")  # Front verandah overlooking pond!
    # Main cafe body (exposed concrete + dark Japanese timber + Shoji-grid upper clerestory per p.33!)
    cf.box_bounds(296.5, 26.2, 0.68, 319.5, 37.2, 3.85, "concrete_raw")
    # Front full-height cafe glass doors & shoji-grid transom windows facing the water pavilion
    for k in range(5):
        wx = 298.8 + k * 4.5
        cf.window_bay(wx, 26.15, 2.15, 3.8, 2.75, axis="X", panes=3, mat_glass="glass_warm")
    # Shoji-grid decorative wood lattice strip above windows
    cf.box(cfx, 26.12, 3.55, 22.8, 0.12, 0.48, "wood_dark")
    # Front verandah columns
    for k in range(7):
        cf.box(296.2 + k * 3.9, 24.0, 2.15, 0.22, 0.22, 3.05, "wood_dark")
    # Multi-tiered dramatic Japanese gable/hip roof (matching p.33 elevation!)
    cf.japanese_hip_roof(cfx, cfy, 3.85, 27.2, 16.4, 2.15, ridge_ratio=0.58, axis="X", curved_white_ridge=False)
    cf.japanese_gable_roof(cfx, cfy + 0.6, 5.45, 19.5, 9.6, 2.35, axis="X", curved_white_ridge=True, curve_lift=0.35)

    cf.finish()

    # ── 4. SHOPS & FUTURE SENIOR CARE CENTER (Master Plan 2 Footprint Massing) ──
    # Per User Req #13 (ห้ามแก้ไของค์ประกอบเดิมที่ไม่ได้รับอนุญาต): Clean neutral architectural massing strictly
    # following Master Plan 2 footprints since no elevation drawings exist for these two zones yet!
    fut = MeshBuilder("Future_Phase_Shops_SeniorCare", "07 Canteen and Cafe", mats)

    # ร้านค้า (Shops — X: 251..286, Y: 25..36.5, 1-story neutral harmonizing pavilion massing)
    fut.box_bounds(251.0, 25.0, 0.25, 286.0, 36.5, 0.62, "concrete_dark")
    fut.box_bounds(251.5, 25.5, 0.62, 285.5, 36.0, 3.75, "future_mass")
    for k in range(6):
        fut.window_bay(254.5 + k * 5.6, 25.46, 2.05, 4.2, 2.35, axis="X", panes=3)
    fut.japanese_hip_roof(268.5, 30.75, 3.75, 36.8, 13.4, 2.15, ridge_ratio=0.65, axis="X", mat_roof="roof_tile_alt", curved_white_ridge=False)

    # ศูนย์ผู้สูงอายุ (Senior Care Center — Future Zone footprint X: 250..314, Y: 58..82)
    # Clean 2-story U/courtyard architectural massing strictly matching Master Plan 2 zone boundary
    fut.box_bounds(250.0, 58.0, 0.25, 314.0, 82.0, 0.60, "concrete_light")
    fut.box_bounds(254.0, 61.0, 0.60, 310.0, 79.0, 7.20, "future_mass")
    for fl in range(2):
        zw = 0.60 + fl * 3.3 + 1.65
        for k in range(9):
            fut.window_bay(258.0 + k * 6.0, 60.95, zw, 3.2, 1.60, axis="X", panes=2)
    fut.japanese_hip_roof(282.0, 70.0, 7.20, 59.0, 21.0, 2.85, ridge_ratio=0.66, axis="X", mat_roof="roof_tile_alt", curved_white_ridge=False)

    fut.finish()

    # Landscape trees around Canteen, Coffee Shop Pond & North Zone
    north_trees = [
        (213.5, 21.0), (244.0, 21.0), (244.0, 60.0), (213.5, 65.0),
        (294.5, 14.5), (294.5, 20.5), (322.5, 10.0), (322.5, 22.0),
        (291.0, 32.0), (291.0, 46.0), (251.0, 19.0), (275.0, 19.0),
        (318.0, 48.0), (318.0, 64.0),
    ]
    for idx, (tx, ty) in enumerate(north_trees):
        s = rng.uniform(0.85, 1.15)
        tm = bio["tree_gold"] if idx % 3 == 0 else bio["tree_b"]
        place_instance(f"Zone45_Tree_{idx}", tm, (tx, ty, 0.25), (s, s, s), rng.uniform(0, 6.28), "08 Landscape")
