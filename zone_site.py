"""Zone 0: Site Terrain, Public Roads (Hwy 3048), Perimeter Fences, Gates (Main + Coffee-Side) & Huai Rat Surroundings."""
import math
import random
from arch_utils import MeshBuilder, place_instance


def build_site_and_gates(mats, bio):
    rng = random.Random(3048)

    # ── 1. SITE PAD, ROADS, PARKING & INTERNAL CIRCULATION ───────────────────
    site = MeshBuilder("Site_Terrain_Roads", "01 Site and Roads", mats)

    # Exact parcel polygon from Master Plan2.pdf (X: 0..330.87 South->North, Y: 0..97.14 East->West)
    parcel_pts = [
        (0.0, 0.0),
        (330.9, 0.0),
        (322.0, 75.85),
        (318.0, 84.5),
        (224.0, 97.16),
        (213.0, 97.16),
        (212.0, 86.0),
        (78.0, 97.4),
        (0.0, 97.14),
    ]
    site.prism_poly(parcel_pts, -0.35, 0.25, "grass")

    # Public Road along Front (East, Y = -11.5 to -4.5) + Hwy 3048 intersection at NE corner (from satellite map!)
    site.box_bounds(-65.0, -11.5, -0.10, 395.0, -4.5, 0.04, "asphalt")
    # Road center dashed line
    for x in range(-50, 385, 9):
        site.box(x, -8.0, 0.055, 4.2, 0.16, 0.01, "road_line")
    # Highway 3048 curving East-Southeast near NE corner (X=338..420, matching satellite map!)
    for i in range(18):
        t0, t1 = i / 18.0, (i + 1) / 18.0
        x0 = 342.0 + t0 * 65.0
        x1 = 342.0 + t1 * 65.0
        y0 = -8.0 - (t0 ** 1.4) * 58.0
        y1 = -8.0 - (t1 ** 1.4) * 58.0
        site.bar((x0, y0, 0.02), (x1, y1, 0.02), 8.2, 0.14, "asphalt")
    # Highway 3048 West-East trunk road north of site (X=358, Y=-90..150)
    site.box_bounds(352.0, -95.0, -0.10, 364.0, 165.0, 0.04, "asphalt")

    # Front roadside drainage canal / moat (คูน้ำด้านหน้า, Y = -4.3 to -1.2) per ความคืบหน้าโรงเรียนใหม่ p.2-3
    site.box_bounds(0.0, -4.5, -0.65, 331.0, -0.8, 0.02, "paddy_earth")
    site.box_bounds(0.5, -4.0, -0.30, 330.5, -1.3, -0.14, "canal_water")
    # Green grass shoulders flanking drainage moat
    site.box_bounds(0.0, -4.5, -0.04, 331.0, -4.0, 0.08, "grass")
    site.box_bounds(0.0, -1.3, -0.04, 331.0, 0.0, 0.16, "grass")

    # Concrete entry bridges over the front drainage canal:
    # 1) Main Entrance Bridge (X = 151.4..192.6 — matches Main Gate side walls cleanly with zero gap!)
    site.box_bounds(151.4, -4.8, 0.02, 192.6, 1.0, 0.28, "concrete_light")
    # 2) Small Coffee-Side Gate Bridge (X = 304..315)
    site.box_bounds(304.0, -4.8, 0.02, 315.0, 1.0, 0.28, "concrete_light")
    # (No gate/bridge in front of Dormitories — temporary construction opening removed per user confirmation!)

    # Front internal boulevard & sidewalks (Master Plan 2: 3.5m sidewalk + 5.0m parking + 6.0m road + 2.0m sidewalk)
    # Continuous front sidewalk inside fence (Y = 0.4..3.6)
    site.box_bounds(2.0, 0.4, 0.24, 326.0, 3.6, 0.36, "concrete_light")
    # Main internal 6.0m road along the campus frontage (Y = 9.0..15.2)
    site.box_bounds(4.0, 9.0, 0.24, 294.0, 15.2, 0.32, "concrete_light")
    # Inner sidewalk along Y = 15.2..17.2
    site.box_bounds(4.0, 15.2, 0.24, 294.0, 17.2, 0.37, "concrete_light")

    # Front Parking Bays (Empty — ZERO cars per Req #11!)
    for x0, x1 in [(6.0, 134.0), (212.0, 290.0)]:
        site.box_bounds(x0, 3.6, 0.24, x1, 9.0, 0.31, "concrete_raw")
        # Crisp painted parking bay dividers every 2.7m
        x = x0 + 2.7
        while x < x1 - 1.0:
            site.box(x, 6.3, 0.32, 0.12, 4.9, 0.015, "road_line")
            x += 2.7

    # Curved Drop-off Plaza & Semi-Circular Green Island in front of Office (X=146..198, Y=0.5..22.5)
    # Slightly above road (Z=0.335 vs 0.320) to completely avoid coplanar Z-fighting!
    site.box_bounds(146.0, 0.5, 0.24, 198.0, 22.0, 0.338, "concrete_light")
    # Semi-circular landscaped central island (center X=172, Y=4.8, rx=15.6, ry=9.8)
    isl_outer = []
    isl_inner = []
    isl_pond = []
    n_arc = 28
    for i in range(n_arc + 1):
        ang = math.pi * (i / n_arc)  # 0..pi (+Y semicircle)
        ca, sa = math.cos(ang), math.sin(ang)
        isl_outer.append((172.0 + ca * 15.6, 4.8 + sa * 9.8))
        isl_inner.append((172.0 + ca * 14.3, 4.8 + sa * 8.6))
        isl_pond.append((172.0 + ca * 11.4, 5.4 + sa * 6.4))
    # Outer raised sidewalk ring around island (matches 151333_0_0.jpg)
    site.prism_poly(isl_outer, 0.33, 0.48, "concrete_light")
    # Grass / landscaped curb on top of island
    site.prism_poly(isl_inner, 0.47, 0.58, "grass_dark")
    # Reflecting pond sitting cleanly ABOVE grass base with crisp curb border ("สระ" per Master Plan 2)
    site.prism_poly(isl_pond, 0.57, 0.64, "water")

    # Parking lot between Shops & Elderly Center (X=250..278, Y=40..56)
    site.box_bounds(248.0, 39.5, 0.24, 282.0, 56.0, 0.31, "concrete_raw")
    for x in range(252, 280, 3):
        site.box(x, 42.3, 0.32, 0.11, 4.6, 0.015, "road_line")
        site.box(x, 53.2, 0.32, 0.11, 4.6, 0.015, "road_line")
    # Access connector road from front road to rear parking (X=242..248, Y=15..56)
    site.box_bounds(242.5, 15.0, 0.24, 248.5, 56.0, 0.32, "concrete_light")
    # Access connector road along South edge of dorms (X=2.5..6.0, Y=15..88)
    site.box_bounds(2.5, 15.0, 0.24, 6.0, 88.0, 0.32, "concrete_light")

    site.finish()

    # ── 2. PERIMETER FENCES (Real concrete-block rear/side + Bamboo front) ───
    fence = MeshBuilder("Perimeter_Fences", "02 Gates and Fences", mats)

    def block_wall_segment(p0, p1, z0=0.24, h=2.15):
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        L = math.hypot(dx, dy)
        ang = math.atan2(dy, dx)
        # Main concrete-block wall (Presentation1 p.35-38)
        fence.box((p0[0] + p1[0]) * 0.5, (p0[1] + p1[1]) * 0.5, z0 + h * 0.5, L, 0.18, h, "concrete_block", rot_z=ang)
        # Top concrete coping beam (ทับหลัง)
        fence.box((p0[0] + p1[0]) * 0.5, (p0[1] + p1[1]) * 0.5, z0 + h + 0.08, L + 0.1, 0.24, 0.16, "concrete_raw", rot_z=ang)
        # Reinforced concrete fence posts every 3.0m
        n_posts = max(2, int(L / 3.0) + 1)
        for i in range(n_posts):
            t = i / (n_posts - 1)
            px = p0[0] + dx * t
            py = p0[1] + dy * t
            fence.box(px, py, z0 + h * 0.5 + 0.05, 0.26, 0.26, h + 0.14, "concrete_raw", rot_z=ang)

    # Rear & Side concrete-block walls along parcel boundary
    boundary_segments = [
        ((0.2, 0.2), (0.2, 97.0)),
        ((0.2, 97.0), (78.0, 97.2)),
        ((78.0, 97.2), (212.0, 85.8)),
        ((212.0, 85.8), (213.0, 97.0)),
        ((213.0, 97.0), (224.0, 97.0)),
        ((224.0, 97.0), (318.0, 84.3)),
        ((318.0, 84.3), (322.0, 75.8)),
        ((322.0, 75.8), (330.7, 0.2)),
    ]
    for a, b in boundary_segments:
        block_wall_segment(a, b)

    # Front fence (Y = 0.2): Continuous concrete curb + Double-layer staggered Bamboo screen joining seamlessly to Main Gate walls (151.4 & 192.6)!
    front_spans = [(0.5, 151.5), (192.5, 300.5), (318.5, 330.5)]
    for x0, x1 in front_spans:
        fence.box_bounds(x0, 0.05, 0.20, x1, 0.35, 0.62, "concrete_raw")
        fence.bamboo_screen(x0 + 0.15, 0.20, x1 - 0.15, 0.20, 0.60, 2.05, spacing=0.26, pole_r=0.038)
        # Concrete pilasters every 6m
        px = x0
        while px <= x1 + 0.1:
            fence.box(px, 0.20, 1.15, 0.30, 0.32, 1.90, "concrete_raw")
            px += 6.0

    fence.finish()

    # ── 3. MAIN ENTRANCE GATE (ประตูทางเข้าหลัก — 151334_0_0.jpg & ความคืบหน้าฯ p.1-2) ──
    gate = MeshBuilder("Main_Entrance_Gate", "02 Gates and Fences", mats)
    gx = 172.0
    gy = 0.5

    # Tapered flared exposed-concrete central gate piers (left & right of 13m clear portal)
    for side in (-1.0, 1.0):
        px = gx + side * 7.0
        # Stepped flared pier mimicking concave tapered SketchUp pier in 151334_0_0.jpg
        for i in range(6):
            t = i / 5.0
            z0 = 0.25 + t * 4.4
            z1 = 0.25 + (t + 0.2) * 4.4
            w_x = 1.65 - 0.85 * (t ** 0.7)
            w_y = 1.25 - 0.35 * (t ** 0.7)
            shift_x = side * (0.35 * (1.0 - t))
            gate.box_bounds(px + shift_x - w_x * 0.5, gy - w_y * 0.5, z0, px + shift_x + w_x * 0.5, gy + w_y * 0.5, z1, "concrete_raw")

    # Central high curved-ridge Japanese roof spanning the main gate (X: 161..183)
    gate.japanese_gable_roof(
        gx, gy, 4.95, 22.8, 5.4, 2.15,
        axis="X", mat_roof="roof_tile", mat_gable="wood_dark",
        mat_fascia="wood_fascia", mat_ridge="roof_ridge_white",
        curved_white_ridge=True, curve_lift=0.45,
    )
    # Exposed timber roof rafters / diagonal trusses beneath main gate canopy (visible in 151334_0_0.jpg!)
    for rx in range(-9, 10, 2):
        gate.bar((gx + rx, gy - 2.3, 4.85), (gx + rx, gy, 6.85), 0.10, 0.14, "wood_med")
        gate.bar((gx + rx, gy + 2.3, 4.85), (gx + rx, gy, 6.85), 0.10, 0.14, "wood_med")
    gate.bar((gx - 9.5, gy, 4.78), (gx + 9.5, gy, 4.78), 0.22, 0.28, "wood_dark")

    # Signboard Beam hanging between the two tapered piers (Exact 1-line Thai+EN text per User Req #2!)
    # Text: "AIU สถาบันพัฒนาเส้นทางอาชีพ"
    sign_w = 11.4
    sign_h = 1.55
    sign_z = 3.88
    # Structural concrete signboard slab
    gate.box(gx, gy - 0.12, sign_z, sign_w, 0.24, sign_h, "concrete_raw")
    # UV-mapped front face (facing -Y, public road) with exact crisp text
    gate.quad(
        (gx - sign_w * 0.5, gy - 0.255, sign_z - sign_h * 0.5),
        (gx + sign_w * 0.5, gy - 0.255, sign_z - sign_h * 0.5),
        (gx + sign_w * 0.5, gy - 0.255, sign_z + sign_h * 0.5),
        (gx - sign_w * 0.5, gy - 0.255, sign_z + sign_h * 0.5),
        "sign_main_gate",
        uvs=[(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)],
    )
    # Hanging vertical steel hanger rods from roof beam to signboard
    for hx_off in (-4.8, 0.0, 4.8):
        gate.bar((gx + hx_off, gy - 0.12, sign_z + sign_h * 0.5), (gx + hx_off, gy - 0.12, 4.95), 0.08, 0.08, "steel_dark")

    # Dark vertical-slat sliding steel entrance gate (partially open/cleanly recessed)
    gate.box_bounds(gx - 6.2, gy - 0.05, 0.30, gx + 6.2, gy + 0.05, 0.42, "steel_dark")
    gate.box_bounds(gx - 6.2, gy - 0.05, 2.25, gx + 6.2, gy + 0.05, 2.35, "steel_dark")
    for i in range(46):
        sx = gx - 6.1 + i * (12.2 / 45.0)
        gate.box(sx, gy, 1.32, 0.05, 0.05, 1.95, "steel_dark")

    # Left & Right Flanking Gate Pavilions / Guard House & Reception Walls (ความคืบหน้าฯ p.1-2)
    for side in (-1.0, 1.0):
        px = gx + side * 14.2
        # Solid exposed-concrete front feature wall with dark clerestory timber band
        gate.box_bounds(px - 6.4, gy - 0.4, 0.25, px + 6.4, gy + 0.2, 2.85, "concrete_raw")
        gate.box_bounds(px - 6.2, gy - 0.32, 2.85, px + 6.2, gy + 0.12, 3.45, "wood_dark")
        # Rear guardroom box (on left side) & covered shelter columns (on right side) matching p.2 right!
        if side < 0:
            gate.box_bounds(px - 5.0, gy + 0.2, 0.25, px + 4.2, gy + 3.6, 3.35, "concrete_raw")
            gate.window_bay(px - 0.5, gy + 3.62, 1.85, 3.6, 1.25, axis="X", panes=3)
            gate.box_bounds(px + 2.2, gy + 3.55, 0.30, px + 3.2, gy + 3.70, 2.35, "wood_med")
        else:
            # Open waiting/security pavilion posts behind front wall
            for cx_off in (-4.8, 0.0, 4.8):
                gate.box(px + cx_off, gy + 3.3, 1.80, 0.26, 0.26, 3.15, "concrete_raw")
        # Lower Japanese hipped pavilion roof with curved white ridge
        gate.japanese_hip_roof(
            px, gy + 1.6, 3.45, 14.6, 5.4, 1.65,
            ridge_ratio=0.58, axis="X",
            curved_white_ridge=True, curve_lift=0.28,
        )

    gate.finish()

    # ── 4. SMALL COFFEE-SIDE GATE (ประตูเล็ก ฝั่งร้านกาแฟ — ความคืบหน้าฯ p.3) ──
    sgate = MeshBuilder("Small_Gate_Cafe", "02 Gates and Fences", mats)
    sx, sy = 309.5, 0.5
    # Sweeping concave curved concrete gate wing walls rising to twin gate posts!
    for side in (-1.0, 1.0):
        # Inner solid pier
        sgate.box_bounds(sx + side * 3.8 - 0.35, sy - 0.35, 0.25, sx + side * 3.8 + 0.35, sy + 0.35, 3.65, "concrete_raw")
        # Sweeping concave curve down to outer wall (8 segments)
        for i in range(10):
            t0, t1 = i / 10.0, (i + 1) / 10.0
            x_a = sx + side * (4.15 + t0 * 5.2)
            x_b = sx + side * (4.15 + t1 * 5.2)
            h_a = 1.85 + 1.80 * ((1.0 - t0) ** 2.4)
            h_b = 1.85 + 1.80 * ((1.0 - t1) ** 2.4)
            xm = (x_a + x_b) * 0.5
            hm = (h_a + h_b) * 0.5
            sgate.box_bounds(min(x_a, x_b), sy - 0.22, 0.25, max(x_a, x_b), sy + 0.22, 0.25 + hm, "concrete_raw")
    # Dark steel slatted gate between posts
    sgate.box_bounds(sx - 3.4, sy - 0.05, 0.35, sx + 3.4, sy + 0.05, 0.45, "steel_dark")
    sgate.box_bounds(sx - 3.4, sy - 0.05, 2.05, sx + 3.4, sy + 0.05, 2.15, "steel_dark")
    for i in range(26):
        bx = sx - 3.3 + i * (6.6 / 25.0)
        sgate.box(bx, sy, 1.25, 0.05, 0.05, 1.75, "steel_dark")
    # Timber truss beam + Curved-ridge Japanese hipped gate roof
    sgate.bar((sx - 4.0, sy, 3.95), (sx + 4.0, sy, 3.95), 0.24, 0.26, "wood_dark")
    for i in range(7):
        tx = sx - 3.2 + i * 1.06
        sgate.bar((tx, sy, 3.95), (tx + 0.53, sy, 4.45), 0.09, 0.09, "wood_med")
    sgate.japanese_hip_roof(
        sx, sy, 4.45, 12.2, 3.4, 1.45,
        ridge_ratio=0.58, axis="X",
        curved_white_ridge=True, curve_lift=0.25,
    )
    sgate.finish()

    # ── 5. HUAI RAT REAL SURROUNDING CONTEXT (Satellite Map & Drone Photos!) ──
    ctx = MeshBuilder("Context_HuaiRat_Surroundings", "09 Surroundings Context", mats)
    # Large surrounding terrain base (endless Huai Rat rice plain extending cleanly to the horizon)
    ctx.box_bounds(-280.0, -240.0, -0.60, 620.0, 420.0, -0.10, "paddy_earth")

    # South irrigation canal (ลำรางสาธารณประโยชน์ along X = -7..-1.5)
    ctx.box_bounds(-6.5, -12.0, -0.45, -1.2, 115.0, -0.14, "canal_water")

    # Patchwork of Buriram Rice Paddies (West behind site, South of canal, East across road)
    paddy_zones = [
        # West behind campus (Y = 100..225)
        (-90, 102, -10, 155, "paddy_green"),
        (-10, 102, 75, 152, "paddy_gold"),
        (75, 102, 155, 158, "paddy_green"),
        (155, 102, 238, 156, "paddy_gold"),
        (238, 102, 325, 155, "paddy_green"),
        (-90, 157, 45, 222, "paddy_gold"),
        (45, 157, 175, 222, "paddy_green"),
        (175, 157, 325, 222, "paddy_gold"),
        (-260, 224, 600, 415, "paddy_green"),
        (-260, -230, 600, -100, "paddy_green"),
        (-260, -100, -92, 224, "paddy_green"),
        (330, 102, 600, 224, "paddy_gold"),
        # South across canal (X = -95..-8)
        (-95, 2, -8, 52, "paddy_gold"),
        (-95, 54, -8, 100, "paddy_green"),
        (-95, -90, -8, -14, "paddy_green"),
        # East across front public road (Y = -98..-14)
        (0, -98, 95, -14, "paddy_gold"),
        (95, -98, 195, -14, "paddy_green"),
        (195, -98, 285, -14, "paddy_gold"),
        (285, -98, 345, -45, "paddy_green"),
    ]
    for x0, y0, x1, y1, mat_k in paddy_zones:
        ctx.box_bounds(x0 + 0.8, y0 + 0.8, -0.12, x1 - 0.8, y1 - 0.8, -0.02, mat_k)

    # Subtle low-detail village context houses North of site & along Hwy 3048 (matching satellite map!)
    village_houses = [
        # North residential cluster along Hwy 3048 (X = 335..415, Y = -45..130)
        (338, 22, 11, 8, 3.6, "village_roof_red"),
        (341, 44, 12, 9, 3.8, "village_roof_blue"),
        (342, 68, 10, 8, 3.4, "village_roof_grey"),
        (372, 18, 13, 9, 4.0, "village_roof_red"),
        (374, 42, 12, 8, 3.8, "village_roof_grey"),
        (376, 66, 11, 9, 3.5, "village_roof_blue"),
        (374, -24, 15, 10, 4.2, "village_roof_blue"),  # Near 3048 junction / 7-11 area
        (395, -36, 12, 9, 3.8, "village_roof_red"),
        # Existing white-roofed agricultural shed across East road near NE (visible on satellite!)
        (292, -24, 18, 11, 4.5, "plaster_white"),
        (274, -28, 14, 10, 4.2, "village_roof_red"),
    ]
    for hx, hy, wx, wy, hh, rmat in village_houses:
        ctx.box(hx, hy, hh * 0.5, wx, wy, hh, "village_wall")
        ctx.japanese_hip_roof(hx, hy, hh, wx + 1.2, wy + 1.2, 2.0, ridge_ratio=0.45, axis="X", mat_roof=rmat, mat_fascia="village_wall", curved_white_ridge=False)

    ctx.finish()

    # ── 6. LANDSCAPE TREES ALONG CAMPUS BOULEVARD & SURROUNDING HEDGEROWS ────
    # Roadside flowering trees inside campus front verge (clean spacing, never blocking gates!)
    for x in list(range(24, 138, 14)) + list(range(210, 294, 14)):
        t_mesh = bio["tree_gold"] if (x % 28 == 0) else bio["tree_b"]
        s = rng.uniform(0.85, 1.08)
        place_instance(f"Boulevard_Tree_{x}", t_mesh, (x, 16.4, 0.25), (s, s, s), rng.uniform(0, 6.28), "08 Landscape")

    # Clipped ornamental shrubs flanking the Drop-off semi-circular island
    for i in range(11):
        ang = math.pi * (0.12 + 0.76 * i / 10.0)
        sx_i = 172.0 + math.cos(ang) * 13.0
        sy_i = 4.9 + math.sin(ang) * 7.6
        s = rng.uniform(0.75, 1.05)
        place_instance(f"Island_Shrub_{i}", bio["shrub"], (sx_i, sy_i, 0.60), (s, s, s * 0.9), rng.uniform(0, 6.28), "08 Landscape")

    # Surrounding Huai Rat rural hedgerow trees (distant context — separate collection for crisp GLB performance)
    bg_pts = (
        [(x, rng.uniform(104, 114)) for x in range(-35, 345, 19)]
        + [(rng.uniform(-22, -10), y) for y in range(5, 105, 18)]
        + [(x, rng.uniform(-24, -16)) for x in range(15, 260, 26)]
        + [(rng.uniform(336, 348), y) for y in range(5, 85, 18)]
    )
    for idx, (bx, by) in enumerate(bg_pts):
        s = rng.uniform(1.15, 1.85)
        tm = rng.choice([bio["tree_a"], bio["tree_b"]])
        place_instance(f"Context_Tree_{idx}", tm, (bx, by, -0.05), (s, s, s * rng.uniform(0.9, 1.2)), rng.uniform(0, 6.28), "09 Surroundings Context")
