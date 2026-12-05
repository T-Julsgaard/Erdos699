"""Asymptotic column test: curve factors (lines, irreducible conics through >=6 grid points) times a residual
interpolant of expected dimension. Value v = min sum a_C deg C + ||R||_2 subject to sum_r m_r c_r = 1,
R_P >= m_r(P) - sum_{C ni P} a_C, R >= 0. v < 1 means a family with gain exists for large scaling, provided the
residual system is non-special (to be checked by an exact jet rank at a concrete degree)."""
import json, sys
from math import gcd
import numpy as np, cvxpy as cp
from scipy.sparse import lil_matrix
frontier_path, rows, outp = sys.argv[1], json.loads(sys.argv[2]), sys.argv[3]
sel = json.loads(sys.argv[4]) if len(sys.argv) > 4 else None
_d = json.load(open(frontier_path))
fr = _d["open_corners"] if "open_corners" in _d else [r for r in _d["by_rows"] if r["rows"] == rows][0]["frontier"]
PTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
lines = {}
for a in range(36):
    for b in range(a + 1, 36):
        (x1, y1), (x2, y2) = PTS[a], PTS[b]
        A, B = y2 - y1, x1 - x2; g = gcd(A, B); A //= g; B //= g
        if A < 0 or (A == 0 and B < 0): A, B = -A, -B
        lines.setdefault((A, B, A * x1 + B * y1), set()).update([a, b])
curves = [(sorted(v), 1) for v in lines.values()] + [(c, 2) for c in json.load(open("conics6.json"))]
Inc = lil_matrix((36, len(curves)))
for l, (pts, d) in enumerate(curves):
    for k in pts: Inc[k, l] = 1
Inc = Inc.tocsr()
deg = np.array([d for _, d in curves], float)
rowof = np.zeros((36, 8))
for k, (x, y) in enumerate(PTS): rowof[k, x + y] = 1
c = cp.Parameter(8)
m = cp.Variable(8, nonneg=True); a = cp.Variable(len(curves), nonneg=True); R = cp.Variable(36, nonneg=True)
import os as _os
if _os.environ.get("CURVECAP", "1") == "1":
    # residual degree Dg must also dominate the residual mass on every listed curve (else the curve is a fixed
    # component and the jet map is not surjective): Dg >= ||R||_2 and deg(C) Dg >= sum_{P in C} R_P.
    Dg = cp.Variable()
    prob = cp.Problem(cp.Minimize(deg @ a + Dg), [R >= rowof @ m - Inc @ a, c @ m == 1, Dg >= cp.norm(R, 2),
                      Inc.T @ R <= cp.multiply(deg, Dg)])
else:
    prob = cp.Problem(cp.Minimize(deg @ a + cp.norm(R, 2)), [R >= rowof @ m - Inc @ a, c @ m == 1])
def caps(z):
    return [max(0.0, 1 - sum(1 - x / 10000 for r, x in zip(rows, z) if r == t)) for t in range(8)]
out = {}
ks = sel if sel is not None else range(len(fr))
for k in ks:
    c.value = np.array(caps(fr[k]))
    prob.solve(solver="CLARABEL")
    out[k] = {"v": prob.value, "m": list(np.round(m.value, 5))}
vals = [o["v"] for o in out.values()]
print(f"rows {rows}: {len(vals)} corners; v<1: {sum(v < 1 - 1e-6 for v in vals)}; min {min(vals):.4f} median {float(np.median(vals)):.4f} max {max(vals):.4f}")
json.dump(out, open(outp, "w"))
