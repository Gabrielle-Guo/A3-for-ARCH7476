"""Minimal ASCII DXF reader (no dependencies): entities with layer, type, points, text."""
import sys
from collections import Counter, defaultdict

def pairs(path):
    with open(path, encoding="cp1252", errors="replace") as f:
        lines = f.read().splitlines()
    for i in range(0, len(lines) - 1, 2):
        yield lines[i].strip(), lines[i + 1].strip()

def read(path):
    section, ents, cur, header = None, [], None, {}
    hv = None
    it = pairs(path)
    for code, val in it:
        if code == "0" and val == "SECTION":
            c, name = next(it); section = name; continue
        if code == "0" and val == "ENDSEC":
            if cur: ents.append(cur); cur = None
            section = None; continue
        if section == "HEADER":
            if code == "9": hv = val
            elif hv: header.setdefault(hv, []).append(val)
        if section in ("ENTITIES", "BLOCKS"):
            if code == "0":
                if cur: ents.append(cur)
                cur = {"type": val, "layer": None, "pts": [], "x": [], "y": [], "text": "", "sec": section, "flags": 0, "raw": defaultdict(list), "bulge": {}}
                continue
            if cur is None: continue
            cur["raw"][code].append(val)
            if code == "8": cur["layer"] = val
            elif code == "10": cur["x"].append(float(val))
            elif code == "20": cur["y"].append(float(val))
            elif code == "42" and cur["type"] == "LWPOLYLINE" and cur["x"]:
                cur["bulge"][len(cur["x"]) - 1] = float(val)
            elif code in ("1", "3"): cur["text"] += val
            elif code == "70":
                try: cur["flags"] = int(val)
                except ValueError: pass
    for e in ents:
        e["pts"] = list(zip(e["x"], e["y"]))
    return header, ents

if __name__ == "__main__":
    h, ents = read(sys.argv[1])
    for k in ("$INSUNITS", "$EXTMIN", "$EXTMAX", "$LUNITS"):
        print(k, h.get(k))
    E = [e for e in ents if e["sec"] == "ENTITIES"]
    print("entities", len(E), "blocks-ents", len(ents) - len(E))
    print(Counter(e["type"] for e in E).most_common())
    lay = Counter((e["layer"], e["type"]) for e in E)
    for (l, t), n in sorted(lay.items(), key=lambda x: -x[1])[:80]:
        print(f"{n:6} {t:12} {l}")
