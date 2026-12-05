"""Check the six point weight certificates on the archived conic supports."""

import json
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


def main():
    here = Path(__file__).resolve().parent
    points = run_path(str(here.parent / "check-octic-72226-joins.py"))["POINTS"]
    monomials = [(x*x, x*y, y*y, x, y, 1) for x, y in points]
    data = read(here / "positive-line-obstructions.json")
    scale = data["scale"]
    supports = read(here.parent / "octic-b17" / "conics6.json")
    positive = []
    for support in supports:
        kernel, dimension = fmpz_mat([monomials[i] for i in support]).nullspace()
        assert dimension == 1
        coefficients = tuple(int(kernel[i, 0]) for i in range(6))
        a, b, c, d, e, f = coefficients
        assert 4*a*c*f - a*e*e - b*b*f + b*d*e - c*d*d != 0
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
