"""A4 site step: draw windows A-F from the LandsD iB1000 map and test the seat in each.

Window rule (stated before running, applied the same way to all six):
  1. Work in a garden frame: u along the garden's north edge (west -> east), v perpendicular (north -> south), metres.
  2. Clear area = inside the garden boundary AND at least `clearance_m` from every mapped iB1000 line
     (paths, planters, structures, the boundary itself). Rasterised at `cell_m`.
  3. Each window is the largest clear rectangle, aligned with the garden edges, inside a `zone_m` x `zone_m` box
     centred on that window's A2 candidate point (A2 map, Part 1). Sides shorter than the seat (2.0 m) are not counted.
The outlines are therefore produced by this code from the map, not drawn by hand.

Seat test per window and per side (each side taken in turn as the walking edge):
  depth  = window size perpendicular to that side; length = size along it.
  A parallel seat (long side along the edge) is swept from the edge inward in 0.05 m steps; the A3 rule is applied
  for w = 0.75 / 1.00 / 1.50 m. Reported: the centre range that passes all three widths, at s = 60 % and s = 70 %.
"""
import json
import math

import numpy as np
from matplotlib.path import Path as MPath

from . import a3_workflow as wf

SIDES = ("north", "east", "south", "west")


def load_extract(path):
    return json.loads(open(path, encoding="utf8").read())


def frame(boundary):
    """Origin = NW corner of the garden; u along the longest edge pointing east; v pointing south."""
    pts = boundary[:]
    best = max(range(len(pts)), key=lambda i: math.dist(pts[i], pts[(i + 1) % len(pts)]))
    (x0, y0), (x1, y1) = pts[best], pts[(best + 1) % len(pts)]
    if x1 < x0:
        (x0, y0), (x1, y1) = (x1, y1), (x0, y0)
    ang = math.atan2(y1 - y0, x1 - x0)
    eu = (math.cos(ang), math.sin(ang))
    ev = (math.sin(ang), -math.cos(ang))                 # 90 deg clockwise of u = "south"
    # origin: the boundary vertex with the smallest (u, v) -> NW corner
    def uv0(p):
        return (p[0] * eu[0] + p[1] * eu[1], p[0] * ev[0] + p[1] * ev[1])
    umin = min(uv0(p)[0] for p in pts); vmin = min(uv0(p)[1] for p in pts)
    ox = umin * eu[0] + vmin * ev[0]; oy = umin * eu[1] + vmin * ev[1]
    return {"ox": ox, "oy": oy, "eu": eu, "ev": ev, "angle_deg": math.degrees(ang)}


def to_uv(F, pts):
    a = np.asarray(pts, float) - (F["ox"], F["oy"])
    return np.stack([a @ np.array(F["eu"]), a @ np.array(F["ev"])], axis=1)


def to_xy(F, uv):
    uv = np.asarray(uv, float)
    return uv[:, :1] * np.array(F["eu"]) + uv[:, 1:] * np.array(F["ev"]) + (F["ox"], F["oy"])


def _area(P):
    P = np.asarray(P, float)
    return 0.5 * abs(np.dot(P[:, 0], np.roll(P[:, 1], -1)) - np.dot(P[:, 1], np.roll(P[:, 0], -1)))


def clear_grid(ext, F, cfg):
    cell, clr = cfg["cell_m"], cfg["clearance_m"]
    B = to_uv(F, ext["garden_boundary"])
    U, V = B[:, 0].max(), B[:, 1].max()
    nu, nv = int(math.ceil(U / cell)), int(math.ceil(V / cell))
    uc = (np.arange(nu) + 0.5) * cell; vc = (np.arange(nv) + 0.5) * cell
    UU, VV = np.meshgrid(uc, vc)                                        # rows = v, cols = u
    inside = MPath(B).contains_points(np.c_[UU.ravel(), VV.ravel()]).reshape(UU.shape)
    blocked = np.zeros_like(inside)
    feats = [f for f in ext["features"] if f["layer"] != "Site_E"]          # site boundaries are not obstacles
    lines = [to_uv(F, f["pts"]) for f in feats] + [np.vstack([B, B[:1]])]
    pts = np.c_[UU.ravel(), VV.ravel()]
    garden_area = _area(B)
    for L in lines[:-1]:                                   # closed mapped shapes (planters, structures) are not clear
        if len(L) > 3 and np.allclose(L[0], L[-1]) and _area(L) < 0.5 * garden_area:
            blocked |= MPath(L).contains_points(pts).reshape(UU.shape)
    for L in lines:
        for (a, b) in zip(L[:-1], L[1:]):
            lo = np.minimum(a, b) - clr; hi = np.maximum(a, b) + clr
            iu0, iu1 = max(int(lo[0] / cell), 0), min(int(hi[0] / cell) + 1, nu)
            iv0, iv1 = max(int(lo[1] / cell), 0), min(int(hi[1] / cell) + 1, nv)
            if iu0 >= iu1 or iv0 >= iv1:
                continue
            pu = UU[iv0:iv1, iu0:iu1]; pv = VV[iv0:iv1, iu0:iu1]
            d = b - a; L2 = float(d @ d)
            t = np.clip(((pu - a[0]) * d[0] + (pv - a[1]) * d[1]) / L2, 0, 1) if L2 > 0 else 0
            dist = np.hypot(pu - (a[0] + t * d[0]), pv - (a[1] + t * d[1]))
            blocked[iv0:iv1, iu0:iu1] |= dist < clr
    return inside & ~blocked, B, (U, V)


def largest_rect(mask, min_cells):
    """Largest-area all-True axis-aligned rectangle with both sides >= min_cells (histogram method)."""
    nv, nu = mask.shape
    h = np.zeros(nu, int)
    best = (0, None)
    for r in range(nv):
        h = np.where(mask[r], h + 1, 0)
        stack = []
        for c in range(nu + 1):
            cur = h[c] if c < nu else 0
            start = c
            while stack and stack[-1][1] >= cur:
                s, hh = stack.pop()
                w = c - s
                if hh >= min_cells and w >= min_cells and hh * w > best[0]:
                    best = (hh * w, (s, c, r - hh + 1, r + 1))       # u0, u1, v0, v1 in cells
                start = s
            stack.append((start, cur))
    return best[1]


def draw_windows(ext, F, grid, cfg):
    cell, z = cfg["cell_m"], cfg["zone_m"]
    out = []
    for name, (au, av) in cfg["window_anchors_uv_m"].items():
        u0 = max(int((au - z / 2) / cell), 0); u1 = min(int((au + z / 2) / cell), grid.shape[1])
        v0 = max(int((av - z / 2) / cell), 0); v1 = min(int((av + z / 2) / cell), grid.shape[0])
        r = largest_rect(grid[v0:v1, u0:u1], int(round(cfg["seat_long_m"] / cell)))
        if r is None:
            out.append({"window": name, "found": False}); continue
        a, b, c, d = r
        rect = ((u0 + a) * cell, (u0 + b) * cell, (v0 + c) * cell, (v0 + d) * cell)
        corners = [(rect[0], rect[2]), (rect[1], rect[2]), (rect[1], rect[3]), (rect[0], rect[3])]
        rect = tuple(round(float(x), 2) for x in rect)
        out.append({"window": name, "found": True, "u0": rect[0], "u1": rect[1], "v0": rect[2], "v1": rect[3],
                    "size_u_m": round(rect[1] - rect[0], 2), "size_v_m": round(rect[3] - rect[2], 2),
                    "corners_hk1980": [[round(x, 2), round(y, 2)] for x, y in to_xy(F, corners)]})
    return out


def edge_dims(win, side):
    """Depth perpendicular to the side, and length along it."""
    return (win["size_v_m"], win["size_u_m"]) if side in ("north", "south") else (win["size_u_m"], win["size_v_m"])


def offset_range(depth, length, cfg, s_pct):
    """Centre distances (from the walking edge) of a parallel seat that pass all three widths."""
    if length < cfg["seat_long_m"] - 1e-9 or depth < cfg["seat_short_m"] - 1e-9:
        return []
    c = dict(cfg, window_m=depth, s_pct=s_pct)
    ok = []
    n = int(round((depth - cfg["seat_short_m"]) / cfg["sweep_step_m"]))
    for k in range(n + 1):
        d = cfg["seat_short_m"] / 2 + k * cfg["sweep_step_m"]
        rect = (d - cfg["seat_short_m"] / 2, d + cfg["seat_short_m"] / 2, 0.0, cfg["seat_long_m"])
        if all(wf.passes(*wf.evaluate(rect, "east", w, c), c) for w in cfg["widths_m"]):
            ok.append(round(d, 2))
    return ok


def _seg_dist(p, a, b):
    d = b - a; L2 = float(d @ d)
    t = 0.0 if L2 == 0 else min(max(float((p - a) @ d) / L2, 0.0), 1.0)
    return float(np.hypot(*(p - (a + t * d))))


def suggest_edges(wins, B):
    """Suggested walking edge = the window side nearest the garden boundary (where the perimeter routes run)."""
    ring = np.vstack([B, B[:1]])
    for win in wins:
        if not win["found"]:
            continue
        u0, u1, v0, v1 = win["u0"], win["u1"], win["v0"], win["v1"]
        sides = {"north": [(u, v0) for u in np.linspace(u0, u1, 9)], "south": [(u, v1) for u in np.linspace(u0, u1, 9)],
                 "west": [(u0, v) for v in np.linspace(v0, v1, 9)], "east": [(u1, v) for v in np.linspace(v0, v1, 9)]}
        dist = {}
        for side, pts in sides.items():
            dist[side] = float(np.mean([min(_seg_dist(np.array(p), a, b) for a, b in zip(ring[:-1], ring[1:])) for p in pts]))
        win["side_to_boundary_m"] = {k: round(v, 2) for k, v in dist.items()}
        win["suggested_edge"] = min(dist, key=dist.get)
    return wins


def independent_clearance(ext, F, wins):
    """Check each window without the raster: min distance from every mapped segment to the rectangle."""
    feats = [to_uv(F, f["pts"]) for f in ext["features"] if f["layer"] != "Site_E"]
    B = to_uv(F, ext["garden_boundary"]); ring = np.vstack([B, B[:1]])
    out = {}
    for win in wins:
        if not win["found"]:
            continue
        u0, u1, v0, v1 = win["u0"], win["u1"], win["v0"], win["v1"]
        rect = np.array([(u0, v0), (u1, v0), (u1, v1), (u0, v1), (u0, v0)])
        best = np.inf
        for L in feats + [ring]:
            for a, b in zip(L[:-1], L[1:]):
                # segment inside or crossing the rectangle -> 0
                if any(u0 < q[0] < u1 and v0 < q[1] < v1 for q in (a, b, (a + b) / 2)):
                    best = 0.0; break
                dmin = min(min(_seg_dist(c, a, b) for c in rect[:-1]),
                           min(_seg_dist(q, r0, r1) for q in (a, b) for r0, r1 in zip(rect[:-1], rect[1:])))
                best = min(best, dmin)
        inside = bool(MPath(B).contains_points(rect[:-1]).all())
        out[win["window"]] = (round(best, 3), inside)
    return out


def window_results(wins, cfg):
    rows = []
    for win in wins:
        if not win["found"]:
            continue
        for side in SIDES:
            depth, length = edge_dims(win, side)
            r60 = offset_range(depth, length, cfg, cfg["s_pct"])
            r70 = offset_range(depth, length, cfg, cfg["s_test_pct"])
            rows.append({
                "window": win["window"], "walking_edge": side,
                "suggested_edge": side == win.get("suggested_edge"),
                "depth_m": round(float(depth), 2), "length_m": round(float(length), 2),
                "seat_fits": bool(depth >= cfg["seat_short_m"] and length >= cfg["seat_long_m"]),
                "pass_centres_s60": f"{min(r60):.2f}-{max(r60):.2f}" if r60 else "none",
                "pass_centres_s70": f"{min(r70):.2f}-{max(r70):.2f}" if r70 else "none",
                "passes_s60": bool(r60), "passes_s70": bool(r70),
            })
    return rows


def seat_in_window(win, side, centre_from_edge, cfg):
    """Seat rectangle (u0, u1, v0, v1) parallel to `side`, centred along it, `centre_from_edge` m from it."""
    L, S = cfg["seat_long_m"], cfg["seat_short_m"]
    um, vm = (win["u0"] + win["u1"]) / 2, (win["v0"] + win["v1"]) / 2
    if side == "north":
        c = win["v0"] + centre_from_edge; return (um - L / 2, um + L / 2, c - S / 2, c + S / 2)
    if side == "south":
        c = win["v1"] - centre_from_edge; return (um - L / 2, um + L / 2, c - S / 2, c + S / 2)
    if side == "west":
        c = win["u0"] + centre_from_edge; return (c - S / 2, c + S / 2, vm - L / 2, vm + L / 2)
    c = win["u1"] - centre_from_edge; return (c - S / 2, c + S / 2, vm - L / 2, vm + L / 2)


def write_geojson(path, F, wins, seats):
    feats = []
    for win in wins:
        if not win["found"]:
            continue
        ring = to_xy(F, [(win["u0"], win["v0"]), (win["u1"], win["v0"]), (win["u1"], win["v1"]), (win["u0"], win["v1"]), (win["u0"], win["v0"])])
        feats.append({"type": "Feature", "properties": {"kind": "window", "window": win["window"], "size_u_m": win["size_u_m"],
                      "size_v_m": win["size_v_m"], "suggested_edge": win["suggested_edge"]},
                      "geometry": {"type": "Polygon", "coordinates": [[[round(x, 3), round(y, 3)] for x, y in ring]]}})
    for name, (u0, u1, v0, v1) in seats.items():
        ring = to_xy(F, [(u0, v0), (u1, v0), (u1, v1), (u0, v1), (u0, v0)])
        feats.append({"type": "Feature", "properties": {"kind": "seat_setout", "window": name},
                      "geometry": {"type": "Polygon", "coordinates": [[[round(x, 3), round(y, 3)] for x, y in ring]]}})
    gj = {"type": "FeatureCollection", "name": "windows_AF",
          "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::2326"}}, "features": feats}
    open(path, "w", encoding="utf8").write(json.dumps(gj, indent=1))


def write_dxf(path, F, wins, seats):
    """Minimal R12 DXF: closed polylines on layer WINDOWS_AF and SEAT_SETOUT, labels on WINDOW_LABELS (EPSG:2326, m)."""
    out = ["0", "SECTION", "2", "HEADER", "9", "$ACADVER", "1", "AC1009", "9", "$INSUNITS", "70", "6", "0", "ENDSEC",
           "0", "SECTION", "2", "ENTITIES"]

    def poly(layer, pts):
        out.extend(["0", "POLYLINE", "8", layer, "66", "1", "10", "0.0", "20", "0.0", "30", "0.0", "70", "1"])
        for x, y in pts:
            out.extend(["0", "VERTEX", "8", layer, "10", f"{x:.3f}", "20", f"{y:.3f}", "30", "0.0"])
        out.extend(["0", "SEQEND", "8", layer])

    for win in wins:
        if not win["found"]:
            continue
        pts = to_xy(F, [(win["u0"], win["v0"]), (win["u1"], win["v0"]), (win["u1"], win["v1"]), (win["u0"], win["v1"])])
        poly("WINDOWS_AF", pts)
        x, y = to_xy(F, [(win["u0"] + 0.4, win["v0"] + 1.2)])[0]
        out.extend(["0", "TEXT", "8", "WINDOW_LABELS", "10", f"{x:.3f}", "20", f"{y:.3f}", "30", "0.0", "40", "0.8",
                    "1", f"{win['window']} {win['size_u_m']:.1f} x {win['size_v_m']:.1f} m"])
    for name, (u0, u1, v0, v1) in seats.items():
        poly("SEAT_SETOUT", to_xy(F, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]))
    out.extend(["0", "ENDSEC", "0", "EOF"])
    open(path, "w", encoding="ascii", newline="\r\n").write("\n".join(out) + "\n")


def site_checks(ext, F, wins, rows, cfg):
    """Expected values: from the DXF vertex listing, the A3 sweep, hand calculation, and the raster tolerance."""
    checks = []

    def add(name, expected, observed, ok):
        checks.append({"n": f"S{len(checks) + 1}", "check": name, "expected": expected, "observed": observed,
                       "status": "PASS" if ok else "FAIL"})

    add("Garden frame angle (north edge, iB1000 vertices 9 -> 10)", "4.74 deg", round(F["angle_deg"], 2), abs(F["angle_deg"] - 4.74) < 0.01)
    B = to_uv(F, ext["garden_boundary"])
    add("Garden extent in the garden frame", "95.0 x 43.1 m", f"{B[:, 0].max():.1f} x {B[:, 1].max():.1f} m",
        abs(B[:, 0].max() - 95.0) < 0.1 and abs(B[:, 1].max() - 43.1) < 0.1)
    rt = np.abs(to_uv(F, to_xy(F, B)) - B).max()
    add("Garden frame round trip (HK1980 -> u,v -> HK1980)", "< 0.001 m", f"{rt:.1e}", rt < 1e-3)
    found = [w for w in wins if w["found"]]
    add("Windows found", "6 of 6 (A-F)", len(found), len(found) == 6)
    add("Every window side >= seat length 2.0 m", "True", str(all(min(w["size_u_m"], w["size_v_m"]) >= 2.0 for w in found)),
        all(min(w["size_u_m"], w["size_v_m"]) >= 2.0 for w in found))
    tol = cfg["clearance_m"] - cfg["cell_m"] / math.sqrt(2)
    ind = independent_clearance(ext, F, wins)
    add("Independent check: every window inside the garden boundary", "True for all six",
        str(all(v[1] for v in ind.values())), all(v[1] for v in ind.values()))
    add("Independent check: nearest mapped line to any window (segment distance, no raster)",
        f">= {tol:.2f} m (0.30 m clearance minus half a cell diagonal)", min(v[0] for v in ind.values()),
        min(v[0] for v in ind.values()) >= tol - 1e-9)
    r = offset_range(6.0, 6.0, cfg, cfg["s_pct"])
    add("Offset range in a 6.0 m deep window equals the A3 sweep", "2.00-2.15 m", f"{min(r):.2f}-{max(r):.2f}", (min(r), max(r)) == (2.0, 2.15))
    r = offset_range(6.0, 6.0, cfg, cfg["s_test_pct"])
    add("Offset range at s = 70 % (hand: centre 2.05 m -> 70 / 95 / 75 %; 2.10 m -> 65 % at w = 0.75)", "2.00-2.05 m",
        f"{min(r):.2f}-{max(r):.2f}", (min(r), max(r)) == (2.0, 2.05))
    r = offset_range(2.65, 2.0, cfg, cfg["s_pct"])
    add("Minimum depth for the full range (seat back at 2.15 + 0.5 m)", "2.65 m deep -> 2.00-2.15 m",
        f"{min(r):.2f}-{max(r):.2f}" if r else "none", bool(r) and (min(r), max(r)) == (2.0, 2.15))
    r1, r2 = offset_range(2.5, 2.0, cfg, cfg["s_pct"]), offset_range(2.45, 2.0, cfg, cfg["s_pct"])
    add("Shallowest window that passes", "2.50 m passes (centre 2.00 m only); 2.45 m fails",
        f"2.50 -> {r1}; 2.45 -> {r2 or 'none'}", r1 == [2.0] and not r2)
    add("Site scenarios", "6 windows x 4 walking edges = 24 rows", len(rows), len(rows) == 24)
    return checks


def site_sensitivity(ext, F, cfg):
    """How the window outlines depend on the two drawing assumptions: search box size and mapped-line clearance."""
    rows = []
    for clr in cfg["sens_clearance_m"]:
        c = dict(cfg, clearance_m=clr)
        grid, B, _ = clear_grid(ext, F, c)
        for zone in cfg["sens_zone_m"]:
            cz = dict(c, zone_m=zone)
            wins = suggest_edges(draw_windows(ext, F, grid, cz), B)
            res = window_results(wins, cz)
            for w in wins:
                if not w["found"]:
                    rows.append({"zone_m": zone, "clearance_m": clr, "window": w["window"], "size_u_m": "", "size_v_m": "",
                                 "sides_pass_s60_of_4": 0, "suggested_edge": ""}); continue
                rr = [r for r in res if r["window"] == w["window"]]
                rows.append({"zone_m": zone, "clearance_m": clr, "window": w["window"], "size_u_m": w["size_u_m"],
                             "size_v_m": w["size_v_m"], "sides_pass_s60_of_4": sum(r["passes_s60"] for r in rr),
                             "suggested_edge": w["suggested_edge"]})
    return rows
