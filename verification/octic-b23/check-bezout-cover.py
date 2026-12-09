"""Certify a low-degree cover optimum, a quartic improvement and genus cutoffs."""

import json
from fractions import Fraction
from math import comb
from pathlib import Path
from runpy import run_path

from flint import fmpz_mat, nmod_mat


HERE = Path(__file__).resolve().parent


def check_cubics(points, lines, prices, denominator):
    cubic = run_path(str(HERE / "check-cubic-factor-obstructions.py"))
    nonrow = [line for line in sorted(lines)
              if len(line) >= 3 and len({sum(points[i]) for i in line}) > 1]
    incidences = [sum(1 << bit for bit, line in enumerate(nonrow) if i in line)
                  for i in range(len(points))]
    values, dx, dy = cubic["interpolation_rows"](points)
    positive = [i for i, price in enumerate(prices) if price]
    profiles = cubic["possible_multiplicities"](
        [points[i] for i in positive], [incidences[i] for i in positive],
        [prices[i] for i in positive], 3 * denominator,
    )
    checked = 0
    for support, double in profiles:
        matrix = [values[positive[i]] for i in support]
        if double is not None:
            i = positive[double]
            matrix.extend((dx[i], dy[i]))
        if nmod_mat(matrix, 1009).rank() != 10:
            assert fmpz_mat(matrix).rank() == 10, (support, double)
        checked += 1
    return checked


def quartic_support(points, coefficients):
    terms = {}
    symmetric_terms = [(a, d - a) for d in range(5) for a in range(d // 2 + 1)]
    for (a, b), coefficient in zip(symmetric_terms, coefficients, strict=True):
        terms[a, b] = terms[b, a] = coefficient
    assert any(value for (a, b), value in terms.items() if a + b == 4)
    shifted = {
        (i, j): sum(coefficient * comb(a, i) * comb(b, j) * 9**(a + b - i - j)
                    for (a, b), coefficient in terms.items() if a >= i and b >= j)
        for i, j in terms
    }
    assert shifted[0, 0] > 0 and min(shifted.values()) >= 0
    support = []
    for i, (x, y) in enumerate(points):
        if sum(c * x**a * y**b for (a, b), c in terms.items()):
            continue
        dx = sum(a * c * x**(a - 1) * y**b for (a, b), c in terms.items() if a)
        dy = sum(b * c * x**a * y**(b - 1) for (a, b), c in terms.items() if b)
        assert dx or dy
        support.append(i)
    return tuple(support)


def check_cover(cover, supports, weights, scale):
    coverage = [Fraction(0)] * len(weights)
    cost = Fraction(0)
    for fraction, degree, support in cover["columns"]:
        assert tuple(support) in supports[degree]
        amount = Fraction(fraction) / scale
        assert amount > 0
        cost += degree * amount
        for i in support:
            coverage[i] += amount
    assert all(value * scale >= weight for value, weight in zip(coverage, weights))
    assert cost == Fraction(cover["cost"])
    return cost


def genus_cutoff(weights, scale):
    norm_squared = sum(weight * weight for weight in weights)
    total = sum(weights)
    assert norm_squared < scale**2

    def margin(degree):
        return (2 * degree * scale - total)**2 - 4 * norm_squared * (degree**2 - 3 * degree + 11)

    degree = 4
    while 2 * degree * scale < total or margin(degree) < 0 or margin(degree + 1) < margin(degree):
        degree += 1
    return degree


def main():
    data = json.loads((HERE / "bezout-cover.json").read_bytes())
    obstructions = json.loads((HERE / "positive-line-obstructions.json").read_bytes())
    scale = obstructions["scale"]
    weights = next(entry["weights"] for entry in obstructions["certificates"]
                   if entry["corner"] == data["corner"])
    prices = data["dual"]
    denominator = data["dual_denominator"]
    points = run_path(str(HERE.parent / "check-octic-72226-joins.py"))["POINTS"]
    lines = run_path(str(HERE / "check-positive-line-obstructions.py"))["line_supports"](points)
    conics = set(map(tuple, json.loads((HERE.parent / "octic-b17" / "conics6.json").read_bytes())))
    assert len(prices) == len(points) and min(prices) >= 0 and max(prices) <= denominator
    assert all(sum(prices[i] for i in line) <= denominator for line in lines)
    assert sum(sorted(prices)[-5:]) <= 2 * denominator
    assert all(sum(prices[i] for i in conic) <= 2 * denominator for conic in conics)
    low, high = data["covers"]
    supports = {1: lines, 2: conics}
    optimum = check_cover(low, supports, weights, scale)
    assert optimum == Fraction(sum(w * p for w, p in zip(weights, prices)), scale * denominator)
    count = check_cubics(points, lines, prices, denominator)
    print(f"Degree at most three: optimum {optimum}, {count:,} overpriced cubic profiles excluded.")

    support = quartic_support(points, data["quartic_coefficients"])
    charge = Fraction(sum(prices[i] for i in support), denominator)
    assert charge > 4 and sum(weights[i] for i in support) <= 4 * scale
    supports[4] = {support}
    improvement = check_cover(high, supports, weights, scale)
    assert 1 < improvement < optimum
    print(f"Quartic: {len(support)} simple points, dual charge {charge}, cover cost {improvement}.")
    for entry in obstructions["certificates"]:
        cutoff = genus_cutoff(entry["weights"], scale)
        print(f"{entry['corner']}: original weight bound holds on irreducible factors of degree >= {cutoff}.")


if __name__ == "__main__":
    main()
