"""P2: the low ranges [10^7, 2^b] of the small indices, by the enumeration of Lemma lem:crt (Chhoda, Section 8).

Lemma lem:crt (from Corollary S, a reported lemma): in a bad triple, let A >= B be the two largest of the row-maximal
prime powers p^{e_p}, p < i (p^{e_p} the largest power of p dividing a row n - r, 0 <= r < i). Then
i^i (AB)^{2 s_i} >= [2(n-1)]^i. Write A = p^a | n - r_p and B = q^b | n - r_q with p != q. So n is a solution of
n = r_p (mod A), n = r_q (mod B) with 0 <= r_p, r_q < i, B <= A <= n, and n <= 1 + (i/2)(AB)^{2s/i}.

The script enumerates all such (p, q, A, B, r_p - r_q) and all solutions n in [LOW, 2^TOP] of the CRT class that pass
the size condition (checked in floating point with a slack of 10^-9 relative, so no true candidate is dropped).
Every candidate is then tested exactly: it is excluded if Corollary S holds with the exact U_i(n), i.e.
[2(n-1)]^i > i^i U_i(n)^4; else if the exact-discriminant criterion eq. disccrit fails with the exact U_i(n), i.e.
K_i U^{2i-2} prod_{r<i-1} (n-2r)^{2(i-r-1)} < 4^{binom(i,2)} prod_{r<i} (n-r)^{2i-r-2} (compared in arb balls, undecided
counts as not excluded); else if there is a prime in (n-i, n] (python-flint's proven primality test). Survivors are
printed and must be settled separately.
Usage: python verification/p2/check-middle-crt.py I TOP [LOW]   (LOW defaults to 10^7)
"""
import math
import sys
import time

from flint import arb, ctx, fmpz

ctx.prec = 512

i, TOP = int(sys.argv[1]), int(sys.argv[2])
LOW = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 7
NTOP = 2 ** TOP
PR = [p for p in range(2, i) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
s = len(PR)
t0 = time.time()
li = math.log(i)
SLACK = 1e-9


def U(n):
    u = 1
    for p in PR:
        pa = p
        while pa <= n:
            if n % pa < i % pa:
                u *= p
            pa *= p
    return u


def size_ok(n, lab):  # i log(2(n-1)) <= i log i + 2 s log(AB), with slack
    return i * math.log(2 * (n - 1)) <= (i * li + 2 * s * lab) * (1 + SLACK)


tuples = candidates = 0
stage = [0, 0]  # candidates failing Corollary S; of those, not excluded by eq. disccrit
LOGK = sum((v * arb(v).log() for v in range(1, i + 1)), arb(0))


def disc_excludes(n, u):
    left = LOGK + (2 * i - 2) * arb(u).log() + sum((2 * (i - r - 1) * arb(n - 2 * r).log() for r in range(i - 1)), arb(0))
    right = math.comb(i, 2) * arb(4).log() + sum(((2 * i - r - 2) * arb(n - r).log() for r in range(i)), arb(0))
    return bool(right > left)


survivors = set()
tested = set()
# least log(AB) for which some n >= LOW passes the size condition
labmin = (i * math.log(2 * (LOW - 1)) - i * li) / (2 * s) * (1 - SLACK)
for p in PR:
    for q in PR:
        if q == p:
            continue
        A = p
        while A <= NTOP:
            la = math.log(A)
            B = q
            while B <= A:
                lab = la + math.log(B)
                if lab >= labmin:
                    lnmax = (i * li + 2 * s * lab) / i * (1 + SLACK) - math.log(2)  # log of the size bound on n
                    if lnmax < 700:
                        nmax = min(NTOP, int(math.exp(lnmax)) + 2)
                    else:  # exp would overflow: round the bound up to a power of two (at most 4 times too large)
                        nmax = min(NTOP, 1 << (int(lnmax / math.log(2)) + 2))
                    inv = pow(A, -1, B)
                    AB = A * B
                    for delta in range(-(i - 1), i):          # delta = r_q - r_p
                        base = A * ((delta * inv) % B)           # n - r_p = A k, k = delta * inv (mod B)
                        for rp in range(max(0, -delta), min(i, i - delta)):
                            n = rp + base
                            while n <= nmax:
                                tuples += 1
                                if n >= LOW and n >= A and n not in tested and size_ok(n, lab):
                                    tested.add(n)
                                    candidates += 1
                                    u = U(n)
                                    if not (2 * (n - 1)) ** i > i ** i * u ** 4:
                                        stage[0] += 1
                                        if not disc_excludes(n, u):
                                            stage[1] += 1
                                            if not any(fmpz(m).is_prime() for m in range(n - i + 1, n + 1)):
                                                survivors.add(n)
                                n += AB
                B *= q
            A *= p
    print(f"  pair ({p}, *) done: {tuples} solutions, {candidates} candidates, {stage} past Cor. S / disccrit, "
          f"{time.time() - t0:.0f}s", flush=True)
print(f"i={i}, n in [{LOW}, 2^{TOP}]: {tuples} CRT solutions, {candidates} distinct candidates tested, "
      f"{stage[0]} fail Corollary S, {stage[1]} of them also pass disccrit and need the prime window, "
      f"survivors {sorted(survivors)[:20]} ({len(survivors)}), {time.time() - t0:.0f}s")
