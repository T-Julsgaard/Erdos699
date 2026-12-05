"""B18: symmetric rounded curve-times-residual column and exact surjectivity of its symmetric jet map.

Rows of 72226 are X+Y=r, so the cone program of octic-b17/asymptotic-columns.py has an X<->Y symmetric optimum
(averaging a solution with its mirror does not increase the convex objective). This script solves it with mirror
constraints, rounds at scale t with a local search, and then checks that the map from symmetric polynomials of degree
<= DG to the symmetric jets of the residual multiplicities is surjective modulo a prime (full row rank). Plasma's
jet-nonvanishing lemma then gives an integer family of degree DG+1 with these multiplicities and no common zero at
any point with X+Y>7. The column degree is sum a_C deg C + DG + 1; the gain is sum_r m_r c_r minus that.

Usage: python verification/octic-b18/jet-rank-sym.py CORNER_INDEX T SLACK [norank]
  SLACK = extra residual degrees beyond the least DG with #symmetric monomials > #symmetric conditions.
"""
import json, sys, os, time
import numpy as np, cvxpy as cp
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))
CK, t, SLACK = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
NORANK = len(sys.argv) > 4 and sys.argv[4] == "norank"
CAPSLACK = int(os.environ.get("CAPSLACK", "0"))   # default 0 reproduces the B18/B21 columns
P = 2147483629
ARGS = sys.argv[:]
cwd = os.getcwd(); os.chdir(os.path.join(HERE, "..", "octic-b17"))
sys.argv = [ARGS[0], "../octic-72226/remaining-corners.json", "[2,1,1,0]", "x"]
exec(open("asymptotic-columns.py").read().split("out = {}")[0])
os.chdir(cwd)
key = {tuple(pts): l for l, (pts, d) in enumerate(curves)}
pidx = {p: i for i, p in enumerate(PTS)}
mirror = [key[tuple(sorted(pidx[(PTS[i][1], PTS[i][0])] for i in pts))] for pts, d in curves]
prob2 = cp.Problem(prob.objective, prob.constraints + [a == a[mirror]])
z = fr[CK]; capv = np.array(caps(z)); c.value = capv; prob2.solve(solver="CLARABEL")
print(f"corner {CK} {z}: symmetric cone value v={prob2.value:.5f}")
OFF = [i for i, (x, y) in enumerate(PTS) if x < y]; DIA = [i for i, (x, y) in enumerate(PTS) if x == y]
def nsym_cond(R):
    return sum(R[i] * (R[i] + 1) // 2 for i in OFF) + sum(sum(1 for a_ in range(R[i]) for b_ in range(a_, R[i] - a_)) for i in DIA)
def nsym_mon(D):
    return sum(1 for s in range(D + 1) for i in range(s // 2 + 1))
def evaluate(mm, aa):
    R = np.rint(np.maximum(0, rowof @ mm - Inc @ aa)).astype(int)
    need = nsym_cond(R); D = 0
    while nsym_mon(D) <= need: D += 1
    load = Inc.T @ R                                     # residual mass on each listed curve
    D = max(D, int(max(np.ceil((load - 1 + CAPSLACK) / deg))))  # restriction to a curve of degree d imposes <= d*D+1 conditions;
    # CAPSLACK > 0 leaves room for unions of curves (parallel lines meet at infinity, so k loaded lines lose ~k(k-1)/2)
    D += SLACK
    return float(capv @ mm) - int(deg @ aa) - D - 1, R, need, D
mm = np.floor(m.value * t + 1e-9).astype(int)
aa = np.round((a.value + a.value[mirror]) / 2 * t).astype(int)
act = sorted({min(l, mirror[l]) for l in np.nonzero(a.value > 1e-6)[0]})
best = evaluate(mm, aa)[0]; improved = True
while improved:
    improved = False
    for kind, idx in [("m", r) for r in range(8)] + [("a", l) for l in act]:
        for step in (1, -1, 2, -2):
            m2, a2 = mm.copy(), aa.copy()
            if kind == "m": m2[idx] += step
            else:
                a2[idx] += step
                if mirror[idx] != idx: a2[mirror[idx]] += step
            if (m2 < 0).any() or (a2 < 0).any(): continue
            g = evaluate(m2, a2)[0]
            if g > best + 1e-12: best, mm, aa, improved = g, m2, a2, True
gain, R, need, DG = evaluate(mm, aa)
print(f"t={t} slack={SLACK}: m={mm.tolist()}, curves {int((aa>0).sum())} of degree {int(deg @ aa)}, residual degree {DG}, "
      f"symmetric conditions {need}, symmetric monomials {nsym_mon(DG)}, column degree {int(deg @ aa) + DG + 1}, gain {gain:.3f}")
if NORANK: sys.exit(0)
mons = [(i, s - i) for s in range(DG + 1) for i in range(s // 2 + 1)]
N = DG + 1
binom = np.array([[comb(n_, r_) % P if r_ <= n_ else 0 for r_ in range(N)] for n_ in range(N)], dtype=object)
binom = binom.astype(np.int64)
I = np.array([u for u, _ in mons]); J = np.array([v for _, v in mons])
def powtab(x):
    o = np.ones(N, dtype=np.int64)
    for e in range(1, N): o[e] = o[e - 1] * x % P
    return o
def jetrow(x0, y0, a_, b_, px, py):
    def one(I_, J_):
        ok = (I_ >= a_) & (J_ >= b_)
        ia = np.where(ok, I_ - a_, 0); jb = np.where(ok, J_ - b_, 0)
        v = binom[I_, a_] * binom[J_, b_] % P * px[ia] % P * py[jb] % P
        return np.where(ok, v, 0)
    v = one(I, J); w = one(J, I)
    return np.where(I == J, v, (v + w) % P)
M = flint.nmod_mat(need, len(mons), P) if False else None
import flint
M = flint.nmod_mat(need, len(mons), P)
row = 0; t0 = time.time()
for i in OFF + DIA:
    x0, y0 = PTS[i]; px, py = powtab(x0), powtab(y0)
    for a_ in range(R[i]):
        for b_ in range(R[i] - a_):
            if x0 == y0 and b_ < a_: continue
            v = jetrow(x0, y0, a_, b_, px, py).tolist()
            for col, val in enumerate(v):
                if val: M[row, col] = val
            row += 1
assert row == need
t1 = time.time(); rk = M.rank()
print(f"symmetric jet matrix {need} x {len(mons)}: rank {rk} mod {P} (build {t1-t0:.0f}s, rank {time.time()-t1:.0f}s) -> "
      + ("SURJECTIVE" if rk == need else f"not surjective (deficit {need-rk})"))
if os.environ.get("OUTJSON"):
    json.dump({"corner_index": CK, "corner": z, "t": t, "slack": SLACK, "row_multiplicities": [int(x) for x in mm],
               "curve_exponents": {str([PTS[i] for i in curves[l][0]]): int(aa[l]) for l in np.nonzero(aa)[0]},
               "curve_degree": int(deg @ aa), "residual_degree": int(DG), "column_degree": int(deg @ aa) + int(DG) + 1,
               "gain": gain, "symmetric_conditions": int(need), "symmetric_monomials": len(mons), "rank": int(rk),
               "prime": P, "capslack": CAPSLACK, "surjective": bool(int(rk) == int(need))}, open(os.environ["OUTJSON"], "w"))
