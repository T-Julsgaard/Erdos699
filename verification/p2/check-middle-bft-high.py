"""P2: i = 17, 23 and 26 <= i <= 34 for n >= 10^7 (Chhoda, Theorem 7.1), fat-line criterion with the BFT saving.

External input (reported lemma): Bennett-Filaseta-Trifonov, On the factorization of consecutive integers, Theorem 2.1.
If x = p^a u and y = q^b v are integers >= 2,000,000 at distance <= 100 and (p,q) is in the table below, then
max(u,v) > min(x,y)^lambda_{p,q}. (Table as transcribed in the archive's w13/middle_bft_tail.md, which also rules out
the theorem's exceptional cases in this range.)

In a bad triple let p^{e_p} be the largest power of p dividing a row n-t, 0 <= t < i, and u_p its cofactor on that row.
For n >= 10^7 all rows are >= 2*10^6 and within i <= 34 of each other, so each table pair gives max(u_p,u_q) > m^lambda
with m = n-i+1 the least row. Write z_p = log u_p / log m. The 14 clauses force z >= v for one of the minimal
vectors v of the clause system, which this script regenerates from the table (all 2^14 choices). Then
    p^{e_p} = row/u_p < n/(n-i+1)^{v_p}.
By the carry formula v_p(binom(n,i)) <= e_p, and on an interval [L,R] also <= E_p(L,R) (Lemma lem:interval) and
e_p <= log_p Q_p, Q_p the largest power of p dividing an integer of [L-i, R]. So on [L,R] the p-part of U_i(n) is at most
p^min(E_p, log_p Q_p, log_p(R/(L-i+1)^{v_p})). The interval is excluded when the fat-line criterion (eq. fatcrit)
    4^H (n-i+1)^{i mu} <= (i!)^mu U^mu n^d
fails for every minimal vector v, with the left side at L and the right at R.

Tail: with U <= n^{s_i} (n-i+1)^{-sum v}, the log-ratio has derivative > [mu(i - s_i + sum v) - d]/n, so it is
increasing when mu(i - s_i + 0.913) > d (0.913 = least sum v); one ball check at a power of two covers the rest.

Floats with a 10^-4 margin, 256-bit arb balls below it. Usage: python verification/p2/check-middle-bft-high.py [LOW]
Compare: the paper reports 1,303,851 bisection nodes for this group; the archive's tail note starts at 2^387.
"""
import itertools
import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx

ctx.prec = 256
LOW = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 7
IDX = [17, 23] + list(range(26, 35))
MARGIN = 1e-4
SP = [2, 3, 5, 7, 11, 13]
TABLE = {(2, 3): 285, (2, 5): 258, (2, 7): 259, (2, 11): 59, (2, 13): 54, (3, 5): 216, (3, 7): 38, (3, 11): 329,
         (3, 13): 231, (5, 7): 227, (5, 11): 199, (5, 13): 163, (7, 13): 98, (11, 13): 37}
t0 = time.time()

# minimal vectors of the clause system: each pair puts its lambda on one of its two primes
edges = list(TABLE.items())
cand = set()
for choice in itertools.product((0, 1), repeat=len(edges)):
    v = dict.fromkeys(SP, 0)
    for ((p, q), lam), c in zip(edges, choice):
        r = (p, q)[c]
        v[r] = max(v[r], lam)
    cand.add(tuple(v[p] for p in SP))
VEC = [v for v in cand if not any(w != v and all(a <= b for a, b in zip(w, v)) for w in cand)]
VEC.sort()
for v in VEC:  # each minimal vector satisfies every clause
    assert all(max(v[SP.index(p)], v[SP.index(q)]) >= lam for (p, q), lam in TABLE.items())
minsum = min(sum(v) for v in VEC)
print(f"{len(cand)} distinct vectors, {len(VEC)} minimal, least sum {minsum}/1000", flush=True)
PR = [p for p in range(2, max(IDX)) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def parts(i, L, R):
    """per prime p < i: (p, min(E_p, log_p Q_p) as an integer exponent)"""
    out = []
    for p in PR:
        if p >= i:
            break
        E, pa = 0, p
        while pa <= R:
            r = i % pa
            if r and (R - L + 1 >= pa or (R // pa) * pa + r - 1 >= L):
                E += 1
            pa *= p
        Q, pa = 0, p
        while R // pa >= -(-(L - i) // pa) and pa <= R:
            Q += 1
            pa *= p
        out.append((p, min(E, Q)))
    return out


total = 0
for i in IDX:
    kappa = 2 * i // 3
    mu = 3 * kappa - i + 1
    Hh = kappa * (kappa + 1) // 2
    d = 3 * Hh
    s = sum(1 for p in PR if p < i)
    expo = mu * (i - s) - d
    expo_b = Fraction(mu) * (i - s + Fraction(minsum, 1000)) - d
    assert expo_b > 0, (i, expo_b)
    lf = math.lgamma(i + 1)
    lfb = sum((arb(v).log() for v in range(2, i + 1)), arb(0))

    def excluded(L, R):
        pe = parts(i, L, R)
        lm, lR = math.log(L - i + 1), math.log(R)
        base = Hh * math.log(4) + i * mu * lm - mu * lf - d * lR
        for v in VEC:
            logU = 0.0
            for p, e in pe:
                c = e * math.log(p)
                if p in SP:
                    c = min(c, lR - v[SP.index(p)] / 1000 * lm)
                logU += c
            m = base - mu * logU
            if m > MARGIN:
                continue
            if m < -MARGIN:
                return False
            lmb, lRb = arb(L - i + 1).log(), arb(R).log()
            logUb = arb(0)
            for p, e in pe:
                c = e * arb(p).log()
                if p in SP:
                    c2 = lRb - arb(v[SP.index(p)]) / 1000 * lmb
                    c = c2 if c2 < c else c  # either value is a valid bound; take the smaller when decided
                logUb += c
            mb = Hh * arb(4).log() + i * mu * lmb - mu * lfb - d * lRb - mu * logUb
            if not mb > 0:
                return False
        return True

    t = LOW.bit_length()
    while True:
        T = 2 ** t
        fb = Hh * arb(4).log() + i * mu * arb(T - i + 1).log() - mu * lfb - (mu * s + d) * arb(T).log() \
            + mu * arb(minsum) / 1000 * arb(T - i + 1).log()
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
    print(f"i={i}: mu={mu}, d={d}, plain exponent {expo}, with saving {float(expo_b):.3f}, tail from 2^{t}, "
          f"{nodes} nodes, {time.time() - t0:.0f}s", flush=True)
print(f"All i in {IDX} excluded for n >= {LOW}: {total} nodes in all, {time.time() - t0:.0f}s")
