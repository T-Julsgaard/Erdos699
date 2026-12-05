"""Exact check of an all-degree curve obstruction at one index-eight frontier corner (queue item B17).

The certificate gives rational point weights w_P on the 36 points (x, y), x + y <= 7, and rational coefficients
lam_C on lines and irreducible conics C through grid points. The checker verifies, in exact arithmetic:
  1. each row sum of w equals the corner's capacity c_r = max(0, 1 - sum_{p: r_p = r}(1 - z_p)) (Appendix C);
  2. every listed curve passes exactly through its listed points and through no other grid point; conics are irreducible (nonzero determinant);
  3. coverage: w_P <= sum of lam_C over listed curves C through P;
  4. each listed curve's own weighted incidence is at most its degree;
  5. sum lam_C deg C < 1.
Then for any nonzero F in C[X, Y] with order >= mu_r at each point of row r: for an irreducible factor D not among
the listed curves, Bezout gives sum_{P in C} mult_P D <= deg C deg D, so sum_P w_P mult_P D <= (sum lam deg) deg D;
for a listed curve, (4) gives the same bound with constant 1. Summing over factors, sum_r mu_r c_r <= deg F.
So no polynomial column of any degree has positive gain at this corner (algebraic proof, given the corner).

Usage: python verification/octic-b17/check-curve-obstruction.py verification/octic-b17/curve-obstruction-14752.json
"""
import json, sys
from fractions import Fraction as Fr
import sympy as sp

cert = json.load(open(sys.argv[1]))
rows, z = cert["rows"], cert["corner"]
PTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
w = {tuple(json.loads(k.replace("(", "[").replace(")", "]"))): Fr(v) for k, v in cert["w"].items()}
assert set(w) == set(PTS) and all(v >= 0 for v in w.values())
caps = [max(Fr(0), 1 - sum(1 - Fr(x, 10000) for r, x in zip(rows, z) if r == t)) for t in range(8)]
assert all(sum(w[p] for p in PTS if sum(p) == t) == caps[t] for t in range(8)), "row sums"
X, Y = sp.symbols("X Y")
cover = {p: Fr(0) for p in PTS}
total = Fr(0)
for pts, d, lam in cert["lam"]:
    lam = Fr(lam); assert lam > 0
    P = [PTS[i] for i in pts]
    if d == 1:
        (x1, y1), (x2, y2) = P[0], P[1]
        eq = (y2 - y1) * (X - x1) - (x2 - x1) * (Y - y1)
    else:
        M = sp.Matrix([[x * x, x * y, y * y, x, y, 1] for x, y in P[:5]])
        ns = M.nullspace(); assert len(ns) == 1
        a, b, c, dd, e, f = ns[0]
        assert sp.Matrix([[2 * a, b, dd], [b, 2 * c, e], [dd, e, 2 * f]]).det() != 0, "reducible conic"
        eq = a * X**2 + b * X * Y + c * Y**2 + dd * X + e * Y + f
    assert all(eq.subs({X: x, Y: y}) == 0 for x, y in P), "point not on curve"
    assert all(eq.subs({X: x, Y: y}) != 0 for x, y in PTS if (x, y) not in P), "curve meets an unlisted grid point"
    for p in P: cover[p] += lam
    assert sum(w[p] for p in P) <= d, "incidence"
    total += lam * d
assert all(w[p] <= cover[p] for p in PTS), "coverage"
assert total < 1
print(f"corner {z}, rows {rows}: exact all-degree obstruction with {len(cert['lam'])} curves, "
      f"sum lam*deg = {float(total):.6f} < 1; capacities {[float(c) for c in caps]}")
