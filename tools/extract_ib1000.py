"""Extract the Harbour Road Garden area from a LandsD iB1000 DXF tile into a small JSON file.

Usage: python tools/extract_ib1000.py <tile.dxf> inputs/ib1000_garden_extract.json
Only needed once; the JSON (not the full tile) is what the workflow reads.
Keeps every LWPOLYLINE, ARC/CIRCLE (as sampled polylines) and text label within 25 m of the garden.
Coordinates: Hong Kong 1980 Grid (EPSG:2326), metres, as in the tile.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dxfread import read  # noqa: E402

GARDEN_LABEL = "Harbour Road Garden"
PAD = 25.0


def bulge_points(xs, ys, bulge, closed):
    """Polyline vertices with arcs (DXF bulge) sampled every 1/8 of the arc."""
    pts, n = [], len(xs)
    for i in range(n if closed else n - 1):
        x0, y0, x1, y1 = xs[i], ys[i], xs[(i + 1) % n], ys[(i + 1) % n]
        pts.append((x0, y0))
        b = bulge.get(i, 0.0)
        c = math.hypot(x1 - x0, y1 - y0)
        if abs(b) > 1e-9 and c > 1e-9:
            th = 4 * math.atan(b)
            d = (c / 2) / math.tan(th / 2)
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            cx, cy = mx - (y1 - y0) / c * d, my + (x1 - x0) / c * d
            R = math.hypot(x0 - cx, y0 - cy)
            a0 = math.atan2(y0 - cy, x0 - cx)
            for k in range(1, 8):
                t = a0 + th * k / 8
                pts.append((cx + R * math.cos(t), cy + R * math.sin(t)))
    if not closed:
        pts.append((xs[-1], ys[-1]))
    return pts


def main(dxf, out):
    _, ents = read(dxf)
    E = [e for e in ents if e["sec"] == "ENTITIES"]
    label = next(e for e in E if e["type"] in ("MTEXT", "TEXT") and GARDEN_LABEL in e["text"])
    lx, ly = label["pts"][0]
    sites = [e for e in E if e["layer"] == "Site_E" and e["type"] == "LWPOLYLINE"]

    def contains(poly, x, y):
        inside, n = False, len(poly)
        for i in range(n):
            x0, y0 = poly[i]; x1, y1 = poly[(i + 1) % n]
            if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
                inside = not inside
        return inside

    garden = next(e for e in sites if contains(e["pts"], lx, ly))
    gx = [p[0] for p in garden["pts"]]; gy = [p[1] for p in garden["pts"]]
    box = (min(gx) - PAD, min(gy) - PAD, max(gx) + PAD, max(gy) + PAD)
    feats, labels = [], []
    for e in E:
        if not e["pts"]:
            continue
        if e["type"] == "LWPOLYLINE":
            pts = bulge_points(e["x"], e["y"], e["bulge"], bool(e["flags"] & 1))
            if e["flags"] & 1:
                pts = pts + [pts[0]]
        elif e["type"] in ("ARC", "CIRCLE"):
            cx, cy = e["pts"][0]; r = float(e["raw"]["40"][0])
            a0, a1 = (float(e["raw"]["50"][0]), float(e["raw"]["51"][0])) if e["type"] == "ARC" else (0.0, 360.0)
            if a1 < a0: a1 += 360.0
            pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / 16)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / 16))) for k in range(17)]
        elif e["type"] in ("MTEXT", "TEXT"):
            x, y = e["pts"][0]
            if box[0] <= x <= box[2] and box[1] <= y <= box[3]:
                txt = e["text"].split(";")[-1].replace("}", "").strip()
                labels.append({"layer": e["layer"], "x": round(x, 3), "y": round(y, 3), "text": txt})
            continue
        else:
            continue
        if any(box[0] <= x <= box[2] and box[1] <= y <= box[3] for x, y in pts):
            feats.append({"layer": e["layer"], "pts": [[round(x, 3), round(y, 3)] for x, y in pts]})
    data = {
        "source": "Lands Department, HKSAR, iB1000 digital topographic map, sheet T11-SW-10C (DXF), revision date 2026-09-27; "
                  "downloaded by the author 2026-12-01. Extract made with tools/extract_ib1000.py.",
        "crs": "EPSG:2326 Hong Kong 1980 Grid, metres",
        "garden_boundary": [[round(x, 3), round(y, 3)] for x, y in garden["pts"]],
        "features": feats, "labels": labels,
    }
    Path(out).write_text(json.dumps(data, ensure_ascii=False), encoding="utf8")
    print(f"garden boundary {len(garden['pts'])} vertices; {len(feats)} line features; {len(labels)} labels -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
