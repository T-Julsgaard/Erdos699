"""P2: the tail n >= 2^(10^6) of i = 14, with the archive's degree-662 fat-point forms and the 1.46 graph saving.

Data (copied, not code): A, B = basis vectors 0 and 1 of the archive's w14/middle_symmetric_exact_14_70_662_0.json
(coefficients of u^a v^b), and the lines of w14/middle_i14_tail_certificate.json. Copy: verification/p2/i14-forms.json.

With z = 13 - x - y, u = xy + yz + zx, v = xyz, put F = L A(u,v), G = L B(u,v). The script checks:
 1. Order >= 70 at every (r,s), r + s < 14. L and A(u,v), B(u,v) are S_3-invariant (the lines x = r, y = r, z = r have
    equal multiplicities), so one point per S_3-orbit suffices. At a point P with ord_L(P) = l, A(u,v) is Taylor-shifted
    to (u0,v0) = (u(P),v(P)); terms of degree a + b >= 70 - l have order >= 70 - l (u - u0 and v - v0 vanish at P) and
    are dropped. The rest is expanded along the 70 lines P + t(1,c), c = 0..69, modulo t^(70-l): a homogeneous part of
    degree m < 70 that vanishes in m + 1 distinct directions is zero.
 2. Res_v(A,B) is nonzero: A(-1,v), B(-1,v) modulo 65521 keep the full v-degrees of A and B and are coprime, so the
    resultant at u = -1 is nonzero mod 65521. Its roots satisfy |u| <= 1 + ||R||_1 <= 1 + N! H^N with N = deg_v A +
    deg_v B (Sylvester), which is < 2^(2 * 10^6 - 1) = n^2/2 at n = 2^(10^6); at an admissible pair u <= -n^2/2.
 3. H = max(|A|_1, |B|_1), and the tail inequality. In a bad triple, V^70 <= |F(j,k)| or |G(j,k)| <= 4^-165 n^495 H n^167
    (165 paired lines), V = binom(n,14)/U >= (n-13)^14 / (14! U), U <= n^(6 - 1.46) (check-tail-edges.py: graph minimum
    1.46 on {2,...,13} for n >= 2^(10^6)). So 70 (14 log(n-13) - log 14! - 4.54 log n) <= log H - 165 log 4 + 662 log n,
    which fails at n = 2^(10^6); the margin has derivative 980/(n-13) - 979.8/n > 0, so it fails for all larger n.
Usage: python verification/p2/check-tail-i14.py
"""
import json
import time
from math import factorial
from pathlib import Path

from flint import arb, ctx as actx, fmpz, fmpz_mpoly_ctx, fmpz_poly, nmod_poly

actx.prec = 256
HERE = Path(__file__).resolve().parent
t0 = time.time()
data = json.loads((HERE / "i14-forms.json").read_text())
i, mu = 14, 70
mons = [tuple(m) for m in data["monomials"]]
vecs = [[int(c) for c in data["A"]], [int(c) for c in data["B"]]]
lines = {tuple(f["line"]): f["multiplicity"] for f in data["linear_factors"]}
assert sum(lines.values()) == 495
assert all(2 * a + 3 * b <= 167 for vec in vecs for (a, b), c in zip(mons, vec) if c)
for r in range(7):  # S_3-invariance of L: x = r, y = r, z = r (x + y = 13 - r) with equal multiplicities
    assert lines.get((1, 0, r), 0) == lines.get((0, 1, r), 0) == lines.get((1, 1, 13 - r), 0)
assert all(k in [(1, 0, r) for r in range(7)] + [(0, 1, r) for r in range(7)] + [(1, 1, 13 - r) for r in range(7)]
           for k in lines)
paired = sum(lines.get((1, 0, r), 0) for r in range(7))
assert paired == 165
cuv = fmpz_mpoly_ctx.get(("u", "v"))
uu, vv = cuv.gens()
polys = [cuv.from_dict({m: c for m, c in zip(mons, vec) if c}) for vec in vecs]

# 1. orders, one point per orbit {(x,y,z)} with x + y + z = 13
orbits = sorted({tuple(sorted((r, s, 13 - r - s))) for r in range(14) for s in range(14 - r)})
least = None
for (r, s, zz) in orbits:
    l = sum(m for (a, b, c), m in lines.items() if a * r + b * s == c)
    K = mu - l
    if K <= 0:
        least = l if least is None else min(least, l)
        continue
    u0, v0 = r * s + s * zz + zz * r, r * s * zz
    for P in polys:
        shifted = P.compose(uu + u0, vv + v0)
        low = {e: int(c) for e, c in shifted.to_dict().items() if e[0] + e[1] < K}
        for cdir in range(K):
            # x = r + t, y = s + c t, z = zz - (1 + c) t
            X, Y, Z = fmpz_poly([r, 1]), fmpz_poly([s, cdir]), fmpz_poly([zz, -(1 + cdir)])
            Ut = X * Y + Y * Z + Z * X - u0
            Vt = X * Y * Z - v0
            assert Ut.coeffs()[:1] in ([], [0]) and Vt.coeffs()[:1] in ([], [0])
            amax = max((e[0] for e in low), default=0)
            bmax = max((e[1] for e in low), default=0)
            Up, Vp = [fmpz_poly([1])], [fmpz_poly([1])]
            for _ in range(amax):
                Up.append(Up[-1].mul_low(Ut, K))
            for _ in range(bmax):
                Vp.append(Vp[-1].mul_low(Vt, K))
            g = fmpz_poly([])
            for (a, b), c in low.items():
                g += c * Up[a].mul_low(Vp[b], K)
            g = g.truncate(K)
            assert g == 0, ("order", (r, s, zz), cdir)
    least = mu if least is None else min(least, mu)
print(f"1. order >= 70 at all 105 points ({len(orbits)} orbits), {time.time() - t0:.0f}s", flush=True)

# 2. resultant nonzero, root bound
p = 65521
degs = []
for P in polys:
    dv = max(e[1] for e in P.to_dict())
    cs = [0] * (dv + 1)
    for (a, b), c in P.to_dict().items():
        cs[b] = (cs[b] + int(c) * (-1) ** a) % p
    f = nmod_poly(cs, p)
    assert f.degree() == dv
    degs.append((dv, f))
assert degs[0][1].gcd(degs[1][1]).degree() == 0
N = degs[0][0] + degs[1][0]
H = max(sum(abs(c) for c in vec) for vec in vecs)
bound = factorial(N) * H ** N
assert bound.bit_length() < 2 * 10 ** 6 - 2
print(f"2. A(-1,v), B(-1,v) mod 65521 have v-degrees {degs[0][0]}, {degs[1][0]} and are coprime; "
      f"roots of Res_v bounded by 2^{bound.bit_length()} < n^2/2", flush=True)

# 3. tail inequality at n = 2^(10^6)
Hn = 10 ** 6 * arb(2).log()
n = arb(2) ** (10 ** 6)
lhs = 70 * (14 * (n - 13).log() - arb(factorial(14)).log() - arb(454) / 100 * Hn)
rhs = arb(H).log() - 165 * arb(4).log() + 662 * Hn
assert lhs > rhs
print(f"3. H < 2^{H.bit_length()}; the fat-point inequality fails at n = 2^(10^6) by {float((lhs - rhs).mid()):.4g} nats "
      f"and for all larger n: no bad triple with i = 14, n >= 2^(10^6). {time.time() - t0:.0f}s")
