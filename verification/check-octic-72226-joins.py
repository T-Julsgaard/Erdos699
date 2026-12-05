"""Verify exact gaps and height joins of the retained 72226 polynomial witnesses.

Usage: python verification/check-octic-72226-joins.py W14 FRONTIER.json
FRONTIER.json is emitted by check-octic-72226-branches.py. This checks the
stated corner witnesses. For a virtual pencil, its existence, coefficient
bound and nonvanishing are the hypotheses recorded in the archive.
"""

import argparse
import hashlib
import json
from functools import cache
from fractions import Fraction
from itertools import combinations_with_replacement
from math import floor, prod
from pathlib import Path


SCREEN_DIGEST = "42e504ccf8b046cae9b1a9df163e3c263d3dc8a04b256886d011d2a7bd2d154f"
PRIMES = (2, 3, 5, 7)
MODULI = (8, 9, 25, 49)
ROWS = (2, 1, 1, 0)
POINTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
SCALE = 10000


def prime_part(value, prime):
    part = 1
    while value % prime == 0:
        value //= prime
        part *= prime
    return part


def row_losses():
    assert tuple(72226 % m for m in MODULI) == ROWS
    losses = []
    for t in range(8):
        fixed_parts = [prime_part(abs(t - r), p) for p, r in zip(PRIMES, ROWS) if t != r]
        # A row with no selected prime also uses n-t >= n/2.
        losses.append((prod(fixed_parts) - 1).bit_length() + (t not in ROWS))
    return losses


def row_capacities(corner):
    return [
        max(0, SCALE - sum(SCALE - e for r, e in zip(ROWS, corner) if r == t))
        for t in range(8)
    ]


def explicit_orders(column):
    if "conic" in column:
        a, b, c, d, e, f = column["conic"]
        if (a, b, c) == (0, 1, 0):
            s, u = -e, -d
            assert 0 <= s <= 7 and 0 <= u <= 7 and s * u == f
        else:
            assert (a, b, c, d) == (0, 0, 1, 0) or (a, b, c, e) == (1, 0, 0, 0), column
            linear = e if c else d
            s, u = next((s, u) for s, u in combinations_with_replacement(range(8), 2)
                        if s + u == -linear and s * u == f)
        assert column["degree"] == 4
        return [(x == s) + (x == u) + (y == s) + (y == u) for x, y in POINTS]

    terms = {(x, y): value for x, y, value in column["poly"]}
    for s in range(8):
        for x_degree, y_degree in ((1, 0), (0, 1), (1, 1)):
            factors = {(x_degree, y_degree): 1}
            if s:
                factors[0, 0] = (-s) ** (x_degree + y_degree)
                if x_degree and y_degree:
                    factors[1, 0] = factors[0, 1] = -s
            if factors == terms:
                assert column["degree"] == x_degree + y_degree
                return [x_degree * (x == s) + y_degree * (y == s) for x, y in POINTS]
    raise ValueError(f"Unknown explicit column: {column}")


def column_bounds(column):
    degree = column["degree"]
    if column.get("virtual_block"):
        source = column["pair_source"]
        assert source["degree"] == degree
        if "point_requirements" in source:
            orders = {(x, y): order for x, y, order in source["point_requirements"]}
            recorded = [orders[x, y] for x, y in POINTS]
        else:
            recorded = [source["mu"][x + y] for x, y in POINTS]
        assert recorded == column["cover"]
        geometry = source["geometry"]
        monomials = (degree + 1) * (degree + 2) // 2
        # Each coefficient is bounded by the recorded height.
        bound = geometry["height_bits"] + (monomials - 1).bit_length()
        return bound, geometry["nonzero_for_n_ge_2_power"]

    orders = explicit_orders(column)
    assert all(proved >= required for proved, required in zip(orders, column["cover"], strict=True))
    # Each recognized column is a product of |X-s| and |Y-s| with 0 <= s <= 7.
    # For 9 <= j <= n-j these factors are positive and at most n.
    return 0, 4


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("frontier", type=Path)
    parser.add_argument("--height-bits", type=int, default=6957362)
    args = parser.parse_args()

    raw = (args.archive / "own/i8_screen_new2110.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SCREEN_DIGEST
    columns = json.loads(raw)["columns"]
    losses = row_losses()

    @cache
    def bounds(index):
        return column_bounds(columns[index])

    witnesses = json.loads(args.frontier.read_bytes())["certificates"]
    thresholds = []
    explicit = 0
    for witness in witnesses:
        weights = [(i, Fraction(w)) for i, w in witness["weights"]]
        assert all(w > 0 for _, w in weights)
        cover = [sum(w * columns[i]["cover"][k] for i, w in weights)
                 for k in range(len(POINTS))]
        mu = [min(cover[t * (t + 1) // 2:(t + 1) * (t + 2) // 2]) for t in range(8)]
        caps = row_capacities(witness["corner"])
        gap = sum(order * Fraction(cap, SCALE) for order, cap in zip(mu, caps))
        gap -= sum(w * columns[i]["degree"] for i, w in weights)
        assert gap > 0 and gap / sum(mu) == Fraction(witness["gap"])
        constant = sum(order * loss for order, loss in zip(mu, losses))
        # The inherited cofactor frontiers use u_p >= (n/200)^e_p.
        constant += 8 * sum(mu[r] * Fraction(e, SCALE) for r, e in zip(ROWS, witness["corner"]))
        constant += sum(w * bounds(i)[0] for i, w in weights)
        nonzero = max(bounds(i)[1] for i, _ in weights)
        thresholds.append(max(4, nonzero, floor(constant / gap) + 1))
        explicit += all(not columns[i].get("virtual_block") for i, _ in weights)

    maximum = max(thresholds, default=0)
    joined = sum(t <= args.height_bits for t in thresholds)
    print(f"Checked {len(witnesses)} positive gaps, including {explicit} with explicit columns only.")
    print(f"At 2^{args.height_bits}: {joined} height joins, maximum cutoff 2^{maximum}.")


if __name__ == "__main__":
    main()
