"""B21 diagnostic: least slack for which greedy Castelnuovo line peeling certifies the residual of a B18 column.
Castelnuovo: if a line L carries residual load sum_{P in L} R_P <= D+1, then surjectivity of the jet map of R in degree D
follows from surjectivity of R - 1_L in degree D-1. Lines through two or more grid points and single points are tried,
the largest admissible load first. Bounded experiment, non-symmetric count.
Usage (repository root): python verification/octic-b21/line-peeling.py CORNER_INDEX T"""
import sys, os, itertools
from math import gcd
src = open("verification/octic-b18/jet-rank-sym.py").read().split("if NORANK: sys.exit(0)")[0]
CK,T = sys.argv[1], sys.argv[2]
sys.argv = ["verification/octic-b18/jet-rank-sym.py", CK, T, "0", "norank"]
__file__ = os.path.abspath("verification/octic-b18/jet-rank-sym.py")
exec(src)
P36 = [(x, y) for x in range(8) for y in range(8 - x)]
# all lines through >= 2 grid points
lines = set()
for p, q in itertools.combinations(P36, 2):
    a, b = q[1]-p[1], p[0]-q[0]; g = gcd(abs(a), abs(b)); a//=g; b//=g
    if a < 0 or (a == 0 and b < 0): a, b = -a, -b
    c = a*p[0] + b*p[1]
    lines.add(frozenset(r for r in P36 if a*r[0]+b*r[1] == c))
lines = [sorted(l) for l in lines] + [[p] for p in P36]
Rd = {PTS[i]: int(R[i]) for i in range(len(PTS))}
def peel(Rd, D):
    Rd = dict(Rd); steps = 0
    while any(Rd.values()):
        if D < 0: return False, steps, sum(Rd.values())
        best = None
        for L in lines:
            ld = sum(Rd[p] for p in L if Rd[p] > 0)
            if 0 < ld <= D + 1 and (best is None or ld > best[0]): best = (ld, L)
        if best is None: return False, steps, sum(Rd.values())
        for p in best[1]:
            if Rd[p] > 0: Rd[p] -= 1
        D -= 1; steps += 1
    return True, steps, D
lo, hi = 0, 1
while not peel(Rd, DG + hi)[0]: lo, hi = hi, hi * 2
while hi - lo > 1:
    mid = (lo + hi) // 2
    if peel(Rd, DG + mid)[0]: hi = mid
    else: lo = mid
print(f"T={T} DG={DG} gain={gain:.3f} least peeling slack {hi} -> gain after slack {gain-hi:.3f}", flush=True)
