"""P2: the tails n >= 2^(10^6) of the small indices, from the archive's 41 Pade alternatives on the primes up to 13.

Input: verification/p2/tail-edges.json and tail-edges-46.json, copied from the archive's w14/i14_graph_certificate.json
(41 alternatives) and w14/relaxed_graph_certificate.json (46): seeds, shapes, targets, content exponents G and starts
M0. Nothing computed there is used except Z, for comparison.

1. Content premises. tail-content.json, tail-content-46.json and tail-content-1950.json (verification/octic-b12/
   content-certificate.py, logs alongside) certify log D_m >= G m from the recorded M0 at all 84 shapes, with M0 >= 2T
   (T = 975 for the one shape with M0 = 1950). The script checks each edge's (shape, G, M0) against it.
2. Endpoint inequalities. The constants Omega, Z, kappa1, kappa, tau_v, L_v of the archive's general unequal-degree
   Pade lemma (w14/unbalanced_pade_audit.tex, reported) are recomputed in ball arithmetic by constants() and
   the helpers of verification/octic-b22/check-archived-edges.py, loaded from that file without running it. Its
   endpoint inequalities are rechecked here with the row loss log(n/X) < 2^-999990 (rows are n - r, r < 25) instead of
   check_edge's log 2. For n >= 2^(10^6) (H_n = 10^6 log 2) every edge then gives: for rows X, Y in (n/2, n] with |X - Y| <= 100 (equal rows allowed, as
   the archive's w14/literature_general_graph.tex states), u_p > n^{alpha_p} or u_q > n^{alpha_q}.
3. Graph minimum (Lemma lem:graph). For each index i the edges on primes p < i give clauses z_p >= alpha_p or
   z_q >= alpha_q (weakened), with z_p = log u_p / log n for the row-maximal rows of each p (all within i <= 25).
   An exact branch-and-bound over the grid of thresholds finds min sum z_p = delta_i.
4. Tail. By eq. Ucof, U_i(n) <= prod_p (n - r_p)/u_p <= n^{s_i - delta_i}. In the fat-line criterion (eq. fatcrit) the
   log-ratio f(n) = H log 4 + i mu log(n-i+1) - mu log i! - (mu (s_i - delta_i) + d) log n is increasing when
   mu(i - s_i + delta_i) > d; then f(2^(10^6)) > 0 excludes every bad triple with n >= 2^(10^6).
Usage: python verification/p2/check-tail-edges.py
"""
import ast
import json
from fractions import Fraction as F
from pathlib import Path

from flint import arb, ctx

ctx.prec = 384
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "octic-b22" / "check-archived-edges.py"
# load the helper functions of check-archived-edges.py (everything up to its sanity section) without its main code
tree = ast.parse(SRC.read_text(encoding="utf-8"))
keep = [node for node in tree.body if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef))
        or (isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "D" for t in node.targets))]
import sys  # noqa: E402
sys.path.insert(0, str(HERE.parent))  # for octic_squarecentre, imported by the helper file
G_ = {}
exec(compile(ast.Module(body=keep, type_ignores=[]), str(SRC), "exec"), G_)
factor = G_["factor"]
assert G_["D"] == 100
# the helper file's sanity check: with a = b = 1 the constants agree with octic_squarecentre.endpoint (Lemma alt)
for (P, Q, shape, G) in [(9, 8, (19, 12, 15), F(37, 10)), (8, 7, (13, 9, 6), F(3, 2))]:
    ours, ref = G_["constants"](1, P, 1, Q, shape, G), G_["endpoint"](P, Q, shape, G)
    assert abs(ours["omega"] - ref.omega) < arb(10) ** -50 and abs(ours["Z"] - ref.z) < arb(10) ** -50

EDGESETS = ["tail-edges.json", "tail-edges-46.json"]       # 41 (i14 graph) and 46 (relaxed graph) alternatives
premises = set()
for name in ["tail-content.json", "tail-content-46.json", "tail-content-1950.json"]:
    for r in json.loads((HERE / name).read_text())["results"]:
        # certified from the recorded start, which must be at least 2T for the prime-interval minorant
        if r["status"] == "PASS" and r["M0_certified"] <= r["M0"] and r["M0"] >= 2 * r["T"]:
            premises.add((tuple(r["shape"]), str(r["G"]), int(r["M0"])))
Hn = 10 ** 6 * arb(2).log()
# Rows in the tail are n - r with r < i <= 25 and n >= 2^(10^6), so log(n / X) < 2^(-999990) for every row X: this
# replaces the log 2 loss of check_edge (where rows were only known to exceed n/2).
ROWLOSS = arb(2) ** (-999990)


def endpoint(a, P, b, Q, sides, shape, G, M, targets):
    """check_edge's inequalities with the row loss ROWLOSS in place of log 2: for m > M, log u_v > tau_v log n - L_v with
    L_v = K_v (1 - log kappa / Z) + log(n/X); for m <= M, log u_v > log X - K_v (M+1) >= log n - log(n/X) - K_v (M+1)."""
    k = G_["constants"](a, P, b, Q, shape, G)
    assert k["omega"] > 0, "Omega"
    large = M * k["omega"] - k["kappa1"].log()
    assert large > 0, "large-m condition"
    margins = []
    for v, (side, ell) in sides.items():
        Kv = (k["h"] if side == "P" else k["c"]) * ell * arb(v).log()
        tau = 1 - Kv / k["Z"]
        L = Kv * (1 - k["kappa"].log() / k["Z"]) + ROWLOSS
        alpha = arb(targets[v]) / 10000
        m1 = (tau - alpha) * Hn - L.max(arb(0))
        m2 = (1 - alpha) * Hn - Kv * (M + 1) - ROWLOSS
        assert m1 > 0 and m2 > 0, ("endpoint", v, float(m1.mid()), float(m2.mid()))
        margins.append(min(float(m1.mid()), float(m2.mid())))
    return float(large.mid()), min(margins), k


clauses = []
least_large = least_margin = None
zdiff = 0.0
for e in [x for name in EDGESETS for x in json.loads((HERE / name).read_text())["edges"]]:
    p, q = e["p"], e["q"]
    a, P, b, Q = e["seed"]
    shape, G, M = tuple(e["shape"]), F(e["G"]), int(e["M0"])
    assert (shape, str(e["G"]), M) in premises, ("content premise", shape)
    pP = p if P % p == 0 else q                      # the seed may be recorded in either orientation
    pQ = q if pP == p else p
    sides = {pP: ("P", factor(P, (pP,))[pP]), pQ: ("Q", factor(Q, (pQ,))[pQ])}
    large, margin, k = endpoint(a, P, b, Q, sides, shape, G, M, {p: e["ap"], q: e["aq"]})
    least_large = large if least_large is None else min(least_large, large)
    least_margin = margin if least_margin is None else min(least_margin, margin)
    zdiff = max(zdiff, abs(float(k["Z"].mid()) - float(arb(e["Z_archive"].split("+/-")[0].strip(" [")).mid())))
    clauses.append((p, F(e["ap"], 10000), q, F(e["aq"], 10000)))
print(f"{len(clauses)} edges pass at n >= 2^(10^6): least large-m margin {least_large:.3g}, least endpoint margin "
      f"{least_margin:.3g}; largest |Z - archive Z| = {zdiff:.2g}")


def graph_min(primes):
    """exact min of sum z over z >= 0 with every clause on these primes satisfied (weak inequalities)"""
    cl = [c for c in clauses if c[0] in primes and c[2] in primes]
    best = [None]

    def rec(z, total):
        if best[0] is not None and total >= best[0]:
            return
        for p, ap, q, aq in cl:
            if z[p] < ap and z[q] < aq:
                for r, ar in ((p, ap), (q, aq)):
                    old = z[r]
                    z[r] = ar
                    rec(z, total - old + ar)
                    z[r] = old
                return
        best[0] = total

    rec(dict.fromkeys(primes, F(0)), F(0))
    return best[0], len(cl)


PR = [2, 3, 5, 7, 11, 13, 17, 19, 23]
lf = {}
for i in [10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 24, 25]:
    small = [p for p in PR if p < i]
    s = sum(1 for p in PR if p < i)
    delta, ncl = graph_min(small)
    kappa = 2 * i // 3
    mu, H = 3 * kappa - i + 1, kappa * (kappa + 1) // 2
    d = 3 * H
    expo = mu * (i - s + delta) - d
    status = "exponent not positive"
    if expo > 0:
        T = 2 ** (10 ** 6)
        lfb = sum((arb(v).log() for v in range(2, i + 1)), arb(0))
        f = H * arb(4).log() + i * mu * arb(T - i + 1).log() - mu * lfb \
            - (mu * (s - arb(delta.numerator) / delta.denominator) + d) * arb(T).log()
        status = "tail closed for n >= 2^(10^6)" if f > 0 else "f(2^(10^6)) not positive"
    print(f"i={i}: primes {small}, {ncl} clauses, graph minimum {float(delta):.4f}, exponent {float(expo):.4f}: {status}")
