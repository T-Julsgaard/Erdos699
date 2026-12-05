"""B22: pair alternatives for 67376 mod 88200 with explicit starting heights.

B5 branched each of the 58 open corners on three borrowed alternatives for the cofactors u, v in n = 2^a u and
n - 2 = 3^b v (Plasma's index-5 records, seed 9 - 8 = 1, "above an effectively computable, unevaluated threshold"):
    (.01,.57)  direction (13,12,49), gcd rate 3597/625
    (.02,.56)  direction (11,10,40), gcd rate 503/100
    (.05,.52)  direction (6,5,18),   gcd rate 1329/500
Their rates sit within about 10^-4 of the truncated prime sums, and the first decay rate c0 vanishes a little below
them. With Plasma's own explicit-constant machinery the (.01,.57) gcd bootstrap stops at m0 = 24,726,779,281, and even
an ideal m0 gives a threshold above 5.6 million bits (`--plasma` reproduces this). The replayed B5 LP shows that the
branches (.0047,.5399), (.0199,.5099) and (.0299,0) suffice (see branch-check in the B22 note), so only
    u > h^(1/50)  or v > h^(27/50)      and      u > h^(3/100) or v > h^(51/100)
are needed. This script proves both with new unequal-block directions whose gcd rate is a few percent below the prime
sum, using Plasma's functions unchanged:
  growth_parameters (Padé rates c0, k0 for the seed and direction), gcd_exponent_lower (theta_mode "log": the
  coefficient gcds of both rectangles exceed exp(ell m) for all m >= 10^k), bootstrap (exact prime-interval
  certificates for every m in [m0, 10^k), stopping at the first unsupported singleton), pair_threshold (explicit
  factorial, integral and gcd constants; for h >= 10^K the two cofactor upper bounds cannot both hold, X, Y in
  [h, h + R], |X - Y| <= D, with separate_terms).
Here X = n, Y = n - 2, h = n - 2 and D = R = 2. Since (n-2)^e >= n^(e - 1/10000) for n >= 10, the alternatives hold
with exponents of n weakened by 1/10000, which is how the branches above are formed.

Plasma's functions come from the clone pinned at 6ca84eeb (research/v1-plasma-replay.md). Usage (repository root):
    python verification/octic-b22/pair-thresholds.py PLASMA_COMPUTATIONS_DIR OUT.json [--plasma]
"""
import json
import sys
import time
from fractions import Fraction
from math import log2
from pathlib import Path

plasma = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(plasma))
from erdos_699_off_diagonal_pade import growth_parameters, gcd_partial_sum  # noqa: E402
from erdos_699_off_diagonal_gcd_numeric import gcd_exponent_lower  # noqa: E402
from erdos_699_off_diagonal_gcd_bootstrap import bootstrap  # noqa: E402
from erdos_699_bft_prime_bootstrap import PrimeLogIntervals  # noqa: E402
from erdos_699_off_diagonal_explicit_pairs import pair_threshold  # noqa: E402

SEED = (9, 8, 1, 1)
if "--plasma" in sys.argv:
    two = json.loads((plasma / "erdos_699_two_three_off_diagonal.json").read_text())["records"]
    cof = json.loads((plasma / "erdos_699_index_5_cofactor_range.json").read_text())["sources"]
    jobs = [(dict(cof[0], primes=[3, 2]), (2, 3, 100, 5700)), (dict(two[0], primes=[3, 2]), (2, 3, 200, 5600)),
            (dict(two[1], primes=[3, 2]), (2, 3, 500, 5200))]
else:
    jobs = []
    for (A, B, C), fraction, edge in (((10, 9, 34), Fraction(95, 100), (2, 3, 200, 5400)),
                                      ((7, 6, 21), Fraction(90, 100), (2, 3, 300, 5100))):
        total, _ = gcd_partial_sum(A, B, C, 1000)
        ell = Fraction(int(total * fraction * 1000), 1000)  # rounded down
        assert ell < total * fraction
        c0, k0, record = growth_parameters(*SEED, A, B, C, ell, terms=1000)
        jobs.append((dict(record, primes=[3, 2]), edge))

theta = PrimeLogIntervals(10 ** 8)
rows = []
for source, edge in jobs:
    directions, requested = source["directions"], Fraction(source["gcd_log_rate"])
    t0 = time.time()
    for exponent in range(6, 13):
        analytic = gcd_exponent_lower(*directions, m0=10 ** exponent, theta_mode="log")
        if Fraction(analytic["ell_lower"]) > requested:
            break
    else:
        raise AssertionError(("no analytic gcd start through 10^12", directions))
    analytic.update({"edge": list(edge), "source_edge": list(edge), "requested_log_rate": str(requested)})
    finite = bootstrap(analytic, theta)
    assert finite["finite_interval_end"] == analytic["m0"] - 1 and Fraction(finite["minimum_margin"]) >= 0
    m0 = finite["finite_interval_start"]
    result = pair_threshold(source, edge, m0, gap=2, maximum_shift=2, separate_terms=True)
    K = result["threshold_power_of_ten"]
    row = {"directions": directions, "edge": list(edge), "targets": [edge[2] / 10000, edge[3] / 10000],
           "gcd_log_rate": str(requested), "gcd_partial_sum_1000": source["gcd_partial_sum"],
           "analytic_m0": analytic["m0"], "analytic_ell_lower": analytic["ell_lower"],
           "bootstrap_m0": m0, "bootstrap_intervals": finite["certified_intervals"],
           "bootstrap_minimum_margin": finite["minimum_margin"],
           "bootstrap_partition_sha256": finite["partition_sha256"],
           "threshold_power_of_ten": K, "threshold_bits": int(K * log2(10)) + 1,
           "pade_intervals": source["intervals"], "threshold": result, "seconds": round(time.time() - t0, 1)}
    print(json.dumps({k: row[k] for k in ("directions", "edge", "gcd_log_rate", "analytic_m0", "bootstrap_m0",
                                          "bootstrap_intervals", "threshold_power_of_ten", "threshold_bits",
                                          "seconds")}), flush=True)
    rows.append(row)
    json.dump({"scope": "Explicit starting heights for the pair alternatives used at 67376 mod 88200 (B5).",
               "height_variable": "h = n - 2, D = R = 2", "plasma_revision": "6ca84eeb1eb98dcb7012e2a628982cfc0b3b809d",
               "prime_log_certificate": theta.metadata, "records": rows}, open(sys.argv[2], "w"), indent=1)
print("largest threshold: %d bits" % max(r["threshold_bits"] for r in rows))
