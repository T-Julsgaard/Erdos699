"""B12: rigorous bracket of Chebyshev's theta on a geometric grid, by a segmented sieve.
Grid g_0 = 1000, g_{k+1} = max(g_k + 1, floor(g_k (1 + 2^-22))) up to XMAX. With w(p) = floor(2^24 ln p) (double
precision, error far below one unit) the table stores TL[k] = sum_{p <= g_k} (w(p) - 1) <= 2^24 theta(g_k) and
TU[k] = sum_{p <= g_k} (w(p) + 2) >= 2^24 theta(g_k). Then for any x in [g_0, XMAX]:
  theta(x) >= TL[k]/2^24 with g_k the largest grid point <= x, and theta(x) <= TU[k]/2^24 with g_k the least >= x.
Usage (repository root): python verification/octic-b12/theta-table.py XMAX OUT.npz   (XMAX 1.2e10: about 15 minutes)"""
import sys, math, time
import numpy as np
XMAX = int(float(sys.argv[1])); OUT = sys.argv[2]; SC = 1 << 24
g = [1000]
r = 1 + 2.0**-22
while g[-1] < XMAX:
    g.append(max(g[-1] + 1, int(g[-1] * r)))
g = np.array(g, dtype=np.int64); print(f"{len(g)} grid points to {g[-1]}", flush=True)
TL = np.zeros(len(g), dtype=np.int64); TU = np.zeros(len(g), dtype=np.int64)
lim = math.isqrt(int(g[-1])) + 1
base = np.ones(lim + 1, bool); base[:2] = False
for p in range(2, math.isqrt(lim) + 1):
    if base[p]: base[p * p::p] = False
bp = np.flatnonzero(base).astype(np.int64)
SEG = 10**8; a = 0; accL = accU = 0; t0 = time.time()
while a <= g[-1]:
    b = min(a + SEG, int(g[-1]) + 1)                 # segment [a, b)
    seg = np.ones(b - a, bool)
    if a == 0: seg[:2] = False
    for p in bp:
        if p * p >= b: break
        s = max(p * p, (a + p - 1) // p * p)
        seg[s - a::p] = False
    ps = np.flatnonzero(seg).astype(np.int64) + a
    w = np.floor(np.log(ps.astype(np.float64)) * SC).astype(np.int64)
    cL = accL + np.cumsum(w - 1); cU = accU + np.cumsum(w + 2)
    gi = np.flatnonzero((g >= a) & (g < b))
    k = np.searchsorted(ps, g[gi], side="right")      # number of primes <= g in this segment
    TL[gi] = np.where(k > 0, cL[np.maximum(k - 1, 0)], accL); TU[gi] = np.where(k > 0, cU[np.maximum(k - 1, 0)], accU)
    if len(ps): accL, accU = int(cL[-1]), int(cU[-1])
    a = b
    if (a // SEG) % 10 == 0: print(f"  sieved to {a:.3e}, {time.time()-t0:.0f}s", flush=True)
np.savez(OUT, g=g, TL=TL, TU=TU)
print(f"theta({g[-1]}) in [{TL[-1]/SC:.6e}, {TU[-1]/SC:.6e}], {time.time()-t0:.0f}s")
