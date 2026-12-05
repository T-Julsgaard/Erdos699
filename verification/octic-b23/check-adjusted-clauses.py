"""Find and check block-adjusted Padé clauses above the verified join height.

Usage: python verification/octic-b23/check-adjusted-clauses.py EDGES.json OPEN.json OUT.json
EDGES is the checked output of check-octic-72226-content.py. NumPy scouts the
strip parameter, and every output clause passes a directed ball-arithmetic check.
"""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from octic_squarecentre import PRIMES, ball, endpoint, factor  # noqa: E402


CENTRE = {3, 5}
SCALE = 10000


def scout(bounds, weights, corners, start, H):
    K = np.array([float(x.mid()) for x in bounds.slopes.values()])
    Z, omega, log_kappa, log_large = (float(x.mid()) for x in
                                     (bounds.z, bounds.omega, bounds.log_kappa, bounds.log_large_bound))
    allowance = weights.sum() * np.log(2)
    start_y = (start + 1) / H
    crossing = start_y
    if Z != omega:
        crossing = max(start_y, (2 * H + Z - omega - log_kappa - log_large) / (H * (Z - omega)))

    def margins(targets):
        credit = (1 - targets / SCALE) * weights
        breakpoints = np.maximum(credit / K, start_y)
        ys = np.column_stack((breakpoints, np.full(len(corners), crossing), np.full(len(corners), start_y)))
        debt = np.maximum(0, ys[:, :, None] * K - credit[:, None, :]).sum(axis=-1)
        large_m = (ys * Z - debt - 2) * H - Z - allowance + log_kappa
        small_term = (ys * omega - debt) * H - omega - allowance - log_large
        values = np.minimum(large_m, small_term)
        i = values.argmax(axis=1)
        r = np.arange(len(corners))
        return values[r, i], ys[r, i]

    lower = np.zeros(len(corners), dtype=int)
    upper = SCALE - corners.max(axis=1)
    while (upper - lower > 1).any():
        mid = (lower + upper) // 2
        scores, _ = margins(corners + mid[:, None])
        feasible = scores > 1
        lower = np.where(feasible, mid, lower)
        upper = np.where(feasible, upper, mid)
    _, ys = margins(corners + lower[:, None])
    return lower, ys


def margins(bounds, targets, y, start, H):
    strip = ball(y)
    if not strip * H > start:
        return False
    log_2 = arb(2).log()
    weights = {p: 2 if p in CENTRE else 1 for p in targets}
    debt = sum((strip * bounds.slopes[p] - ball(weights[p] * Fraction(SCALE - a, SCALE))).max(arb(0))
               for p, a in targets.items())
    allowance = sum(weights.values()) * log_2
    first = strip * bounds.z - debt - 2
    second = strip * bounds.omega - debt
    return (first > 0 and second > 0
            and first * H > bounds.z + allowance - bounds.log_kappa
            and second * H > bounds.omega + allowance + bounds.log_large_bound)


def read(path):
    return json.loads(path.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checked_edges", type=Path)
    parser.add_argument("open_corners", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--height-bits", type=int, default=72953120)
    args = parser.parse_args()
    if args.height_bits < 1:
        parser.error("--height-bits must be positive")
    ctx.prec = 384
    H = args.height_bits * arb(2).log()
    edges = read(args.checked_edges)["edges"]
    open_corners = np.array([e["corner"] for e in read(args.open_corners)["open_corners"]], dtype=int)
    open_corners = open_corners.reshape((-1, len(PRIMES)))
    best = [None] * len(open_corners)
    for edge in edges:
        P, Q = edge["P"], edge["Q"]
        left, right = set(factor(P)), set(factor(Q))
        assert (left <= CENTRE and right.isdisjoint(CENTRE)) or (right <= CENTRE and left.isdisjoint(CENTRE))
        bounds = endpoint(P, Q, tuple(edge["shape"]), Fraction(edge["G"]))
        assert bounds.omega > 0 and bounds.z > 0
        primes = tuple(bounds.slopes)
        weights = np.array([2 if p in CENTRE else 1 for p in primes])
        projected = open_corners[:, [PRIMES.index(p) for p in primes]]
        raises, ys = scout(bounds, weights, projected, edge["M0"], float(H.mid()))
        for i in np.flatnonzero(raises):
            delta = int(raises[i])
            if best[i] is not None and best[i][0] >= delta:
                continue
            targets = dict(zip(primes, (projected[i] + delta).tolist()))
            y = Fraction(round(ys[i] * 10**12), 10**12)
            if margins(bounds, targets, y, edge["M0"], H):
                best[i] = delta, dict(edge, targets=targets, strip=str(y))
    results = [b for b in best if b is not None]
    selected = {json.dumps(record, sort_keys=True): record for _, record in results}
    args.output.write_text(json.dumps({"edges": list(selected.values())}) + "\n", encoding="utf-8")
    highest = max((delta for delta, _ in results), default=0)
    print(f"{len(selected)} checked clauses raise the targets at {len(results)} of {len(best)} corners. "
          f"Largest uniform raise {highest}/{SCALE}.")


if __name__ == "__main__":
    main()
