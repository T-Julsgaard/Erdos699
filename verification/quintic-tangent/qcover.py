"""Index five (queue item B6): how much column order can contact along a row line exclude?

Points (n, j) = (t, r), 0 <= r <= t <= 4.  Group exponents x_p (row sums mu, nu, 1, 1, 1).
The contact site s = (t0, r0) sits on the row line n = t0, which carries a smooth power of size
beta = 1 - mu (t0 = 0) or 1 - nu (t0 = 1); rho is the column order of j - r0 at that prime.
A polynomial F of degree d with multiplicities m_p and contact K along n = t0 at s gives
   sum m_p x_p + w <= d,  w = min(K rho, beta + rho (m_s - 1)) <= K rho.
Curve family: all lines through two points, all conics through five points, and all conics
through s tangent to n = t0 there and through three more points.
  upper: max rho such that some x satisfies every family curve's own inequality;
  lower: max rho with x and a Bezout certificate: coefficients c_C >= 0, sum c_C deg C <= 1,
         the row line n = t0 has c >= rho and covers s only with c - rho, and the
         certificate covers x at every point.  (Every support curve also satisfies its own
         inequality, so curves dividing F factor out.)
Usage: py qcover.py mu nu t0 r0
"""
import sys, itertools
from fractions import Fraction as Fr
import sympy as sp
import numpy as np
from scipy.optimize import linprog

n, j = sp.symbols('n j')
PTS = [(t, r) for t in range(5) for r in range(t + 1)]
mon2 = [n**a * j**b for a in range(3) for b in range(3 - a)]

def mult(F, p):
    G = sp.expand(F.subs({n: n + p[0], j: j + p[1]}, simultaneous=True))
    P = sp.Poly(G, n, j)
    return min(a + b for (a, b) in P.monoms()) if not P.is_zero else 99

def contact(F, s):
    G = sp.expand(F.subs({n: s[0], j: j + s[1]}, simultaneous=True))
    if G == 0: return 99
    return min(m[0] for m in sp.Poly(G, j).monoms())

def curves(s):
    out = {}
    def add(F, d):
        F = sp.factor_terms(sp.expand(F))
        key = sp.srepr(sp.Poly(F, n, j).monic().as_expr())
        if key in out: return
        out[key] = (d, tuple(min(mult(F, p), d) for p in PTS), contact(F, s), F)
    for t in range(5): add(n - t, 1)
    for p, q in itertools.combinations(PTS, 2):
        add((n - p[0]) * (q[1] - p[1]) - (j - p[1]) * (q[0] - p[0]), 1)
    cs = sp.symbols('c0:6')
    gen = sum(c * m for c, m in zip(cs, mon2))
    def conic_from(conds):
        M = sp.Matrix([[sp.diff(e, c) for c in cs] for e in conds])
        ns = M.nullspace()
        if len(ns) == 1:
            F = sum(v * m for v, m in zip(ns[0], mon2))
            return F
    for S in itertools.combinations(PTS, 5):
        F = conic_from([gen.subs({n: p[0], j: p[1]}) for p in S])
        if F is not None and sp.Poly(F, n, j).total_degree() == 2: add(F, 2)
    others = [p for p in PTS if p != s]
    tang = sp.diff(gen, j).subs({n: s[0], j: s[1]})
    for S in itertools.combinations(others, 3):
        conds = [gen.subs({n: s[0], j: s[1]}), tang] + [gen.subs({n: p[0], j: p[1]}) for p in S]
        F = conic_from(conds)
        if F is not None and sp.Poly(F, n, j).total_degree() == 2: add(F, 2)
    return list(out.values())

def lp(mu, nu, s, fam, cert):
    t0, r0 = s; si = PTS.index(s)
    beta = 1 - mu if t0 == 0 else 1 - nu
    rowkey = [k for k, c in enumerate(fam) if c[0] == 1 and all((c[1][i] == 1) == (PTS[i][0] == t0) for i in range(15))][0]
    nC = len(fam); nx = 15
    # variables: x (15), rho, c (nC) if cert
    nv = nx + 1 + (nC if cert else 0)
    A, b, Aeq, beq = [], [], [], []
    for k, (d, m, K, F) in enumerate(fam):
        row = [0.0] * nv
        for i in range(15): row[i] = m[i]
        if k == rowkey:
            A.append(row); b.append(d - beta)          # the row line itself: v = beta exactly
        else:
            row[nx] = min(K, d) if m[si] > 0 else 0       # w <= K rho
            A.append(row); b.append(d)
    for t in range(5):
        row = [0.0] * nv
        for i, p in enumerate(PTS):
            if p[0] == t: row[i] = 1
        Aeq.append(row); beq.append([mu, nu, 1, 1, 1][t])
    if cert:
        for i in range(15):          # coverage: x_i - sum c_C m_C(i) (+ rho at the site for the row line) <= 0
            row = [0.0] * nv; row[i] = 1
            for k, (d, m, K, F) in enumerate(fam): row[nx + 1 + k] = -m[i]
            if i == si: row[nx] = 1
            A.append(row); b.append(0)
        row = [0.0] * nv; row[nx] = 1; row[nx + 1 + rowkey] = -1; A.append(row); b.append(0)
        row = [0.0] * nv
        for k, (d, m, K, F) in enumerate(fam): row[nx + 1 + k] = d
        A.append(row); b.append(1)
    cost = [0.0] * nv; cost[nx] = -1
    res = linprog(cost, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * nv, method='highs')
    return res

if __name__ == '__main__':
    mu, nu = float(Fr(sys.argv[1])), float(Fr(sys.argv[2])); s = (int(sys.argv[3]), int(sys.argv[4]))
    import pickle, os
    fn = (sys.argv[5] if len(sys.argv) > 5 else 'curves') + f'_{s[0]}{s[1]}.pkl'
    if os.path.exists(fn): fam = pickle.load(open(fn, 'rb'))
    else:
        fam = curves(s); pickle.dump(fam, open(fn, 'wb'))
    print(len(fam), 'curves;', sum(1 for c in fam if c[0] == 2), 'conics')
    for cert in (False, True):
        r = lp(mu, nu, s, fam, cert)
        print(('lower (certified)' if cert else 'upper (curve inequalities)'), 'rho =', round(r.x[15], 4) if r.status == 0 else r.message,
              ' x =', np.round(r.x[:15], 3) if r.status == 0 else '')
