"""B19: per-prime thresholds theta_p at the 72226 residual corners: the least value of z_p alone (others fixed) with
cone value v <= VT (default .99) in the asymptotic-column program of octic-b17 (run with CURVECAP=0; the curve caps
never bind asymptotically). Bisection to 2/10000. Run from verification/octic-b17:
  CURVECAP=0 python ../octic-b19/thresholds-v99.py ../octic-72226/remaining-corners.json OUT.json [VT]"""
import json, sys
import numpy as np
ARGS = sys.argv[:]
sys.argv = [ARGS[0], ARGS[1], "[2,1,1,0]", "x"]
exec(open("asymptotic-columns.py").read().split("out = {}")[0])
VT = float(ARGS[3]) if len(ARGS) > 3 else 0.99
def v(z):
    c.value = np.array(caps(z)); prob.solve(solver="CLARABEL"); return prob.value
PR = (2, 3, 5, 7); out = []
for z in fr:
    th = {}
    for i, p in enumerate(PR):
        def ok(x):
            w = list(z); w[i] = x; return v(w) <= VT
        if ok(z[i]): th[p] = z[i]; continue
        if not ok(9999): th[p] = None; continue
        lo, hi = z[i], 9999
        while hi - lo > 2:
            mid = (lo + hi) // 2
            if ok(mid): hi = mid
            else: lo = mid
        th[p] = hi
    out.append({"corner": z, "theta": th})
json.dump(out, open(ARGS[2], "w"))
gaps = np.array([[(r["theta"][p] - r["corner"][i]) if r["theta"][p] is not None else np.nan for i, p in enumerate(PR)] for r in out])
print(f"{len(out)} corners; one-coordinate raises to v<={VT}: median {np.nanmedian(gaps,0)}, max {np.nanmax(gaps,0)}, "
      f"impossible alone {np.isnan(gaps).sum(0)}")
