"""Derivation of the 67376 frontier and endpoint checks of its 1,363 Pade edges (queue item B9, 5 December 2026).

Chhoda's archive derives the 19,335-corner frontier of the class 67376 mod 88200 (rows (0,2,1,1) for the primes
2,3,5,7) as follows (`w14/own/i8_frontier_67376.py` and the log `i8_screen_n67376all.log`): start from the record's
certified frontier for these rows (948 corners) and branch it on every edge of `i8_edges_67376_all98.json`. An edge
with targets {p: a_p} is the alternative "u_p > n^(a_p/10000) for some p", so a corner v with v_p < a_p for every
target prime is replaced by the corners obtained by raising one coordinate to its target. The minimal elements of the
result are the frontier. This script replays that derivation and compares it with the stored frontier, both in the
frontier file and in the screen whose certificates check-octic-67376.py replays.

It then checks every edge's endpoint inequalities in 384-bit ball arithmetic, as `check-eight-frontier.py --pade`
does for the single 7/6 edge of the class 20826 (Lemma alt of the paper with the square-centre transfer). All 1,363
edges have seeds P - Q = 1 split between the centre primes {5,7} on n - 1 and the outer primes {2,3}; P gets the rate
h = c + e - d and Q the rate c, each multiplied by the prime's exponent. For an outer prime the stored target a is the
ordinary threshold; for a centre prime the stored target t is the doubled one, and the check uses the smallest
ordinary threshold a = 2t - 9998 with (10000 + a) // 2 - 1 = t, whose doubling slack is 1/10000.

The content premise is not checked. Each edge's G is 49/50 of the asymptotic content rate of its shape, rounded
down to 1/1000; the script only recomputes that rate. At the class 20826 the corresponding premise is an archived
exploratory computation (root_product_content_8859.json) over a finite range plus an analytic tail.

Usage: python verification/check-octic-67376-edges.py PATH, where PATH is the `w14` directory of Chhoda's archive
(https://zenodo.org/records/23217290), extracted from erdos699_computations.tar.xz. Needs numpy and python-flint.
The archived scripts are not executed. About a minute.
"""

import hashlib
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, ctx

from octic_squarecentre import PRIMES, content_premise, endpoint, factor
CENTRE = {5, 7}
DIGESTS = {
    "weighted89_eight_squarecenter_certified_frontier.json": None,
    "own/i8_frontier_67376_base.json": None,
    "own/i8_edges_67376_all98.json": None,
    "own/i8_frontier_n67376all.json": None,
    "own/i8_screen_n67376all.json": "764a2a9542dec4ae3bfcd8cf21168aad0205e1b30b36dffc5b89759846963c9e",
}

root = Path(sys.argv[1])
data = {}
for name, expected in DIGESTS.items():
    raw = (root / name).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert expected is None or digest == expected, name
    data[name] = json.loads(raw)
    print(f"{name}: sha256 {digest}")

# ---------- 1. the derivation of the frontier ----------
record = [r for r in data["weighted89_eight_squarecenter_certified_frontier.json"]["by_rows"] if r["rows"] == [0, 2, 1, 1]]
assert len(record) == 1
base = data["own/i8_frontier_67376_base.json"]
assert base["rows"] == [0, 2, 1, 1] and sorted(map(tuple, base["frontier"])) == sorted(map(tuple, record[0]["frontier"]))
assert len(base["frontier"]) == 948


def minimal(vectors):
    a = np.unique(vectors, axis=0)
    keep = np.ones(len(a), bool)
    for i in range(0, len(a), 1000):
        block = a[i:i + 1000]
        below = (a[None, :, :] <= block[:, None, :]).all(2)
        equal = (a[None, :, :] == block[:, None, :]).all(2)
        keep[i:i + len(block)] = ~(below & ~equal).any(1)
    return a[keep]


def dominated(X, Y, strict):
    """For each row x of X: is some row y of Y with y <= x (and y != x when strict)?"""
    out = np.zeros(len(X), bool)
    for i in range(0, len(X), 200):
        block = X[i:i + 200]
        below = (Y[None, :, :] <= block[:, None, :]).all(2)
        if strict:
            below &= ~(Y[None, :, :] == block[:, None, :]).all(2)
        out[i:i + len(block)] = below.any(1)
    return out


edges = data["own/i8_edges_67376_all98.json"]["edges"]
assert len(edges) == 1363 and data["own/i8_edges_67376_all98.json"]["GFRAC"] == "49/50"
current = minimal(np.array(base["frontier"], dtype=np.int64))
active = 0
for edge in edges:
    targets = [(PRIMES.index(int(p)), a) for p, a in edge["targets"].items()]
    satisfied = np.zeros(len(current), bool)
    for k, a in targets:
        satisfied |= current[:, k] >= a
    if satisfied.all():
        continue
    active += 1
    kept = current[satisfied]
    parts = []
    for k, a in targets:
        raised = current[~satisfied].copy()
        raised[:, k] = a
        parts.append(raised)
    raised = minimal(np.concatenate(parts))
    raised = raised[~dominated(raised, kept, strict=False)]
    kept = kept[~dominated(kept, raised, strict=True)]
    current = np.concatenate([kept, raised])
derived = {tuple(v) for v in current.tolist()}
stored = {tuple(v) for v in data["own/i8_frontier_n67376all.json"]["frontier"]}
screen = data["own/i8_screen_n67376all.json"]["results"][0]
assert screen["rows"] == [0, 2, 1, 1]
assert derived == stored == {tuple(v) for v in screen["frontier"]} and len(derived) == 19335
print(f"Frontier: the 948 record corners branched on the 1363 edges (in file order; {active} change the frontier) "
      f"give exactly the 19335 stored corners")

# ---------- 2. endpoint inequalities of every edge ----------
ctx.prec = 384


height_log = 1_000_000 * arb(2).log()
rate_cache = {}
least = {"omega": None, "large": None, "small_m": None, "margin": None}


def track(key, value):
    if least[key] is None or value < least[key]:
        least[key] = value


for edge in edges:
    P, R = edge["P"], edge["Q"]
    left, right = factor(P), factor(R)
    assert P - R == 1 and (set(left) <= CENTRE) != (set(right) <= CENTRE)
    assert set(left) | set(right) == {int(p) for p in edge["targets"]}
    c, d, e = edge["shape"]
    assert c > d > 0 and e > 0
    G = Q(edge["G"])
    shape = (c, d, e)
    if shape not in rate_cache:
        rate_cache[shape] = content_premise(*shape)
    assert G == rate_cache[shape]
    M = edge["M0"]
    assert M >= 2000
    bounds = endpoint(P, R, shape, G)
    large = M * bounds.omega - bounds.log_large_bound
    small_m = 2 * height_log - (M + 1) * bounds.z
    assert bounds.omega > 0 and bounds.z > 0 and large > 0 and small_m > 0
    track("omega", bounds.omega)
    track("large", large)
    track("small_m", small_m)
    for p_text, stored_target in edge["targets"].items():
        p = int(p_text)
        assert 0 < stored_target < 10000
        ordinary = 2 * stored_target - 9998 if p in CENTRE else stored_target
        if p in CENTRE:
            assert -10000 < ordinary < 10000
            assert (10000 + ordinary) // 2 - 1 == stored_target
            slack = Q(10000 + ordinary, 20000) - Q(stored_target, 10000)
            assert slack == Q(1, 10000) and 2 * slack * 1_010_000 > 1
        margin, small = bounds.target_margins(p, ordinary, M, height_log)
        assert margin > 0 and small > 0, (edge, p)
        track("margin", margin)

print(f"Endpoints: all 1363 edges pass at 384 bits ({len(rate_cache)} shapes; each G is 49/50 of the asymptotic "
      f"content rate, which is assumed, not certified)")
print("Least values: " + ", ".join(f"{k} {float(v.mid()):.4g}" for k, v in least.items()))
print("All checks passed.")
