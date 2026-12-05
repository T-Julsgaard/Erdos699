import json, sys, math
import numpy as np
ARGS = sys.argv[:]
sys.argv = [ARGS[0], "frontier-72226-bad.json", "[2,1,1,0]", "x"]
exec(open("asymptotic-columns.py").read().split("out = {}")[0])
res = json.load(open("asymptotic-72226.json"))
best = sorted(res.items(), key=lambda kv: kv[1]["v"])[:3]
for k, r in best:
    z = fr[int(k)]; c.value = np.array(caps(z)); prob.solve(solver="CLARABEL")
    capv = np.array(caps(z))
    for t in [50, 100, 200, 400, 800, 1600, 3200]:
        mm = np.floor(m.value * t + 1e-9).astype(int)       # row multiplicities
        aa = np.round(a.value * t).astype(int)
        Rp = np.maximum(0, rowof @ mm - Inc @ aa)
        need = int(sum(x * (x + 1) // 2 for x in Rp))
        DG = math.ceil((-3 + math.sqrt(9 + 8 * need)) / 2)
        while (DG + 1) * (DG + 2) // 2 <= need: DG += 1
        D = int(deg @ aa) + DG + 1
        gain = float(capv @ mm) - D
        print(f"corner {z} v={r['v']:.4f} t={t}: degree {D}, conditions {need}, gain {gain:.2f}")
        if gain > 0: break
