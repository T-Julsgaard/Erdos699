"""B11: try to certify the 348 bad corners of class 72226 (rows (2,1,1,0)) after branching on new wide-shape edges.
For each bad corner v and edge with all targets above v, the children raise one target coordinate; all children
must get a positive LP gap with the screen's column pool (same LP as octic-67376/solve-branch-lp.py).
Usage: py b11lp.py SCREEN.json EDGES1.json [EDGES2.json ...]"""
import json, sys, collections, numpy as np
from fractions import Fraction as Q
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

s = json.load(open(sys.argv[1]))
cols = s['columns']; res = s['results'][0]; bad = res['bad']; rows = res['rows']
assert rows == [2, 1, 1, 0]
PR = (2, 3, 5, 7)
POINTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
use = [i for i, c in enumerate(cols) if c.get('unconditionally_nonzero') is True or c.get('virtual_block')]
deg = np.array([float(cols[i]['degree']) for i in use]); cov = np.array([cols[i]['cover'] for i in use], dtype=float)
nc = len(use)
A_ub = csr_matrix(np.hstack([-cov.T, np.array([[1.0 if sum(POINTS[k]) == t else 0 for t in range(8)] for k in range(36)])]))
A_eq = np.zeros((1, nc + 8)); A_eq[0, nc:] = 1


def caps(e):
    return [max(Q(0), 1 - sum(1 - Q(x, 10000) for r, x in zip(rows, e) if r == t)) for t in range(8)]


cache = {}


def gap(e):
    e = tuple(e)
    if e in cache: return cache[e]
    cp = caps(e)
    r = linprog(np.concatenate([deg, -np.array([float(c) for c in cp])]), A_ub=A_ub, b_ub=np.zeros(36), A_eq=A_eq, b_eq=[1],
                bounds=[(0, None)] * (nc + 8), method='highs')
    lam = r.x[:nc]
    sup = [(use[i], Q(round(lam[i] * 10 ** 7), 10 ** 7)) for i in range(nc) if lam[i] > 1e-9]
    sup = [(i, w) for i, w in sup if w > 0]
    mu = [min(sum(w * cols[i]['cover'][k] for i, w in sup) for k in range(36) if sum(POINTS[k]) == t) for t in range(8)]
    g = (sum(m * c for m, c in zip(mu, cp)) - sum(w * cols[i]['degree'] for i, w in sup)) / sum(mu) if sum(mu) else Q(-1)
    cache[e] = (float(g), sup)
    return cache[e]


# sanity: the stored bad corners have no positive gap
print('bad corners', len(bad), 'sample gaps', [round(gap(v)[0], 5) for v in bad[:5]], flush=True)
edges = []
for f in sys.argv[2:]:
    edges += json.load(open(f))['edges']
print('candidate edges', len(edges), flush=True)
T = [({PR.index(int(p)): a for p, a in e['targets'].items()}, e) for e in edges]


def certify(v, depth=0):
    """Return a list of (child, gap) certificates covering v, or None."""
    g, _ = gap(v)
    if g > 1e-7: return [(tuple(v), g)]
    if depth >= 2: return None
    cands = [(min(a - v[k] for k, a in t.items()), t, e) for t, e in T if all(a > v[k] for k, a in t.items())]
    cands.sort(key=lambda z: -z[0])
    for _, t, e in cands[:25]:
        out = []
        for k, a in t.items():
            w = list(v); w[k] = a
            sub = certify(w, depth + 1)
            if sub is None: break
            out += sub
        else:
            return out
    return None


ok = 0; fails = []
for n, v in enumerate(bad):
    c = certify(v)
    if c is None: fails.append(v)
    else: ok += 1
    if n % 25 == 0: print(n, 'certified', ok, 'failed', len(fails), flush=True)
print('certified', ok, 'of', len(bad), '; failing', len(fails), fails[:10], flush=True)
json.dump(dict(fails=fails), open('b11_fails.json', 'w'))
