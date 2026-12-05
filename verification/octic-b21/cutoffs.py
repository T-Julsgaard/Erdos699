"""B21: approximate height cutoffs of the cover. For each column in cover.json, recompute its rounding (jet-rank-sym.py,
deterministic), check that the row multiplicities match the column file, and compute the column-Hadamard bound log2 H of
its symmetric jet matrix as in verification/octic-b18/height-scan.py (sum of the largest M column norms, bounding every
maximal minor and adjugate entry). A covered corner closes inside the verified range when
(log2 H + 10^4) / gain <= RANGE bits, with gain the column's gain at that corner and 10^4 bits for the bounded factors of
the other rows (the B18/B20 estimate; not a full constant accounting).
Usage (repository root): python verification/octic-b21/cutoffs.py [RANGE_BITS, default 6957362]"""
import sys, os, json, math
import numpy as np
RANGE = int(sys.argv[1]) if len(sys.argv) > 1 else 6957362
cov = json.load(open("verification/octic-b21/cover.json"))["covered"]
heights = {}
for b in sorted({v["by"] for v in cov.values()}):
    col = json.load(open(f"verification/octic-b21/columns/{b}.json"))
    sys.argv = ['x', str(b), str(col["t"]), '0', 'norank']
    src = open('verification/octic-b18/jet-rank-sym.py').read().replace('if NORANK: sys.exit(0)', '').split('M = flint.nmod_mat(need')[0]
    g = {"__file__": os.path.abspath('verification/octic-b18/jet-rank-sym.py')}
    exec(src, g)
    assert [int(x) for x in g["mm"]] == col["row_multiplicities"] and int(g["need"]) == col["symmetric_conditions"]
    need, mons, R, PTS, OFF, DIA, DG = (g[k] for k in ("need", "mons", "R", "PTS", "OFF", "DIA", "DG"))
    N = DG + 1
    lb = np.array([[math.lgamma(n + 1) - math.lgamma(r + 1) - math.lgamma(n - r + 1) if r <= n else -np.inf for r in range(N)] for n in range(N)]) / math.log(2)
    I = np.array([u for u, _ in mons]); J = np.array([v for _, v in mons])
    m = np.full(len(mons), -np.inf); acc = np.zeros(len(mons))
    for i in OFF + DIA:
        x0, y0 = PTS[i]
        lx = math.log2(x0) if x0 else None; ly = math.log2(y0) if y0 else None
        for a_ in range(R[i]):
            for b_ in range(R[i] - a_):
                if x0 == y0 and b_ < a_: continue
                def one(I_, J_):
                    ok = (I_ >= a_) & (J_ >= b_)
                    ex = np.where(ok, I_ - a_, 0); ey = np.where(ok, J_ - b_, 0)
                    ok = ok & ((ex == 0) | (lx is not None)) & ((ey == 0) | (ly is not None))
                    val = lb[np.where(ok, I_, 0), a_] + lb[np.where(ok, J_, 0), b_] + ex * (lx or 0) + ey * (ly or 0)
                    return np.where(ok, val, -np.inf)
                v1 = one(I, J); v2 = one(J, I)
                v = np.where(I == J, v1, np.logaddexp2(v1, v2))
                # running log2 of the sum of squares per column
                nm = np.maximum(m, v); fin = np.isfinite(nm)
                acc = np.where(fin, acc * np.exp2(2 * np.where(fin, m - nm, 0)) + np.exp2(2 * np.where(fin, v - nm, 0)), acc)
                m = nm
    colnorm = m + 0.5 * np.log2(acc)
    heights[b] = float(np.sort(colnorm)[-need:].sum())
    print(f"column {b} t={col['t']}: column-Hadamard {heights[b]:.4e} bits", flush=True)
inside = {k: v for k, v in cov.items() if (heights[v["by"]] + 1e4) / v["gain"] <= RANGE}
cut = sorted((heights[v["by"]] + 1e4) / v["gain"] for v in cov.values())
print(f"{len(inside)} of {len(cov)} covered corners have cutoff <= 2^{RANGE}; median cutoff 2^{cut[len(cut)//2]:.3e}, "
      f"max 2^{cut[-1]:.3e}; range needed for all: {cut[-1]:.3e} bits")
json.dump({"range_bits": RANGE, "heights": heights, "inside": sorted(int(k) for k in inside),
           "cutoff_bits": {k: (heights[v["by"]] + 1e4) / v["gain"] for k, v in cov.items()}},
          open("verification/octic-b21/cutoffs.json", "w"), indent=0)
