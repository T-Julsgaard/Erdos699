"""Replay for the index-five contact barrier (queue item B6, 5 December 2026).

Each certificate in verification/quintic-tangent/cert_*.json gives a profile (mu, nu), a contact
site s = (t0, r0) on the row line n = t0, a column order rho, group exponents x at the fifteen
low-label points (t, r), 0 <= r <= t <= 4, and support curves C with coefficients c_C.

The checker recomputes, in exact arithmetic and from the curves themselves:
  * the row sums of x: mu, nu, 1, 1, 1;
  * for every irreducible factor G of every support curve, its own inequality
        sum_p mult_p(G) x_p + w(G) <= deg G,
    with w = beta for the row line n = t0 (beta = 1 - mu or 1 - nu) and w = K rho otherwise,
    K the contact of G with n = t0 at s (zero when G misses s);
  * the coverage sum_C c_C mult_p(C) >= x_p, where the row line n = t0 covers s only with
    c_row - rho, and c_row >= rho;
  * the total sum_C c_C deg C <= 1.
Then for every polynomial F with multiplicities m_p and contact K along n = t0 at s, Bezout with the
support curves gives sum m_p x_p + K rho <= deg F after removing common factors, so no polynomial
excludes this column order at this profile.

Usage: py verification/check-quintic-contact.py
"""
import glob, json, os
from fractions import Fraction as Fr
import sympy as sp

n, j = sp.symbols('n j')
PTS = [(t, r) for t in range(5) for r in range(t + 1)]


def mult(F, p):
    G = sp.Poly(sp.expand(F.subs({n: n + p[0], j: j + p[1]}, simultaneous=True)), n, j)
    return min(a + b for a, b in G.monoms())


def contact(F, s):
    G = sp.expand(F.subs({n: s[0], j: j + s[1]}, simultaneous=True))
    if G == 0:
        return None                      # F contains the row line
    return min(m[0] for m in sp.Poly(G, j).monoms())


def check(path):
    c = json.load(open(path))
    mu, nu, rho = Fr(c['mu']), Fr(c['nu']), Fr(c['rho'])
    s = tuple(c['site']); si = PTS.index(s)
    beta = 1 - mu if s[0] == 0 else 1 - nu
    x = [Fr(v) for v in c['x']]
    assert x[0] == mu and all(v >= 0 for v in x)
    for t, tot in enumerate((mu, nu, 1, 1, 1)):
        assert sum(x[i] for i, p in enumerate(PTS) if p[0] == t) == tot, 'row sum'
    cover = [Fr(0)] * 15; total = Fr(0); c_row = Fr(0); factors = 0
    for sup in c['support']:
        F = sp.sympify(sup['F']); cc = Fr(sup['c']); d = sp.Poly(F, n, j).total_degree()
        assert d == sup['deg'] and cc > 0
        m = [mult(F, p) for p in PTS]
        for i in range(15):
            cover[i] += cc * m[i]
        total += cc * d
        if sp.expand(sp.Poly(F, n, j).monic().as_expr() - (n - s[0])) == 0:
            c_row += cc
        for G, e in sp.factor_list(F)[1]:
            dg = sp.Poly(G, n, j).total_degree(); mg = [mult(G, p) for p in PTS]
            K = contact(G, s)
            w = beta if K is None else (K * rho if mg[si] else 0)
            assert sum(Fr(a) * b for a, b in zip(mg, x)) + w <= dg, ('factor inequality', str(G))
            factors += 1
    assert c_row >= rho, 'row line coefficient'
    cover[si] -= rho
    assert all(cover[i] >= x[i] for i in range(15)), 'coverage'
    assert total <= 1, 'total'
    print(f"{os.path.basename(path)}: (mu, nu) = ({mu}, {nu}), site {s}, rho = {rho}: "
          f"{len(c['support'])} curves, {factors} irreducible factors, total {float(total):.6f}")


here = os.path.dirname(os.path.abspath(__file__))
paths = sorted(glob.glob(os.path.join(here, 'quintic-tangent', 'cert_*.json')))
assert paths, 'no certificates'
for p in paths:
    check(p)
print('All certificates verified.')
