"""Check the six point weights on all nonsingular conic supports."""

import argparse
import json
from itertools import combinations
from math import comb, gcd
from pathlib import Path
from runpy import run_path

from flint import fmpz_mat


def positive_on_physical_quadrant(coefficients):
    a, b, c, d, e, f = coefficients
    return (a >= 0 and c >= 0 and (b >= 0 or 4 * a * c >= b * b)
            and d + 18 * a + 9 * b >= 0 and e + 9 * b + 18 * c >= 0
            and f + 9 * (d + e) + 81 * (a + b + c) > 0)


def read(path):
    return json.loads(path.read_bytes())


def nonsingular(coefficients):
    a, b, c, d, e, f = coefficients
    return 4*a*c*f - a*e*e - b*b*f + b*d*e - c*d*d != 0


def enumerate_supports(monomials):
    import numpy as np

    equations = set()
    for rows in combinations(monomials, 5):
        kernel, dimension = fmpz_mat(rows).nullspace()
        if dimension != 1:
            continue
        coefficients = tuple(int(kernel[i, 0]) for i in range(6))
        if not nonsingular(coefficients):
            continue
        divisor = gcd(*coefficients)
        if next(value for value in coefficients if value) < 0:
            divisor = -divisor
        equations.add(tuple(value // divisor for value in coefficients))

    equations = sorted(equations)
    # Bound every intermediate partial sum in the integer matrix product.
    assert 6 * max(abs(value) for row in equations for value in row) * max(map(max, monomials)) < 2**63
    evaluation = np.array(monomials, dtype=np.int64).T
    supports = set()
    for start in range(0, len(equations), 20000):
        batch = np.array(equations[start:start + 20000], dtype=np.int64)
        vanishes = (batch @ evaluation) == 0
        for row in vanishes[vanishes.sum(axis=1) >= 6]:
            supports.add(tuple(np.flatnonzero(row).tolist()))
    print(f"Enumerated {comb(len(monomials), 5)} point sets, {len(equations)} nonsingular conics "
          f"and {len(supports)} supports of size at least six.")
    return supports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exhaustive", action="store_true", help="regenerate every support using NumPy and FLINT")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    points = run_path(str(here.parent / "check-octic-72226-joins.py"))["POINTS"]
    monomials = [(x*x, x*y, y*y, x, y, 1) for x, y in points]
    data = read(here / "positive-line-obstructions.json")
    scale = data["scale"]
    supports = read(here.parent / "octic-b17" / "conics6.json")
    if args.exhaustive:
        assert enumerate_supports(monomials) == set(map(tuple, supports))
    positive = []
    for support in supports:
        kernel, dimension = fmpz_mat([monomials[i] for i in support]).nullspace()
        assert dimension == 1
        coefficients = tuple(int(kernel[i, 0]) for i in range(6))
        assert nonsingular(coefficients)
        observed = [i for i, terms in enumerate(monomials)
                    if sum(term * coefficient for term, coefficient in zip(terms, coefficients)) == 0]
        assert observed == support
        if positive_on_physical_quadrant(coefficients) or positive_on_physical_quadrant(tuple(-x for x in coefficients)):
            positive.append(support)
    print(f"Checked {len(supports)} archived conics, of which {len(positive)} pass the positivity test.")
    for certificate in data["certificates"]:
        weights = certificate["weights"]
        five = sum(sorted(weights, reverse=True)[:5])
        maximum = max(sum(weights[i] for i in support) for support in positive)
        archive_maximum = max(sum(weights[i] for i in support) for support in supports)
        assert max(five, maximum, archive_maximum) <= 2 * scale
        print(f"{certificate['corner']}: maximum weight {maximum}/{scale} for the positive conics, "
              f"{archive_maximum}/{scale} over all archived conics.")


if __name__ == "__main__":
    main()
