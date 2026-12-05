# Bounded dyadic-row search for the bounded-bd sector at index three (queue item B2, session two, 5 December 2026).
#
# For every dyadic row n = 2^h u with u odd, 3u^3 < 2^h, 16 <= h <= HMAX and u <= UMAX, put M = (n-2)/2, which is odd,
# and Q1 = (n-1)/lam, where lam = 1, or lam = 3 when v_3(n-1) = 1 (both are tried, since the factor three may be inactive). For each unitary divisor B of M with 23 <= B < M
# (the branches B = 7, 15 are excluded at all heights in the cubic note), put A = M/B. A column with middle group B and
# e = bd = H_1/(Q1 B^2) <= EMAX needs
#     r A = e B^2 + lam            (so e = -lam B^{-2} mod A),
#     A^2 - Y^2 = e Q1             (since j - 1 = B(A - Y), k - 1 = B(A + Y)),
# and the script tests every such e <= EMAX for A^2 - e Q1 being a square. These are necessary conditions only.
#
# Usage: py verification/check-cubic-bounded-bd-dyadic.py [HMAX=52] [UMAX=499] [EMAX=100000]   (about 30 seconds)
import sys, math, time
from sympy import factorint
HMAX, UMAX, EMAX = (int(sys.argv[i]) if len(sys.argv) > i else d for i, d in ((1, 52), (2, 499), (3, 100000)))
rows = cand = 0; hits = []; t0 = time.time()
for h in range(16, HMAX + 1):
    for u in range(1, UMAX + 1, 2):
        if 3 * u ** 3 >= 2 ** h: break
        n = 2 ** h * u; M = (n - 2) // 2
        comps = [p ** k for p, k in factorint(M).items()]
        rows += 1
        for lam in ((1, 3) if (n - 1) % 3 == 0 and (n - 1) % 9 != 0 else (1,)):
          Q1 = (n - 1) // lam
          for mask in range(1, 1 << len(comps)):
              B = math.prod(c for i, c in enumerate(comps) if mask >> i & 1)
              if B < 23 or B == M: continue
              A = M // B
              e = (-lam * pow(B * B, -1, A)) % A or A
              if e > EMAX: continue
              cand += 1
              while e <= EMAX:
                  Y2 = A * A - e * Q1
                  if Y2 >= 0:
                      Y = math.isqrt(Y2)
                      if Y * Y == Y2: hits.append((h, u, B, e, 1 + B * (A - Y)))
                  e += A
print(f"dyadic rows: {rows}; unitary divisors B >= 23 with some e <= {EMAX} in the class -lam/B^2 mod A: {cand}; "
      f"square hits: {hits} ({time.time() - t0:.0f}s)")
assert not hits, 'a candidate column appeared'
print('All checks passed.')
