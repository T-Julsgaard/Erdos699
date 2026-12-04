"""Irreducible curves of degree <= 3 through many of the ten quartic points.
Degree 1, 2: through every subset fixing a unique curve.  Degree 3: unique cubics
with one prescribed double point and six simple points, or nine simple points."""
import itertools, pickle
import sympy as sp
from quartic_nef import PTS, cond_rows, kernel_Q, monos
from curves import mults, n, j


def curve_from(d, m):
    rows, N = cond_rows(d, m)
    ker = kernel_Q(rows, N)
    if len(ker) != 1:
        return None
    v = ker[0]
    F = sum(c * n ** a * j ** b for c, (a, b) in zip(v, monos(d)))
    F = sp.Poly(sp.expand(F * sp.ilcm(*[sp.Rational(c).q for c in v])), n, j)
    return F


found = {}


def add(F):
    for fac, _ in sp.factor_list(F.as_expr())[1]:
        P = sp.Poly(fac, n, j)
        if P.total_degree() == 0:
            continue
        mv = mults(P.as_expr())
        k = (P.total_degree(), mv)
        if sum(mv) >= 2 and k not in found:
            found[k] = str(P.as_expr())


idx = range(len(PTS))
for d, size in ((1, 2), (2, 5)):
    for S in itertools.combinations(idx, size):
        m = [1 if i in S else 0 for i in idx]
        F = curve_from(d, m)
        if F is not None:
            add(F)
for dbl in idx:
    others = [i for i in idx if i != dbl]
    for S in itertools.combinations(others, 6):
        m = [2 if i == dbl else (1 if i in S else 0) for i in idx]
        F = curve_from(3, m)
        if F is not None:
            add(F)
for S in itertools.combinations(idx, 9):
    m = [1 if i in S else 0 for i in idx]
    F = curve_from(3, m)
    if F is not None:
        add(F)

pickle.dump(found, open("curves2.pkl", "wb"))
print(len(found))
for (dg, mv), F in sorted(found.items(), key=lambda t: (t[0][0], -sum(t[0][1]))):
    print(dg, mv, F)
