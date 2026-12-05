"""Verify the exact symmetric jet rank of an axis-factor column.

Usage: python verification/octic-b23/check-axis-jet.py INPUT.json OUTPUT.json
The input gives corner, mu, axis, residual_degree, degree, need and gain_units.
The output is a checked column record for check-octic-72226-joins.py.
"""

import argparse
import json
import runpy
from fractions import Fraction
from math import comb, floor, isqrt
from pathlib import Path

import flint
import numpy as np


PRIME = 2147483629


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    goal = json.loads(args.input.read_bytes())
    helpers = runpy.run_path(str(Path(__file__).resolve().parents[1] / "check-octic-72226-joins.py"))
    points = helpers["POINTS"]
    mu, axis = goal["mu"], goal["axis"]
    residual_degree = goal["residual_degree"]
    assert len(mu) == len(axis) == 8 and min(mu + axis) >= 0
    assert 2 * sum(axis) + residual_degree + 1 == goal["degree"]
    capacity = helpers["row_capacities"](goal["corner"])
    gain = sum(order * cap for order, cap in zip(mu, capacity)) - helpers["SCALE"] * goal["degree"]
    assert gain == goal["gain_units"] > 0
    assert all(PRIME % k for k in range(2, isqrt(PRIME) + 1))

    degree_range = range(residual_degree + 1)
    basis = [(a, d - a) for d in degree_range for a in range(d // 2 + 1)]
    orders = [(x, y, max(0, mu[x + y] - axis[x] - axis[y])) for x, y in points if x <= y]
    assert all(r <= residual_degree + 1 for _, _, r in orders)
    jets = [(x, y, a, b) for x, y, r in orders for a in range(r) for b in range(r - a)
            if x < y or a <= b]
    assert len(jets) == goal["need"] <= len(basis)
    print(f"Building {len(jets)} by {len(basis)} symmetric jet matrix.", flush=True)

    choose = np.array([[comb(i, k) % PRIME if k <= i else 0 for k in degree_range]
                       for i in degree_range], dtype=np.int64)
    powers = np.array([[pow(x, i, PRIME) for i in degree_range] for x in range(8)], dtype=np.int64)
    first, second = np.array(basis, dtype=np.int64).T
    degrees = np.arange(residual_degree + 1)
    matrix = flint.nmod_mat(len(jets), len(basis), PRIME)
    for row, (x, y, a, b) in enumerate(jets):
        x_terms = choose[:, a] * powers[x, np.maximum(0, degrees - a)] % PRIME
        y_terms = choose[:, b] * powers[y, np.maximum(0, degrees - b)] % PRIME
        one = x_terms[first] * y_terms[second] % PRIME
        other = x_terms[second] * y_terms[first] % PRIME
        values = np.where(first == second, one, (one + other) % PRIME)
        for column, value in enumerate(values.tolist()):
            if value:
                matrix[row, column] = value
    print("Checking exact rank.", flush=True)
    rank = matrix.rank()
    print(f"Rank {rank}/{len(jets)} modulo {PRIME}.", flush=True)
    assert rank == len(jets), "the symmetric jet map is not surjective"

    factors = {
        str([point for point in points if point[coordinate] == shift]): value
        for coordinate in range(2) for shift, value in enumerate(axis) if value
    }
    record = dict(corner=goal["corner"], row_multiplicities=mu, curve_exponents=factors,
                  curve_degree=2 * sum(axis), residual_degree=residual_degree, column_degree=goal["degree"],
                  rank=rank, symmetric_conditions=len(jets), symmetric_monomials=len(basis),
                  surjective=True, prime=PRIME)
    constant = helpers["jet_column_bounds"](record) + helpers["row_constant"](
        mu, goal["corner"], helpers["row_losses"]())
    gap = Fraction(gain, helpers["SCALE"])
    cutoff = floor(constant / gap) + 1
    print(f"Positive gain {gap}, bit cutoff {cutoff}.", flush=True)
    args.output.write_text(json.dumps(record) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
