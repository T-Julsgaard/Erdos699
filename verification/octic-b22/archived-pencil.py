"""B22: turn an archived pencil basis (residual basis times its recorded line factors) into the format of
regenerate-pencil.py, so that certify-pencils.py can check it. The archived `basis` is in the symmetric coordinates
S = X + Y, T = XY (monomial [i, j] = S^i T^j; the record's kernel_coordinate_system and integer_kernel_check say so).
The line [a, b, c] is a X + b Y - c. certify-pencils.py then rechecks every point multiplicity of the products.
Usage: python verification/octic-b22/archived-pencil.py K ARCHIVE.json OUT.json"""
import json, sys
import flint
sys.set_int_max_str_digits(0)
k, src, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
p = json.load(open("verification/octic-b22/pencils.json"))[k]
d = json.load(open(src))
assert d["degree"] == p["degree"] and d["verified"] is True and d["kernel_coordinate_system"] == "S=X+Y,W=(X-Y)^2"
ctx = flint.fmpz_mpoly_ctx.get(("X", "Y"), "lex")
X, Y = ctx.gens()
line = 1
for f in d["factors"]:
    a, b, c = f["line"]
    line *= (a * X + b * Y - c) ** f["multiplicity"]
mons = [(i, s - i) for s in range(p["degree"] + 1) for i in range(s + 1)]
basis = []
for v in d["basis"]:
    q = ctx.from_dict({tuple(m): int(c) for m, c in zip(d["monomials"], v) if int(c)}).compose(X + Y, X * Y) * line
    dd = {tuple(int(e) for e in m): int(c) for m, c in q.to_dict().items()}
    basis.append([dd.get(m, 0) for m in mons])
json.dump({"pencil": k, "source": src.replace("\\", "/").split("/")[-1], "monomials": mons,
           "basis": [[str(x) for x in v] for v in basis]}, open(out, "w"))
print(f"pencil {k}: {len(basis)} archived vectors, degree {p['degree']}, line factors {d['factors']}")
