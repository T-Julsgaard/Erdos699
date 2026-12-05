"""P2: the indices 121 <= i <= 289 for n >= 10^9 (Chhoda, Theorem 7.1, second part of the group 121 <= i <= 289).

A bad triple (n,i,j) satisfies the exact-discriminant inequality (paper, eq. disccrit)
    K_i U_i(n)^{2i-2} prod_{r=0}^{i-2} (n-2r)^{2(i-r-1)} >= 4^{binom(i,2)} prod_{r=0}^{i-1} (n-r)^{2i-r-2},
with K_i = prod_{v=1}^i v^v. On an interval [L,H], Lemma lem:interval bounds U_i(n) <= prod_{p<i} p^{E_p(L,H)},
where E_p counts the prime powers p^a <= H with r = i mod p^a > 0 such that [L,H] meets a residue interval
[b p^a, b p^a + r - 1]. The interval is excluded when the inequality fails with the left side evaluated at H (it
increases in n) and the right side at L. Intervals that are not excluded are bisected.

Above a power of two T the envelope is replaced by U_i(n) <= n^{s_i}, s_i = pi(i-1), since p^{v_p(binom(n,i))} <= n
(the paper's Lemma lem:envelope has the sharper n^{s_i}/D_i, which this check does not use). Then
log R(n) = log(right/left) has derivative at least [(3/2)i(i-1) - (2i-2)s_i]/n - i(i-1)/(n-2i), which is positive for
n > N_0 = 2i[(3/2)i(i-1) - (2i-2)s_i] / [(1/2)i(i-1) - (2i-2)s_i] (the denominator is positive because i > 4 s_i).
So log R(T) > 0 with T > N_0 excludes every n >= T.

Logarithms are compared in double precision with a margin of 10^-4 nats; anything closer is decided in 256-bit ball
arithmetic (python-flint).
Usage: python verification/p2/check-middle-121-high.py [LOW]   (LOW defaults to 10^9)
Compare: the archive reports 14,363 bisection nodes for this group.
"""
import math
import sys
import time

import numpy as np
from flint import arb, ctx

ctx.prec = 256
LOW = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 9
LO, HI = 121, 289
MARGIN = 1e-4
PR = [p for p in range(2, HI) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
t0 = time.time()


def envelope(i, L, H):
    """exponents E_p(L,H) for p < i"""
    out = []
    for p in PR:
        if p >= i:
            break
        e, pa = 0, p
        while pa <= H:
            r = i % pa
            if r:
                b = H // pa
                if H - L + 1 >= pa or b * pa + r - 1 >= L:
                    e += 1
            pa *= p
        out.append((p, e))
    return out


def setup(i):
    rl = np.arange(0, i - 1)          # r = 0..i-2, weights 2(i-r-1)
    wl = 2 * (i - rl - 1)
    rr = np.arange(0, i)              # r = 0..i-1, weights 2i-r-2
    wr = 2 * i - rr - 2
    logK = sum(v * math.log(v) for v in range(1, i + 1))
    return rl, wl, rr, wr, logK


def compare(i, L, H, logU, S):
    """margin = log(right at L) - log(left at H), positive means the interval is excluded"""
    rl, wl, rr, wr, logK = S
    left = logK + (2 * i - 2) * logU + float(np.dot(wl, np.log(float(H) - 2.0 * rl)))
    right = math.comb(i, 2) * math.log(4) + float(np.dot(wr, np.log(float(L) - 1.0 * rr)))
    m = right - left
    if abs(m) > MARGIN:
        return m > 0
    # ball arithmetic
    leftb = sum((v * arb(v).log() for v in range(1, i + 1)), arb(0)) + (2 * i - 2) * logUb(i, L, H)
    leftb += sum((int(w) * arb(H - 2 * int(r)).log() for r, w in zip(rl, wl)), arb(0))
    rightb = math.comb(i, 2) * arb(4).log() + sum((int(w) * arb(L - int(r)).log() for r, w in zip(rr, wr)), arb(0))
    return bool(rightb > leftb)


def logUb(i, L, H):
    return sum((e * arb(p).log() for p, e in envelope(i, L, H)), arb(0))


total_nodes = 0
for i in range(LO, HI + 1):
    S = setup(i)
    s = sum(1 for p in PR if p < i)
    Di = 1  # p^{v_p(binom(n,i))} <= n gives U_i(n) <= n^{s_i}; the paper's divisor D_i is not needed here
    A = 1.5 * i * (i - 1) - (2 * i - 2) * s
    B = 0.5 * i * (i - 1) - (2 * i - 2) * s
    assert B > 0
    N0 = 2 * i * A / B
    # tail start: least power of two T >= max(N0, LOW) with log R(T) > 0 (ball arithmetic)
    t = max(int(math.log2(max(N0, LOW))) + 1, 30)
    while True:
        T = 2 ** t
        rl, wl, rr, wr, _ = S
        left = sum((v * arb(v).log() for v in range(1, i + 1)), arb(0)) + (2 * i - 2) * (s * arb(T).log() - arb(Di).log())
        left += sum((int(w) * arb(T - 2 * int(r)).log() for r, w in zip(rl, wl)), arb(0))
        right = math.comb(i, 2) * arb(4).log() + sum((int(w) * arb(T - int(r)).log() for r, w in zip(rr, wr)), arb(0))
        if right > left:
            break
        t += 1
    # bisection of [LOW, T]
    stack, nodes = [(LOW, T)], 0
    while stack:
        L, H = stack.pop()
        nodes += 1
        logU = sum(e * math.log(p) for p, e in envelope(i, L, H))
        if compare(i, L, H, logU, S):
            continue
        assert H - L > 1, ("interval not excluded", i, L, H)
        mid = (L + H) // 2
        stack.append((L, mid))
        stack.append((mid, H))
    total_nodes += nodes
    if i % 20 == 1 or i == HI:
        print(f"i={i}: tail from 2^{t}, {nodes} nodes, {time.time() - t0:.0f}s", flush=True)
print(f"All 121 <= i <= 289 excluded for n >= {LOW}: {total_nodes} bisection nodes in all, {time.time() - t0:.0f}s")
