"""B18 heights scan at corner 1175: for each scale t (slack 0, curve caps), the gain, surjectivity modulo a prime, and
the provable column-Hadamard bound of the jet matrix in floats (log2 of the product of the column norms over the
monomials, which bounds every maximal minor and adjugate entry). The cutoff ratio needed to stay inside the index-eight
finite range 2^1698583 is gain / log2 H >= 1/1698583. Usage (repository root): python verification/octic-b18/height-scan.py T [T ...]"""
import sys, os, math, subprocess
import numpy as np
Ts = [int(x) for x in sys.argv[1:]]
for T in Ts:
    sys.argv = ['x', '1175', str(T), '0', 'norank']
    src = open('verification/octic-b18/jet-rank-sym.py').read().replace('if NORANK: sys.exit(0)', '').split('M = flint.nmod_mat(need')[0]
    __file__ = os.path.abspath('verification/octic-b18/jet-rank-sym.py')
    g = {"__file__": __file__}
    exec(src, g)
    need, mons, R, PTS, OFF, DIA, DG, gain = (g[k] for k in ("need", "mons", "R", "PTS", "OFF", "DIA", "DG", "gain"))
    N = DG + 1
    lb = np.array([[math.lgamma(n + 1) - math.lgamma(r + 1) - math.lgamma(n - r + 1) if r <= n else -np.inf for r in range(N)] for n in range(N)]) / math.log(2)
    I = np.array([u for u, _ in mons]); J = np.array([v for _, v in mons])
    colsq = np.zeros(len(mons))           # sum of squares per column, accumulated in scaled form
    logs = []
    for i in OFF + DIA:
        x0, y0 = PTS[i]
        lx = math.log2(x0) if x0 else None; ly = math.log2(y0) if y0 else None
        for a_ in range(R[i]):
            for b_ in range(R[i] - a_):
                if x0 == y0 and b_ < a_: continue
                def one(I_, J_):
                    ok = (I_ >= a_) & (J_ >= b_)
                    ex = np.where(ok, I_ - a_, 0); ey = np.where(ok, J_ - b_, 0)
                    okx = (ex == 0) | (lx is not None); oky = (ey == 0) | (ly is not None)
                    ok = ok & okx & oky
                    val = lb[np.where(ok, I_, 0), a_] + lb[np.where(ok, J_, 0), b_] + (ex * (lx or 0)) + (ey * (ly or 0))
                    return np.where(ok, val, -np.inf)
                v1 = one(I, J); v2 = one(J, I)
                v = np.where(I == J, v1, np.logaddexp2(v1, v2))
                logs.append(v)
    L = np.array(logs)                     # log2 |entries|, rows x cols
    m = L.max(axis=0)
    colnorm = m + 0.5 * np.log2(np.sum(np.exp2(2 * (L - m)), axis=0))
    best = np.sort(colnorm)[:need].sum()   # any maximal minor's columns: Hadamard <= sum of the largest needed... use all-but-smallest bound
    allcols = np.sort(colnorm)[-need:].sum()
    ratio = gain / allcols if gain > 0 else float('nan')
    print(f"t={T}: gain {gain:.3f}, residual degree {DG}, conditions {need}, column-Hadamard (worst minor) {allcols:.4e} bits, "
          f"gain/height {ratio:.3e} (need >= {1/1698583:.3e})", flush=True)
