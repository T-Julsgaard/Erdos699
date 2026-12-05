"""B21 diagnostic: symmetric Castelnuovo peeling within the monomial surplus, leaving a remainder for dense rank.
Peels: a mirror pair of lines (L, sigma L) with load sum_{P in L} R_P <= D+1, degree D -> D-2; a row X+Y=c with orbit load
(diagonal point counted ceil(R/2)) <= floor(D/2)+1, D -> D-1; the diagonal X=Y with load <= D+1, D -> D-2 and R -> R-2 on it.
Each peel lowers the symmetric surplus nsym(D) - conditions by its waste (capacity - load); peels of least waste are taken
while the surplus stays at least KEEP. Bounded experiment.
Usage (repository root): python verification/octic-b21/hybrid-peeling.py CORNER_INDEX T SLACKS [KEEP]   e.g. 4 1350 0,1,2"""
import sys, os, itertools
from math import gcd
src = open("verification/octic-b18/jet-rank-sym.py").read().split("if NORANK: sys.exit(0)")[0]
CK, T = sys.argv[1], sys.argv[2]; SL = [int(x) for x in sys.argv[3].split(",")]; KEEP = int(sys.argv[4]) if len(sys.argv) > 4 else 10
sys.argv = ["verification/octic-b18/jet-rank-sym.py", CK, T, "0", "norank"]
__file__ = os.path.abspath("verification/octic-b18/jet-rank-sym.py")
exec(src)
P36 = [(x, y) for x in range(8) for y in range(8 - x)]
L = set()
for p, q in itertools.combinations(P36, 2):
    a, b = q[1]-p[1], p[0]-q[0]; g = gcd(abs(a), abs(b)); a//=g; b//=g
    if a < 0 or (a == 0 and b < 0): a, b = -a, -b
    L.add((a, b, a*p[0] + b*p[1]))
def pts(l): a, b, c = l; return [r for r in P36 if a*r[0]+b*r[1] == c]
def mir(l): a, b, c = l; return (b, a, c) if (b > 0 or (b == 0 and a > 0)) else (-b, -a, -c)
peels = []   # (kind, line)
seen = set()
for l in L:
    m = mir(l)
    if l in seen: continue
    seen.add(l); seen.add(m)
    if l == (1, -1, 0) or l == mir(l) and l[0] == l[1] == 0: pass
    if l[0] == l[1]: peels.append(("row", l))           # X+Y=c, self-mirror
    elif l[0] == -l[1] and l[2] == 0: peels.append(("diag", l))  # X=Y
    else: peels.append(("pair", l))
def nsym(D): return 0 if D < 0 else sum(s // 2 + 1 for s in range(D + 1))
def cdiag(R): return sum(s // 2 + 1 for s in range(R))
def conds(Rd):
    return sum(r*(r+1)//2 for p, r in Rd.items() if p[0] < p[1]) + sum(cdiag(r) for p, r in Rd.items() if p[0] == p[1])
def peel_eff(kind, l, Rd, D):
    P = pts(l)
    if kind == "pair":
        if D < 1: return None
        load = sum(Rd[p] for p in P); cap = D + 1; e = 2
    elif kind == "row":
        load = sum(Rd[p] for p in P if p[0] < p[1]) + sum((Rd[p] + 1) // 2 for p in P if p[0] == p[1]); cap = D // 2 + 1; e = 1
    else:
        if D < 1: return None
        load = sum(Rd[p] for p in P); cap = D + 1; e = 2
    if load == 0 or load > cap: return None
    return cap - load, load, e
def apply(kind, l, Rd):
    Rd = dict(Rd); P = pts(l)
    if kind == "pair":
        Q = set(P) | {(y, x) for x, y in P}
        for p in Q: Rd[p] = max(0, Rd[p] - (2 if (p in P and (p[1], p[0]) in P and p[0] == p[1]) else 1))
    elif kind == "row":
        for p in P: Rd[p] = max(0, Rd[p] - 1)
    else:
        for p in P: Rd[p] = max(0, Rd[p] - 2)
    return Rd
R0 = {PTS[i]: int(R[i]) for i in range(len(PTS))}
c0 = conds(R0)
for s in SL:
    D = DG + s; Rd = dict(R0); budget = nsym(D) - c0; steps = 0
    while True:
        best = None
        for kind, l in peels:
            e_ = peel_eff(kind, l, Rd, D)
            if e_ and e_[0] <= budget - KEEP and (best is None or e_[0] < best[0][0] or (e_[0] == best[0][0] and e_[1] > best[0][1])): best = (e_, kind, l)
        if best is None: break
        (w, load, e), kind, l = best
        Rd = apply(kind, l, Rd); D -= e; budget -= w; steps += 1
        assert nsym(D) - conds(Rd) == budget, (nsym(D) - conds(Rd), budget)
    print(f"T={T} slack {s} (gain after {gain - s:.3f}): {steps} peels, remainder degree {D}, conditions {conds(Rd)} (from {c0}), surplus {budget}", flush=True)
