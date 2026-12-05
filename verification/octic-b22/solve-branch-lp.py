# B22: exact certificates for the 58 open corners at 67376 x 3 branches (.0047,.5399), (.0199,.5099), (.0299,0), from the
# two pair alternatives with explicit thresholds (pair-thresholds.py). Same LP as verification/octic-67376/solve-branch-lp.py.
# Usage: python verification/octic-b22/solve-branch-lp.py W14_OWN OUT.json
import json, sys, time, collections, numpy as np
from fractions import Fraction as Q
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
D = sys.argv[1]
s = json.load(open(D + '/i8_screen_n67376all.json'))
cols = s['columns']; bad = s['results'][0]['bad']; rows = s['results'][0]['rows']
POINTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
use = [i for i, c in enumerate(cols) if c.get('unconditionally_nonzero') is True or c.get('virtual_block')]
deg = np.array([float(cols[i]['degree']) for i in use]); cov = np.array([cols[i]['cover'] for i in use], dtype=float)
nc = len(use)
A_ub = csr_matrix(np.hstack([-cov.T, np.array([[1.0 if sum(POINTS[k]) == t else 0 for t in range(8)] for k in range(36)])]))
A_eq = np.zeros((1, nc + 8)); A_eq[0, nc:] = 1
def caps(e):
    return [max(Q(0), 1 - sum(1 - Q(x, 10000) for r, x in zip(rows, e) if r == t)) for t in range(8)]
def solve(e):
    cp = caps(e)
    r = linprog(np.concatenate([deg, -np.array([float(c) for c in cp])]), A_ub=A_ub, b_ub=np.zeros(36), A_eq=A_eq, b_eq=[1],
                bounds=[(0, None)] * (nc + 8), method='highs')
    lam = r.x[:nc]
    sup = [(use[i], Q(round(lam[i] * 10**7), 10**7)) for i in range(nc) if lam[i] > 1e-9]
    sup = [(i, w) for i, w in sup if w > 0]
    # exact: mu_t = min over row-t points of sum w cover
    mu = [min(sum(w * cols[i]['cover'][k] for i, w in sup) for k in range(36) if sum(POINTS[k]) == t) for t in range(8)]
    gap = sum(m * c for m, c in zip(mu, cp)) - sum(w * cols[i]['degree'] for i, w in sup)
    return -r.fun, sup, mu, gap / sum(mu)
branches = [(47, 5399), (199, 5099), (299, 0)]
used = collections.Counter(); out = []; worst = None
for v in bad:
    for x, y in branches:
        e = [max(v[0], x), max(v[1], y), v[2], v[3]]
        g, sup, mu, gx = solve(e)
        assert gx > 0, (v, x, y)
        worst = gx if worst is None or gx < worst else worst
        for i, _ in sup: used[i] += 1
        out.append({'corner': v, 'branch': [x, y], 'weights': [[i, str(w)] for i, w in sup], 'gap': str(gx)})
print(f'all {len(out)} certificates exact-positive; least normalized gap', float(worst))
kinds = collections.Counter()
for i in used:
    c = cols[i]
    k = 'poly' if not c.get('virtual_block') else (c.get('source') or ('point_jet' if 'point_jet' in c else 'pair_jet'))
    kinds[k] += 1
print('distinct columns used', len(used), dict(kinds))
for i, cnt in used.most_common(12):
    c = cols[i]; print(i, cnt, 'deg', c['degree'], 'virtual' if c.get('virtual_block') else 'poly', 'even_n', c.get('even_n'), c.get('source'), (c.get('pair_source') or {}).get('file'), 'mu', c.get('mu'))
json.dump(out, open(sys.argv[2], 'w'))
