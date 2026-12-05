"""P2: the indices 121 <= i <= 289 for n < 10^9 (Chhoda, Theorem 7.1, first part of the group 121 <= i <= 289).

Claim: for every n < 10^9 and every 121 <= i <= 289 with 2i < n, either there is a prime in (n-i, n] or
[2(n-1)]^i > i^i U_i(n)^4, where U_i(n) = prod_{p<i} p^{v_p(binom(n,i))}. Either condition excludes every bad triple
(n,i,j) (paper: prime window; Corollary S with the exact U, from the canonical divisor bound q^4 >= (2(n-1)/i)^i).

Only n with no prime in (n-i, n] need the second test: n = p + d with p the largest prime <= n and d >= i. So the
script sieves the primes below 10^9 + 289, and for every prime gap of length > 121 tests all n = p + d, d in
[121, gap-1], against all i in [121, min(289, d)]. v_p(binom(n,i)) is counted by Kummer's carry formula
sum_a [n mod p^a < i mod p^a] (exact integers). The criterion is compared in floating point with a relative safety
margin; any pair within the margin is decided by exact integer arithmetic.

Usage: python verification/p2/check-middle-121-low.py [LIMIT [INDICES]]   (default 10^9 and 121-289; about ten
minutes, 1 GB memory). INDICES is a comma list of indices and ranges, e.g. 29,35-120 with LIMIT 10^7 (paper: 7,417,190
row checks).
Compare: the archive's prime_gap_121_1e9.json reports 641,305 rows, 10,572,377 checks and no failure.
"""
import math
import sys
import time

import numpy as np

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 9
SPEC = sys.argv[2] if len(sys.argv) > 2 else "121-289"
IDX = sorted({k for part in SPEC.split(",") for k in (range(int(part.split("-")[0]), int(part.split("-")[-1]) + 1))})
LO, HI = IDX[0], IDX[-1]
t0 = time.time()


def primes_below(n):
    sieve = np.ones(n // 2, dtype=bool)
    sieve[0] = False
    for k in range(3, int(n ** 0.5) + 1, 2):
        if sieve[k // 2]:
            sieve[k * k // 2::k] = False
    return np.concatenate([[2], 2 * np.nonzero(sieve)[0] + 1])


P = primes_below(LIMIT + HI + 1)
print(f"{len(P)} primes below {LIMIT + HI + 1}, {time.time() - t0:.0f}s", flush=True)
small = [int(p) for p in P if p < HI]
gaps = np.diff(P)
starts = np.nonzero(gaps > LO)[0]
print(f"{len(starts)} prime gaps longer than {LO}; largest gap {int(gaps.max())}", flush=True)

I = np.array(IDX, dtype=np.int64)
logI = np.log(I.astype(float))
rows = checks = exact = 0
failures = []
for k in starts:
    p, g = int(P[k]), int(gaps[k])
    d = np.arange(LO, g, dtype=np.int64)
    n = p + d
    keep = n < LIMIT
    n, d = n[keep], d[keep]
    if len(n) == 0:
        continue
    mask = (I[None, :] <= d[:, None]) & (2 * I[None, :] < n[:, None])
    logU = np.zeros((len(n), len(I)))
    for q in small:
        lq = math.log(q)
        qa = q
        while qa <= n.max():
            carry = (n[:, None] % qa) < (I[None, :] % qa)
            carry &= (I[None, :] > q)          # only primes q < i contribute to U_i
            logU += lq * carry
            qa *= q
    lhs = I[None, :] * np.log(2.0 * (n[:, None] - 1))
    rhs = I[None, :] * logI[None, :] + 4 * logU
    margin = (lhs - rhs) / lhs
    rows += int(mask.any(1).sum())
    checks += int(mask.sum())
    close = mask & (np.abs(margin) < 1e-9)
    bad = mask & (margin <= 0) & ~close
    for a, b in zip(*np.nonzero(close | bad)):
        nn, ii = int(n[a]), int(I[b])
        exact += 1
        U = 1
        for q in small:
            if q >= ii:
                break
            v, qa = 0, q
            while qa <= nn:
                v += (nn % qa) < (ii % qa)
                qa *= q
            U *= q ** v
        if not (2 * (nn - 1)) ** ii > ii ** ii * U ** 4:
            failures.append((nn, ii))
print(f"rows {rows}, checks {checks}, exact fallbacks {exact}, failures {len(failures)} {failures[:10]}, "
      f"{time.time() - t0:.0f}s")
assert not failures
print(f"For every n < {LIMIT} and i in {SPEC} with 2i < n: a prime in (n-i, n] or Corollary S with exact U_i(n).")
