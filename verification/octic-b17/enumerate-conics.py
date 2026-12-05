import itertools, json
import numpy as np
from fractions import Fraction
import sympy as sp
PTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
M = np.array([[x*x, x*y, y*y, x, y, 1] for x, y in PTS], dtype=float)
combos = np.array(list(itertools.combinations(range(36), 5)))
found = {}
B = 50000
for s in range(0, len(combos), B):
    c = combos[s:s+B]
    A = M[c]                       # (b,5,6)
    _, S, Vt = np.linalg.svd(A)
    good = S[:, 4] > 1e-6          # rank 5
    v = Vt[good, 5, :]             # null vectors
    vals = np.abs(M @ v.T)         # (36, b)
    scale = np.abs(v).max(axis=1)
    on = vals < 1e-7 * np.maximum(1, scale)[None, :] * 100
    cnt = on.sum(axis=0)
    for k in np.nonzero(cnt >= 6)[0]:
        key = tuple(np.nonzero(on[:, k])[0])
        if key not in found: found[key] = v[k]
# keep irreducible: exact conic through first 5 points, check det
out = []
for key, v in found.items():
    rowsM = sp.Matrix([[x*x, x*y, y*y, x, y, 1] for x, y in (PTS[i] for i in key)])
    ns = rowsM.nullspace()
    if len(ns) != 1: continue
    a, b, c, d, e, f = ns[0]
    det = sp.Matrix([[2*a, b, d], [b, 2*c, e], [d, e, 2*f]]).det()
    if det != 0:
        out.append([int(i) for i in key])
print(len(found), "conic point sets with >=6 points;", len(out), "irreducible")
json.dump(out, open("conics6.json", "w"))
