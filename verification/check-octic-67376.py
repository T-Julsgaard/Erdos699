"""Exact certificates for the whole frontier of the class 67376 mod 88200 at index eight (queue items B5 and B8).

Chhoda's exploratory screen `i8_screen_n67376all.json` has 19,335 lower corners in the position pattern (0,2,1,1)
for the primes 2,3,5,7. It stores a primal LP solution for 19,277 of them and leaves 58 with no positive gap.

Part 1 (B8) replays the stored primal solutions. Part 2 (B5) splits each of the 58 corners by the borrowed pair
alternatives for the primes 2 and 3 into four branches, with lower pairs (.0047,.5699), (.0099,.5599), (.0199,.5199)
and (.0499,0) taken coordinatewise with the corner. The weights for the 232 branches are stored in
`octic-67376/branch-certificates.json`; they were found by `octic-67376/solve-branch-lp.py` (scipy, two minutes).

For every certificate the script checks, in exact rational arithmetic, that the weighted product of columns has
multiplicity at least mu_t at every point of row t, with mu_t the row minimum, and that

    gap = (sum_t mu_t cap_t - sum_i w_i deg_i) / sum_t mu_t > 0,

where cap_t is the rough capacity of row t at the corner. It then computes the constant in the form used by the
replayed 20826 certificate (check-eight-frontier.py): 1/1000 plus the weighted coefficient bounds, the smooth
valuations at the other rows and the cofactor term, and checks that constant / gap and every nonvanishing cutoff lie
below Chhoda's height bound 2^1698583. Coefficient bounds: 0 bits for X - s and Y - s, -2 bits for (X-s)(Y-s), since
0 < (j-s)(k-s) <= n^2/4; 2 log2 of the coefficient sum for the quartics q(X,Y) q(Y,X); and for a pencil the recorded
coefficient height plus log2 of its number of monomials. The covers of all explicit columns are recomputed from their
polynomials, and each pencil's cover is compared with its recorded point requirements.

Usage: python verification/check-octic-67376.py PATH, where PATH is the `w14/own` directory of Chhoda's archive
(https://zenodo.org/records/23217290). The archived scripts are not executed. About ten seconds.
With a second argument CERTIFIED.json (B22, verification/octic-b22/certified-pencils.json) the regenerated pencil
heights and cutoffs replace the recorded ones, checked against the B12 range 2^4348354.
"""

import hashlib
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

SCREEN_SHA256 = "764a2a9542dec4ae3bfcd8cf21168aad0205e1b30b36dffc5b89759846963c9e"
POINTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
PRIMES = (2, 3, 5, 7)
LOG64 = (64, 102, 149, 180)
BRANCHES = [(47, 5699), (99, 5599), (199, 5199), (499, 0)]
CHHODA_BOUND_BITS = 1698583

directory = Path(sys.argv[1])
# Optional B22 mode: PATH CERTIFIED.json BRANCHES.json BOUND_BITS. The regenerated pencils of
# verification/octic-b22/certify-pencils.py replace the recorded heights and cutoffs; the branch certificates come from
# the two pair alternatives with explicit thresholds (verification/octic-b22/pair-thresholds.json); and BOUND_BITS is
# the finite range of the class (a CRT bootstrap record), which must exceed every threshold and cutoff.
OVERRIDE = {}
BOUND_BITS = CHHODA_BOUND_BITS
BRANCH_FILE = Path(__file__).parent / "octic-67376" / "branch-certificates.json"
if len(sys.argv) > 2:
    for record in json.loads(Path(sys.argv[2]).read_text()):
        OVERRIDE[record["column"]] = (record["member_height_bits"], record["nonzero_for_n_ge_2_power"])
    BRANCH_FILE, BOUND_BITS = Path(sys.argv[3]), int(sys.argv[4])
    pairs = json.loads((Path(__file__).parent / "octic-b22" / "pair-thresholds.json").read_text())["records"]
    assert sorted(tuple(r["edge"]) for r in pairs) == [(2, 3, 200, 5400), (2, 3, 300, 5100)]
    assert all(r["threshold_bits"] < BOUND_BITS for r in pairs)
    # u > h^.02 or v > h^.54; u > h^.03 or v > h^.51 (h = n - 2, exponents of n weakened by 1/10000)
    BRANCHES = [(47, 5399), (199, 5099), (299, 0)]
    print(f"B22 mode: {len(OVERRIDE)} certified pencils, branches {BRANCHES}, pair thresholds "
          f"{[r['threshold_bits'] for r in pairs]} bits, bound 2^{BOUND_BITS}")
raw = (directory / "i8_screen_n67376all.json").read_bytes()
assert hashlib.sha256(raw).hexdigest() == SCREEN_SHA256, "screen file digest"
screen = json.loads(raw)
columns = screen["columns"]
result = screen["results"][0]
ROWS = result["rows"]
assert ROWS == [0, 2, 1, 1] and len(result["bad"]) == 58 and len(result["frontier"]) == 19335
for p, exponent in zip(PRIMES, LOG64):
    assert 2 ** (exponent - 1) < p ** 64 <= 2 ** exponent


# ---------- polynomials ----------
def multiply(p, q):
    out = {}
    for (a, b), c in p.items():
        for (d, e), f in q.items():
            out[(a + d, b + e)] = out.get((a + d, b + e), 0) + c * f
    return {k: v for k, v in out.items() if v}


def multiplicity(p, x0, y0):
    shifted = {}
    for (a, b), c in p.items():
        for i in range(a + 1):
            for j in range(b + 1):
                shifted[(i, j)] = shifted.get((i, j), 0) + c * math.comb(a, i) * math.comb(b, j) * x0 ** (a - i) * y0 ** (b - j)
    return min(i + j for (i, j), v in shifted.items() if v)


def line(s, variable):
    return {(1, 0) if variable == "X" else (0, 1): 1, **({(0, 0): -s} if s else {})}


ALLOWED = {}
for s in range(8):
    ALLOWED[frozenset(line(s, "X").items())] = ("X - s", Q(0))
    ALLOWED[frozenset(line(s, "Y").items())] = ("Y - s", Q(0))
    ALLOWED[frozenset(multiply(line(s, "X"), line(s, "Y")).items())] = ("(X-s)(Y-s)", Q(-2))


def column_data(i):
    """Return (kind, coefficient bound bits, nonvanishing cutoff bits) after checking the column's cover."""
    column = columns[i]
    if column.get("virtual_block"):
        source = column["pair_source"]
        if "point_requirements" in source:  # point jet: a multiplicity at each point
            required = {(x, y): m for x, y, m in source["point_requirements"]}
            assert [required[p] for p in POINTS] == column["cover"], i
        else:  # row jet: one multiplicity on each row
            assert [source["mu"][x + y] for x, y in POINTS] == column["cover"], i
        assert source["degree"] == column["degree"], i
        degree = column["degree"]
        monomials = Q(math.ceil(64 * math.log2((degree + 1) * (degree + 2) / 2)), 64)
        geometry = source["geometry"]
        if OVERRIDE:
            assert i in OVERRIDE, f"pencil column {i} not regenerated"
            return "pencil", Q(OVERRIDE[i][0]) + monomials, OVERRIDE[i][1]
        return "pencil", Q(geometry["height_bits"]) + monomials, geometry["nonzero_for_n_ge_2_power"]
    if "conic" in column:
        a, b, c, d, e, f = column["conic"]
        q = {k: v for k, v in {(2, 0): a, (1, 1): b, (0, 2): c, (1, 0): d, (0, 1): e, (0, 0): f}.items() if v}
        p = multiply(q, {(y, x): v for (x, y), v in q.items()})
        assert column.get("unconditionally_nonzero") is True and max(x + y for x, y in p) == column["degree"]
        bits = Q(math.ceil(128 * math.log2(max(1, sum(abs(v) for v in column["conic"])))), 64)
        kind = "quartic"
    else:
        p = {(x, y): c for x, y, c in column["poly"]}
        assert frozenset(p.items()) in ALLOWED, i
        kind, bits = ALLOWED[frozenset(p.items())]
        assert max(x + y for x, y in p) == column["degree"]
    assert all(multiplicity(p, *POINTS[k]) >= column["cover"][k] for k in range(36)), i
    return kind, bits, 40


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def capacities(exponents):
    return [max(Q(0), 1 - sum(1 - Q(e, 10000) for r, e in zip(ROWS, exponents) if r == t)) for t in range(8)]


cache = {}


def check(weights, exponents):
    """Exact gap, constant and cutoff of one certificate."""
    for i, w in weights:
        assert w > 0
        if i not in cache:
            cache[i] = column_data(i)
    mu = [min(sum(w * columns[i]["cover"][k] for i, w in weights) for k in range(36) if sum(POINTS[k]) == t)
          for t in range(8)]
    total = sum(mu)
    mu = [m / total for m in mu]
    weights = [(i, w / total) for i, w in weights]
    gap = sum(m * c for m, c in zip(mu, capacities(exponents))) - sum(w * columns[i]["degree"] for i, w in weights)
    constant = Q(1, 1000) + sum(w * cache[i][1] for i, w in weights)
    constant += sum(mu[t] * valuation(abs(t - r), p) * Q(bits, 64)
                    for p, r, bits in zip(PRIMES, ROWS, LOG64) for t in range(8) if t != r)
    constant += 8 * sum(mu[r] * Q(e, 10000) for r, e in zip(ROWS, exponents))
    assert gap > 0, exponents
    cutoff = max([40] + [cache[i][2] for i, _ in weights])
    return gap, constant / gap, cutoff


def report(label, results):
    least = min(g for g, _, _ in results)
    threshold = max(t for _, t, _ in results)
    cutoff = max(c for _, _, c in results)
    print(f"{label}: least gap {float(least):.3g}, largest height threshold {math.ceil(threshold)} bits, "
          f"largest nonvanishing cutoff {cutoff} bits")
    assert threshold < BOUND_BITS and cutoff < BOUND_BITS
    return threshold, cutoff


# ---------- part 1: the stored primal solutions ----------
bad = {tuple(v) for v in result["bad"]}
good = [v for v in result["frontier"] if tuple(v) not in bad]
assert len(good) == len(result["primal_ids"])
pool = [[(i, Q(w).limit_denominator(10 ** 6)) for i, w in p["weights"] if w > 0] for p in screen["primal_pool"]]
part1 = [check(pool[pid], v) for v, pid in zip(good, result["primal_ids"])]
used1 = {i for pid in set(result["primal_ids"]) for i, _ in pool[pid]}
report(f"Part 1: {len(good)} corners with stored solutions ({len(set(result['primal_ids']))} distinct)", part1)

# ---------- part 2: the 58 open corners, by branch ----------
certificates = json.loads(BRANCH_FILE.read_text())
seen = set()
part2 = []
used2 = set()
for record in certificates:
    corner, branch = record["corner"], record["branch"]
    assert tuple(corner) in bad and tuple(branch) in BRANCHES
    seen.add((tuple(corner), tuple(branch)))
    exponents = [max(corner[0], branch[0]), max(corner[1], branch[1]), corner[2], corner[3]]
    weights = [(i, Q(w)) for i, w in record["weights"]]
    used2 |= {i for i, _ in weights}
    gap, threshold, cutoff = check(weights, exponents)
    assert gap == Q(record["gap"])
    part2.append((gap, threshold, cutoff))
assert len(seen) == len(certificates) == len(BRANCHES) * len(bad)
report(f"Part 2: {len(certificates)} branch certificates for the {len(bad)} open corners", part2)

print("Pencils used (all covers match their recorded point or row requirements):")
for i in sorted(used1 | used2):
    if cache[i][0] == "pencil":
        source = columns[i]["pair_source"]
        print(f"  column {i}: degree {columns[i]['degree']}, {source['file']}, sha256 {source['sha256']}, "
              f"coefficient bound {float(cache[i][1]):.1f} bits, nonzero for n >= 2^{cache[i][2]}"
              f"{'' if i in used1 else ' (part 2 only)'}{'' if i in used2 else ' (part 1 only)'}")
kinds = {}
for i in used1 | used2:
    kinds[cache[i][0]] = kinds.get(cache[i][0], 0) + 1
print("Columns used by kind:", dict(sorted(kinds.items())), "- explicit covers recomputed from their polynomials")
print("All checks passed.")
