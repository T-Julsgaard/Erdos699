"""P2: the middle ranges [2^b_i, 2^(10^6)] of the small indices, with BFT Proposition 6.1 and the fat-line criterion.

External input (reported lemma, checked against the author-hosted PDF of Bennett-Filaseta-Trifonov, page 21):
Proposition 6.1. For primes 2 <= p < q <= 13 and nonnegative integers k,l,x1,x2 with |p^k x1 - q^l x2| <= 100 and
10000 < p^k x1 < exp(10^6), either max(x1,x2) > min(p^k x1, q^l x2)^(1/3) or the pair is one of 93 exceptions, all
with p^k x1 <= 2,693,359,375 < 2^32 (the paper's table of the largest p^k x1 per prime pair).

In a bad triple with 2^32 < n <= 2^(10^6), take for each prime p < i a row n - r_p with maximal v_p, n - r_p = p^{e_p} u_p.
The rows are within i <= 25 of each other, so every pair of primes p < q <= 13 below i gives max(u_p,u_q) > (n-i+1)^(1/3).
Hence at most one of the t primes p <= 13 below i has u_p <= (n-i+1)^(1/3), and since v_p(binom(n,i)) <= e_p,
    U_i(n) <= prod p^{e_p} <= n^{s_i} (n-i+1)^{-(t-1)/3}.
Put this into the fat-line criterion (eq. fatcrit) 4^H (n-i+1)^{i mu} <= (i!)^mu U^mu n^d. The log-ratio
f(n) = H log 4 + mu(i + (t-1)/3) log(n-i+1) - mu log i! - (mu s_i + d) log n has f' > 0 when the exponent
mu(i - s_i + (t-1)/3) - d is positive, so f(2^b) > 0 excludes every bad triple with 2^b <= n <= 2^(10^6).
The script finds the least such b >= 33 per index in 256-bit arb balls. Usage: python verification/p2/check-middle-prop61.py
"""
from fractions import Fraction

from flint import arb, ctx

ctx.prec = 256
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23]
LOWTOP = {11: 332, 13: 332, 15: 332, 16: 332, 18: 332, 19: 332, 21: 332, 22: 332, 24: 332, 25: 332, 12: 1310, 14: 1468, 20: 400}
# LOWTOP: the paper's low range (enumeration of Lemma lem:crt) reaches 10^100 > 2^332, or 2^1310, 2^1468, 2^400.
# Coverage needs b <= LOWTOP. i = 10 (exponent 0) and i = 20 need the paper's other inputs (forms, a (17,19) alternative).
for i in [10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 24, 25]:
    kappa = 2 * i // 3
    mu, H = 3 * kappa - i + 1, kappa * (kappa + 1) // 2
    d = 3 * H
    s = sum(1 for p in PR if p < i)
    t = sum(1 for p in PR if p < i and p <= 13)
    sig = Fraction(t - 1, 3)
    expo = mu * (i - s + sig) - d
    lfb = sum((arb(v).log() for v in range(2, i + 1)), arb(0))
    b = None
    if expo > 0:
        for bb in range(33, 5000):
            T = 2 ** bb
            lT, lm = arb(T).log(), arb(T - i + 1).log()
            f = H * arb(4).log() + mu * (i + arb(sig.numerator) / sig.denominator) * lm - mu * lfb - (mu * s + d) * lT
            if f > 0:
                b = bb
                break
    ok = b is not None and i in LOWTOP and b <= LOWTOP[i]
    print(f"i={i}: s={s}, t={t}, mu={mu}, d={d}, exponent {float(expo):.3f}, fat-line + Prop. 6.1 from 2^{b}; "
          f"low range to 2^{LOWTOP.get(i)}: {'covered' if ok else 'NOT covered by this check'}")
