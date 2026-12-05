"""B18: exact jet rank of a rounded curve-times-residual column at an index-eight corner (5 December 2026).

At a corner z (rows (2,1,1,0) for 72226), solve the cone program of verification/octic-b17/asymptotic-columns.py,
round at scale t: row multiplicities m_r = floor(t m_r*), curve exponents a_C = round(t a_C*), residual
multiplicities R_P = max(0, m_{r(P)} - sum_{C ni P} a_C). The residual degree DG is the least with
binom(DG+2,2) > #conditions (one spare dimension for a pencil). The jet matrix has one row per condition
d^a/dX^a d^b/dY^b G(P) = 0 (a+b < R_P, divided by a!b!) and one column per monomial X^i Y^j, i+j <= DG; its entries
are binom(i,a) binom(j,b) x^(i-a) y^(j-b) mod a prime. Full row rank modulo the prime implies full row rank over Q,
so the residual space has the expected dimension. Gain of the column F = prod C^{a_C} * G:
sum_r m_r c_r - (sum a_C deg C + DG).

Usage: python verification/octic-b18/jet-rank.py CORNER_INDEX T [PRIME]   (corner index into
verification/octic-72226/remaining-corners.json)
"""
import json, sys, math, time
import numpy as np
from math import comb
sys.path.insert(0, ".")
HERE = __file__.rsplit("/", 1)[0].rsplit("\\", 1)[0] if ("/" in __file__ or "\\" in __file__) else "."
B17 = HERE + "/../octic-b17/"
CK, t = int(sys.argv[1]), int(sys.argv[2])
P = int(sys.argv[3]) if len(sys.argv) > 3 else 2147483629
ARGS = sys.argv[:]
import os
cwd = os.getcwd(); os.chdir(B17)
sys.argv = [ARGS[0], "../octic-72226/remaining-corners.json", "[2,1,1,0]", "x"]
exec(open("asymptotic-columns.py").read().split("out = {}")[0])
os.chdir(cwd)
k = CK; z = fr[k]; capv = np.array(caps(z)); c.value = capv; prob.solve(solver="CLARABEL")
mm = np.floor(m.value * t + 1e-9).astype(int)
aa = np.round(a.value * t).astype(int)
act = np.nonzero(a.value > 1e-6)[0]          # curves used by the cone solution
def evaluate(mm, aa):
    Rp = np.maximum(0, rowof @ mm - Inc @ aa)
    need = int(sum(x * (x + 1) // 2 for x in Rp))
    DG = 0
    while (DG + 1) * (DG + 2) // 2 <= need: DG += 1
    return float(capv @ mm) - int(deg @ aa) - DG, Rp, need, DG
best = evaluate(mm, aa)[0]
improved = True
while improved:                               # coordinate local search on integer m_r and active a_C
    improved = False
    for kind, idx in [("m", r) for r in range(8)] + [("a", l) for l in act]:
        for step in (1, -1, 2, -2):
            m2, a2 = mm.copy(), aa.copy()
            if kind == "m": m2[idx] += step
            else: a2[idx] += step
            if (m2 < 0).any() or (a2 < 0).any(): continue
            g = evaluate(m2, a2)[0]
            if g > best + 1e-12: best, mm, aa, improved = g, m2, a2, True
gain, Rp, need, DG = evaluate(mm, aa)
EXTRA = int(os.environ.get("EXTRA", "0")); DG += EXTRA; gain -= EXTRA
Dcurve = int(deg @ aa)
if len(ARGS) > 4 and ARGS[4] == "norank":
    print(f"t={t}: gain {gain:.3f}, degree {Dcurve + DG}, conditions {need}"); sys.exit(0)
print(f"corner {k} {z} v={prob.value:.5f} t={t}: m={mm.tolist()} curve degree {Dcurve} ({int((aa>0).sum())} curves), "
      f"residual degree {DG}, conditions {need}, monomials {(DG+1)*(DG+2)//2}, gain {gain:.3f}")
# build jet matrix mod P
mons = [(i, d - i) for d in range(DG + 1) for i in range(d + 1)]
I = np.array([u for u, _ in mons], dtype=np.int64); J = np.array([v for _, v in mons], dtype=np.int64)
N = DG + 1
binom = np.zeros((N, N), dtype=np.int64)
for n_ in range(N):
    for r_ in range(n_ + 1): binom[n_, r_] = comb(n_, r_) % P
def powtab(x):
    out = np.ones(N, dtype=np.int64)
    for e in range(1, N): out[e] = out[e - 1] * x % P
    return out
rows_ = []
for kpt, (x0, y0) in enumerate(PTS):
    R = int(Rp[kpt])
    if R == 0: continue
    px, py = powtab(x0), powtab(y0)
    for a_ in range(R):
        for b_ in range(R - a_):
            ok = (I >= a_) & (J >= b_)
            ia = np.where(ok, I - a_, 0); jb = np.where(ok, J - b_, 0)
            v = binom[I, a_] * binom[J, b_] % P
            v = v * px[ia] % P * py[jb] % P
            rows_.append(np.where(ok, v, 0))
A = np.array(rows_, dtype=np.int64)
assert A.shape[0] == need
def rank_mod_p(A, p):
    A = A.copy() % p; nr, nc = A.shape; r = 0
    for col in range(nc):
        if r == nr: break
        piv = np.nonzero(A[r:, col])[0]
        if len(piv) == 0: continue
        pr = r + piv[0]
        if pr != r: A[[r, pr]] = A[[pr, r]]
        inv = pow(int(A[r, col]), p - 2, p)
        A[r, col:] = A[r, col:] * inv % p
        rest = np.nonzero(A[:, col])[0]; rest = rest[rest != r]
        if len(rest):
            f = A[rest, col][:, None]
            A[np.ix_(rest, np.arange(col, nc))] = (A[np.ix_(rest, np.arange(col, nc))] - f * A[r, col:][None, :]) % p
        r += 1
    return r
t0 = time.time()
try:
    import flint
    M = flint.nmod_mat(A.tolist(), P); rk = M.rank(); how = "flint"
except Exception as e:
    rk = rank_mod_p(A, P); how = "numpy"
print(f"jet matrix {A.shape[0]} x {A.shape[1]}: rank {rk} mod {P} ({how}, {time.time()-t0:.1f}s) -> "
      f"{'FULL ROW RANK, expected dimension' if rk == A.shape[0] else 'SPECIAL (rank deficit %d)' % (A.shape[0]-rk)}")
