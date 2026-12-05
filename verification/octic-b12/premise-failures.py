"""B12: the archived content premise log D_m >= G m fails as stated for some shapes at small m.
For each shape listed with failing m in content-67376.json, compute log D_m / m with every selected t (no truncation:
an interval needs (S m - 2)/t >= 2, so t <= S m/2) in double precision at the recorded failing m, and report those
below G. Double-precision error is below 10^-9 here, against gaps of order 10^-3. Bounded computation.
Usage (repository root): python verification/octic-b12/premise-failures.py [MAX_SHAPES]"""
import json, sys, math
from fractions import Fraction as F
import numpy as np
d = json.load(open("verification/octic-b12/content-67376.json"))["results"]
lim = int(sys.argv[1]) if len(sys.argv) > 1 else 10**9
cands = [r for r in d if r.get("bad_count", 0) > 0][:lim]
Smax = max(r["shape"][0] + r["shape"][2] for r in cands); mmax = max(max(r["bad_m"]) for r in cands)
N = Smax * mmax // 2 + 10
sv = np.ones(N + 1, bool); sv[:2] = False
for p in range(2, math.isqrt(N) + 1):
    if sv[p]: sv[p * p::p] = False
cum = np.cumsum(np.where(sv, np.log(np.maximum(np.arange(N + 1), 1).astype(float)), 0.0))
shapes_false = 0; worst = None
for r in cands:
    c, dd, e = r["shape"]; S = c + e; vs = (e, c - dd, dd); G = F(r["G"]); below = []
    for m in r["bad_m"]:
        tot = 0.0
        for t in range(1, S * m // 2 + 1):
            fs = [v * t // S for v in vs]
            if sum(fs) == t - 2 and all(v * t % S for v in vs):
                l = max(F(v, f + 1) for v, f in zip(vs, fs)); lo = (l * m).__floor__(); hi = (S * m - 2) // t
                if hi > lo: tot += cum[hi] - cum[lo]
        if tot / m < float(G) - 1e-9: below.append((m, round(tot / m, 5)))
    if below:
        shapes_false += 1
        gap = float(G) - min(v for _, v in below)
        if worst is None or gap > worst[0]: worst = (gap, r["shape"], float(G), below[:3])
print(f"{shapes_false} of {len(cands)} shapes with recorded failing m have log D_m < G m at some such m (all t); "
      f"largest gap {worst[0]:.4f} at shape {worst[1]} (G={worst[2]:.4f}): {worst[3]}")
