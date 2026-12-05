"""P2: interval bisection with the fat-line criterion (Chhoda, Theorem 7.1, group i = 29 and 35 <= i <= 120, n >= 10^7).

Lemma lem:vdr (fat lines): for i >= 5 let kappa = floor(2i/3), mu = 3 kappa - i + 1, H = kappa(kappa+1)/2, d = 3H. A bad
triple (n,i,j) satisfies (paper, eq. fatcrit)
    4^H (n-i+1)^{i mu} <= (i!)^mu U_i(n)^mu n^d.
On an interval [L,R] the envelope of Lemma lem:interval gives U_i(n) <= prod_{p<i} p^{E_p(L,R)}, and [L,R] is excluded
when 4^H (L-i+1)^{i mu} > (i!)^mu (envelope)^mu R^d. Intervals that are not excluded are bisected.

Tail: with U_i(n) <= n^{s_i} (p^{v_p binom(n,i)} <= n), log of right/left is
f(n) = H log 4 + i mu log(n-i+1) - mu log i! - (mu s_i + d) log n, with f'(n) > [i mu - mu s_i - d]/n > 0 when the
exponent mu(i - s_i) - d is positive. So f(T) > 0 at one power of two T excludes every n >= T.

Logarithms are compared in double precision with a 10^-4 margin; closer cases are decided in 256-bit arb balls.
Usage: python verification/p2/check-middle-fat-high.py [LOW [INDICES]]   (defaults 10^7 and 29,35-120)
Compare: the paper reports 2,227,170 and 41,249 nodes for this group.
"""
import math
import sys
import time

from flint import arb, ctx

ctx.prec = 256
LOW = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 7
SPEC = sys.argv[2] if len(sys.argv) > 2 else "29,35-120"
IDX = sorted({k for part in SPEC.split(",") for k in range(int(part.split("-")[0]), int(part.split("-")[-1]) + 1)})
MARGIN = 1e-4
PR = [p for p in range(2, IDX[-1]) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
t0 = time.time()


def envelope(i, L, R):
    out = []
    for p in PR:
        if p >= i:
            break
        e, pa = 0, p
        while pa <= R:
            r = i % pa
            if r and (R - L + 1 >= pa or (R // pa) * pa + r - 1 >= L):
                e += 1
            pa *= p
        out.append((p, e))
    return out


total = 0
for i in IDX:
    kappa = 2 * i // 3
    mu = 3 * kappa - i + 1
    Hh = kappa * (kappa + 1) // 2
    d = 3 * Hh
    s = sum(1 for p in PR if p < i)
    expo = mu * (i - s) - d
    assert expo > 0, (i, expo)
    lf = math.lgamma(i + 1)
    lfb = sum((arb(v).log() for v in range(2, i + 1)), arb(0))

    def excluded(L, R, ball=False):
        env = envelope(i, L, R)
        if not ball:
            m = Hh * math.log(4) + i * mu * math.log(L - i + 1) - mu * lf \
                - mu * sum(e * math.log(p) for p, e in env) - d * math.log(R)
            if abs(m) > MARGIN:
                return m > 0
        mb = Hh * arb(4).log() + i * mu * arb(L - i + 1).log() - mu * lfb \
            - mu * sum((e * arb(p).log() for p, e in env), arb(0)) - d * arb(R).log()
        return bool(mb > 0)

    t = max(LOW.bit_length(), 1)
    while True:
        T = 2 ** t
        fb = Hh * arb(4).log() + i * mu * arb(T - i + 1).log() - mu * lfb - (mu * s + d) * arb(T).log()
        if fb > 0:
            break
        t += 1
    stack, nodes = [(LOW, T)], 0
    while stack:
        L, R = stack.pop()
        nodes += 1
        if excluded(L, R):
            continue
        assert R - L > 1, ("interval not excluded", i, L, R)
        mid = (L + R) // 2
        stack.append((L, mid))
        stack.append((mid, R))
    total += nodes
    print(f"i={i}: mu={mu}, d={d}, exponent {expo}, tail from 2^{t}, {nodes} nodes, {time.time() - t0:.0f}s", flush=True)
print(f"All i in {SPEC} excluded for n >= {LOW} by the fat-line criterion: {total} nodes in all, {time.time() - t0:.0f}s")
