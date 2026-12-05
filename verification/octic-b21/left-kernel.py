"""B21 diagnostic: left kernel of the B18 symmetric jet matrix of a column that is not surjective, and its support.
At corner 851, t=675 the one kernel vector is supported on the lines X=0 and Y=3 (with mirrors); see the B21 note.
Usage (repository root, about five minutes): python verification/octic-b21/left-kernel.py CORNER_INDEX T SLACK"""
import sys, os, json, time
src = open("verification/octic-b18/jet-rank-sym.py").read()
src = src.replace("t1 = time.time(); rk = M.rank()", "t1=time.time(); rk=need")
src = src.split('print(f"symmetric jet matrix')[0]
sys.argv = ["verification/octic-b18/jet-rank-sym.py"] + sys.argv[1:4]
__file__ = os.path.abspath("verification/octic-b18/jet-rank-sym.py")
exec(src)
labels = []
for i in OFF + DIA:
    for a_ in range(R[i]):
        for b_ in range(R[i] - a_):
            if PTS[i][0] == PTS[i][1] and b_ < a_: continue
            labels.append((PTS[i], a_, b_))
t2 = time.time()
K, nul = M.transpose().nullspace()
print("left kernel dim", nul, "time", round(time.time()-t2))
from collections import defaultdict
for c_ in range(nul):
    sup = defaultdict(list)
    for r_ in range(need):
        if int(K[r_, c_]): sup[labels[r_][0]].append((labels[r_][1], labels[r_][2]))
    print("kernel vector", c_, "support points:", {p: (len(v), R[pidx[p]], min(a+b for a,b in v), max(a+b for a,b in v)) for p, v in sup.items()})
print("R:", {PTS[i]: int(R[i]) for i in OFF + DIA if R[i] > 0}, "DG", DG)
