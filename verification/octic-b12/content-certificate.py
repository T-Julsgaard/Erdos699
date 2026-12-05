"""B12: certificates for the content premise log D_m >= G m (m >= M0) of Pade edge shapes (c,d,e).

Definition (Chhoda's archive, `w14/own/i8_content_8859.py`, `w14/general_pade.py`): with S = c+e and v = (e, c-d, d),
a slope index t is selected when sum_v floor(v t/S) = t-2 and no v t/S is an integer; its lower slope is
l_t = max_v v/(floor(v t/S)+1), and D_m is the product over selected t of the primes p with l_t m < p <= (S m - 2)/t.
So log D_m >= sum_{t <= T} (theta((S m - 2)/t) - theta(l_t m))^+ for every truncation T.

Four ranges, each a lower bound valid for every m in a block [L, R]:
 finite   M0 <= m <= 10^7: primes in (R l_t, (S L - 2)/t] lie in every interval of the block. log p is replaced by
          (floor(2^24 ln p) - 1)/2^24, computed in double precision (error far below one unit, so the -1 is safe).
 table    10^7 < m <= M1 = 10^8: the same blocks, with theta bracketed on the geometric grid of theta-table.py.
 middle   M1 <= m < 10^16, blocks [L, 2L]: theta(x) > x - 1.95 sqrt(x) for 1427 <= x < 10^19 and theta(x) < x for
          0 < x < 10^19 (Buthe 2018). Below 1427 the constant 1.95 fails (just below 1423 it needs 2.0529), so there
          the certificate uses x - 2.06 sqrt(x), checked here by direct count for 0 < x < 1427. Where x >= 89967803
          also |theta(x) - x| < x/ln^3 x (Dusart 2018), used with the value at the block's least x.
 tail     m >= 10^16: (1 - eta(L hi)) hi - (1 + eta) l_t per t, monotone in m, eta(x) = 1/ln^3 x.
All middle and tail arithmetic is in arb balls (384 bits). An m in [M0, M1] where a singleton block fails is recorded, and the certificate starts after the last one
(M0_certified); those m are lower-bound failures, so M0_certified is conservative. Output: per shape, T, the number of finite blocks, their least
margin and the SHA-256 of the block list [[L, R, value], ...] (blocks are deterministic), the middle blocks with margins,
and the tail margin. Replay = rerun; about one second per shape after the sieve.
Usage (repository root): python verification/octic-b12/content-certificate.py SHAPES.json OUT.json [M1] [T] [TABLE.npz]
  Defaults: exact sieve to 10^7, then the theta-table.py grid to M1 = 10^8, linear bounds to 10^16, Dusart tail."""
import json, sys, time, math, hashlib
from fractions import Fraction as F
import numpy as np
from flint import arb, fmpq, ctx
ctx.prec = 384
SCALE = 1 << 24
ETA = F(213, 10**6)
def A(x): return arb(fmpq(x.numerator, x.denominator)) if isinstance(x, F) else arb(x)

def selected(shape, T):
    c, d, e = shape; S = c + e; vs = (e, c - d, d); out = []
    for t in range(1, T + 1):
        fs = [v * t // S for v in vs]
        if sum(fs) == t - 2 and all(v * t % S for v in vs):
            out.append((t, max(F(v, f + 1) for v, f in zip(vs, fs))))
    return out

def rate(shape, T):
    S = shape[0] + shape[2]
    return sum((max(F(0), F(S, t) - l) for t, l in selected(shape, T)), F(0))

def sieve(limit):
    odd = np.ones((limit + 1) // 2, dtype=bool); odd[0] = False
    for p in range(3, math.isqrt(limit) + 1, 2):
        if odd[p // 2]: odd[p * p // 2::p] = False
    primes = np.concatenate((np.array([2], dtype=np.int64), 2 * np.flatnonzero(odd).astype(np.int64) + 1))
    w = np.floor(np.log(primes.astype(np.float64)) * SCALE).astype(np.int64) - 1
    return primes, np.concatenate(([0], np.cumsum(w)))

def check_small_theta():
    # theta(x) >= x - 2.06 sqrt(x) for 0 < x < 1427: the worst x in [p_k, p_{k+1}) is just below p_{k+1}
    ps = [p for p in range(2, 1500) if all(p % q for q in range(2, math.isqrt(p) + 1))]
    th = 0.0; prev = 1
    for p in ps:
        x = min(p, 1427)                         # sup of x over [prev, p) with theta = th
        assert th - x + 2.06 * math.sqrt(x) > 1e-6, p
        th += math.log(p); prev = p
        if p > 1427: break

def finite(shape, G, M0, M1, sel, primes, pref):
    """Blocks [L, R] covering [M0, M1] where the lower bound holds; an m where even the singleton block fails is
    recorded in `bad` and skipped. The premise is then certified on [max(bad) + 1, M1]."""
    S = shape[0] + shape[2]
    ts = np.array([t for t, _ in sel], dtype=np.int64)
    ln = np.array([l.numerator for _, l in sel], dtype=np.int64); ld = np.array([l.denominator for _, l in sel], dtype=np.int64)
    rows = []; bad = []; L = M0
    while L <= M1:
        R = min(M1, L + max(1, L // 4000))
        while True:
            lo = R * ln // ld; hi = (S * L - 2) // ts          # primes p with lo < p <= hi
            use = hi > lo
            assert int(hi.max()) <= int(primes[-1])
            a = np.searchsorted(primes, lo[use], side="right"); b = np.searchsorted(primes, hi[use], side="right")
            value = int((pref[b] - pref[a]).sum())
            if value * G.denominator >= G.numerator * R * SCALE or R == L: break
            R = L + (R - L) // 2
        if value * G.denominator >= G.numerator * R * SCALE: rows.append([L, R, value])
        else: bad.append(L)
        L = R + 1
    return rows, bad

def finite_table(shape, G, A_, B_, sel, tab):
    """Blocks covering [A_, B_] with theta bracketed by the grid table (theta-table.py); lower bound per t is
    TL(grid point <= hi) - TU(grid point >= lo), clipped at 0. Returns rows and the m where singletons fail."""
    g, TL, TU = tab
    S = shape[0] + shape[2]
    ts = np.array([t for t, _ in sel], dtype=np.int64)
    ln = np.array([l.numerator for _, l in sel], dtype=np.int64); ld = np.array([l.denominator for _, l in sel], dtype=np.int64)
    rows = []; bad = []; L = A_
    while L <= B_:
        R = min(B_, L + max(1, L // 4000))
        while True:
            lo = R * ln // ld; hi = (S * L - 2) // ts
            use = hi > lo; lo = lo[use]; hi = hi[use]
            assert int(hi.max()) <= int(g[-1]) and int(lo.min()) >= int(g[0])
            kh = np.searchsorted(g, hi, side="right") - 1; kl = np.searchsorted(g, lo, side="left")
            value = int(np.maximum(TL[kh] - TU[kl], 0).sum())
            if value * G.denominator >= G.numerator * R * SCALE or R == L: break
            R = L + (R - L) // 2
        if value * G.denominator >= G.numerator * R * SCALE: rows.append([L, R, value])
        else: bad.append(L)
        L = R + 1
    return rows, bad

def eta(x0):
    """Upper bound for 1/ln^3 x0 (Dusart: |theta(x) - x| < x/ln^3 x for x >= 89967803), as an arb upper endpoint."""
    v = 1 / A(F(x0)).log() ** 3
    return v.mid() + v.rad()

def middle_and_tail(shape, G, M1, sel, LEND=10**16):
    """Doubling blocks [L, 2L] from M1 to LEND, then the tail m >= LEND. Per selected t, with hi = S/t - 2/(L t):
    theta((S m - 2)/t)/m >= hi - C sqrt(S/(L t)) (C = 1.95 if L hi >= 1427, Buthe; else 2.06, checked directly), or
    >= (1 - eta(L hi)) hi when L hi >= 89967803 (Dusart); theta(l_t m)/m <= l_t (Buthe, l_t m < 10^19)."""
    S = shape[0] + shape[2]; rows = []; L = M1
    while L < LEND:
        R = min(2 * L, LEND); total = arb(0)
        for t, lo in sel:
            hi = F(S, t) - F(2, L * t)
            assert R * F(S, t) < 10**19 and R * lo < 10**19
            C = F(39, 20) if L * hi >= 1427 else F(103, 50)
            lower = A(hi) - A(C) * A(F(S, L * t)).sqrt()
            if L * hi >= 89967803:
                alt = (1 - eta(L * hi)) * A(hi)
                if alt > lower: lower = alt
            if lower - A(lo) > 0: total += lower - A(lo)
        if not total > A(G): return None, (L, float(total.mid()))
        rows.append([L, R, str(total - A(G))]); L = R
    tail = arb(0)
    for t, lo in sel:
        hi = F(S, t) - F(2, L * t)
        if L * hi < 89967803: continue                     # contributes >= 0
        up = (1 + eta(max(L * lo, F(89967803)))) * A(lo)   # theta(x) < x below 89967803 (Buthe), Dusart above
        d = (1 - eta(L * hi)) * A(hi) - up
        if d > 0: tail += d
    if not tail > A(G): return None, ("tail", float(tail.mid()))
    return rows, str(tail - A(G))

if __name__ == "__main__":
    shapes = json.load(open(sys.argv[1]))["shapes"]; OUT = sys.argv[2]
    M1 = int(sys.argv[3]) if len(sys.argv) > 3 else 10**8; M1A = min(M1, 10**7)
    TAB = sys.argv[5] if len(sys.argv) > 5 else None; T0 = int(sys.argv[4]) if len(sys.argv) > 4 else 1000
    check_small_theta()
    Smax = max(s["shape"][0] + s["shape"][2] for s in shapes)
    tab = None
    if M1 > M1A:
        z = np.load(TAB); tab = (z['g'], z['TL'], z['TU']); assert int(tab[0][-1]) >= Smax * M1 // 2
    t0 = time.time(); primes, pref = sieve(Smax * M1A // 2 + 10); print(f"sieve to {Smax * M1A // 2}: {len(primes)} primes, {time.time()-t0:.0f}s", flush=True)
    res = []; fails = 0
    for k, s in enumerate(shapes):
        shape = s["shape"]; G = F(s["G"]); S = shape[0] + shape[2]
        T = T0
        while True:
            sel = selected(shape, T)
            rows, tail = middle_and_tail(shape, G, M1, sel)
            if rows is not None or T >= 64 * T0: break
            T *= 2
        if rows is None:
            fails += 1; res.append({"shape": shape, "G": s["G"], "status": "FAIL", "where": str(tail), "T": T}); print(shape, "FAIL", tail, flush=True); continue
        M0 = int(s.get("M0", 2000)); fin, bad = finite(shape, G, M0, M1A, sel, primes, pref)
        if M1 > M1A:
            fin2, bad2 = finite_table(shape, G, M1A + 1, M1, sel, tab); fin += fin2; bad += bad2
        M0c = max(bad) + 1 if bad else M0
        fin = [r for r in fin if r[0] >= M0c]
        fmin = min(F(v, SCALE * R) - G for L_, R, v in fin)
        dig = hashlib.sha256(json.dumps(fin).encode()).hexdigest()
        res.append({"shape": shape, "G": s["G"], "status": "PASS", "T": T, "M0": M0, "M0_certified": M0c,
                    "bad_m": bad[:50], "bad_count": len(bad), "M1": M1, "finite_blocks": len(fin),
                    "finite_least_margin": float(fmin), "finite_sha256": dig, "middle": rows, "tail_margin": tail})
        print(f"{k+1}/{len(shapes)} {shape} G={float(G):.3f} T={T}: certified from m={M0c} (recorded M0 {M0}, {len(bad)} failing m), "
              f"finite blocks {len(fin)}, middle min margin {min(float(r[2].split()[0].strip('[')) for r in rows):.4f}, "
              f"tail margin {float(tail.strip('[').split()[0]):.4f}", flush=True)
    json.dump({"M1": M1, "results": res}, open(OUT, "w"))
    print(f"{len(shapes) - fails} of {len(shapes)} shapes certified")
