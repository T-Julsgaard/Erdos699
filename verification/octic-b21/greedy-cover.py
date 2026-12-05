"""B21: greedy cover of the 72226 residual corners by exact high-degree columns (B18 construction).
Repeatedly take the uncovered corner of least cone value v (< VMAX), find the least scale t (step 25) whose rounded
symmetric column (curve caps, slack 0) has positive gain and at most CMAX symmetric conditions, certify surjectivity
of its jet matrix modulo a prime (verification/octic-b18/jet-rank-sym.py), and mark every residual corner where the
same column has positive gain. Columns are written to columns/<corner>.json; the cover to cover.json.
Usage (repository root): python verification/octic-b21/greedy-cover.py VALUES.json VMAX CMAX"""
import json, sys, os, subprocess, math
import numpy as np
vals = json.load(open(sys.argv[1])); VMAX = float(sys.argv[2]); CMAX = int(sys.argv[3])
fr = json.load(open("verification/octic-72226/remaining-corners.json"))["open_corners"]
rows = [2, 1, 1, 0]
def caps(z):
    return np.array([max(0.0, 1 - sum(1 - x / 10000 for r, x in zip(rows, z) if r == t)) for t in range(8)])
CAP = np.array([caps(z) for z in fr])
os.makedirs("verification/octic-b21/columns", exist_ok=True)
covered = {}; tried = set()
if os.path.exists("verification/octic-b21/cover.json"):
    st = json.load(open("verification/octic-b21/cover.json")); covered = {int(k): v for k, v in st["covered"].items()}; tried = set(st["tried"])
order = sorted((v["v"], int(k)) for k, v in vals.items() if v["v"] < VMAX)
for v, k in order:
    if k in covered or k in tried: continue
    tried.add(k)
    t = max(100, int(math.ceil(2.0 / (1 - v) / 25) * 25)); col = None
    while True:
        out = subprocess.run([sys.executable, "verification/octic-b18/jet-rank-sym.py", str(k), str(t), "0", "norank"],
                             capture_output=True, text=True).stdout
        line = [l for l in out.splitlines() if l.startswith("t=")][-1]
        gain = float(line.split("gain ")[1]); cond = int(line.split("symmetric conditions ")[1].split(",")[0])
        if cond > CMAX: break
        if gain > 0:
            fn = f"verification/octic-b21/columns/{k}.json"
            subprocess.run([sys.executable, "verification/octic-b18/jet-rank-sym.py", str(k), str(t), "0"],
                           capture_output=True, text=True, env={**os.environ, "OUTJSON": fn})
            c = json.load(open(fn))
            if c["surjective"]: col = c; break
        t += 25
    if col:
        g = CAP @ np.array(col["row_multiplicities"]) - col["column_degree"]
        new = [i for i in np.nonzero(g > 0)[0] if int(i) not in covered]
        for i in new: covered[int(i)] = {"by": k, "gain": round(float(g[i]), 4)}
        print(f"corner {k} v={v:.5f}: column t={col['t']} degree {col['column_degree']} gain {col['gain']:.3f} "
              f"conditions {col['symmetric_conditions']} -> covers {len(new)} new, total {len(covered)}", flush=True)
    else:
        print(f"corner {k} v={v:.5f}: no surjective positive-gain column within {CMAX} conditions", flush=True)
    json.dump({"covered": covered, "tried": sorted(tried)}, open("verification/octic-b21/cover.json", "w"))
print("done; covered", len(covered), flush=True)
