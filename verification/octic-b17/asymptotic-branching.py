import json, os, sys
import numpy as np
ARGS = sys.argv[:]
# usage: python asymptotic-branching.py FRONTIER SELECTION.json DEPTH   (rows (2,1,1,0); FRONTIER in by_rows form)
sys.argv = [ARGS[0], ARGS[1], "[2,1,1,0]", "x"]
exec(open("asymptotic-columns.py").read().split("out = {}")[0])
PR = (2, 3, 5, 7)
cache = {}
def ok(z):
    z = tuple(z)
    if z not in cache:
        c.value = np.array(caps(z)); prob.solve(solver="CLARABEL"); cache[z] = prob.value < 1 - 1e-6
    return cache[z]
E = json.load(open("../../research/coordination/b11-handoff/wide-edges.json"))
E = E["edges"] if isinstance(E, dict) else E
E += json.load(open(os.environ["W14"] + "/own/i8_edges_2110.json"))["edges"]
E = [{PR.index(int(p)): a for p, a in e["targets"].items()} for e in E]
def children(z, e):
    out = []
    for i, a in e.items():
        w = list(z); w[i] = a; out.append(tuple(w))
    return out
memo = {}
def closes(z, depth):
    z = tuple(z)
    if ok(z): return True
    if depth == 0: return False
    key = (z, depth)
    if key in memo: return memo[key]
    app = [e for e in E if all(z[i] < a for i, a in e.items())]
    # rank edges by number of children passing immediately
    app.sort(key=lambda e: -sum(ok(ch) for ch in children(z, e)))
    res = False
    for e in app[:4]:
        if all(closes(ch, depth - 1) for ch in children(z, e)): res = True; break
    memo[key] = res
    return res
D = int(ARGS[3])
n = 0; bad = []
SEL = json.load(open(ARGS[2]))
for k, z in [(k, fr[k]) for k in SEL]:
    if closes(z, D): n += 1
    else: bad.append(k)
print(f"depth {D}: {n} of {len(SEL)} corners close (asymptotic columns + existing edges); LP calls {len(cache)}")
json.dump(bad, open(f"res_branch_bad_d{D}.json", "w"))
