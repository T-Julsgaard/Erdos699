"""B22: endpoint inequalities of the 66 archived Padé edges used by bypass-frontier.py.

The edges come from four archive certificates: `pairwise_permuted_certificate.json` and the coincident families
`additional_coincident_prime_triples`, `coefficient_coincident_prime_triples` and `coefficient_coincident_full`.
All use one construction, stated in the archive's `unbalanced_pade_audit.tex`, `coincident_prime_extensions.tex`,
`additional_coincident_prime_triples.tex` and `coefficient_coincident_prime_triples.tex`. This script recomputes the
constants from those formulas in ball arithmetic. It does not run or import any archived code.

Seed a P - b Q = D0 > 0, shape (c,d,e), h = c+e-d, (x,y,z) = (e, c-d, d), S = c+e, z0 = D0/(aP). Each prime v of the
seed has exponent l_v, and b_v = h l_v on the P side, c l_v on the Q side. Rows X = P^{hm} U and Y = Q^{cm} W, with
m = min_v floor(k_v/b_v), satisfy 0 < |X - Y| <= D = 100 and n/2 < X, Y <= n. The identity
    a^{hm} P^{hm} P_d - b^{cm} Q^{cm} Q_d = E_d,  with  P^{hm} T_d = E_d W - b^{cm} Q_d (X - Y)
and the nonzero adjacent determinant give, for m > M with M Omega > log kappa1, the bound n >= Y > kappa e^{Zm}. Then
at a prime v attaining the minimum, log u_v > tau_v log n - L_v; for m <= M, log u_v > log n - log 2 - K_v (M+1).

The constants:
    H = S log S - x log x - y log y - z log z,  C0 = sqrt(S/(xyz)) e^{1/(12S)} / (2 pi),  t_0 = y,  t_1 = xz/S
    f_Q(u) = u^y (1-u)^z (1-(1-z0)u)^x,  f_E(u) = u^x (1-u)^z (1-z0 u)^y  (maxima F_Q, F_E on [0,1])
    J_{Q,d} = int u^{y+d-1} (1-u)^{z-d} (1-(1-z0)u)^{x-d},  J_{E,d} = int u^{x-d} (1-u)^{z-d} (1-z0 u)^{y+d-1}
    K_{Q,d} = t_d C0 J_{Q,d} / F_Q,  K_{E,d} = t_d C0 J_{E,d} / F_E,  q* = H + log F_Q,  e* = H + log F_E
    Omega = h log P - c log b - e log(aP) - q* + G
    Z = c log Q + h log P - (c-d) log(aP) - (e+d) log D0 - e* + G
    kappa1 = 2 D max_d (aP)^{-d} K_{Q,d},  K_E = max_d (aP)^{d-1} D0^{1-2d} K_{E,d},  kappa = 1/(4 K_E)
    K_v = b_v log v,  tau_v = 1 - K_v/Z,  L_v = K_v (1 - log kappa / Z) + log 2.
Checked, with M = the recorded M0 and H_n = HEIGHT_BITS log 2, for every seed prime v with target alpha_v:
    Omega > 0,  M Omega > log kappa1,  (tau_v - alpha_v) H_n > max(L_v, 0),  (1 - alpha_v) H_n > K_v (M+1) + log 2.
The maximiser of each f is the root in (0,1) of its logarithmic derivative; log f is concave there, so it is the
maximum. The integrals J are exact rationals (binomial expansion and beta integrals).

The content premise g_d >= e^{G m} for m >= M0 is certified separately (record-content.log, B12's definition, which
matches the archive's prime-interval minorant). The script checks that each edge's (shape, G, M0) is one of the 474
certified premises (record-premises.json) and that M0 >= 2000, where the interval lemma needs m >= 2t for t <= 1000.

Usage (repository root): python verification/octic-b22/check-archived-edges.py W14 [HEIGHT_BITS]
"""
import json
import sys
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path

from flint import arb, ctx

ctx.prec = 384
W = Path(sys.argv[1])
ARGS = [a for a in sys.argv[2:] if not a.startswith("--")]
HB = int(ARGS[0]) if ARGS else 1_698_583
CLASS20826 = "--20826" in sys.argv
HERE = Path(__file__).resolve().parent
D = 100


def A(x):
    x = F(x)
    return arb(x.numerator) / x.denominator


def factor(n, primes):
    out = {}
    for p in primes:
        while n % p == 0:
            n //= p
            out[p] = out.get(p, 0) + 1
    assert n == 1, "seed is not composed of the stated primes"
    return out


def beta(i, j):
    """B(i, j) for positive integers."""
    return F(factorial(i - 1) * factorial(j - 1), factorial(i + j - 1))


def integral(alpha, beta_, gamma, r):
    """int_0^1 u^alpha (1-u)^beta (1 - r u)^gamma du, exact, for integers alpha, beta, gamma >= 0."""
    return sum(comb(gamma, j) * (-r) ** j * beta(alpha + j + 1, beta_ + 1) for j in range(gamma + 1))


def peak(first, mid, last, r):
    """max over [0,1] of u^first (1-u)^mid (1 - r u)^last, 0 < r < 1, first > 0."""
    S = first + mid + last
    R = A(r)
    K = first * (1 + R) + mid + last * R
    u = 2 * first / (K + (K * K - 4 * R * S * first).sqrt())
    assert 0 < u and u < 1
    # the logarithmic derivative vanishes at u (a root of r S u^2 - K u + first = 0)
    residual = first / u - mid / (1 - u) - last * R / (1 - R * u)
    assert abs(residual) < arb(10) ** -60
    value = u ** first * (1 - u) ** mid * (1 - R * u) ** last
    return value


def constants(a, P, b, Q, shape, G):
    c, d, e = shape
    assert c > d > 0 and e > 0
    D0 = a * P - b * Q
    assert D0 > 0
    z0 = F(D0, a * P)
    assert 0 < z0 < 1
    x, y, z = e, c - d, d
    S, h = c + e, c + e - d
    Hent = S * arb(S).log() - sum(v * arb(v).log() for v in (x, y, z))
    C0 = A(F(S, x * y * z)).sqrt() * A(F(1, 12 * S)).exp() / (2 * arb.pi())
    t = [A(y), A(F(x * z, S))]
    FQ, FE = peak(y, z, x, 1 - z0), peak(x, z, y, z0)
    KQ, KE = [], []
    for delta in (0, 1):
        JQ = integral(y + delta - 1, z - delta, x - delta, 1 - z0)
        JE = integral(x - delta, z - delta, y + delta - 1, z0)
        assert JQ > 0 and JE > 0
        KQ.append(t[delta] * C0 * A(JQ) / FQ)
        KE.append(t[delta] * C0 * A(JE) / FE)
    qstar, estar = Hent + FQ.log(), Hent + FE.log()
    lP, lQ, laP = arb(P).log(), arb(Q).log(), arb(a * P).log()
    omega = h * lP - c * arb(b).log() - e * laP - qstar + A(G)
    Z = c * lQ + h * lP - (c - d) * laP - (e + d) * arb(D0).log() - estar + A(G)
    k1 = [2 * D * KQ[dl] / arb(a * P) ** dl for dl in (0, 1)]
    ke = [arb(a * P) ** (dl - 1) * arb(D0) ** (1 - 2 * dl) * KE[dl] for dl in (0, 1)]
    kappa1 = k1[0].max(k1[1])
    KEmax = ke[0].max(ke[1])
    kappa = 1 / (4 * KEmax)
    return dict(D0=D0, h=h, c=c, omega=omega, Z=Z, kappa1=kappa1, kappa=kappa)


def check_edge(a, P, b, Q, sides, shape, G, M, targets, Hn, middle=None):
    """sides: {prime: (side, exponent)}; targets: {prime: target/10000}. Returns the least margins.

    middle: for the AP-triple form (additional_ap_prime_triples.tex), the middle prime q of three rows N-s, N, N+s.
    Then X, Y are the central square N^2 and the outer product (N-s)(N+s), so X, Y <= n^2 and |X - Y| = s^2 <= 100;
    the stripping index uses 2 k_q for the middle prime, K_q = b_q log q / 2, and tau_v = 1 - 2 K_v / Z."""
    k = constants(a, P, b, Q, shape, G)
    assert k["omega"] > 0, "Omega"
    large = M * k["omega"] - k["kappa1"].log()
    assert large > 0, "large-m condition"
    margins = []
    for v, (side, ell) in sides.items():
        Kv = (k["h"] if side == "P" else k["c"]) * ell * arb(v).log()
        if middle is not None:
            if v == middle:
                Kv = Kv / 2
        tau = 1 - (2 if middle is not None else 1) * Kv / k["Z"]
        L = Kv * (1 - k["kappa"].log() / k["Z"]) + arb(2).log()
        alpha = A(F(targets[v], 10000))
        m1 = (tau - alpha) * Hn - L.max(arb(0))
        m2 = (1 - alpha) * Hn - Kv * (M + 1) - arb(2).log()
        assert m1 > 0 and m2 > 0, ("endpoint", v)
        margins.append(min(float(m1.mid()), float(m2.mid())))
    return float(large.mid()), min(margins), k


# ---- sanity check: with a = b = D0 = 1 the constants agree with octic_squarecentre.endpoint (Lemma alt, B9) ----
sys.path.insert(0, str(HERE.parent))
from octic_squarecentre import endpoint  # noqa: E402

for (P, Q, shape, G) in [(9, 8, (19, 12, 15), F(37, 10)), (36, 35, (15, 11, 11), F(201863, 50000)), (8, 7, (13, 9, 6), F(3, 2))]:
    ours = constants(1, P, 1, Q, shape, G)
    b9 = endpoint(P, Q, shape, G)
    assert abs(ours["omega"] - b9.omega) < arb(10) ** -50 and abs(ours["Z"] - b9.z) < arb(10) ** -50
print("Sanity: for unit seeds the constants agree with octic_squarecentre.endpoint (Omega and Z) to 1e-50")

# ---------------- the 66 edges ----------------
clauses = json.loads((HERE / ("bypass-clauses-20826.json" if CLASS20826 else "bypass-clauses.json")).read_text())
premises = {(tuple(p["shape"]), str(p["G"]), int(p["M0"])) for p in json.loads((HERE / "record-premises.json").read_text())["shapes"]}
# B22 content certificates for the 20826 shapes (content-certificate.py, content-20826.log): certified from M0
for r in json.loads((HERE / "content-20826.json").read_text())["results"]:
    assert r["status"] == "PASS" and r["M0_certified"] == r["M0"]
    premises.add((tuple(r["shape"]), str(r["G"]), int(r["M0"])))
Hn = HB * arb(2).log()
cache = {}
least_large, least_margin, count = None, None, 0
diff = 0.0
compared = 0
for family, index, targets in clauses:
    if family == "pair" or family.startswith("own/"):
        continue
    if family not in cache:
        cache[family] = json.loads(((HERE if family.startswith("new-") else W) / family).read_text())["edges"]
    e = cache[family][index]
    shape, G = tuple(e["shape"]), F(e["G"])
    M = int(e.get("content_M0", e["M0"]))
    assert int(e["M0"]) == M and M >= 2000
    assert (shape, str(e["G"]), M) in premises, "content premise certified"
    if family in ("pairwise_permuted_certificate.json", "new-edges-20826.json"):
        a, P, b, Q, pp, pq = e["seed"]
        fp, fq = factor(P, (pp,)), factor(Q, (pq,))
        sides = {pp: ("P", fp[pp]), pq: ("Q", fq[pq])}
        tg = {e["p"]: e["ap"], e["q"]: e["aq"]}
        assert set(tg) == {pp, pq}
    else:
        a, b = int(e.get("a", 1)), int(e.get("b", 1))
        P, Q = int(e["P"]), int(e["Q"])
        left = {int(p): x for p, x in e["left_seed"].items()}
        right = {int(p): x for p, x in e["right_seed"].items()}
        assert factor(P, tuple(left)) == left and factor(Q, tuple(right)) == right
        sides = {**{p: ("P", x) for p, x in left.items()}, **{p: ("Q", x) for p, x in right.items()}}
        tg = {int(p): int(x) for p, x in e["targets"].items()}
        single = int(e["middle_prime"] if "_ap_" in family else e["singleton_prime"])
        assert set(tg) == set(sides) and (single in left) != (single in right)
        assert len(left if single in right else right) == 2, "the other side carries the two outer or shared primes"
    assert {k: v for k, v in targets} == {(2, 3, 5, 7).index(p): t for p, t in tg.items()}, "clause = edge targets"
    large, margin, k = check_edge(a, P, b, Q, sides, shape, G, M, tg, Hn, middle=single if "_ap_" in family else None)
    count += 1
    least_large = large if least_large is None else min(least_large, large)
    least_margin = margin if least_margin is None else min(least_margin, margin)
    if "Z" in e or "constants" in e:
        z_rec = e["Z"] if "Z" in e else e["constants"]["Z"]
        compared += 1
        diff = max(diff, abs(float(k["Z"].mid()) - float(arb(z_rec.split("+/-")[0].strip(" [")).mid())))
print(f"{count} {'archived and new' if CLASS20826 else 'archived'} edges pass at n >= 2^{HB}: least large-m margin {least_large:.3g}, "
      f"least endpoint margin {least_margin:.3g} (natural log units); largest |Z - recorded Z| over {compared} recorded values = {diff:.2g}")
