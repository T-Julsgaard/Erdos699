"""Add cubics to the curve family of qcover.py: through nine points, and through the site
tangent to its row line plus seven more points.  Exact kernels over Q.
Usage: py qcubics.py t0 r0"""
import sys, itertools, pickle
from fractions import Fraction as Fr
from math import comb
import sympy as sp
from qcover import PTS, mult, contact, n, j
sys.path.insert(0, '../quartic-two-adic-lp')
from quartic_nef import kernel_Q, rank_mod
s = (int(sys.argv[1]), int(sys.argv[2])); si = PTS.index(s)
ms = [(a, b) for a in range(4) for b in range(4 - a)]
def ev(p, al=0, be=0):
    return [comb(a, al) * comb(b, be) * p[0] ** (a - al) * p[1] ** (b - be) if a >= al and b >= be else 0 for a, b in ms]
fam = pickle.load(open(f'curves_{s[0]}{s[1]}.pkl', 'rb'))
seen = set(); new = []
def add(rows):
    if rank_mod(rows, 10) != 9: return
    v = kernel_Q(rows, 10)[0]
    if all(v[k] == 0 for k, (a, b) in enumerate(ms) if a + b == 3): return
    g = next(x for x in v if x != 0); v = tuple(x / g for x in v)
    if v in seen: return
    seen.add(v)
    F = sum(sp.Rational(x.numerator, x.denominator) * n**a * j**b for x, (a, b) in zip(v, ms))
    new.append((3, tuple(min(mult(F, p), 3) for p in PTS), contact(F, s), F))
for S in itertools.combinations(range(15), 9):
    add([ev(PTS[i]) for i in S])
others = [i for i in range(15) if i != si]
for S in itertools.combinations(others, 7):
    add([ev(s), ev(s, 0, 1)] + [ev(PTS[i]) for i in S])
print(len(new), 'cubics')
pickle.dump(fam + new, open(f'curves3_{s[0]}{s[1]}.pkl', 'wb'))
