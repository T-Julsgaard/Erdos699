"""Use the B31 cover to check every quartic at the hard profile."""

import json
from fractions import Fraction
from itertools import combinations
from math import comb, gcd
from pathlib import Path
from runpy import run_path

from flint import fmpz_mat, nmod_mat


HERE = Path(__file__).resolve().parent
TERMS = [(a, d - a) for d in range(5) for a in range(d + 1)]


def jet_rows(x, y):
    return [
        [comb(a, i) * comb(b, j) * x**(a - i) * y**(b - j) if a >= i and b >= j else 0
         for a, b in TERMS]
        for i, j in TERMS
    ]


def kernel_curve(matrix):
    if nmod_mat(matrix, 1009).rank() == len(TERMS):
        return None
    kernel, dimension = fmpz_mat(matrix).nullspace()
    if not dimension:
        return None
    assert dimension == 1
    coefficients = tuple(int(kernel[i, 0]) for i in range(len(TERMS)))
    divisor = gcd(*coefficients)
    if next(value for value in coefficients if value) < 0:
        divisor = -divisor
    return tuple(value // divisor for value in coefficients)


def simple_intersections(support, evaluations):
    outside = sorted(set(range(len(evaluations))) - set(support))
    curves = set()
    pencils = 0
    for selected in combinations(support, 14):
        matrix = [evaluations[i] for i in selected]
        if nmod_mat(matrix, 1009).rank() == 14:
            continue
        rank = fmpz_mat(matrix).rank()
        if rank == 14:
            continue
        assert rank == 13
        pencils += 1
        for i in outside:
            curve = kernel_curve(matrix + [evaluations[i]])
            assert curve is not None
            curves.add(curve)
    return pencils, curves


def singular_intersections(support, jets, line_masks, distinct, doubles, triples):
    curves = set()
    checked = 0
    for selected in combinations(support, distinct):
        mask = sum(1 << i for i in selected)
        appearances = [(line, (line & mask).bit_count()) for line in line_masks]
        if any(count > 4 for _, count in appearances):
            continue
        forbidden = 0
        for line, count in appearances:
            if count >= (3 if triples else 4):
                forbidden |= line
        eligible = [i for i in selected if not (forbidden & (1 << i))]
        occupied = [line & mask for line, count in appearances if count == 3]
        for singular in combinations(eligible, doubles + triples):
            extra = sum(1 << i for i in singular)
            if any((line & extra).bit_count() >= 2 for line in occupied):
                continue
            matrix = [jets[i][0] for i in selected]
            for i in singular:
                matrix.extend(jets[i][1:(6 if triples else 3)])
            curve = kernel_curve(matrix)
            if curve is not None:
                curves.add(curve)
            checked += 1
    return checked, curves


def weight_bound(curves, jets, weights, scale):
    maximum = 0
    for coefficients in curves:
        orders = [
            next(a + b for (a, b), row in zip(TERMS, jet)
                 if sum(v * c for v, c in zip(row, coefficients)))
            for jet in jets
        ]
        maximum = max(maximum, sum(w * m for w, m in zip(weights, orders)))
    assert maximum <= 4 * scale
    return Fraction(maximum, scale)


def main():
    cover = json.loads((HERE / "bezout-cover.json").read_bytes())
    obstructions = json.loads((HERE / "positive-line-obstructions.json").read_bytes())
    weights = next(entry["weights"] for entry in obstructions["certificates"]
                   if entry["corner"] == cover["corner"])
    scale = obstructions["scale"]
    high = cover["covers"][1]
    (quartic,) = [(Fraction(a) / scale, support) for a, degree, support in high["columns"] if degree == 4]
    coefficient, support = quartic
    assert 4 * (Fraction(high["cost"]) - 1) <= 3 * coefficient
    assert sum(weights[i] for i in support) <= 4 * scale

    points = run_path(str(HERE.parent / "check-octic-72226-joins.py"))["POINTS"]
    jets = [jet_rows(x, y) for x, y in points]
    pencils, curves = simple_intersections(support, [jet[0] for jet in jets])
    maximum = weight_bound(curves, jets, weights, scale)
    print(f"Simple: {comb(len(support), 14)} sets, {pencils} pencils, "
          f"{len(curves)} extensions, maximum weight {maximum}.")

    line_supports = run_path(str(HERE / "check-positive-line-obstructions.py"))["line_supports"]
    line_masks = [sum(1 << support[i] for i in line)
                  for line in line_supports([points[i] for i in support]) if len(line) >= 3]
    for distinct, doubles, triples in [(13, 1, 0), (12, 2, 0), (12, 0, 1), (11, 3, 0)]:
        checked, curves = singular_intersections(support, jets, line_masks, distinct, doubles, triples)
        maximum = weight_bound(curves, jets, weights, scale)
        print(f"{doubles} double, {triples} triple: {checked} profiles, {len(curves)} curves, "
              f"maximum weight {maximum}.")


if __name__ == "__main__":
    main()
