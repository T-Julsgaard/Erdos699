"""P2: the rows (n,i) that Corollary S leaves below 10^7, checked over every j with exact integers.

A triple (n,i,j) with i < j <= n/2 is bad when no prime p >= i divides both binom(n,i) and binom(n,j). For each listed
(n,i) this script tests every j directly with math.comb. The default list is the survivors of the low-range sieve:
(2200,17) for i = 17, 23, 26..34 and eight rows for 10 <= i <= 25.
Usage: python verification/p2/check-2200-17.py [n,i n,i ...]
"""
import sys
from math import comb

PAIRS = [tuple(map(int, a.split(","))) for a in sys.argv[1:]] or [
    (2200, 17), (126, 11), (126, 12), (126, 13), (330, 11), (330, 12), (330, 13), (630, 11), (2200, 14)]
for n, i in PAIRS:
    a = comb(n, i)
    big = [p for p in range(i, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1)) and a % p == 0]
    bad = [j for j in range(i + 1, n // 2 + 1) if not any(comb(n, j) % p == 0 for p in big)]
    print(f"({n},{i}): primes >= {i} dividing binom(n,i): {big}; bad j: {bad}")
    assert not bad
print("No bad triple for the listed rows.")
