"""B20: extend the finite range of ES(8) in one residue class modulo 88200 by exact CRT bootstrap steps
(the method of the paper's Section 7.1, Lemma "coupled exponent cover"), using only the canonical divisor.

Bad triple (n,8,j): q = binom(n,8)/g divides binom(n,8) and binom(n,j), and q^4 >= (2(n-1)/8)^8 (paper, Lemma
canonical divisor), so q >= ((n-1)/4)^2. In a bad triple every prime factor of q is < 8, hence
  ((n-1)/4)^2 <= prod_{p in 2,3,5,7} p^{v_p binom(n,8)} = prod_p M_p * C_p,
where M_p = p^{v_p(n - r_p)} on the row r_p of maximal valuation fixed by the class, and
C_p = p^{sum_{r != r_p} v_p(r - r_p) - v_p(8!)} (valid once v_p(n - r_p) exceeds every v_p(r - r_p), true for n in the
class above 2^b with b large, since M_p >= p^(exponent in 88200) already exceeds those). Hence with x_p = log M_p / log n,
  sum_p x_p >= 2 - delta,  delta = (4 + log2 prod C_p + 2 log2(n/(n-1))) / log2 n.
Coupled cover with h: for t = floor(h(2 - delta) - 4) + 1 there are 0 <= k_p <= h with sum k_p = t and M_p >= n^{k_p/h}
>= 2^{b k_p / h} when n > 2^b. For each such box, n lies in the CRT cell n = class (mod 88200), n = r_p (mod p^{E_p})
with E_p = least E with p^(h E) >= 2^(b k_p). The least n > 2^b in each cell is computed exactly; the minimum over boxes
L gives: every counterexample in the class with n > 2^b has n >= L. So ES(8) holds in the class for n <= L - 1.

Usage: python verification/octic-b20/crt-bootstrap.py CLASS B0 H STEPS [OUT.json]
"""
import sys, json, math, itertools, time, hashlib
import gmpy2
from gmpy2 import mpz
CLASS, B0, H, STEPS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
PR = (2, 3, 5, 7); PK = {2: 8, 3: 9, 5: 25, 7: 49}; EK = {2: 3, 3: 2, 5: 2, 7: 2}
rows = {p: CLASS % PK[p] for p in PR}
assert all(0 <= rows[p] <= 7 for p in PR), "class must put every row in 0..7"
def vp(x, p):
    if x == 0: return 10**9
    x = abs(x); k = 0
    while x % p == 0: x //= p; k += 1
    return k
v8f = {p: sum(vp(m, p) for m in range(1, 9)) for p in PR}
logC = 0.0; Cexp = {}
for p in PR:
    e = sum(vp(r - rows[p], p) for r in range(8) if r != rows[p]) - v8f[p]
    assert all(vp(r - rows[p], p) < EK[p] for r in range(8) if r != rows[p]), "class power must exceed other-row valuations"
    Cexp[p] = e; logC += e * math.log2(p)
print(f"class {CLASS}: rows {rows}, C exponents {Cexp}, log2 prod C = {logC:.3f}")
b = B0; log = []
for step in range(STEPS):
    delta = (4 + max(logC, 0) + 1e-6) / b
    t = math.floor(H * (2 - delta) - 4) + 1
    boxes = [k for k in itertools.product(range(H + 1), repeat=4) if sum(k) == t]
    t0 = time.time(); best = None
    for k in boxes:
        mods = []
        for p, kp in zip(PR, k):
            # least E with p^(H E) >= 2^(b kp), exact check
            E = max(0, math.ceil(b * kp / (H * math.log2(p))) - 2)
            while mpz(p) ** (H * E) < mpz(2) ** (b * kp): E += 1
            e = max(E, EK[p]); mods.append((mpz(p) ** e, (rows[p] if E >= EK[p] else CLASS) % (mpz(p) ** e)))
        N = mpz(1); R = mpz(0)
        for m, r in mods:                      # incremental CRT
            # R = R (mod N), R = r (mod m)
            inv = gmpy2.invert(N % m, m)
            R = R + N * (((r - R) % m) * inv % m); N = N * m
            R %= N
        assert all(R % m == r % m for m, r in mods)
        lo = mpz(2) ** b
        least = R if R > lo else R + N * ((lo - R) // N + 1)
        if best is None or least < best[0]: best = (least, k, int(N.bit_length()))
    L, kmin, nbits = best
    newb = int((L - 1).bit_length()) - 1        # 2^newb <= L - 1
    rec = {"step": step + 1, "from_bits": b, "h": H, "t": t, "boxes": len(boxes), "least_box": list(kmin),
           "least_modulus_bits": nbits, "least_n_bits": int(L.bit_length()), "new_bits": newb,
           "least_n_sha256": hashlib.sha256(gmpy2.digits(L, 16).encode()).hexdigest(), "seconds": round(time.time() - t0, 1)}
    print(rec, flush=True); log.append(rec)
    assert newb > b
    b = newb
print(f"ES(8) holds in class {CLASS} for every n <= 2^{b}")
if len(sys.argv) > 5:
    json.dump({"class": CLASS, "rows": rows, "start_bits": B0, "final_bits": b, "steps": log}, open(sys.argv[5], "w"), indent=1)
