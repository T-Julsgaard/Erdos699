"""Exact replay of the branch certificates for the 58 open corners at 67376 mod 88200 (queue item B5, 5 December 2026).

The exploratory screen `i8_screen_n67376all.json` in Chhoda's archive leaves 58 lower corners with no positive gap.
Each corner is split by the borrowed pair alternatives for the primes 2 and 3 into four branches, with lower pairs
(.0047,.5699), (.0099,.5599), (.0199,.5199) and (.0499,0), taken coordinatewise with the corner. For every one of the
232 branches, `octic-67376/branch-certificates.json` stores nonnegative rational weights on columns of the screen's own
column pool. This script checks, in exact rational arithmetic, that the weighted product has multiplicity at least
mu_t at every point of row t, with mu_t the row minimum, and that

    gap = sum_t mu_t cap_t - sum_i w_i deg_i > 0,

where cap_t is the rough capacity of row t at the branch corner. It also lists the columns used, with their provenance,
and an estimate of the height above which each certificate applies.

Usage: python verification/check-octic-67376-branches.py PATH, where PATH is the `w14/own` directory of Chhoda's archive
(https://zenodo.org/records/23217290). The archived scripts are not executed. The LP that produced the weights is
`verification/octic-67376/solve-branch-lp.py` (scipy); it is not needed for the replay.
"""

import hashlib
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

SCREEN_SHA256 = "764a2a9542dec4ae3bfcd8cf21168aad0205e1b30b36dffc5b89759846963c9e"
POINTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
BRANCHES = [(47, 5699), (99, 5599), (199, 5199), (499, 0)]
CHHODA_BOUND_BITS = 1698583

directory = Path(sys.argv[1])
raw = (directory / "i8_screen_n67376all.json").read_bytes()
assert hashlib.sha256(raw).hexdigest() == SCREEN_SHA256, "screen file digest"
screen = json.loads(raw)
columns = screen["columns"]
result = screen["results"][0]
assert result["rows"] == [0, 2, 1, 1] and len(result["bad"]) == 58
certificates = json.loads((Path(__file__).parent / "octic-67376" / "branch-certificates.json").read_text())


def capacities(exponents):
    return [max(Q(0), 1 - sum(1 - Q(e, 10000) for r, e in zip(result["rows"], exponents) if r == t))
            for t in range(8)]


def coefficient_bits(column):
    """Crude bound on log2 |P(j,k)| - deg log2 n, used only for the height estimate."""
    if column.get("virtual_block"):
        degree = column["degree"]
        return column["pair_source"]["geometry"]["height_bits"] + math.log2((degree + 1) * (degree + 2) / 2)
    return 2 * math.log2(max(1, sum(abs(c) for c in column["conic"])))


def multiply(p, q):
    out = {}
    for (a, b), c in p.items():
        for (d, e), f in q.items():
            out[(a + d, b + e)] = out.get((a + d, b + e), 0) + c * f
    return {k: v for k, v in out.items() if v}


def shifted(p, x0, y0):
    """Coefficients of p(x0 + u, y0 + v)."""
    out = {}
    for (a, b), c in p.items():
        for i in range(a + 1):
            for j in range(b + 1):
                key = (i, j)
                out[key] = out.get(key, 0) + c * math.comb(a, i) * math.comb(b, j) * x0 ** (a - i) * y0 ** (b - j)
    return {k: v for k, v in out.items() if v}


def multiplicity(p, x0, y0):
    return min(i + j for i, j in shifted(p, x0, y0))


def quartic(conic):
    a, b, c, d, e, f = conic  # q = aX^2 + bXY + cY^2 + dX + eY + f, column = q(X,Y) q(Y,X)
    q = {k: v for k, v in {(2, 0): a, (1, 1): b, (0, 2): c, (1, 0): d, (0, 1): e, (0, 0): f}.items() if v}
    return multiply(q, {(j, i): v for (i, j), v in q.items()})


def check_cover(i):
    column = columns[i]
    if column.get("virtual_block"):
        required = {(x, y): m for x, y, m in column["pair_source"]["point_requirements"]}
        assert [required[p] for p in POINTS] == column["cover"], i
        assert column["pair_source"]["degree"] == column["degree"]
    else:
        p = quartic(column["conic"])
        assert max(a + b for a, b in p) == column["degree"] == 4
        assert all(multiplicity(p, *POINTS[k]) >= column["cover"][k] for k in range(36)), i


seen = set()
used = {}
least_gap = None
largest_threshold = 0
for record in certificates:
    corner, branch = record["corner"], record["branch"]
    assert corner in result["bad"] and tuple(branch) in BRANCHES
    seen.add((tuple(corner), tuple(branch)))
    exponents = [max(corner[0], branch[0]), max(corner[1], branch[1]), corner[2], corner[3]]
    weights = [(i, Q(w)) for i, w in record["weights"]]
    assert all(w > 0 for _, w in weights)
    for i, _ in weights:
        column = columns[i]
        assert column.get("unconditionally_nonzero") is True or column.get("virtual_block")
        used[i] = used.get(i, 0) + 1
    mu = [min(sum(w * columns[i]["cover"][k] for i, w in weights) for k in range(36) if sum(POINTS[k]) == t)
          for t in range(8)]
    total = sum(mu)
    gap = (sum(m * c for m, c in zip(mu, capacities(exponents)))
           - sum(w * columns[i]["degree"] for i, w in weights)) / total
    assert gap > 0 and gap == Q(record["gap"]), (corner, branch)
    least_gap = gap if least_gap is None or gap < least_gap else least_gap
    # generous constant: coefficient bits, the 1/1000 geometry term, 8 cofactor bits and 64 bits for smooth valuations
    constant = sum(float(w / total) * coefficient_bits(columns[i]) for i, w in weights) + 1 / 1000 + 8 + 64
    largest_threshold = max(largest_threshold, constant / float(gap))

assert len(seen) == len(certificates) == 4 * 58
for i in used:
    check_cover(i)
print(f"232 branch certificates (58 corners x 4 lower pairs) verified exactly; least normalized gap {float(least_gap):.6f}")
print("Explicit quartic covers recomputed from their conics; pencil covers match their point requirements")
cutoff = 40
for i in sorted(used):
    column = columns[i]
    if column.get("virtual_block"):
        source = column["pair_source"]
        geometry = source["geometry"]
        cutoff = max(cutoff, geometry["nonzero_for_n_ge_2_power"])
        print(f"  column {i}: virtual pencil of degree {column['degree']} from {source['file']} "
              f"(sha256 {source['sha256'][:12]}...), coefficient height {geometry['height_bits']} bits, "
              f"nonzero for n >= 2^{geometry['nonzero_for_n_ge_2_power']}; used {used[i]} times")
    else:
        print(f"  column {i}: explicit quartic from the conic {column['conic']}; used {used[i]} times")
print(f"Estimated height threshold at most {math.ceil(largest_threshold)} bits; nonvanishing cutoff 2^{cutoff}; "
      f"both below Chhoda's bound 2^{CHHODA_BOUND_BITS}")
assert largest_threshold < CHHODA_BOUND_BITS and cutoff < CHHODA_BOUND_BITS
print("All checks passed.")
