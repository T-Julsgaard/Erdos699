"""Exact rational all-degree obstruction at one corner: point weights w with row sums = capacities (rounded down),
curve coefficients lam with w_P <= sum_{C ni P} lam_C, sum lam_C deg C < 1, each curve's own weighted incidence <= deg."""
import json, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix
from math import gcd
fr = [r for r in json.load(open(sys.argv[1]))["by_rows"] if r["rows"] == json.loads(sys.argv[2])][0]["frontier"]
rows = json.loads(sys.argv[2]); obs = json.load(open(sys.argv[3]))
k = min((v, k) for k, v in enumerate(obs) if v is not None)[1]
z = fr[k]
PTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
lines = {}
for a in range(36):
    for b in range(a + 1, 36):
        (x1, y1), (x2, y2) = PTS[a], PTS[b]
        A, B = y2 - y1, x1 - x2; g = gcd(A, B); A //= g; B //= g
        if A < 0 or (A == 0 and B < 0): A, B = -A, -B
        lines.setdefault((A, B, A * x1 + B * y1), set()).update([a, b])
curves = [(sorted(v), 1) for v in lines.values()] + [(cc, 2) for cc in json.load(open("conics6.json"))]
capsF = [max(Fr(0), 1 - sum(1 - Fr(x, 10000) for r, x in zip(rows, z) if r == t)) for t in range(8)]
# LP with margin: incidences <= deg*(1-eps) to leave room for rounding
nP, nC = 36, len(curves)
A = lil_matrix((nP + nC, nP + nC)); b = np.zeros(nP + nC)
for i in range(nP): A[i, i] = 1
for l, (pts, d) in enumerate(curves):
    for i in pts: A[i, nP + l] = -1; A[nP + l, i] = 1
    rowline = d == 1 and len({sum(PTS[i]) for i in pts}) == 1 and len(pts) == sum(PTS[pts[0]]) + 1
    b[nP + l] = d if (rowline and capsF[sum(PTS[pts[0]])] == 1) else d - 1e-6
Aeq = np.zeros((8, nP + nC))
for i, (x, y) in enumerate(PTS): Aeq[x + y, i] = 1
cost = np.concatenate([np.zeros(nP), [d for _, d in curves]])
res = linprog(cost, A_ub=csr_matrix(A), b_ub=b, A_eq=Aeq, b_eq=[float(c) for c in capsF], bounds=[(0, None)] * (nP + nC), method="highs")
lam = [Fr(x * (1 + 1e-5)).limit_denominator(10**7) if x > 1e-9 else Fr(0) for x in res.x[nP:]]
wf = res.x[:nP]
# exact w: scale each row to hit the exact capacity, then cap by coverage
w = []
for t in range(8):
    idx = [i for i, (x, y) in enumerate(PTS) if x + y == t]
    cov = {i: sum(lam[l] for l, (pts, d) in enumerate(curves) if i in pts) for i in idx}
    raw = [Fr(max(wf[i], 0)).limit_denominator(10**6) for i in idx]
    s = sum(raw); target = capsF[t]
    ww = {i: (r * target / s if s else Fr(0)) for i, r in zip(idx, raw)}
    w += [ww[i] for i in idx] if False else []
    for i in idx: w.append((i, ww[i], cov[i]))
W = {i: x for i, x, _ in w}
okcov = all(x <= cv for _, x, cv in w)
rowsum = all(sum(W[i] for i, (x, y) in enumerate(PTS) if x + y == t) == capsF[t] for t in range(8))
incv = [(float(sum(W[i] for i in pts) - d), pts) for pts, d in curves if sum(W[i] for i in pts) > d]
inc = not incv
print("incidence violations", len(incv), max(incv)[0] if incv else 0)
tot = sum(l * d for l, (_, d) in zip(lam, curves))
print("corner", z, "capacities", [float(c) for c in capsF])
print("exact checks: coverage", okcov, "row sums", rowsum, "incidences", inc, "sum lam*deg =", tot, float(tot))
viol = [(float(x - cv)) for _, x, cv in w if x > cv]
print("coverage violations", len(viol), max(viol) if viol else 0)
json.dump({"corner": z, "rows": rows, "w": {str(PTS[i]): str(x) for i, x in W.items()},
           "lam": [[curves[l][0], curves[l][1], str(x)] for l, x in enumerate(lam) if x]}, open("cert_obs14752.json", "w"))
