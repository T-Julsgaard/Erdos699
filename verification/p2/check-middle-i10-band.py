"""P2: the middle range 2^404 <= n <= 2^(10^6) of i = 10, with the archive's fat-point forms (paper, Lemma lem:forms).

Data (copied, not code): A and B are basis vectors 0 and 2 of the archive's w14/middle_symmetric_exact_10_16_111_0.json
(coefficients of u^a v^b); the line part L is the list linear_factors of w14/middle_i10_band_certificate.json (lines
a x + b y = c with multiplicities). Copies: verification/p2/i10-forms.json. Everything below is recomputed here.

With z = 9 - x - y, u = xy + yz + zx and v = xyz, put F = L A(u,v) and G = L B(u,v). The script checks:
 1. F and G have order >= 16 at every (r,s) in Z_{>=0}^2 with r + s < 10 (order of L at the point, from the lines
    through it, plus the least total degree of A and B re-expanded at the point), and degree <= 81 + 30 = 111.
 2. R(u) = Res_v(A, B) is a nonzero integer polynomial with no root u <= -1 (all nonzero coefficients of R(-1-t)
    have one sign and the constant term is nonzero).
 3. H = max(|A|_1, |B|_1) < 2^79.
 4. The size inequality below at n = 2^404, and that it is monotone in n.
Argument. Let (n,10,j) be bad, k = n - j, 2^404 <= n <= 2^(10^6). At (x,y) = (j,k) every factor of L is positive:
the paired lines x = r, y = r give (j-r)(k-r) <= (n-2r)^2/4, the others are at most n, so L(j,k) <= 4^-27 n^81
(27 pairs). Also u = jk + n(9-n) <= -1 (n >= 22) and |u| <= n^2, |v| <= n^3, so |A|, |B| <= H n^30, and by 2 one of
F(j,k), G(j,k) is nonzero. By the fat-point lemma (Lemma lem:fat, reported) V_10(n)^16 divides it, so
V^16 <= H 4^-27 n^111. By BFT Proposition 6.1 (rows in (2^32, e^(10^6)), at most one of the primes 2,3,5,7 has
u_p <= (n-9)^(1/3)), U_10(n) <= prod p^{e_p} <= n^4/(n-9), and binom(n,10) >= (n-9)^10/10!, so
V = binom(n,10)/U >= (n-9)^11/(10! n^4). A bad triple needs (n-9)^176 4^27 <= H (10!)^16 n^175; the left side over
the right is increasing in n (176 n > 175 (n-9)), and it fails at n = 2^404.
Usage: python verification/p2/check-middle-i10-band.py
"""
import json
from math import factorial
from pathlib import Path

from flint import fmpz_mpoly_ctx, fmpz_poly

HERE = Path(__file__).resolve().parent
data = json.loads((HERE / "i10-forms.json").read_text())
i, mu = 10, 16
mons = [tuple(m) for m in data["monomials"]]
vecs = [data["A"], data["B"]]
lines = [(tuple(f["line"]), f["multiplicity"]) for f in data["linear_factors"]]
ctx = fmpz_mpoly_ctx.get(("x", "y"))
x, y = ctx.gens()

# 1. orders
assert sum(m for _, m in lines) == 81
assert all(2 * a + 3 * b <= 30 for (a, b), c in zip(mons, vecs[0]) if c) and all(
    2 * a + 3 * b <= 30 for (a, b), c in zip(mons, vecs[1]) if c)
paired = sum(m for (a, b, c), m in lines if (a, b) == (1, 0))
assert paired == 27 and all(dict(lines).get((1, 0, t), 0) == dict(lines).get((0, 1, t), 0) for t in range(i))


def form_at(vec, r, s):
    X, Y = x + r, y + s
    Z = (i - 1) - X - Y
    U, V = X * Y + Y * Z + Z * X, X * Y * Z
    upow, vpow = [ctx.from_dict({(0, 0): 1})], [ctx.from_dict({(0, 0): 1})]
    for _ in range(15):
        upow.append(upow[-1] * U)
    for _ in range(10):
        vpow.append(vpow[-1] * V)
    out = ctx.from_dict({})
    for (a, b), c in zip(mons, vec):
        if c:
            out += c * upow[a] * vpow[b]
    return out


least = None
for r in range(i):
    for s in range(i - r):
        ordL = sum(m for (a, b, c), m in lines if a * r + b * s == c)
        for vec in vecs:
            P = form_at(vec, r, s)
            assert P != 0
            ordA = min(sum(e) for e in P.to_dict())
            assert ordL + ordA >= mu, (r, s, ordL, ordA)
            least = ordL + ordA if least is None else min(least, ordL + ordA)
print(f"1. F = L A(u,v), G = L B(u,v): degree <= 111, order >= {least} >= {mu} at all 55 points")

# 2. resultant
cuv = fmpz_mpoly_ctx.get(("u", "v"))
polys = [cuv.from_dict({m: c for m, c in zip(mons, vec) if c}) for vec in vecs]
R = polys[0].resultant(polys[1], "v")
d = R.to_dict()
assert R != 0 and all(e[1] == 0 for e in d)
coeffs = [0] * (1 + max(e[0] for e in d))
for e, c in d.items():
    coeffs[e[0]] = int(c)
Ru = fmpz_poly(coeffs)
shifted = [int(c) for c in Ru(fmpz_poly([-1, -1])).coeffs()]
nz = [c for c in shifted if c]
assert shifted[0] != 0 and (all(c > 0 for c in nz) or all(c < 0 for c in nz))
print(f"2. Res_v(A,B) has degree {Ru.degree()} and no root u <= -1 (R(-1-t) has coefficients of one sign)")

# 3. height
H = max(sum(abs(c) for c in vec) for vec in vecs)
assert H < 2 ** 79
print(f"3. max L1 norm of A, B: 2^{H.bit_length() - 1} <= H < 2^79")

# 4. size inequality at n = 2^404 (monotone in n)
n = 2 ** 404
assert (n - 9) ** 176 * 4 ** 27 > H * factorial(10) ** 16 * n ** 175
assert -3 * 22 ** 2 + 36 * 22 < -4  # u = jk + 9n - n^2 <= -3n^2/4 + 9n <= -1 for n >= 22
print("4. (n-9)^176 4^27 > H (10!)^16 n^175 at n = 2^404 and beyond: no bad triple with i = 10, 2^404 <= n <= 2^(10^6)")
