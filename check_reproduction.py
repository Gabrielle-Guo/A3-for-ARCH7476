"""Compare a fresh run with the reference results.

Called at the end of run_all.py; can also be run on its own after run_all.py:
    python check_reproduction.py
"""
import csv
import sys
from pathlib import Path

TOL = 0.01
NUM = ("corridor_overlap_m2", "band_share_pct")
TABLES = [
    ("a3_scenarios.csv", ("variant", "edge_proxy", "w_m"), NUM, ("passes_rule",)),
    ("a4_window_size.csv", ("rule", "window_m", "variant", "edge_proxy", "w_m"), NUM, ("passes_rule",)),
    ("a4_site_results.csv", ("window", "walking_edge"), ("depth_m", "length_m"), ("pass_centres_s60", "pass_centres_s70", "suggested_edge")),
    ("a4_site_sensitivity.csv", ("zone_m", "clearance_m", "window"), ("size_u_m", "size_v_m"), ("sides_pass_s60_of_4",)),
]


def _key(r, cols):
    return tuple(f"{float(r[c]):.2f}" if c in ("w_m", "window_m", "zone_m", "clearance_m") else r[c] for c in cols)


def _load(path, cols):
    with open(path, encoding="utf8", newline="") as f:
        return {_key(r, cols): r for r in csv.DictReader(f)}


def _num(x):
    return None if x in ("", None) else float(x)


def compare(root):
    root = Path(root)
    msgs, ok = [], True
    for name, cols, num_cols, exact_cols in TABLES:
        new = _load(root / "outputs" / name, cols)
        ref = _load(root / "reference" / name.replace(".csv", "_reference.csv"), cols)
        problems = [] if set(new) == set(ref) else [f"{name}: scenario keys differ ({len(new)} new vs {len(ref)} reference)"]
        for key in sorted(set(new) & set(ref)):
            for col in num_cols:
                a, b = _num(new[key][col]), _num(ref[key][col])
                if (a is None) != (b is None) or (a is not None and abs(a - b) > TOL):
                    problems.append(f"{name} {key} {col}: got {new[key][col]}, reference {ref[key][col]}")
            for col in exact_cols:
                if new[key][col].strip().lower() != ref[key][col].strip().lower():
                    problems.append(f"{name} {key} {col} differs")
        if problems:
            ok = False
            msgs += problems
        else:
            msgs.append(f"{name}: all {len(ref)} rows match within {TOL}")
    return ok, msgs


if __name__ == "__main__":
    ok, msgs = compare(Path(__file__).resolve().parent)
    print(("REPRODUCED" if ok else "NOT REPRODUCED (expected if inputs/ were edited)") + ":")
    for m in msgs:
        print("  -", m)
    sys.exit(0 if ok else 1)
