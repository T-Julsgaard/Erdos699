"""P2: the pair (n,i) = (2200,17), the one row below 10^7 that Corollary S leaves for i = 17, 23, 26 <= i <= 34.

A triple (n,i,j) with i < j <= n/2 is bad when no prime p >= i divides both binom(n,i) and binom(n,j). This script
checks every j with 17 < j <= 1100 directly with exact integers (math.comb), so it does not need the paper's exact
discriminant at j = n/2. Usage: python verification/p2/check-2200-17.py
"""
from math import comb, gcd

n, i = 2200, 17
a = comb(n, i)
primes = [p for p in range(i, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
big = [p for p in primes if a % p == 0]          # primes p >= i dividing binom(n,i)
bad = [j for j in range(i + 1, n // 2 + 1) if not any(comb(n, j) % p == 0 for p in big)]
print(f"primes >= {i} dividing binom({n},{i}): {big}")
print(f"bad j: {bad}")
assert not bad
print(f"No bad triple ({n},{i},j).")
