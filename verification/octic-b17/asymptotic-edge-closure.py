import json, os, sys
import numpy as np
ARGS = sys.argv[:]
sys.argv = [ARGS[0], "frontier-72226-bad.json", "[2,1,1,0]", "x"]
exec(open("asymptotic-columns.py").read().split("out = {}")[0])
def v(z):
    c.value = np.array(caps(z)); prob.solve(solver="CLARABEL"); return prob.value
PR = (2, 3, 5, 7)
out = []
for z in fr:
    th = {}
    for i, p in enumerate(PR):
        def ok(x):
            w = list(z); w[i] = x; return v(w) < 1 - 1e-6
        if ok(z[i]): th[p] = z[i]; continue
        if not ok(9999): th[p] = None; continue
        lo, hi = z[i], 9999
        while hi - lo > 2:
            mid = (lo + hi) // 2
            if ok(mid): hi = mid
            else: lo = mid
        th[p] = hi
    out.append({"corner": z, "theta": th})
json.dump(out, open("theta_asym72226.json", "w"))
E = json.load(open("../../research/coordination/b11-handoff/wide-edges.json"))
E = E["edges"] if isinstance(E, dict) else E
E += json.load(open(os.environ["W14"] + "/own/i8_edges_2110.json"))["edges"]
closed = 0; defs = []
for r in out:
    t = r["theta"]; best = -10**9
    for e in E:
        best = max(best, min((a - t[int(p)]) if t[int(p)] is not None else -10**9 for p, a in e["targets"].items()))
    if best >= 0: closed += 1
    else: defs.append(best)
print("edges", len(E), "closed by one edge with asymptotic columns:", closed, "of", len(out))
if defs: print("unclosed deficits (1e-4): median", int(np.median(defs)), "worst", min(defs))
