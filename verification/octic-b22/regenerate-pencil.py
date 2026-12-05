"""B22: regenerate an interpolation pencil exactly. For pencil k of pencils.json (degree D; row multiplicities mu_r at
every grid point of row r = x+y, or point requirements), build the integer jet matrix of all polynomials of degree <= D
(columns = monomials X^i Y^j) and compute its exact nullspace with python-flint (fmpz_mat). Reports the nullity, the gcd
of the basis (forced factors), and the coefficient height of a primitive integer basis.
Usage (repository root): python verification/octic-b22/regenerate-pencil.py K [OUT.json]"""
import json, sys, time
sys.set_int_max_str_digits(0)
from math import comb
import flint
k = int(sys.argv[1]); p = json.load(open("verification/octic-b22/pencils.json"))[k]
D = p["degree"]; pts = [(x, t - x) for t in range(8) for x in range(t + 1)]
req = {pt: (p["requirements"][pt[0] + pt[1]] if p["kind"] == "row" else None) for pt in pts}
if p["kind"] == "point": req = {(x, y): m for x, y, m in p["requirements"]}
mons = [(i, s - i) for s in range(D + 1) for i in range(s + 1)]
rows = []
for (x0, y0), m in req.items():
    for a in range(m):
        for b in range(m - a):
            rows.append([comb(i, a) * comb(j, b) * x0 ** (i - a) * y0 ** (j - b) if i >= a and j >= b else 0 for i, j in mons])
t0 = time.time()
M = flint.fmpz_mat(rows)
K, nul = M.nullspace()
print(f"pencil {k} (column {p['column']}): degree {D}, {len(rows)} conditions x {len(mons)} monomials, nullity {nul}, {time.time()-t0:.1f}s")
R = flint.fmpz_mpoly_ctx.get(("X", "Y"), "lex") if hasattr(flint, "fmpz_mpoly_ctx") else None
basis = []
for c in range(nul):
    v = [int(K[r, c]) for r in range(len(mons))]
    g = 0
    for x in v: g = __import__("math").gcd(g, x)
    basis.append([x // g for x in v])
H = max(abs(x) for v in basis for x in v)
print(f"primitive basis height {H.bit_length()} bits (recorded {p['height_bits']})")
if R is not None:
    polys = [R.from_dict({mons[i]: v[i] for i in range(len(mons)) if v[i]}) for v in basis]
    g = polys[0]
    for q in polys[1:]: g = g.gcd(q)
    print("gcd of basis:", g.factor() if g.total_degree() > 0 else 1)
if len(sys.argv) > 2: json.dump({"pencil": k, "monomials": mons, "basis": [[str(x) for x in v] for v in basis]}, open(sys.argv[2], "w"))
