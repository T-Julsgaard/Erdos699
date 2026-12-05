import json, sys
from math import gcd
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix
frontier_path, rows, use_conics, outp = sys.argv[1], json.loads(sys.argv[2]), sys.argv[3] == "1", sys.argv[4]
_d = json.load(open(frontier_path))
fr = _d["open_corners"] if "open_corners" in _d else [r for r in _d["by_rows"] if r["rows"] == rows][0]["frontier"]
I = 8
PTS = [(x, t - x) for t in range(I) for x in range(t + 1)]
lines = {}
for a in range(36):
    for b in range(a + 1, 36):
        (x1, y1), (x2, y2) = PTS[a], PTS[b]
        A, B = y2 - y1, x1 - x2
        g = gcd(A, B); A //= g; B //= g
        if A < 0 or (A == 0 and B < 0): A, B = -A, -B
        lines.setdefault((A, B, A * x1 + B * y1), set()).update([a, b])
curves = [(sorted(v), 1) for v in lines.values()]
if use_conics:
    curves += [(c, 2) for c in json.load(open("conics6.json"))]
nP, nC = 36, len(curves)
Aub = lil_matrix((nP + nC, nP + nC)); bub = np.zeros(nP + nC)
for k in range(nP): Aub[k, k] = 1
for l, (pts, d) in enumerate(curves):
    for k in pts:
        Aub[k, nP + l] = -1
        Aub[nP + l, k] = 1
    bub[nP + l] = d
Aub = csr_matrix(Aub)
cost = np.concatenate([np.zeros(nP), [d for _, d in curves]])
Aeq = np.zeros((I, nP + nC))
for k, (x, y) in enumerate(PTS): Aeq[x + y, k] = 1
def caps(z):
    return [max(0.0, 1 - sum(1 - x / 10000 for r, x in zip(rows, z) if r == t)) for t in range(I)]
def cover(z):
    res = linprog(cost, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=caps(z), bounds=[(0, None)] * (nP + nC), method="highs")
    return res.fun if res.status == 0 else None
vals = [cover(z) for z in fr]
ok = [v for v in vals if v is not None]
print(f"rows {rows}: {len(fr)} corners, {nC} curves; feasible {len(ok)}; cover<1: {sum(v < 1 - 1e-9 for v in ok)}; "
      f"min {min(ok):.4f} median {float(np.median(ok)):.4f}")
json.dump(vals, open(outp, "w"))
