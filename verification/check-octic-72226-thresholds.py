"""Verify exact one-coordinate LP thresholds at the selected 72226 corner.

Usage: python verification/check-octic-72226-thresholds.py PATH
PATH is the w14 directory from Chhoda's archive. Standard library only.
"""

import argparse
import hashlib
import json
from fractions import Fraction
from itertools import accumulate
from math import floor, lcm
from pathlib import Path


PRIMES = (2, 3, 5, 7)
ROWS = (2, 1, 1, 0)
POINT_OFFSETS = tuple(accumulate(range(9)))
SCALE = 10000


def point_slice(row):
    return slice(POINT_OFFSETS[row], POINT_OFFSETS[row + 1])


def verify(archive):
    records = json.loads((Path(__file__).parent / "octic-72226/one-coordinate-certificates.json").read_bytes())
    source = (archive / "own/i8_screen_new2110.json").read_bytes()
    assert hashlib.sha256(source).hexdigest() == records["archive_sha256"]
    data = json.loads(source)
    screen_data, = data["results"]
    corner = records["corner"]
    assert tuple(screen_data["rows"]) == ROWS and corner in screen_data["bad"]
    columns = data["columns"]
    eligible = {j for j, column in enumerate(columns)
                if column.get("unconditionally_nonzero") is True or column.get("virtual_block")}
    gains = [max(Fraction(0), 1 - sum(1 - Fraction(e, SCALE) for e, r in zip(corner, ROWS) if r == t))
             for t in range(8)]
    assert set(ROWS) == {cert["row"] for cert in records["certificates"]}
    for certificate in records["certificates"]:
        row = certificate["row"]
        critical = Fraction(certificate["critical_gain"])
        weights = [(j, Fraction(weight)) for j, weight in certificate["weights"]]
        assert all(j in eligible and weight > 0 for j, weight in weights)
        point_cover = [sum(weight * columns[j]["cover"][k] for j, weight in weights) for k in range(36)]
        mu = [min(point_cover[point_slice(t)]) for t in range(8)]
        degree = sum(weight * columns[j]["degree"] for j, weight in weights)
        assert mu[row] > 0 and degree == sum(mu[t] * gains[t] for t in range(8) if t != row) + mu[row] * critical

        dual = [Fraction(weight) for weight in certificate["dual"]]
        assert len(dual) == 36 and min(dual) >= 0
        assert all(sum(dual[point_slice(t)]) >= (critical if t == row else gains[t]) for t in range(8))
        denominator = lcm(*(term.denominator for term in dual))
        numerators = [int(term * denominator) for term in dual]
        for j, column in enumerate(columns):
            assert sum(x * y for x, y in zip(numerators, column["cover"], strict=True)) <= denominator * column["degree"], j

        for index, prime in enumerate(PRIMES):
            if ROWS[index] != row:
                continue
            least_integer_target = corner[index] + floor((critical - gains[row]) * SCALE) + 1
            print(f"p={prime}: row gain must exceed {critical}; first target {least_integer_target}/{SCALE}")
    print(f"All three exact thresholds verified against the full pool of {len(columns)} archived columns.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    verify(parser.parse_args().archive)
