"""Least uniform raise (1e-4 units, bisection to 5) that brings the cone value v of each selected corner below VT.
Run from verification/octic-b17: python ../octic-b18/raise-to-target-v.py FRONTIER ROWS SELECTION.json OUT.json VT
(the B18 heights gauge uses VT = 0.99 on ../octic-72226/remaining-corners.json)."""
import json, sys
import numpy as np
ARGS = sys.argv[:]
sys.argv = [ARGS[0], ARGS[1], ARGS[2], "x"]
exec(open("asymptotic-columns.py").read().split("out = {}")[0])
sel = json.load(open(ARGS[3])); VT = float(ARGS[5])
def v(z):
    c.value = np.array(caps(z)); prob.solve(solver="CLARABEL"); return prob.value
res = {}
for k in sel:
    z = fr[k]; lo, hi = -1, 800
    if v(z) < VT: res[k] = 0; continue
    while hi - lo > 5:
        mid = (lo + hi) // 2
        if v([min(9999, x + mid) for x in z]) < VT: hi = mid
        else: lo = mid
    res[k] = hi
d = np.array(list(res.values()))
print(f"{len(d)} corners; least uniform raise for an asymptotic column (1e-4): median {int(np.median(d))}, 90th {int(np.percentile(d,90))}, max {d.max()}")
json.dump(res, open(ARGS[4], "w"))
